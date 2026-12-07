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


from typing import Any, ClassVar

from pydantic import BaseModel, Field, model_serializer


class DeploymentsBaseModel(BaseModel):
    """AgentKit deployments 接口的基础模型。"""

    model_config = {"populate_by_name": True, "arbitrary_types_allowed": True}

    _nullable_fields: ClassVar[frozenset[str]] = frozenset()

    @model_serializer(mode="wrap")
    def _serialize_nullable(self, handler, info):
        """省略未设置字段，保留契约允许且调用方显式传入的 null。"""
        result = handler(self)
        if info.exclude_none:
            for name in self.model_fields_set & self._nullable_fields:
                if getattr(self, name) is None:
                    field = type(self).model_fields[name]
                    key = field.alias if info.by_alias else name
                    result[key] = None
        return result


class ControlDeploymentScheduleInput(DeploymentsBaseModel):
    """AgentKit 契约模型 ControlDeploymentScheduleInput。"""

    type: str | None = Field(None, alias="Type", description="调度类型")
    expression: str | None = Field(None, alias="Expression", description="调度表达式")
    timezone: str | None = Field(None, alias="Timezone", description="IANA 时区")


class ControlCreateDeploymentRequest(DeploymentsBaseModel):
    """AgentKit 契约模型 ControlCreateDeploymentRequest。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(["schedule"])
    name: str = Field(..., alias="Name", description="名称")
    agent_id: str = Field(..., alias="AgentID", description="Agent / Harness ID")
    agent_version: int | None = Field(
        None, alias="AgentVersion", description="Harness 版本"
    )
    environment_id: str = Field(..., alias="EnvironmentId", description="目标环境")
    initial_events: list[Any] = Field(
        ..., alias="InitialEvents", description="初始事件"
    )
    description: str | None = Field(None, alias="Description", description="描述")
    metadata: dict[str, str] | None = Field(
        None, alias="Metadata", description="调用方元数据"
    )
    schedule: ControlDeploymentScheduleInput | None = Field(
        None, alias="Schedule", description="自动触发调度"
    )
    runtime_id: str | None = Field(
        None, alias="RuntimeId", description="物理 AgentKit Runtime ID"
    )
    runtime_template_id: str | None = Field(
        None,
        alias="RuntimeTemplateId",
        description="self-hosted 兼容模型路由的 RuntimeTemplate ID",
    )
    runtime_type: str | None = Field(
        None, alias="RuntimeType", description="self-hosted 兼容模型路由的 Runtime 类型"
    )
    ark_api_key_name: str | None = Field(
        None, alias="ArkApiKeyName", description="方舟模型 Key 名称引用"
    )
    client_token: str | None = Field(None, alias="ClientToken", description="幂等令牌")
    project_name: str | None = Field(
        None, alias="ProjectName", description="资源归属项目"
    )


class ControlDeploymentSchedule(DeploymentsBaseModel):
    """AgentKit 契约模型 ControlDeploymentSchedule。"""

    type: str = Field(..., alias="Type", description="调度类型")
    expression: str = Field(..., alias="Expression", description="调度表达式")
    timezone: str = Field(..., alias="Timezone", description="IANA 时区")
    last_run_at: str | None = Field(
        None, alias="LastRunAt", description="最近一次自动触发时间"
    )
    upcoming_runs_at: list[str] = Field(
        ..., alias="UpcomingRunsAt", description="未来触发时间"
    )


class ControlDeploymentResult(DeploymentsBaseModel):
    """AgentKit 契约模型 ControlDeploymentResult。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(
        ["schedule", "paused_reason"]
    )
    type: str = Field(..., alias="Type", description="资源类型")
    deployment_id: str = Field(..., alias="DeploymentId", description="Deployment ID")
    name: str = Field(..., alias="Name", description="名称")
    description: str | None = Field(None, alias="Description", description="描述")
    environment_id: str = Field(..., alias="EnvironmentId", description="目标环境")
    initial_events: list[Any] = Field(
        ..., alias="InitialEvents", description="初始事件"
    )
    metadata: dict[str, str] = Field(..., alias="Metadata", description="调用方元数据")
    schedule: ControlDeploymentSchedule | None = Field(
        None, alias="Schedule", description="自动触发调度"
    )
    status: str = Field(..., alias="Status", description="状态")
    paused_reason: Any | None = Field(
        None, alias="PausedReason", description="暂停原因"
    )
    archived_at: str | None = Field(None, alias="ArchivedAt", description="归档时间")
    created_at: str = Field(..., alias="CreatedAt", description="创建时间")
    updated_at: str = Field(..., alias="UpdatedAt", description="更新时间")
    revision: int = Field(..., alias="Revision", description="版本号")
    runtime_id: str | None = Field(
        None, alias="RuntimeId", description="物理 AgentKit Runtime ID"
    )
    runtime_template_id: str | None = Field(
        None,
        alias="RuntimeTemplateId",
        description="self-hosted 兼容模型路由的 RuntimeTemplate ID",
    )
    runtime_type: str | None = Field(
        None, alias="RuntimeType", description="self-hosted 兼容模型路由的 Runtime 类型"
    )
    ark_api_key_name: str | None = Field(
        None, alias="ArkApiKeyName", description="方舟模型 Key 名称引用"
    )
    workspace_id: str | None = Field(
        None, alias="WorkspaceId", description="兼容可选字段"
    )
    agent_id: str = Field(..., alias="AgentID", description="已固定的 Agent ID")
    agent_version: int = Field(
        ..., alias="AgentVersion", description="已固定的 Agent 版本"
    )


