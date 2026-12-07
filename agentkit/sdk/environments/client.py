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
    CreateDevboxInstanceRequest,
    CreateDevboxInstanceResponse,
    CreateEnvironmentRequest,
    CreateEnvironmentResponse,
    CreateEnvironmentWithImageBuildRequest,
    CreateEnvironmentWithImageBuildResponse,
    DeleteDevboxInstanceRequest,
    DeleteDevboxInstanceResponse,
    DeleteEnvironmentRequest,
    DeleteEnvironmentResponse,
    ExecuteDevboxInstanceCommandRequest,
    ExecuteDevboxInstanceCommandResponse,
    GetDevboxInstanceCommandResultRequest,
    GetDevboxInstanceCommandResultResponse,
    GetDevboxInstanceRequest,
    GetDevboxInstanceResponse,
    GetEnvironmentBuildStatusRequest,
    GetEnvironmentBuildStatusResponse,
    GetEnvironmentRequest,
    GetEnvironmentResponse,
    ListDevboxInstancesRequest,
    ListDevboxInstancesResponse,
    ListEnvironmentsRequest,
    ListEnvironmentsResponse,
    RebootDevboxInstanceRequest,
    RebootDevboxInstanceResponse,
    StartDevboxInstanceRequest,
    StartDevboxInstanceResponse,
    StopDevboxInstanceRequest,
    StopDevboxInstanceResponse,
    UpdateEnvironmentRequest,
    UpdateEnvironmentResponse,
)


class AgentkitEnvironmentsClient(BaseAgentkitClient):
    """AgentKit environments 服务客户端。"""

    API_ACTIONS: ClassVar[dict[str, str]] = {
        "CreateEnvironment": "CreateEnvironment",
        "CreateEnvironmentWithImageBuild": "CreateEnvironmentWithImageBuild",
        "GetEnvironmentBuildStatus": "GetEnvironmentBuildStatus",
        "CreateDevboxInstance": "CreateDevboxInstance",
        "ExecuteDevboxInstanceCommand": "ExecuteDevboxInstanceCommand",
        "GetDevboxInstanceCommandResult": "GetDevboxInstanceCommandResult",
        "GetDevboxInstance": "GetDevboxInstance",
        "ListDevboxInstances": "ListDevboxInstances",
        "StartDevboxInstance": "StartDevboxInstance",
        "StopDevboxInstance": "StopDevboxInstance",
        "RebootDevboxInstance": "RebootDevboxInstance",
        "DeleteDevboxInstance": "DeleteDevboxInstance",
        "GetEnvironment": "GetEnvironment",
        "ListEnvironments": "ListEnvironments",
        "UpdateEnvironment": "UpdateEnvironment",
        "DeleteEnvironment": "DeleteEnvironment",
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
            service_name="environments",
        )

    def create_environment(
        self, request: CreateEnvironmentRequest
    ) -> CreateEnvironmentResponse:
        """调用 CreateEnvironment，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="CreateEnvironment",
            request=request,
            response_type=CreateEnvironmentResponse,
        )

    def create_environment_with_image_build(
        self, request: CreateEnvironmentWithImageBuildRequest
    ) -> CreateEnvironmentWithImageBuildResponse:
        """调用 CreateEnvironmentWithImageBuild，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="CreateEnvironmentWithImageBuild",
            request=request,
            response_type=CreateEnvironmentWithImageBuildResponse,
        )

    def get_environment_build_status(
        self, request: GetEnvironmentBuildStatusRequest
    ) -> GetEnvironmentBuildStatusResponse:
        """调用 GetEnvironmentBuildStatus，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="GetEnvironmentBuildStatus",
            request=request,
            response_type=GetEnvironmentBuildStatusResponse,
        )

    def create_devbox_instance(
        self, request: CreateDevboxInstanceRequest
    ) -> CreateDevboxInstanceResponse:
        """调用 CreateDevboxInstance，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="CreateDevboxInstance",
            request=request,
            response_type=CreateDevboxInstanceResponse,
        )

    def execute_devbox_instance_command(
        self, request: ExecuteDevboxInstanceCommandRequest
    ) -> ExecuteDevboxInstanceCommandResponse:
        """调用 ExecuteDevboxInstanceCommand，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="ExecuteDevboxInstanceCommand",
            request=request,
            response_type=ExecuteDevboxInstanceCommandResponse,
        )

    def get_devbox_instance_command_result(
        self, request: GetDevboxInstanceCommandResultRequest
    ) -> GetDevboxInstanceCommandResultResponse:
        """调用 GetDevboxInstanceCommandResult，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="GetDevboxInstanceCommandResult",
            request=request,
            response_type=GetDevboxInstanceCommandResultResponse,
        )

    def get_devbox_instance(
        self, request: GetDevboxInstanceRequest
    ) -> GetDevboxInstanceResponse:
        """调用 GetDevboxInstance，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="GetDevboxInstance",
            request=request,
            response_type=GetDevboxInstanceResponse,
        )

    def list_devbox_instances(
        self, request: ListDevboxInstancesRequest
    ) -> ListDevboxInstancesResponse:
        """调用 ListDevboxInstances，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="ListDevboxInstances",
            request=request,
            response_type=ListDevboxInstancesResponse,
        )

    def start_devbox_instance(
        self, request: StartDevboxInstanceRequest
    ) -> StartDevboxInstanceResponse:
        """调用 StartDevboxInstance，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="StartDevboxInstance",
            request=request,
            response_type=StartDevboxInstanceResponse,
        )

    def stop_devbox_instance(
        self, request: StopDevboxInstanceRequest
    ) -> StopDevboxInstanceResponse:
        """调用 StopDevboxInstance，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="StopDevboxInstance",
            request=request,
            response_type=StopDevboxInstanceResponse,
        )

    def reboot_devbox_instance(
        self, request: RebootDevboxInstanceRequest
    ) -> RebootDevboxInstanceResponse:
        """调用 RebootDevboxInstance，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="RebootDevboxInstance",
            request=request,
            response_type=RebootDevboxInstanceResponse,
        )

    def delete_devbox_instance(
        self, request: DeleteDevboxInstanceRequest
    ) -> DeleteDevboxInstanceResponse:
        """调用 DeleteDevboxInstance，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="DeleteDevboxInstance",
            request=request,
            response_type=DeleteDevboxInstanceResponse,
        )

    def get_environment(self, request: GetEnvironmentRequest) -> GetEnvironmentResponse:
        """调用 GetEnvironment，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="GetEnvironment",
            request=request,
            response_type=GetEnvironmentResponse,
        )

    def list_environments(
        self, request: ListEnvironmentsRequest
    ) -> ListEnvironmentsResponse:
        """调用 ListEnvironments，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="ListEnvironments",
            request=request,
            response_type=ListEnvironmentsResponse,
        )

    def update_environment(
        self, request: UpdateEnvironmentRequest
    ) -> UpdateEnvironmentResponse:
        """调用 UpdateEnvironment，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="UpdateEnvironment",
            request=request,
            response_type=UpdateEnvironmentResponse,
        )

    def delete_environment(
        self, request: DeleteEnvironmentRequest
    ) -> DeleteEnvironmentResponse:
        """调用 DeleteEnvironment，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="DeleteEnvironment",
            request=request,
            response_type=DeleteEnvironmentResponse,
        )
