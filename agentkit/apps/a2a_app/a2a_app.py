# Copyright (c) 2025 Beijing Volcano Engine Technology Co., Ltd. and/or its affiliates.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import hashlib
import inspect
import json
import logging
import os
import uvicorn

from typing import Callable
from typing_extensions import override
from a2a.server.agent_execution import AgentExecutor
from a2a.server.agent_execution.context import RequestContext
from a2a.server.events.event_queue import EventQueue
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.tasks import InMemoryTaskStore
from a2a.server.tasks.task_store import TaskStore
from a2a.types import AgentCard
from starlette.applications import Starlette
from starlette.responses import JSONResponse, Response
from starlette.routing import Route
from starlette.requests import Request

from agentkit.apps.a2a_app.telemetry import telemetry
from agentkit.apps.base_app import BaseAgentkitApp
from agentkit.apps.utils import AGENTKIT_SPAN_ATTRIBUTES

logger = logging.getLogger(__name__)

try:
    # a2a-sdk 1.x
    from a2a.server.routes import create_agent_card_routes, create_jsonrpc_routes

    _A2A_1X = True
except ImportError:  # a2a-sdk 0.3.x
    from a2a.server.apps import A2AStarletteApplication

    _A2A_1X = False


def _agent_card_1x_payload(agent_card: AgentCard) -> dict:
    """Return a 1.x-shaped AgentCard payload accepted by AgentKit A2A Center.

    a2a-sdk's compatibility layer injects a top-level ``protocolVersion`` next
    to ``supportedInterfaces``. AgentKit A2A Center rejects that combination
    with ``protocolVersion and supportedInterfaces cannot be used together``.
    Keep the legacy shape on ``/.well-known/agent.json`` and serve this 1.x
    shape on the standard card path.
    """
    from a2a.server.request_handlers.response_helpers import agent_card_to_dict

    payload = agent_card_to_dict(agent_card)
    payload.pop("protocolVersion", None)
    # Keep the legacy ``url`` for clients that do not understand
    # ``supportedInterfaces`` yet (for example a 1.0-only card).
    if not payload.get("url") and payload.get("supportedInterfaces"):
        payload["url"] = payload["supportedInterfaces"][0]["url"]
    return payload


def _wrap_agent_executor_execute_func(execute_func: Callable) -> Callable:
    async def wrapper(*args, **kwargs):
        executor_instance: AgentExecutor = args[0]
        context: RequestContext = args[1]
        event_queue: EventQueue = args[2]

        with telemetry.tracer.start_as_current_span(
            name="a2a_invocation", attributes=AGENTKIT_SPAN_ATTRIBUTES
        ) as span:
            exception = None
            result = None
            try:
                result = await execute_func(
                    executor_instance, context=context, event_queue=event_queue
                )

            except Exception as e:
                logger.error("Invoke agent execute function failed: %s", e)
                exception = e
                raise e
            finally:
                # handler trace span and metrics
                telemetry.trace_a2a_agent(
                    execute_func,
                    span,
                    context,
                    result,
                    exception,
                )

        return result

    return wrapper