class ControlGetDeploymentRequest(DeploymentsBaseModel):
    """AgentKit 契约模型 ControlGetDeploymentRequest。"""

    deployment_id: str = Field(..., alias="DeploymentId", description="Deployment ID")


class ControlListDeploymentsRequest(DeploymentsBaseModel):
    """AgentKit 契约模型 ControlListDeploymentsRequest。"""

    environment_id: str | None = Field(
        None, alias="EnvironmentId", description="按环境过滤"
    )
    agent_id: str | None = Field(None, alias="AgentID", description="按 Agent 过滤")
    status: str | None = Field(None, alias="Status", description="按状态过滤")
    include_archived: bool | None = Field(
        None, alias="IncludeArchived", description="是否包含已归档"
    )
    max_results: int | None = Field(None, alias="MaxResults", description="每页数量")
    next_token: str | None = Field(None, alias="NextToken", description="分页游标")
    project_name: str | None = Field(
        None, alias="ProjectName", description="资源归属项目"
    )


class ControlListDeploymentsResult(DeploymentsBaseModel):
    """AgentKit 契约模型 ControlListDeploymentsResult。"""

    items: list[ControlDeploymentResult] = Field(
        ..., alias="Items", description="Deployment 列表"
    )
    next_token: str | None = Field(None, alias="NextToken", description="下一页游标")


