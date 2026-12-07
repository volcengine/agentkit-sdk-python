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
    CreateE2BAPIKeyRequest,
    CreateE2BAPIKeyResponse,
    CreateSessionRequest,
    CreateSessionResponse,
    CreateSessionSnapshotRequest,
    CreateSessionSnapshotResponse,
    CreateToolRequest,
    CreateToolResponse,
    DeleteE2BAPIKeyRequest,
    DeleteE2BAPIKeyResponse,
    DeleteSessionRequest,
    DeleteSessionResponse,
    DeleteSessionSnapshotRequest,
    DeleteSessionSnapshotResponse,
    DeleteToolRequest,
    DeleteToolResponse,
    GetSessionLogsRequest,
    GetSessionLogsResponse,
    GetSessionRequest,
    GetSessionResponse,
    GetSessionSnapshotRequest,
    GetSessionSnapshotResponse,
    GetToolRequest,
    GetToolResponse,
    GetToolWebshellEndpointRequest,
    GetToolWebshellEndpointResponse,
    ListE2BAPIKeysRequest,
    ListE2BAPIKeysResponse,
    ListSessionSnapshotsRequest,
    ListSessionSnapshotsResponse,
    ListSessionsRequest,
    ListSessionsResponse,
    ListToolMonitorDimensionValuesRequest,
    ListToolMonitorDimensionValuesResponse,
    ListToolTypesRequest,
    ListToolTypesResponse,
    ListToolsRequest,
    ListToolsResponse,
    PauseSessionRequest,
    PauseSessionResponse,
    ResumeSessionFromSnapshotRequest,
    ResumeSessionFromSnapshotResponse,
    ResumeSessionRequest,
    ResumeSessionResponse,
    SetSessionTtlRequest,
    SetSessionTtlResponse,
    UpdateToolRequest,
    UpdateToolResponse,
)