class AgentkitA2aApp(BaseAgentkitApp):
    def __init__(self) -> None:
        super().__init__()

        self._agent_executor: AgentExecutor | None = None
        self._task_store: TaskStore | None = None
        self._ping_func: Callable | None = None

    def agent_executor(self, **kwargs) -> Callable:
        """Wrap an AgentExecutor class, init it, then bind it to the app instance."""

        def wrapper(cls: type) -> type[AgentExecutor]:
            if not issubclass(cls, AgentExecutor):
                raise TypeError(
                    f"{cls.__name__} must inherit from `a2a.server.agent_execution.AgentExecutor`"
                )

            if self._agent_executor:
                raise RuntimeError("An executor is already bound to this app instance.")

            # Wrap the execute method for intercepting context and event_queue
            cls.execute = _wrap_agent_executor_execute_func(cls.execute)

            # Initialize and bind the executor instance
            self._agent_executor = cls(**kwargs)

            return cls

        return wrapper

    def task_store(self, **kwargs) -> Callable:
        """Wrap a TaskStore class, init it, then bind it to the app instance."""

        def wrapper(cls: type) -> type[TaskStore]:
            if not issubclass(cls, TaskStore):
                raise TypeError(
                    f"{cls.__name__} must inherit from `a2a.server.tasks.task_store.TaskStore`"
                )

            if self._task_store:
                raise RuntimeError(
                    "A task store is already bound to this app instance."
                )

            self._task_store = cls(**kwargs)
            return cls

        return wrapper

    def ping(self, func: Callable) -> Callable:
        """Register a zero-argument health check function and expose it via GET /ping.

        The function must accept no arguments and should return either a string or a dict.
        The response shape mirrors SimpleApp: {"status": <str|dict>}.
        """
        # Ensure zero-argument function similar to SimpleApp
        if len(list(inspect.signature(func).parameters.keys())) != 0:
            raise AssertionError(
                f"Health check function `{func.__name__}` should not receive any arguments."
            )

        self._ping_func = func
        return func

    def _format_ping_status(self, result: str | dict) -> dict:
        # Align behavior with SimpleApp: always wrap into {"status": result}
        if isinstance(result, (str, dict)):
            return {"status": result}
        logger.error(
            f"Health check function {getattr(self._ping_func, '__name__', 'unknown')} must return `dict` or `str` type."
        )
        return {"status": "error", "message": "Invalid response type."}

    async def ping_endpoint(self, request: Request) -> Response:
        if not self._ping_func:
            logger.error("Ping handler function is not set")
            return Response(status_code=404)

        try:
            result = (
                await self._ping_func()
                if inspect.iscoroutinefunction(self._ping_func)
                else self._ping_func()
            )
            payload = self._format_ping_status(result)
            return JSONResponse(content=payload)
        except Exception as e:
            logger.exception("Ping handler function failed: %s", e)
            return JSONResponse(
                content={"status": "error", "message": str(e)},
                status_code=500,
            )

    def add_env_detect_route(self, app: Starlette):
        def is_agentkit_runtime() -> bool:
            if os.getenv("RUNTIME_IAM_ROLE_TRN", ""):
                return True
            else:
                return False

        route = Route(
            "/env",
            endpoint=lambda request: JSONResponse(
                {"env": "agentkit" if is_agentkit_runtime() else "veadk"}
            ),
            methods=["GET"],
            name="env_detect",
        )
        app.routes.append(route)

    def add_ping_route(self, app: Starlette):
        app.add_route("/ping", self.ping_endpoint, methods=["GET"])

    def _build_a2a_app(self, agent_card: AgentCard) -> Starlette:
        """Build the A2A Starlette application without binding a socket.

        a2a-sdk 1.x removed ``A2AStarletteApplication``; use the route factory
        there.  a2a-sdk 0.3.x still provides ``A2AStarletteApplication`` and has
        no ``a2a.server.routes`` module, so fall back to it.  Both branches
        serve the historical ``/.well-known/agent.json`` path alongside the
        standard card path so existing discovery code keeps working.
        """
        if not self._agent_executor:
            raise RuntimeError(
                "At least one executor should be provided via `@agent_executor(...)`."
            )
        task_store = self._task_store
        if task_store is None:
            logger.warning(
                "No task store provided. You can provide a task store via `@task_store(...)`. Using in-memory task store instead."
            )
            task_store = InMemoryTaskStore()

        if not _A2A_1X:
            # a2a-sdk 0.3.x's DefaultRequestHandler does not accept agent_card;
            # the application owns the card route instead.
            handler = DefaultRequestHandler(
                agent_executor=self._agent_executor,
                task_store=task_store,
            )
            app = A2AStarletteApplication(
                agent_card=agent_card,
                http_handler=handler,
            ).build()
            # A2AStarletteApplication only serves the standard card path.  Add
            # the historical path for parity with the a2a 1.x branch.
            app.routes.append(
                Route(
                    "/.well-known/agent.json",
                    endpoint=lambda request: JSONResponse(
                        agent_card.model_dump(mode="json")
                    ),
                    methods=["GET"],
                    name="legacy_agent_card",
                )
            )
            return app

        handler = DefaultRequestHandler(
            agent_executor=self._agent_executor,
            task_store=task_store,
            agent_card=agent_card,
        )

        async def _serve_1x_card(request: Request) -> Response:
            payload = _agent_card_1x_payload(agent_card)
            body = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
            etag = f'"{hashlib.sha256(body.encode("utf-8")).hexdigest()[:32]}"'
            if request.headers.get("if-none-match") == etag:
                return Response(status_code=304, headers={"ETag": etag})
            return Response(
                content=body,
                media_type="application/json",
                headers={"ETag": etag},
            )

        return Starlette(
            routes=[
                Route(
                    "/.well-known/agent-card.json",
                    endpoint=_serve_1x_card,
                    methods=["GET"],
                ),
                *create_agent_card_routes(
                    agent_card, card_url="/.well-known/agent.json"
                ),
                *create_jsonrpc_routes(
                    handler,
                    rpc_url="/",
                    enable_v0_3_compat=True,
                ),
            ]
        )

    @override
    def run(self, agent_card: AgentCard, host: str, port: int = 8000):
        a2a_app = self._build_a2a_app(agent_card)

        # Register routes in the same style
        self.add_ping_route(a2a_app)
        self.add_env_detect_route(a2a_app)

        uvicorn.run(a2a_app, host=host, port=port)
