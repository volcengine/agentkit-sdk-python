# Copyright (c) 2026 Beijing Volcano Engine Technology Co., Ltd. and/or its affiliates.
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


# Generated from AgentKit bdbe4710f3c6d9d306fd787b960f55373de9ee3e
# Do not edit manually; run tools/generate_agentkit_sdk.py.

from __future__ import annotations


from typing import ClassVar

from agentkit.client import BaseAgentkitClient

from .types import (
    CreateRouteRequest,
    CreateRouteResponse,
    DeleteEndpointRequest,
    DeleteEndpointResponse,
    ListEndpointsRequest,
    ListEndpointsResponse,
)


class AgentkitEndpointsClient(BaseAgentkitClient):
    """AgentKit endpoints 服务客户端。"""

    API_ACTIONS: ClassVar[dict[str, str]] = {
        "CreateRoute": "CreateRoute",
        "DeleteEndpoint": "DeleteEndpoint",
        "ListEndpoints": "ListEndpoints",
    }

    def __init__(
        self,
        access_key: str = "",
        secret_key: str = "",
        region: str = "",
        session_token: str = "",
    ) -> None:
        """初始化凭据、地域及服务接口表。"""
        super().__init__(
            access_key=access_key,
            secret_key=secret_key,
            region=region,
            session_token=session_token,
            service_name="endpoints",
        )

    def create_route(self, request: CreateRouteRequest) -> CreateRouteResponse:
        """调用 CreateRoute，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="CreateRoute",
            request=request,
            response_type=CreateRouteResponse,
        )

    def delete_endpoint(self, request: DeleteEndpointRequest) -> DeleteEndpointResponse:
        """调用 DeleteEndpoint，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="DeleteEndpoint",
            request=request,
            response_type=DeleteEndpointResponse,
        )

    def list_endpoints(self, request: ListEndpointsRequest) -> ListEndpointsResponse:
        """调用 ListEndpoints，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="ListEndpoints",
            request=request,
            response_type=ListEndpointsResponse,
        )
