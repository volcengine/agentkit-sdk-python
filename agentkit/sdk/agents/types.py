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


class AgentsBaseModel(BaseModel):
    """AgentKit agents 接口的基础模型。"""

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


class ControlAgentGet(AgentsBaseModel):
    """AgentKit 契约模型 ControlAgentGet。"""

    agent_id: str = Field(..., alias="AgentID", description="Harness ID")
    agent_version: int | None = Field(
        None, alias="AgentVersion", description="历史版本"
    )


class ControlGetAgentResult(AgentsBaseModel):
    """AgentKit 契约模型 ControlGetAgentResult。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(
        ["description", "model", "system", "multi_agent", "archived_at", "payload"]
    )
    agent_id: str | None = Field(None, alias="AgentID", description="资源标识")
    type: str | None = Field(None, alias="Type", description="Harness 类型")
    name: str | None = Field(None, alias="Name", description="名称")
    agent_version: int | None = Field(None, alias="AgentVersion", description="版本")
    description: str | None = Field(None, alias="Description", description="描述")
    model: Any | None = Field(None, alias="Model", description="模型配置")
    agent_loop: str | None = Field(
        None, alias="AgentLoop", description="Agent loop 实现"
    )
    system: str | None = Field(None, alias="System", description="系统提示词")
    tools: list[Any] | None = Field(None, alias="Tools", description="工具配置")
    mcp_servers: list[Any] | None = Field(
        None, alias="McpServers", description="MCP 服务配置"
    )
    skills: list[Any] | None = Field(None, alias="Skills", description="技能配置")
    knowledge_contexts: list[Any] | None = Field(
        None, alias="KnowledgeContexts", description="OpenViking Context 知识绑定"
    )
    multi_agent: Any | None = Field(
        None, alias="MultiAgent", description="固定子 Harness 委派清单"
    )
    metadata: dict[str, Any] | None = Field(
        None, alias="Metadata", description="业务元数据"
    )
    created_at: str | None = Field(None, alias="CreatedAt", description="创建时间")
    updated_at: str | None = Field(None, alias="UpdatedAt", description="最后更新时间")
    archived_at: str | None = Field(
        None, alias="ArchivedAt", description="首次归档时间"
    )
    additional_fields: dict[str, Any] | None = Field(
        None, alias="AdditionalFields", description="历史扩展字段"
    )
    workspace_id: str | None = Field(
        None, alias="WorkspaceId", description="兼容可选字段"
    )
    payload: Any | None = Field(None, alias="Payload", description="自定义 JSON 数据")
    status: str | None = Field(None, alias="Status", description="资源状态")
    runtime_id: str | None = Field(None, alias="RuntimeId", description="运行实例 ID")
    environment_id: str | None = Field(
        None, alias="EnvironmentId", description="默认 Environment ID"
    )
    runtime_template_id: str | None = Field(
        None,
        alias="RuntimeTemplateId",
        description="默认 RuntimeTemplate ID（即将过期）",
    )


class ControlListFilter(AgentsBaseModel):
    """AgentKit 契约模型 ControlListFilter。"""

    name: str | None = Field(None, alias="Name", description="过滤字段名")
    values: list[str] | None = Field(None, alias="Values", description="匹配值")


class ControlAgentList(AgentsBaseModel):
    """AgentKit 契约模型 ControlAgentList。"""

    max_results: int | None = Field(None, alias="MaxResults", description="每页条数")
    next_token: str | None = Field(None, alias="NextToken", description="分页游标")
    include_archived: bool | None = Field(
        None, alias="IncludeArchived", description="包含归档"
    )
    status: str | None = Field(None, alias="Status", description="资源状态筛选")
    runtime_id: str | None = Field(
        None, alias="RuntimeId", description="已绑定的运行实例 ID"
    )
    project_name: str | None = Field(
        None, alias="ProjectName", description="资源归属项目"
    )
    metadata: dict[str, Any] | None = Field(
        None, alias="Metadata", description="元数据筛选"
    )
    filters: list[ControlListFilter] | None = Field(
        None, alias="Filters", description="过滤条件"
    )
    page_number: int | None = Field(
        None, alias="PageNumber", description="仅 Console 场景使用的分页字段"
    )
    page_size: int | None = Field(
        None, alias="PageSize", description="仅 Console 场景使用的分页字段"
    )


class ControlAgentResponse(AgentsBaseModel):
    """AgentKit 契约模型 ControlAgentResponse。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(
        ["description", "model", "system", "multi_agent", "archived_at", "payload"]
    )
    agent_id: str = Field(..., alias="AgentID", description="资源标识")
    type: str = Field(..., alias="Type", description="Harness 类型")
    name: str = Field(..., alias="Name", description="名称")
    agent_version: int = Field(..., alias="AgentVersion", description="版本")
    description: str | None = Field(..., alias="Description", description="描述")
    model: Any | None = Field(None, alias="Model", description="模型配置")
    agent_loop: str = Field(..., alias="AgentLoop", description="Agent loop 实现")
    system: str | None = Field(..., alias="System", description="系统提示词")
    tools: list[Any] = Field(..., alias="Tools", description="工具配置")
    mcp_servers: list[Any] = Field(..., alias="McpServers", description="MCP 服务配置")
    skills: list[Any] = Field(..., alias="Skills", description="技能配置")
    knowledge_contexts: list[Any] = Field(
        ..., alias="KnowledgeContexts", description="OpenViking Context 知识绑定"
    )
    multi_agent: Any | None = Field(
        None, alias="MultiAgent", description="固定子 Harness 委派清单"
    )
    metadata: dict[str, Any] = Field(..., alias="Metadata", description="业务元数据")
    created_at: str = Field(..., alias="CreatedAt", description="创建时间")
    updated_at: str = Field(..., alias="UpdatedAt", description="最后更新时间")
    archived_at: str | None = Field(..., alias="ArchivedAt", description="首次归档时间")
    additional_fields: dict[str, Any] | None = Field(
        None, alias="AdditionalFields", description="历史扩展字段"
    )
    workspace_id: str | None = Field(
        None, alias="WorkspaceId", description="兼容可选字段"
    )
    payload: Any | None = Field(None, alias="Payload", description="自定义 JSON 数据")
    status: str = Field(..., alias="Status", description="资源状态")
    runtime_id: str | None = Field(None, alias="RuntimeId", description="运行实例 ID")
    environment_id: str | None = Field(
        None, alias="EnvironmentId", description="默认 Environment ID"
    )
    runtime_template_id: str | None = Field(
        None,
        alias="RuntimeTemplateId",
        description="默认 RuntimeTemplate ID（即将过期）",
    )


