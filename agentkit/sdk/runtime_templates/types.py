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

from pydantic import BaseModel, Field, model_serializer


class RuntimeTemplatesBaseModel(BaseModel):
    """AgentKit runtime_templates 接口的基础模型。"""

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


class ControlTemplateResources(RuntimeTemplatesBaseModel):
    """AgentKit 契约模型 ControlTemplateResources。"""

    cpu_milli: int | None = Field(
        None, alias="CpuMilli", description="单个实例的 vCPU 配额，单位为毫核"
    )
    memory_mi_b: int | None = Field(
        None, alias="MemoryMiB", description="单个实例的内存配额，单位为 MiB"
    )
    min_replicas: int | None = Field(
        None, alias="MinReplicas", description="最少运行时实例数"
    )
    max_replicas: int | None = Field(
        None, alias="MaxReplicas", description="最多运行时实例数"
    )


class ControlTemplateRuntime(RuntimeTemplatesBaseModel):
    """AgentKit 契约模型 ControlTemplateRuntime。"""

    port: int | None = Field(None, alias="Port", description="端口")
    start_command: str | None = Field(
        None, alias="StartCommand", description="启动命令"
    )


class ControlTemplateCreateVpc(RuntimeTemplatesBaseModel):
    """AgentKit 契约模型 ControlTemplateCreateVpc。"""

    vpc_id: str = Field(..., alias="VpcId", description="运行时接入的私有网络 ID")
    subnet_ids: list[str] = Field(
        ..., alias="SubnetIds", description="运行时接入的子网 ID 列表"
    )
    security_group_ids: list[str] | None = Field(
        None, alias="SecurityGroupIds", description="运行时私网配置使用的安全组 ID 列表"
    )
    enable_shared_internet_access: bool | None = Field(
        None, alias="EnableSharedInternetAccess", description="私网模式的公网出口选择"
    )


class ControlTemplateCreateNetwork(RuntimeTemplatesBaseModel):
    """AgentKit 契约模型 ControlTemplateCreateNetwork。"""

    enable_public_network: bool | None = Field(
        None, alias="EnablePublicNetwork", description="是否允许运行时通过公网访问"
    )
    enable_private_network: bool | None = Field(
        None, alias="EnablePrivateNetwork", description="是否启用运行时私网访问"
    )
    vpc_configuration: ControlTemplateCreateVpc | None = Field(
        None, alias="VpcConfiguration", description="开启私网访问时使用的 VPC 配置"
    )


class ControlRuntimeKeyAuth(RuntimeTemplatesBaseModel):
    """AgentKit 契约模型 ControlRuntimeKeyAuth。"""

    api_key_name: str = Field(
        ..., alias="ApiKeyName", description="接收 API Key 的参数名"
    )
    api_key_location: str | None = Field(
        None, alias="ApiKeyLocation", description="调用运行时时传递 API Key 的位置"
    )


class ControlRuntimeCustomJwtAuthorizer(RuntimeTemplatesBaseModel):
    """AgentKit 契约模型 ControlRuntimeCustomJwtAuthorizer。"""

    discovery_url: str = Field(
        ..., alias="DiscoveryUrl", description="用于获取令牌验证配置的 OIDC 发现地址"
    )
    allowed_clients: list[str] | None = Field(
        None, alias="AllowedClients", description="允许调用运行时的客户端 ID 列表"
    )


class ControlRuntimeAuthorizerConfiguration(RuntimeTemplatesBaseModel):
    """AgentKit 契约模型 ControlRuntimeAuthorizerConfiguration。"""

    key_auth: ControlRuntimeKeyAuth | None = Field(
        None, alias="KeyAuth", description="API Key 认证"
    )
    custom_jwt_authorizer: ControlRuntimeCustomJwtAuthorizer | None = Field(
        None, alias="CustomJwtAuthorizer", description="自定义 JWT 认证"
    )


class ControlTemplateCreateTag(RuntimeTemplatesBaseModel):
    """AgentKit 契约模型 ControlTemplateCreateTag。"""

    key: str = Field(..., alias="Key", description="标签键")
    value: str = Field(..., alias="Value", description="标签值")


class ControlRuntimeRequestModifierConfig(RuntimeTemplatesBaseModel):
    """AgentKit 契约模型 ControlRuntimeRequestModifierConfig。"""

    function_id: str | None = Field(
        None, alias="FunctionId", description="处理入站请求的 veFaaS 函数 ID"
    )
    path: str | None = Field(
        None, alias="Path", description="应用请求修改器的 HTTP 路径"
    )


