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
    CreateAPIKeyRequest,
    CreateAPIKeyResponse,
    DeleteAPIKeyRequest,
    DeleteAPIKeyResponse,
    GetAPIKeyRequest,
    GetAPIKeyResponse,
    ListAPIKeysRequest,
    ListAPIKeysResponse,
)


class AgentkitApiKeysClient(BaseAgentkitClient):
    """AgentKit api_keys 服务客户端。"""

    API_ACTIONS: ClassVar[dict[str, str]] = {
        "CreateAPIKey": "CreateAPIKey",
        "GetAPIKey": "GetAPIKey",
        "ListAPIKeys": "ListAPIKeys",
        "DeleteAPIKey": "DeleteAPIKey",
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
            service_name="api_keys",
        )

    def create_api_key(self, request: CreateAPIKeyRequest) -> CreateAPIKeyResponse:
        """调用 CreateAPIKey，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="CreateAPIKey",
            request=request,
            response_type=CreateAPIKeyResponse,
        )

    def get_api_key(self, request: GetAPIKeyRequest) -> GetAPIKeyResponse:
        """调用 GetAPIKey，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="GetAPIKey",
            request=request,
            response_type=GetAPIKeyResponse,
        )

    def list_api_keys(self, request: ListAPIKeysRequest) -> ListAPIKeysResponse:
        """调用 ListAPIKeys，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="ListAPIKeys",
            request=request,
            response_type=ListAPIKeysResponse,
        )

    def delete_api_key(self, request: DeleteAPIKeyRequest) -> DeleteAPIKeyResponse:
        """调用 DeleteAPIKey，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="DeleteAPIKey",
            request=request,
            response_type=DeleteAPIKeyResponse,
        )