class ControlListAgentsResponse(AgentsBaseModel):
    """AgentKit 契约模型 ControlListAgentsResponse。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(["next_token"])
    items: list[ControlAgentResponse] = Field(..., alias="Items", description="数据")
    next_token: str | None = Field(None, alias="NextToken", description="下一页游标")
    page_number: int | None = Field(
        None, alias="PageNumber", description="仅 Console 场景使用的分页字段"
    )
    page_size: int | None = Field(
        None, alias="PageSize", description="仅 Console 场景使用的分页字段"
    )
    total_count: int | None = Field(
        None, alias="TotalCount", description="仅 Console 场景使用的分页字段"
    )


class ControlAgentActionUpdate(AgentsBaseModel):
    """AgentKit 契约模型 ControlAgentActionUpdate。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(
        [
            "description",
            "system",
            "tools",
            "mcp_servers",
            "skills",
            "knowledge_contexts",
            "multi_agent",
            "metadata",
            "payload",
            "client_token",
        ]
    )
    agent_id: str = Field(..., alias="AgentID", description="Harness ID")
    name: str | None = Field(None, alias="Name", description="名称")
    description: str | None = Field(None, alias="Description", description="描述")
    model: Any | None = Field(None, alias="Model", description="模型配置")
    system: str | None = Field(None, alias="System", description="系统提示词")
    tools: list[Any] | None = Field(None, alias="Tools", description="工具定义")
    mcp_servers: list[Any] | None = Field(
        None, alias="McpServers", description="MCP 定义"
    )
    skills: list[Any] | None = Field(None, alias="Skills", description="Skill 引用")
    knowledge_contexts: list[Any] | None = Field(
        None, alias="KnowledgeContexts", description="OpenViking Context 知识绑定"
    )
    multi_agent: Any | None = Field(
        None, alias="MultiAgent", description="固定子 Harness 委派清单"
    )
    metadata: dict[str, Any] | None = Field(
        None, alias="Metadata", description="元数据"
    )
    agent_version: int | None = Field(
        None, alias="AgentVersion", description="预期版本"
    )
    payload: Any | None = Field(None, alias="Payload", description="自定义 JSON 数据")
    environment_id: str | None = Field(
        None, alias="EnvironmentId", description="默认 Environment ID"
    )
    client_token: str | None = Field(None, alias="ClientToken", description="幂等令牌")


class ControlAgentArchive(AgentsBaseModel):
    """AgentKit 契约模型 ControlAgentArchive。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(["client_token"])
    agent_id: str = Field(..., alias="AgentID", description="Harness ID")
    client_token: str | None = Field(None, alias="ClientToken", description="幂等令牌")


class ControlAgentDelete(AgentsBaseModel):
    """AgentKit 契约模型 ControlAgentDelete。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(["client_token"])
    agent_id: str = Field(..., alias="AgentID", description="Harness ID")
    client_token: str | None = Field(None, alias="ClientToken", description="幂等令牌")
    agent_version: int | None = Field(
        None, alias="AgentVersion", description="要软删除的正式版本号。"
    )