class ControlUpdateDeploymentRequest(DeploymentsBaseModel):
    """AgentKit 契约模型 ControlUpdateDeploymentRequest。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(["metadata", "schedule"])
    deployment_id: str = Field(..., alias="DeploymentId", description="Deployment ID")
    revision: int | None = Field(None, alias="Revision", description="期望版本号")
    name: str | None = Field(None, alias="Name", description="名称")
    agent_id: str | None = Field(
        None, alias="AgentID", description="Agent / Harness ID"
    )
    agent_version: int | None = Field(
        None, alias="AgentVersion", description="Harness 版本"
    )
    environment_id: str | None = Field(
        None, alias="EnvironmentId", description="目标环境"
    )
    initial_events: list[Any] | None = Field(
        None, alias="InitialEvents", description="初始事件"
    )
    description: str | None = Field(None, alias="Description", description="描述")
    metadata: dict[str, str] | None = Field(
        None, alias="Metadata", description="调用方元数据"
    )
    schedule: ControlDeploymentScheduleInput | None = Field(
        None, alias="Schedule", description="自动触发调度"
    )
    runtime_id: str | None = Field(
        None, alias="RuntimeId", description="物理 AgentKit Runtime ID"
    )
    runtime_template_id: str | None = Field(
        None,
        alias="RuntimeTemplateId",
        description="self-hosted 兼容模型路由的 RuntimeTemplate ID",
    )
    runtime_type: str | None = Field(
        None, alias="RuntimeType", description="self-hosted 兼容模型路由的 Runtime 类型"
    )
    ark_api_key_name: str | None = Field(
        None, alias="ArkApiKeyName", description="方舟模型 Key 名称引用"
    )
    client_token: str | None = Field(None, alias="ClientToken", description="幂等令牌")


class ControlArchiveDeploymentRequest(DeploymentsBaseModel):
    """AgentKit 契约模型 ControlArchiveDeploymentRequest。"""

    deployment_id: str = Field(..., alias="DeploymentId", description="Deployment ID")
    client_token: str | None = Field(None, alias="ClientToken", description="幂等令牌")


class ControlPauseDeploymentRequest(DeploymentsBaseModel):
    """AgentKit 契约模型 ControlPauseDeploymentRequest。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(["reason"])
    deployment_id: str = Field(..., alias="DeploymentId", description="Deployment ID")
    reason: Any | None = Field(None, alias="Reason", description="暂停原因")
    client_token: str | None = Field(None, alias="ClientToken", description="幂等令牌")


class ControlUnpauseDeploymentRequest(DeploymentsBaseModel):
    """AgentKit 契约模型 ControlUnpauseDeploymentRequest。"""

    deployment_id: str = Field(..., alias="DeploymentId", description="Deployment ID")
    client_token: str | None = Field(None, alias="ClientToken", description="幂等令牌")


class ControlRunDeploymentRequest(DeploymentsBaseModel):
    """AgentKit 契约模型 ControlRunDeploymentRequest。"""

    deployment_id: str = Field(..., alias="DeploymentId", description="Deployment ID")
    client_token: str | None = Field(None, alias="ClientToken", description="幂等令牌")