class ControlTemplateCreate(RuntimeTemplatesBaseModel):
    """AgentKit 契约模型 ControlTemplateCreate。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(
        [
            "description",
            "image_url",
            "envs",
            "runtime",
            "meta",
            "client_token",
            "session_store_id",
        ]
    )
    name: str = Field(..., alias="Name", description="运行时名称")
    description: str | None = Field(
        None, alias="Description", description="运行时的用途说明"
    )
    role_name: str = Field(
        ..., alias="RoleName", description="运行时绑定的 IAM 执行角色名称"
    )
    resources: ControlTemplateResources | None = Field(
        None, alias="Resources", description="运行时实例规格与伸缩范围"
    )
    image_url: str | None = Field(None, alias="ImageUrl", description="运行时镜像地址")
    envs: dict[str, str] | None = Field(
        None, alias="Envs", description="注入运行时实例的环境变量"
    )
    runtime: ControlTemplateRuntime | None = Field(
        None, alias="Runtime", description="运行时的端口与启动命令"
    )
    meta: dict[str, str] | None = Field(
        None, alias="Meta", description="运行时资源标签字典"
    )
    client_token: str | None = Field(
        None, alias="ClientToken", description="客户端提供的幂等令牌"
    )
    session_store_id: str | None = Field(
        None, alias="SessionStoreId", description="运行时关联的会话存储资源 ID"
    )
    network_configuration: ControlTemplateCreateNetwork | None = Field(
        None, alias="NetworkConfiguration", description="运行时公网及私网访问配置"
    )
    project_name: str | None = Field(
        None, alias="ProjectName", description="运行时归属的项目名称"
    )
    authorizer_configuration: ControlRuntimeAuthorizerConfiguration | None = Field(
        None,
        alias="AuthorizerConfiguration",
        description="访问运行时服务时采用的入站鉴权配置",
    )
    tags: list[ControlTemplateCreateTag] | None = Field(
        None, alias="Tags", description="运行时资源标签列表"
    )
    artifact_type: str | None = Field(
        None, alias="ArtifactType", description="运行时镜像类型"
    )
    apmplus_enable: bool | None = Field(
        None, alias="ApmplusEnable", description="是否启用 APMPlus 监控与日志服务"
    )
    max_concurrency: int | None = Field(
        None, alias="MaxConcurrency", description="单个运行时实例允许的最大并发请求数"
    )
    agent_space_id: str | None = Field(
        None, alias="AgentSpaceId", description="关联的 A2A 智能体空间 ID"
    )
    knowledge_id: str | None = Field(
        None, alias="KnowledgeId", description="关联的知识库 ID"
    )
    llmshield_app_id: str | None = Field(
        None, alias="LlmshieldAppId", description="关联的大模型应用防火墙资产 ID"
    )
    mcp_toolset_id: str | None = Field(
        None, alias="MCPToolsetId", description="关联的 MCP 工具集 ID"
    )
    memory_id: str | None = Field(None, alias="MemoryId", description="关联的记忆库 ID")
    model_agent_name: str | None = Field(
        None, alias="ModelAgentName", description="推理模型接入点名称"
    )
    tool_id: str | None = Field(None, alias="ToolId", description="关联的工具 ID")
    gateway_mode: str | None = Field(
        None, alias="GatewayMode", description="运行时的网关模式"
    )
    gateway_instance_id: str | None = Field(
        None, alias="GatewayInstanceId", description="专属网关实例 ID"
    )
    latency_sec: int | None = Field(
        None, alias="LatencySec", description="运行时请求执行超时时间，单位为秒"
    )
    request_modifier_config: ControlRuntimeRequestModifierConfig | None = Field(
        None,
        alias="RequestModifierConfig",
        description="按路径交由 veFaaS 函数修改请求的配置",
    )


class ControlCreateRuntimeResult(RuntimeTemplatesBaseModel):
    """AgentKit 契约模型 ControlCreateRuntimeResult。"""

    runtime_id: str = Field(
        ..., alias="RuntimeId", description="创建请求受理后返回的运行时 ID"
    )


class CreateRuntimeTemplateRequest(ControlTemplateCreate):
    """CreateRuntimeTemplate 的请求参数。"""


class CreateRuntimeTemplateResponse(ControlCreateRuntimeResult):
    """CreateRuntimeTemplate 的Result 返回值。"""


ControlTemplateResources.model_rebuild()
ControlTemplateRuntime.model_rebuild()
ControlTemplateCreateVpc.model_rebuild()
ControlTemplateCreateNetwork.model_rebuild()
ControlRuntimeKeyAuth.model_rebuild()
ControlRuntimeCustomJwtAuthorizer.model_rebuild()
ControlRuntimeAuthorizerConfiguration.model_rebuild()
ControlTemplateCreateTag.model_rebuild()
ControlRuntimeRequestModifierConfig.model_rebuild()
ControlTemplateCreate.model_rebuild()
ControlCreateRuntimeResult.model_rebuild()