class AgentkitToolsClient(BaseAgentkitClient):
    """AgentKit tools 服务客户端。"""

    API_ACTIONS: ClassVar[dict[str, str]] = {
        "CreateTool": "CreateTool",
        "UpdateTool": "UpdateTool",
        "GetTool": "GetTool",
        "GetToolWebshellEndpoint": "GetToolWebshellEndpoint",
        "ListTools": "ListTools",
        "ListToolMonitorDimensionValues": "ListToolMonitorDimensionValues",
        "ListToolTypes": "ListToolTypes",
        "DeleteTool": "DeleteTool",
        "CreateE2BAPIKey": "CreateE2BAPIKey",
        "ListE2BAPIKeys": "ListE2BAPIKeys",
        "DeleteE2BAPIKey": "DeleteE2BAPIKey",
        "GetSession": "GetSession",
        "CreateSession": "CreateSession",
        "SetSessionTtl": "SetSessionTtl",
        "PauseSession": "PauseSession",
        "ResumeSession": "ResumeSession",
        "DeleteSession": "DeleteSession",
        "ListSessions": "ListSessions",
        "GetSessionLogs": "GetSessionLogs",
        "ListSessionSnapshots": "ListSessionSnapshots",
        "CreateSessionSnapshot": "CreateSessionSnapshot",
        "GetSessionSnapshot": "GetSessionSnapshot",
        "DeleteSessionSnapshot": "DeleteSessionSnapshot",
        "ResumeSessionFromSnapshot": "ResumeSessionFromSnapshot",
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
            service_name="tools",
        )

    def create_tool(self, request: CreateToolRequest) -> CreateToolResponse:
        """调用 CreateTool，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="CreateTool",
            request=request,
            response_type=CreateToolResponse,
        )

    def update_tool(self, request: UpdateToolRequest) -> UpdateToolResponse:
        """调用 UpdateTool，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="UpdateTool",
            request=request,
            response_type=UpdateToolResponse,
        )

    def get_tool(self, request: GetToolRequest) -> GetToolResponse:
        """调用 GetTool，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="GetTool",
            request=request,
            response_type=GetToolResponse,
        )

    def get_tool_webshell_endpoint(
        self, request: GetToolWebshellEndpointRequest
    ) -> GetToolWebshellEndpointResponse:
        """调用 GetToolWebshellEndpoint，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="GetToolWebshellEndpoint",
            request=request,
            response_type=GetToolWebshellEndpointResponse,
        )

    def list_tools(self, request: ListToolsRequest) -> ListToolsResponse:
        """调用 ListTools，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="ListTools",
            request=request,
            response_type=ListToolsResponse,
        )

    def list_tool_monitor_dimension_values(
        self, request: ListToolMonitorDimensionValuesRequest
    ) -> ListToolMonitorDimensionValuesResponse:
        """调用 ListToolMonitorDimensionValues，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="ListToolMonitorDimensionValues",
            request=request,
            response_type=ListToolMonitorDimensionValuesResponse,
        )

    def list_tool_types(self, request: ListToolTypesRequest) -> ListToolTypesResponse:
        """调用 ListToolTypes，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="ListToolTypes",
            request=request,
            response_type=ListToolTypesResponse,
        )

    def delete_tool(self, request: DeleteToolRequest) -> DeleteToolResponse:
        """调用 DeleteTool，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="DeleteTool",
            request=request,
            response_type=DeleteToolResponse,
        )

    def create_e2b_api_key(
        self, request: CreateE2BAPIKeyRequest
    ) -> CreateE2BAPIKeyResponse:
        """调用 CreateE2BAPIKey，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="CreateE2BAPIKey",
            request=request,
            response_type=CreateE2BAPIKeyResponse,
        )

    def list_e2b_api_keys(
        self, request: ListE2BAPIKeysRequest
    ) -> ListE2BAPIKeysResponse:
        """调用 ListE2BAPIKeys，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="ListE2BAPIKeys",
            request=request,
            response_type=ListE2BAPIKeysResponse,
        )

    def delete_e2b_api_key(
        self, request: DeleteE2BAPIKeyRequest
    ) -> DeleteE2BAPIKeyResponse:
        """调用 DeleteE2BAPIKey，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="DeleteE2BAPIKey",
            request=request,
            response_type=DeleteE2BAPIKeyResponse,
        )

    def get_session(self, request: GetSessionRequest) -> GetSessionResponse:
        """调用 GetSession，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="GetSession",
            request=request,
            response_type=GetSessionResponse,
        )

    def create_session(self, request: CreateSessionRequest) -> CreateSessionResponse:
        """调用 CreateSession，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="CreateSession",
            request=request,
            response_type=CreateSessionResponse,
        )

    def set_session_ttl(self, request: SetSessionTtlRequest) -> SetSessionTtlResponse:
        """调用 SetSessionTtl，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="SetSessionTtl",
            request=request,
            response_type=SetSessionTtlResponse,
        )

    def pause_session(self, request: PauseSessionRequest) -> PauseSessionResponse:
        """调用 PauseSession，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="PauseSession",
            request=request,
            response_type=PauseSessionResponse,
        )

    def resume_session(self, request: ResumeSessionRequest) -> ResumeSessionResponse:
        """调用 ResumeSession，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="ResumeSession",
            request=request,
            response_type=ResumeSessionResponse,
        )

    def delete_session(self, request: DeleteSessionRequest) -> DeleteSessionResponse:
        """调用 DeleteSession，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="DeleteSession",
            request=request,
            response_type=DeleteSessionResponse,
        )

    def list_sessions(self, request: ListSessionsRequest) -> ListSessionsResponse:
        """调用 ListSessions，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="ListSessions",
            request=request,
            response_type=ListSessionsResponse,
        )

    def get_session_logs(
        self, request: GetSessionLogsRequest
    ) -> GetSessionLogsResponse:
        """调用 GetSessionLogs，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="GetSessionLogs",
            request=request,
            response_type=GetSessionLogsResponse,
        )

    def list_session_snapshots(
        self, request: ListSessionSnapshotsRequest
    ) -> ListSessionSnapshotsResponse:
        """调用 ListSessionSnapshots，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="ListSessionSnapshots",
            request=request,
            response_type=ListSessionSnapshotsResponse,
        )

    def create_session_snapshot(
        self, request: CreateSessionSnapshotRequest
    ) -> CreateSessionSnapshotResponse:
        """调用 CreateSessionSnapshot，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="CreateSessionSnapshot",
            request=request,
            response_type=CreateSessionSnapshotResponse,
        )

    def get_session_snapshot(
        self, request: GetSessionSnapshotRequest
    ) -> GetSessionSnapshotResponse:
        """调用 GetSessionSnapshot，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="GetSessionSnapshot",
            request=request,
            response_type=GetSessionSnapshotResponse,
        )

    def delete_session_snapshot(
        self, request: DeleteSessionSnapshotRequest
    ) -> DeleteSessionSnapshotResponse:
        """调用 DeleteSessionSnapshot，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="DeleteSessionSnapshot",
            request=request,
            response_type=DeleteSessionSnapshotResponse,
        )

    def resume_session_from_snapshot(
        self, request: ResumeSessionFromSnapshotRequest
    ) -> ResumeSessionFromSnapshotResponse:
        """调用 ResumeSessionFromSnapshot，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="ResumeSessionFromSnapshot",
            request=request,
            response_type=ResumeSessionFromSnapshotResponse,
        )