class ControlAgentDeleteResponse(AgentsBaseModel):
    """AgentKit 契约模型 ControlAgentDeleteResponse。"""

    agent_id: str = Field(..., alias="AgentID", description="已删除的 Harness ID")


class ControlAgentVersions(AgentsBaseModel):
    """AgentKit 契约模型 ControlAgentVersions。"""

    agent_id: str = Field(..., alias="AgentID", description="Harness ID")
    max_results: int | None = Field(None, alias="MaxResults", description="每页条数")
    next_token: str | None = Field(None, alias="NextToken", description="分页游标")


class ControlListAgentVersionsResponse(AgentsBaseModel):
    """AgentKit 契约模型 ControlListAgentVersionsResponse。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(["next_token"])
    items: list[ControlAgentResponse] = Field(..., alias="Items", description="数据")
    next_token: str | None = Field(None, alias="NextToken", description="下一页游标")


class ControlAgentCreate(AgentsBaseModel):
    """AgentKit 契约模型 ControlAgentCreate。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(
        [
            "description",
            "system",
            "tools",
            "mcp_servers",
            "skills",
            "knowledge_contexts",
            "multi_agent",
            "metadata",
            "payload",
            "runtime_id",
            "client_token",
        ]
    )
    name: str = Field(..., alias="Name", description="名称")
    description: str | None = Field(None, alias="Description", description="描述")
    model: Any | None = Field(None, alias="Model", description="模型配置")
    agent_loop: str | None = Field(
        None, alias="AgentLoop", description="Agent loop 实现"
    )
    system: str | None = Field(None, alias="System", description="系统提示词")
    tools: list[Any] | None = Field(None, alias="Tools", description="工具定义")
    mcp_servers: list[Any] | None = Field(
        None, alias="McpServers", description="MCP 定义"
    )
    skills: list[Any] | None = Field(None, alias="Skills", description="Skill 引用")
    knowledge_contexts: list[Any] | None = Field(
        None, alias="KnowledgeContexts", description="OpenViking Context 知识绑定"
    )
    multi_agent: Any | None = Field(
        None, alias="MultiAgent", description="固定子 Harness 委派清单"
    )
    metadata: dict[str, Any] | None = Field(
        None, alias="Metadata", description="元数据"
    )
    type: str | None = Field(None, alias="Type", description="Harness 类型")
    payload: Any | None = Field(None, alias="Payload", description="自定义 JSON 数据")
    runtime_id: str | None = Field(None, alias="RuntimeId", description="运行实例 ID")
    environment_id: str | None = Field(
        None, alias="EnvironmentId", description="默认 Environment ID"
    )
    client_token: str | None = Field(None, alias="ClientToken", description="幂等令牌")
    project_name: str | None = Field(
        None, alias="ProjectName", description="资源归属项目"
    )


class GetAgentRequest(ControlAgentGet):
    """GetAgent 的请求参数。"""


class GetAgentResponse(ControlGetAgentResult):
    """GetAgent 的Result 返回值。"""


class ListAgentsRequest(ControlAgentList):
    """ListAgents 的请求参数。"""


class ListAgentsResponse(ControlListAgentsResponse):
    """ListAgents 的Result 返回值。"""


class UpdateAgentRequest(ControlAgentActionUpdate):
    """UpdateAgent 的请求参数。"""


class UpdateAgentResponse(ControlAgentResponse):
    """UpdateAgent 的Result 返回值。"""


class ArchiveAgentRequest(ControlAgentArchive):
    """ArchiveAgent 的请求参数。"""


class ArchiveAgentResponse(ControlAgentResponse):
    """ArchiveAgent 的Result 返回值。"""


class DeleteAgentRequest(ControlAgentDelete):
    """DeleteAgent 的请求参数。"""


class DeleteAgentResponse(ControlAgentDeleteResponse):
    """DeleteAgent 的Result 返回值。"""


class ListAgentVersionsRequest(ControlAgentVersions):
    """ListAgentVersions 的请求参数。"""


class ListAgentVersionsResponse(ControlListAgentVersionsResponse):
    """ListAgentVersions 的Result 返回值。"""


class CreateAgentRequest(ControlAgentCreate):
    """CreateAgent 的请求参数。"""


class CreateAgentResponse(ControlAgentResponse):
    """CreateAgent 的Result 返回值。"""


ControlAgentGet.model_rebuild()
ControlGetAgentResult.model_rebuild()
ControlListFilter.model_rebuild()
ControlAgentList.model_rebuild()
ControlAgentResponse.model_rebuild()
ControlListAgentsResponse.model_rebuild()
ControlAgentActionUpdate.model_rebuild()
ControlAgentArchive.model_rebuild()
ControlAgentDelete.model_rebuild()
ControlAgentDeleteResponse.model_rebuild()
ControlAgentVersions.model_rebuild()
ControlListAgentVersionsResponse.model_rebuild()
ControlAgentCreate.model_rebuild()
