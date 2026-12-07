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
    ArchiveAgentRequest,
    ArchiveAgentResponse,
    CreateAgentRequest,
    CreateAgentResponse,
    DeleteAgentRequest,
    DeleteAgentResponse,
    GetAgentRequest,
    GetAgentResponse,
    ListAgentVersionsRequest,
    ListAgentVersionsResponse,
    ListAgentsRequest,
    ListAgentsResponse,
    UpdateAgentRequest,
    UpdateAgentResponse,
)


class AgentkitAgentsClient(BaseAgentkitClient):
    """AgentKit agents 服务客户端。"""

    API_ACTIONS: ClassVar[dict[str, str]] = {
        "GetAgent": "GetAgent",
        "ListAgents": "ListAgents",
        "UpdateAgent": "UpdateAgent",
        "ArchiveAgent": "ArchiveAgent",
        "DeleteAgent": "DeleteAgent",
        "ListAgentVersions": "ListAgentVersions",
        "CreateAgent": "CreateAgent",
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
            service_name="agents",
        )

    def get_agent(self, request: GetAgentRequest) -> GetAgentResponse:
        """调用 GetAgent，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="GetAgent",
            request=request,
            response_type=GetAgentResponse,
        )

    def list_agents(self, request: ListAgentsRequest) -> ListAgentsResponse:
        """调用 ListAgents，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="ListAgents",
            request=request,
            response_type=ListAgentsResponse,
        )

    def update_agent(self, request: UpdateAgentRequest) -> UpdateAgentResponse:
        """调用 UpdateAgent，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="UpdateAgent",
            request=request,
            response_type=UpdateAgentResponse,
        )

    def archive_agent(self, request: ArchiveAgentRequest) -> ArchiveAgentResponse:
        """调用 ArchiveAgent，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="ArchiveAgent",
            request=request,
            response_type=ArchiveAgentResponse,
        )

    def delete_agent(self, request: DeleteAgentRequest) -> DeleteAgentResponse:
        """调用 DeleteAgent，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="DeleteAgent",
            request=request,
            response_type=DeleteAgentResponse,
        )

    def list_agent_versions(
        self, request: ListAgentVersionsRequest
    ) -> ListAgentVersionsResponse:
        """调用 ListAgentVersions，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="ListAgentVersions",
            request=request,
            response_type=ListAgentVersionsResponse,
        )

    def create_agent(self, request: CreateAgentRequest) -> CreateAgentResponse:
        """调用 CreateAgent，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="CreateAgent",
            request=request,
            response_type=CreateAgentResponse,
        )
