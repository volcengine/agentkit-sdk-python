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
    ArchiveMemoryStoreRequest,
    ArchiveMemoryStoreResponse,
    CreateMemoryStoreRequest,
    CreateMemoryStoreResponse,
    DeleteMemoryStoreRequest,
    DeleteMemoryStoreResponse,
    GetMemoryStoreRequest,
    GetMemoryStoreResponse,
    ListMemoryStoresRequest,
    ListMemoryStoresResponse,
    UpdateMemoryStoreRequest,
    UpdateMemoryStoreResponse,
)


class AgentkitMemoryStoresClient(BaseAgentkitClient):
    """AgentKit memory_stores 服务客户端。"""

    API_ACTIONS: ClassVar[dict[str, str]] = {
        "CreateMemoryStore": "CreateMemoryStore",
        "ListMemoryStores": "ListMemoryStores",
        "GetMemoryStore": "GetMemoryStore",
        "UpdateMemoryStore": "UpdateMemoryStore",
        "ArchiveMemoryStore": "ArchiveMemoryStore",
        "DeleteMemoryStore": "DeleteMemoryStore",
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
            service_name="memory_stores",
        )

    def create_memory_store(
        self, request: CreateMemoryStoreRequest
    ) -> CreateMemoryStoreResponse:
        """调用 CreateMemoryStore，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="CreateMemoryStore",
            request=request,
            response_type=CreateMemoryStoreResponse,
        )

    def list_memory_stores(
        self, request: ListMemoryStoresRequest
    ) -> ListMemoryStoresResponse:
        """调用 ListMemoryStores，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="ListMemoryStores",
            request=request,
            response_type=ListMemoryStoresResponse,
        )

    def get_memory_store(
        self, request: GetMemoryStoreRequest
    ) -> GetMemoryStoreResponse:
        """调用 GetMemoryStore，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="GetMemoryStore",
            request=request,
            response_type=GetMemoryStoreResponse,
        )

    def update_memory_store(
        self, request: UpdateMemoryStoreRequest
    ) -> UpdateMemoryStoreResponse:
        """调用 UpdateMemoryStore，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="UpdateMemoryStore",
            request=request,
            response_type=UpdateMemoryStoreResponse,
        )

    def archive_memory_store(
        self, request: ArchiveMemoryStoreRequest
    ) -> ArchiveMemoryStoreResponse:
        """调用 ArchiveMemoryStore，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="ArchiveMemoryStore",
            request=request,
            response_type=ArchiveMemoryStoreResponse,
        )

    def delete_memory_store(
        self, request: DeleteMemoryStoreRequest
    ) -> DeleteMemoryStoreResponse:
        """调用 DeleteMemoryStore，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="DeleteMemoryStore",
            request=request,
            response_type=DeleteMemoryStoreResponse,
        )