class ControlDeploymentRunResult(DeploymentsBaseModel):
    """AgentKit 契约模型 ControlDeploymentRunResult。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(["error", "trigger_context"])
    type: str = Field(..., alias="Type", description="资源类型")
    deployment_run_id: str = Field(..., alias="DeploymentRunId", description="Run ID")
    deployment_id: str = Field(..., alias="DeploymentId", description="Deployment ID")
    created_at: str = Field(..., alias="CreatedAt", description="创建时间")
    session_id: str | None = Field(None, alias="SessionId", description="Session ID")
    error: Any | None = Field(None, alias="Error", description="失败信息")
    trigger_context: Any | None = Field(
        None, alias="TriggerContext", description="触发上下文"
    )
    agent_id: str = Field(..., alias="AgentID", description="已固定的 Agent ID")
    agent_version: int = Field(
        ..., alias="AgentVersion", description="已固定的 Agent 版本"
    )


class ControlGetDeploymentRunRequest(DeploymentsBaseModel):
    """AgentKit 契约模型 ControlGetDeploymentRunRequest。"""

    deployment_run_id: str = Field(..., alias="DeploymentRunId", description="Run ID")


class ControlListDeploymentRunsRequest(DeploymentsBaseModel):
    """AgentKit 契约模型 ControlListDeploymentRunsRequest。"""

    deployment_id: str | None = Field(
        None, alias="DeploymentId", description="按 Deployment 过滤"
    )
    session_id: str | None = Field(
        None, alias="SessionId", description="按 Session 过滤"
    )
    trigger_type: str | None = Field(
        None, alias="TriggerType", description="按触发类型过滤"
    )
    max_results: int | None = Field(None, alias="MaxResults", description="每页数量")
    next_token: str | None = Field(None, alias="NextToken", description="分页游标")
    project_name: str | None = Field(
        None, alias="ProjectName", description="资源归属项目"
    )


class ControlListDeploymentRunsResult(DeploymentsBaseModel):
    """AgentKit 契约模型 ControlListDeploymentRunsResult。"""

    items: list[ControlDeploymentRunResult] = Field(
        ..., alias="Items", description="Run 列表"
    )
    next_token: str | None = Field(None, alias="NextToken", description="下一页游标")


class CreateDeploymentRequest(ControlCreateDeploymentRequest):
    """CreateDeployment 的请求参数。"""


class CreateDeploymentResponse(ControlDeploymentResult):
    """CreateDeployment 的Result 返回值。"""


class GetDeploymentRequest(ControlGetDeploymentRequest):
    """GetDeployment 的请求参数。"""


class GetDeploymentResponse(ControlDeploymentResult):
    """GetDeployment 的Result 返回值。"""


class ListDeploymentsRequest(ControlListDeploymentsRequest):
    """ListDeployments 的请求参数。"""


class ListDeploymentsResponse(ControlListDeploymentsResult):
    """ListDeployments 的Result 返回值。"""


class UpdateDeploymentRequest(ControlUpdateDeploymentRequest):
    """UpdateDeployment 的请求参数。"""


class UpdateDeploymentResponse(ControlDeploymentResult):
    """UpdateDeployment 的Result 返回值。"""


class ArchiveDeploymentRequest(ControlArchiveDeploymentRequest):
    """ArchiveDeployment 的请求参数。"""


class ArchiveDeploymentResponse(ControlDeploymentResult):
    """ArchiveDeployment 的Result 返回值。"""


class PauseDeploymentRequest(ControlPauseDeploymentRequest):
    """PauseDeployment 的请求参数。"""


class PauseDeploymentResponse(ControlDeploymentResult):
    """PauseDeployment 的Result 返回值。"""


class UnpauseDeploymentRequest(ControlUnpauseDeploymentRequest):
    """UnpauseDeployment 的请求参数。"""


class UnpauseDeploymentResponse(ControlDeploymentResult):
    """UnpauseDeployment 的Result 返回值。"""


class RunDeploymentRequest(ControlRunDeploymentRequest):
    """RunDeployment 的请求参数。"""


class RunDeploymentResponse(ControlDeploymentRunResult):
    """RunDeployment 的Result 返回值。"""


class GetDeploymentRunRequest(ControlGetDeploymentRunRequest):
    """GetDeploymentRun 的请求参数。"""


class GetDeploymentRunResponse(ControlDeploymentRunResult):
    """GetDeploymentRun 的Result 返回值。"""


class ListDeploymentRunsRequest(ControlListDeploymentRunsRequest):
    """ListDeploymentRuns 的请求参数。"""


class ListDeploymentRunsResponse(ControlListDeploymentRunsResult):
    """ListDeploymentRuns 的Result 返回值。"""


ControlDeploymentScheduleInput.model_rebuild()
ControlCreateDeploymentRequest.model_rebuild()
ControlDeploymentSchedule.model_rebuild()
ControlDeploymentResult.model_rebuild()
ControlGetDeploymentRequest.model_rebuild()
ControlListDeploymentsRequest.model_rebuild()
ControlListDeploymentsResult.model_rebuild()
ControlUpdateDeploymentRequest.model_rebuild()
ControlArchiveDeploymentRequest.model_rebuild()
ControlPauseDeploymentRequest.model_rebuild()
ControlUnpauseDeploymentRequest.model_rebuild()
ControlRunDeploymentRequest.model_rebuild()
ControlDeploymentRunResult.model_rebuild()
ControlGetDeploymentRunRequest.model_rebuild()
ControlListDeploymentRunsRequest.model_rebuild()
ControlListDeploymentRunsResult.model_rebuild()
