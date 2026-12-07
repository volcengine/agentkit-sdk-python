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
    CreateEnvironmentResourceRequest,
    CreateEnvironmentResourceResponse,
    DeleteEnvironmentResourceRequest,
    DeleteEnvironmentResourceResponse,
    GetEnvironmentResourceRequest,
    GetEnvironmentResourceResponse,
    ListEnvironmentResourcesRequest,
    ListEnvironmentResourcesResponse,
    UpdateEnvironmentResourceRequest,
    UpdateEnvironmentResourceResponse,
)


class AgentkitEnvironmentResourcesClient(BaseAgentkitClient):
    """AgentKit environment_resources 服务客户端。"""

    API_ACTIONS: ClassVar[dict[str, str]] = {
        "CreateEnvironmentResource": "CreateEnvironmentResource",
        "GetEnvironmentResource": "GetEnvironmentResource",
        "ListEnvironmentResources": "ListEnvironmentResources",
        "UpdateEnvironmentResource": "UpdateEnvironmentResource",
        "DeleteEnvironmentResource": "DeleteEnvironmentResource",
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
            service_name="environment_resources",
        )

    def create_environment_resource(
        self, request: CreateEnvironmentResourceRequest
    ) -> CreateEnvironmentResourceResponse:
        """调用 CreateEnvironmentResource，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="CreateEnvironmentResource",
            request=request,
            response_type=CreateEnvironmentResourceResponse,
        )

    def get_environment_resource(
        self, request: GetEnvironmentResourceRequest
    ) -> GetEnvironmentResourceResponse:
        """调用 GetEnvironmentResource，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="GetEnvironmentResource",
            request=request,
            response_type=GetEnvironmentResourceResponse,
        )

    def list_environment_resources(
        self, request: ListEnvironmentResourcesRequest
    ) -> ListEnvironmentResourcesResponse:
        """调用 ListEnvironmentResources，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="ListEnvironmentResources",
            request=request,
            response_type=ListEnvironmentResourcesResponse,
        )

    def update_environment_resource(
        self, request: UpdateEnvironmentResourceRequest
    ) -> UpdateEnvironmentResourceResponse:
        """调用 UpdateEnvironmentResource，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="UpdateEnvironmentResource",
            request=request,
            response_type=UpdateEnvironmentResourceResponse,
        )

    def delete_environment_resource(
        self, request: DeleteEnvironmentResourceRequest
    ) -> DeleteEnvironmentResourceResponse:
        """调用 DeleteEnvironmentResource，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="DeleteEnvironmentResource",
            request=request,
            response_type=DeleteEnvironmentResourceResponse,
        )
