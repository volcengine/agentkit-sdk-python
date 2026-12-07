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
    ArchiveDeploymentRequest,
    ArchiveDeploymentResponse,
    CreateDeploymentRequest,
    CreateDeploymentResponse,
    GetDeploymentRequest,
    GetDeploymentResponse,
    GetDeploymentRunRequest,
    GetDeploymentRunResponse,
    ListDeploymentRunsRequest,
    ListDeploymentRunsResponse,
    ListDeploymentsRequest,
    ListDeploymentsResponse,
    PauseDeploymentRequest,
    PauseDeploymentResponse,
    RunDeploymentRequest,
    RunDeploymentResponse,
    UnpauseDeploymentRequest,
    UnpauseDeploymentResponse,
    UpdateDeploymentRequest,
    UpdateDeploymentResponse,
)


class AgentkitDeploymentsClient(BaseAgentkitClient):
    """AgentKit deployments 服务客户端。"""

    API_ACTIONS: ClassVar[dict[str, str]] = {
        "CreateDeployment": "CreateDeployment",
        "GetDeployment": "GetDeployment",
        "ListDeployments": "ListDeployments",
        "UpdateDeployment": "UpdateDeployment",
        "ArchiveDeployment": "ArchiveDeployment",
        "PauseDeployment": "PauseDeployment",
        "UnpauseDeployment": "UnpauseDeployment",
        "RunDeployment": "RunDeployment",
        "GetDeploymentRun": "GetDeploymentRun",
        "ListDeploymentRuns": "ListDeploymentRuns",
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
            service_name="deployments",
        )

    def create_deployment(
        self, request: CreateDeploymentRequest
    ) -> CreateDeploymentResponse:
        """调用 CreateDeployment，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="CreateDeployment",
            request=request,
            response_type=CreateDeploymentResponse,
        )

    def get_deployment(self, request: GetDeploymentRequest) -> GetDeploymentResponse:
        """调用 GetDeployment，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="GetDeployment",
            request=request,
            response_type=GetDeploymentResponse,
        )

    def list_deployments(
        self, request: ListDeploymentsRequest
    ) -> ListDeploymentsResponse:
        """调用 ListDeployments，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="ListDeployments",
            request=request,
            response_type=ListDeploymentsResponse,
        )

    def update_deployment(
        self, request: UpdateDeploymentRequest
    ) -> UpdateDeploymentResponse:
        """调用 UpdateDeployment，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="UpdateDeployment",
            request=request,
            response_type=UpdateDeploymentResponse,
        )

    def archive_deployment(
        self, request: ArchiveDeploymentRequest
    ) -> ArchiveDeploymentResponse:
        """调用 ArchiveDeployment，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="ArchiveDeployment",
            request=request,
            response_type=ArchiveDeploymentResponse,
        )

    def pause_deployment(
        self, request: PauseDeploymentRequest
    ) -> PauseDeploymentResponse:
        """调用 PauseDeployment，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="PauseDeployment",
            request=request,
            response_type=PauseDeploymentResponse,
        )

    def unpause_deployment(
        self, request: UnpauseDeploymentRequest
    ) -> UnpauseDeploymentResponse:
        """调用 UnpauseDeployment，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="UnpauseDeployment",
            request=request,
            response_type=UnpauseDeploymentResponse,
        )

    def run_deployment(self, request: RunDeploymentRequest) -> RunDeploymentResponse:
        """调用 RunDeployment，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="RunDeployment",
            request=request,
            response_type=RunDeploymentResponse,
        )

    def get_deployment_run(
        self, request: GetDeploymentRunRequest
    ) -> GetDeploymentRunResponse:
        """调用 GetDeploymentRun，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="GetDeploymentRun",
            request=request,
            response_type=GetDeploymentRunResponse,
        )

    def list_deployment_runs(
        self, request: ListDeploymentRunsRequest
    ) -> ListDeploymentRunsResponse:
        """调用 ListDeploymentRuns，返回解析后的 Result。"""
        return self._invoke_api(
            api_action="ListDeploymentRuns",
            request=request,
            response_type=ListDeploymentRunsResponse,
        )
