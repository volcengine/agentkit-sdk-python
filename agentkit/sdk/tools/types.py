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

from enum import Enum

from pydantic import BaseModel, Field, model_serializer


class ToolsBaseModel(BaseModel):
    """AgentKit tools 接口的基础模型。"""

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


class KeyAuth(ToolsBaseModel):
    """AgentKit 契约模型 KeyAuth。"""

    api_key: str | None = Field(None, alias="ApiKey", description="")
    api_key_location: str | None = Field(None, alias="ApiKeyLocation", description="")
    api_key_name: str | None = Field(None, alias="ApiKeyName", description="")


class CustomJWTAuthorizer(ToolsBaseModel):
    """AgentKit 契约模型 CustomJWTAuthorizer。"""

    discovery_url: str | None = Field(None, alias="DiscoveryUrl", description="")
    allowed_clients: list[str] | None = Field(
        None, alias="AllowedClients", description=""
    )
    access_token: str | None = Field(None, alias="AccessToken", description="")


class AuthorizerConfiguration(ToolsBaseModel):
    """AgentKit 契约模型 AuthorizerConfiguration。"""

    key_auth: KeyAuth | None = Field(None, alias="KeyAuth", description="")
    custom_jwt_authorizer: CustomJWTAuthorizer | None = Field(
        None, alias="CustomJwtAuthorizer", description=""
    )


class Env(ToolsBaseModel):
    """AgentKit 契约模型 Env。"""

    key: str | None = Field(None, alias="Key", description="")
    value: str | None = Field(None, alias="Value", description="")


class Tag(ToolsBaseModel):
    """AgentKit 契约模型 Tag。"""

    key: str | None = Field(None, alias="Key", description="")
    value: str | None = Field(None, alias="Value", description="")
    type: str | None = Field(None, alias="Type", description="")


class VpcConfiguration(ToolsBaseModel):
    """AgentKit 契约模型 VpcConfiguration。"""

    vpc_id: str | None = Field(None, alias="VpcId", description="")
    subnet_ids: list[str] | None = Field(None, alias="SubnetIds", description="")
    security_group_ids: list[str] | None = Field(
        None, alias="SecurityGroupIds", description=""
    )
    enable_shared_internet_access: bool | None = Field(
        None, alias="EnableSharedInternetAccess", description=""
    )


class NetworkConfiguration(ToolsBaseModel):
    """AgentKit 契约模型 NetworkConfiguration。"""

    enable_public_network: bool | None = Field(
        None, alias="EnablePublicNetwork", description=""
    )
    enable_private_network: bool | None = Field(
        None, alias="EnablePrivateNetwork", description=""
    )
    vpc_configuration: VpcConfiguration | None = Field(
        None, alias="VpcConfiguration", description=""
    )


class TlsConfiguration(ToolsBaseModel):
    """AgentKit 契约模型 TlsConfiguration。"""

    enable_log: bool | None = Field(None, alias="EnableLog", description="")
    tls_topic_id: str | None = Field(None, alias="TlsTopicId", description="")
    tls_project_id: str | None = Field(None, alias="TlsProjectId", description="")


class Credentials(ToolsBaseModel):
    """AgentKit 契约模型 Credentials。"""

    access_key_id: str | None = Field(None, alias="AccessKeyId", description="")
    secret_access_key: str | None = Field(None, alias="SecretAccessKey", description="")


class TosMountPoint(ToolsBaseModel):
    """AgentKit 契约模型 TosMountPoint。"""

    endpoint: str | None = Field(None, alias="Endpoint", description="")
    bucket_name: str | None = Field(None, alias="BucketName", description="")
    bucket_path: str | None = Field(None, alias="BucketPath", description="")
    local_mount_path: str | None = Field(None, alias="LocalMountPath", description="")
    read_only: bool | None = Field(None, alias="ReadOnly", description="")


class CredentialType(str, Enum):
    """工具契约枚举值。"""

    TOS_CREDENTIAL_TYPE_UNSPECIFIED = "TOS_CREDENTIAL_TYPE_UNSPECIFIED"
    TOS_CREDENTIAL_TYPE_ACCESS_KEY = "TOS_CREDENTIAL_TYPE_ACCESS_KEY"
    TOS_CREDENTIAL_TYPE_IAM_ROLE = "TOS_CREDENTIAL_TYPE_IAM_ROLE"


class TosMountConfig(ToolsBaseModel):
    """AgentKit 契约模型 TosMountConfig。"""

    enable_tos: bool | None = Field(None, alias="EnableTos", description="")
    credentials: Credentials | None = Field(None, alias="Credentials", description="")
    mount_points: list[TosMountPoint] | None = Field(
        None, alias="MountPoints", description=""
    )
    credential_type: CredentialType | int | None = Field(
        None, alias="CredentialType", description=""
    )


class CreateToolReq(ToolsBaseModel):
    """AgentKit 契约模型 CreateToolReq。"""

    name: str | None = Field(None, alias="Name", description="")
    description: str | None = Field(None, alias="Description", description="")
    tool_type: str | None = Field(None, alias="ToolType", description="")
    role_name: str | None = Field(None, alias="RoleName", description="")
    authorizer_configuration: AuthorizerConfiguration | None = Field(
        None, alias="AuthorizerConfiguration", description=""
    )
    apmplus_enable: bool | None = Field(None, alias="ApmplusEnable", description="")
    envs: list[Env] | None = Field(None, alias="Envs", description="")
    tags: list[Tag] | None = Field(None, alias="Tags", description="")
    project_name: str | None = Field(None, alias="ProjectName", description="")
    client_token: str | None = Field(None, alias="ClientToken", description="")
    network_configuration: NetworkConfiguration | None = Field(
        None, alias="NetworkConfiguration", description=""
    )
    tls_configuration: TlsConfiguration | None = Field(
        None, alias="TlsConfiguration", description=""
    )
    image_url: str | None = Field(None, alias="ImageUrl", description="")
    command: str | None = Field(None, alias="Command", description="")
    port: int | None = Field(None, alias="Port", description="")
    tos_mount_config: TosMountConfig | None = Field(
        None, alias="TosMountConfig", description=""
    )
    cpu_milli: int | None = Field(None, alias="CpuMilli", description="")
    memory_mb: int | None = Field(None, alias="MemoryMb", description="")
    model_agent_name: str | None = Field(None, alias="ModelAgentName", description="")
    lark_app_id: str | None = Field(None, alias="LarkAppId", description="")
    lark_app_secret: str | None = Field(None, alias="LarkAppSecret", description="")
    use_coding_plan: bool | None = Field(None, alias="UseCodingPlan", description="")
    skill_space_id: str | None = Field(None, alias="SkillSpaceId", description="")
    enable_object_set_isolation: bool | None = Field(
        None, alias="EnableObjectSetIsolation", description=""
    )
    enable_security: bool | None = Field(None, alias="EnableSecurity", description="")
    enable_snapshot: bool | None = Field(None, alias="EnableSnapshot", description="")
    enable_mcp: bool | None = Field(None, alias="EnableMcp", description="")
    enable_e2b: bool | None = Field(None, alias="EnableE2B", description="")
    max_instance: int | None = Field(None, alias="MaxInstance", description="")
    idle_instance: int | None = Field(None, alias="IdleInstance", description="")
    workspace_id: str | None = Field(None, alias="WorkspaceId", description="")


class CreateToolRes(ToolsBaseModel):
    """AgentKit 契约模型 CreateToolRes。"""

    tool_id: str | None = Field(None, alias="ToolId", description="")


class UpdateToolPatch(ToolsBaseModel):
    """AgentKit 契约模型 UpdateToolPatch。"""

    tool_id: str | None = Field(None, alias="ToolId", description="")
    description: str | None = Field(None, alias="Description", description="")
    apmplus_enable: bool | None = Field(None, alias="ApmplusEnable", description="")
    tool_type: str | None = Field(None, alias="ToolType", description="")
    image_url: str | None = Field(None, alias="ImageUrl", description="")
    command: str | None = Field(None, alias="Command", description="")
    port: int | None = Field(None, alias="Port", description="")
    envs: list[Env] | None = Field(None, alias="Envs", description="")
    tos_mount_config: TosMountConfig | None = Field(
        None, alias="TosMountConfig", description=""
    )
    cpu_milli: int | None = Field(None, alias="CpuMilli", description="")
    memory_mb: int | None = Field(None, alias="MemoryMb", description="")
    model_agent_name: str | None = Field(None, alias="ModelAgentName", description="")
    use_coding_plan: bool | None = Field(None, alias="UseCodingPlan", description="")
    lark_app_id: str | None = Field(None, alias="LarkAppId", description="")
    lark_app_secret: str | None = Field(None, alias="LarkAppSecret", description="")
    enable_snapshot: bool | None = Field(None, alias="EnableSnapshot", description="")
    enable_mcp: bool | None = Field(None, alias="EnableMcp", description="")
    enable_e2b: bool | None = Field(None, alias="EnableE2B", description="")
    max_instance: int | None = Field(None, alias="MaxInstance", description="")
    idle_instance: int | None = Field(None, alias="IdleInstance", description="")


class UpdateToolRes(ToolsBaseModel):
    """AgentKit 契约模型 UpdateToolRes。"""

    tool_id: str | None = Field(None, alias="ToolId", description="")


class GetToolReq(ToolsBaseModel):
    """AgentKit 契约模型 GetToolReq。"""

    tool_id: str | None = Field(None, alias="ToolId", description="")


class NetworkConfigurationRes(ToolsBaseModel):
    """AgentKit 契约模型 NetworkConfigurationRes。"""

    network_type: str | None = Field(None, alias="NetworkType", description="")
    endpoint: str | None = Field(None, alias="Endpoint", description="")
    vpc_configuration: VpcConfiguration | None = Field(
        None, alias="VpcConfiguration", description=""
    )
    endpoint_type: str | None = Field(None, alias="EndpointType", description="")


class RuntimeInfo(ToolsBaseModel):
    """AgentKit 契约模型 RuntimeInfo。"""

    id: str | None = Field(None, alias="Id", description="")
    name: str | None = Field(None, alias="Name", description="")


class GetToolRes(ToolsBaseModel):
    """AgentKit 契约模型 GetToolRes。"""

    tool_id: str | None = Field(None, alias="ToolId", description="")
    name: str | None = Field(None, alias="Name", description="")
    description: str | None = Field(None, alias="Description", description="")
    status: str | None = Field(None, alias="Status", description="")
    tool_type: str | None = Field(None, alias="ToolType", description="")
    authorizer_configuration: AuthorizerConfiguration | None = Field(
        None, alias="AuthorizerConfiguration", description=""
    )
    role_name: str | None = Field(None, alias="RoleName", description="")
    apmplus_enable: bool | None = Field(None, alias="ApmplusEnable", description="")
    created_at: str | None = Field(None, alias="CreatedAt", description="")
    updated_at: str | None = Field(None, alias="UpdatedAt", description="")
    project_name: str | None = Field(None, alias="ProjectName", description="")
    tags: list[Tag] | None = Field(None, alias="Tags", description="")
    network_configurations: list[NetworkConfigurationRes] | None = Field(
        None, alias="NetworkConfigurations", description=""
    )
    associated_runtimes: list[RuntimeInfo] | None = Field(
        None, alias="AssociatedRuntimes", description=""
    )
    tls_configuration: TlsConfiguration | None = Field(
        None, alias="TlsConfiguration", description=""
    )
    image_url: str | None = Field(None, alias="ImageUrl", description="")
    command: str | None = Field(None, alias="Command", description="")
    port: int | None = Field(None, alias="Port", description="")
    envs: list[Env] | None = Field(None, alias="Envs", description="")
    tos_mount_config: TosMountConfig | None = Field(
        None, alias="TosMountConfig", description=""
    )
    cpu_milli: int | None = Field(None, alias="CpuMilli", description="")
    memory_mb: int | None = Field(None, alias="MemoryMb", description="")
    model_agent_name: str | None = Field(None, alias="ModelAgentName", description="")
    lark_app_id: str | None = Field(None, alias="LarkAppId", description="")
    lark_app_secret: str | None = Field(None, alias="LarkAppSecret", description="")
    use_coding_plan: bool | None = Field(None, alias="UseCodingPlan", description="")
    skill_space_id: str | None = Field(None, alias="SkillSpaceId", description="")
    policy_name: str | None = Field(None, alias="PolicyName", description="")
    enable_object_set_isolation: bool | None = Field(
        None, alias="EnableObjectSetIsolation", description=""
    )
    enable_security: bool | None = Field(None, alias="EnableSecurity", description="")
    enable_snapshot: bool | None = Field(None, alias="EnableSnapshot", description="")
    enable_mcp: bool | None = Field(None, alias="EnableMcp", description="")
    e2b_template_id: str | None = Field(None, alias="E2BTemplateId", description="")
    enable_e2b: bool | None = Field(None, alias="EnableE2B", description="")
    max_instance: int | None = Field(None, alias="MaxInstance", description="")
    idle_instance: int | None = Field(None, alias="IdleInstance", description="")
    error_code: str | None = Field(None, alias="ErrorCode", description="")
    status_message: str | None = Field(None, alias="StatusMessage", description="")
    workspace_id: str | None = Field(None, alias="WorkspaceId", description="")


class GetToolWebshellEndpointReq(ToolsBaseModel):
    """AgentKit 契约模型 GetToolWebshellEndpointReq。"""

    tool_id: str | None = Field(None, alias="ToolId", description="")
    session_id: str | None = Field(None, alias="SessionId", description="")


class GetToolWebshellEndpointRes(ToolsBaseModel):
    """AgentKit 契约模型 GetToolWebshellEndpointRes。"""

    endpoint: str | None = Field(None, alias="Endpoint", description="")


class Filter(ToolsBaseModel):
    """AgentKit 契约模型 Filter。"""

    name: str | None = Field(None, alias="Name", description="")
    name_contains: str | None = Field(None, alias="NameContains", description="")
    values: list[str] | None = Field(None, alias="Values", description="")


class TagFilter(ToolsBaseModel):
    """AgentKit 契约模型 TagFilter。"""

    key: str | None = Field(None, alias="Key", description="")
    values: list[str] | None = Field(None, alias="Values", description="")


class ListToolsReq(ToolsBaseModel):
    """AgentKit 契约模型 ListToolsReq。"""

    create_time_before: str | None = Field(
        None, alias="CreateTimeBefore", description=""
    )
    create_time_after: str | None = Field(None, alias="CreateTimeAfter", description="")
    update_time_before: str | None = Field(
        None, alias="UpdateTimeBefore", description=""
    )
    update_time_after: str | None = Field(None, alias="UpdateTimeAfter", description="")
    filters: list[Filter] | None = Field(None, alias="Filters", description="")
    next_token: str | None = Field(None, alias="NextToken", description="")
    max_results: int | None = Field(None, alias="MaxResults", description="")
    page_number: int | None = Field(None, alias="PageNumber", description="")
    page_size: int | None = Field(None, alias="PageSize", description="")
    tag_filters: list[TagFilter] | None = Field(
        None, alias="TagFilters", description=""
    )
    project_name: str | None = Field(None, alias="ProjectName", description="")
    workspace_id: str | None = Field(None, alias="WorkspaceId", description="")


class BuiltInToolForListTools(ToolsBaseModel):
    """AgentKit 契约模型 BuiltInToolForListTools。"""

    tool_id: str | None = Field(None, alias="ToolId", description="")
    name: str | None = Field(None, alias="Name", description="")
    description: str | None = Field(None, alias="Description", description="")
    status: str | None = Field(None, alias="Status", description="")
    tool_type: str | None = Field(None, alias="ToolType", description="")
    authorizer_configuration: AuthorizerConfiguration | None = Field(
        None, alias="AuthorizerConfiguration", description=""
    )
    role_name: str | None = Field(None, alias="RoleName", description="")
    apmplus_enable: bool | None = Field(None, alias="ApmplusEnable", description="")
    created_at: str | None = Field(None, alias="CreatedAt", description="")
    updated_at: str | None = Field(None, alias="UpdatedAt", description="")
    tags: list[Tag] | None = Field(None, alias="Tags", description="")
    project_name: str | None = Field(None, alias="ProjectName", description="")
    network_configurations: list[NetworkConfigurationRes] | None = Field(
        None, alias="NetworkConfigurations", description=""
    )
    tls_configuration: TlsConfiguration | None = Field(
        None, alias="TlsConfiguration", description=""
    )
    image_url: str | None = Field(None, alias="ImageUrl", description="")
    command: str | None = Field(None, alias="Command", description="")
    port: int | None = Field(None, alias="Port", description="")
    envs: list[Env] | None = Field(None, alias="Envs", description="")
    cpu_milli: int | None = Field(None, alias="CpuMilli", description="")
    memory_mb: int | None = Field(None, alias="MemoryMb", description="")
    model_agent_name: str | None = Field(None, alias="ModelAgentName", description="")
    enable_snapshot: bool | None = Field(None, alias="EnableSnapshot", description="")
    enable_mcp: bool | None = Field(None, alias="EnableMcp", description="")
    e2b_template_id: str | None = Field(None, alias="E2BTemplateId", description="")
    enable_e2b: bool | None = Field(None, alias="EnableE2B", description="")
    idle_instance: int | None = Field(None, alias="IdleInstance", description="")
    workspace_id: str | None = Field(None, alias="WorkspaceId", description="")


class ListToolsRes(ToolsBaseModel):
    """AgentKit 契约模型 ListToolsRes。"""

    tools: list[BuiltInToolForListTools] | None = Field(
        None, alias="Tools", description=""
    )
    next_token: str | None = Field(None, alias="NextToken", description="")
    page_size: int | None = Field(None, alias="PageSize", description="")
    page_number: int | None = Field(None, alias="PageNumber", description="")
    total_count: int | None = Field(None, alias="TotalCount", description="")


class ListToolMonitorDimensionValuesReq(ToolsBaseModel):
    """AgentKit 契约模型 ListToolMonitorDimensionValuesReq。"""

    target_name: str | None = Field(None, alias="TargetName", description="")
    filters: list[Filter] | None = Field(None, alias="Filters", description="")
    page_number: int | None = Field(None, alias="PageNumber", description="")
    page_size: int | None = Field(None, alias="PageSize", description="")
    region: str | None = Field(None, alias="Region", description="")
    region_id: str | None = Field(None, alias="RegionId", description="")
    namespace: str | None = Field(None, alias="Namespace", description="")
    sub_namespace: str | None = Field(None, alias="SubNamespace", description="")
    offset: int | None = Field(None, alias="Offset", description="")
    limit: int | None = Field(None, alias="Limit", description="")


class ToolMonitorDimensionValue(ToolsBaseModel):
    """AgentKit 契约模型 ToolMonitorDimensionValue。"""

    value: str | None = Field(None, alias="Value", description="")
    description_cn: str | None = Field(None, alias="DescriptionCN", description="")
    description_en: str | None = Field(None, alias="DescriptionEN", description="")
    description: str | None = Field(None, alias="Description", description="")


class ListToolMonitorDimensionValuesRes(ToolsBaseModel):
    """AgentKit 契约模型 ListToolMonitorDimensionValuesRes。"""

    values: list[ToolMonitorDimensionValue] | None = Field(
        None, alias="Values", description=""
    )
    total_count: int | None = Field(None, alias="TotalCount", description="")
    page_number: int | None = Field(None, alias="PageNumber", description="")
    page_size: int | None = Field(None, alias="PageSize", description="")


class ListToolTypesReq(ToolsBaseModel):
    """AgentKit 契约模型 ListToolTypesReq。"""

    tool_types: list[str] | None = Field(None, alias="ToolTypes", description="")
    next_token: str | None = Field(None, alias="NextToken", description="")
    max_results: int | None = Field(None, alias="MaxResults", description="")


class BuiltInToolImageForList(ToolsBaseModel):
    """AgentKit 契约模型 BuiltInToolImageForList。"""

    tool_type: str | None = Field(None, alias="ToolType", description="")
    image_url: str | None = Field(None, alias="ImageUrl", description="")


class ListToolTypesRes(ToolsBaseModel):
    """AgentKit 契约模型 ListToolTypesRes。"""

    tool_types: list[BuiltInToolImageForList] | None = Field(
        None, alias="ToolTypes", description=""
    )
    next_token: str | None = Field(None, alias="NextToken", description="")


class DeleteToolReq(ToolsBaseModel):
    """AgentKit 契约模型 DeleteToolReq。"""

    tool_id: str | None = Field(None, alias="ToolId", description="")
    client_token: str | None = Field(None, alias="ClientToken", description="")


class DeleteToolRes(ToolsBaseModel):
    """AgentKit 契约模型 DeleteToolRes。"""

    tool_id: str | None = Field(None, alias="ToolId", description="")


class CreateE2BAPIKeyReq(ToolsBaseModel):
    """AgentKit 契约模型 CreateE2BAPIKeyReq。"""

    name: str | None = Field(None, alias="Name", description="")


class CreateE2BAPIKeyRes(ToolsBaseModel):
    """AgentKit 契约模型 CreateE2BAPIKeyRes。"""

    id: str | None = Field(None, alias="Id", description="")
    api_key: str | None = Field(None, alias="ApiKey", description="")
    name: str | None = Field(None, alias="Name", description="")
    account_id: str | None = Field(None, alias="AccountId", description="")
    created_at: str | None = Field(None, alias="CreatedAt", description="")


class ListE2BAPIKeysReq(ToolsBaseModel):
    """AgentKit 契约模型 ListE2BAPIKeysReq。"""

    page_number: int | None = Field(None, alias="PageNumber", description="")
    page_size: int | None = Field(None, alias="PageSize", description="")


class E2BAPIKeyForList(ToolsBaseModel):
    """AgentKit 契约模型 E2BAPIKeyForList。"""

    id: str | None = Field(None, alias="Id", description="")
    api_key: str | None = Field(None, alias="ApiKey", description="")
    name: str | None = Field(None, alias="Name", description="")
    account_id: str | None = Field(None, alias="AccountId", description="")
    created_at: str | None = Field(None, alias="CreatedAt", description="")


class ListE2BAPIKeysRes(ToolsBaseModel):
    """AgentKit 契约模型 ListE2BAPIKeysRes。"""

    items: list[E2BAPIKeyForList] | None = Field(None, alias="Items", description="")
    total: int | None = Field(None, alias="Total", description="")


class DeleteE2BAPIKeyReq(ToolsBaseModel):
    """AgentKit 契约模型 DeleteE2BAPIKeyReq。"""

    id: str | None = Field(None, alias="Id", description="")


class DeleteE2BAPIKeyRes(ToolsBaseModel):
    """AgentKit 契约模型 DeleteE2BAPIKeyRes。"""


class GetSessionReq(ToolsBaseModel):
    """AgentKit 契约模型 GetSessionReq。"""

    session_id: str | None = Field(None, alias="SessionId", description="")
    tool_id: str | None = Field(None, alias="ToolId", description="")


class SessionMeta(ToolsBaseModel):
    """AgentKit 契约模型 SessionMeta。"""

    webshell_url: str | None = Field(None, alias="WebshellUrl", description="")
    vnc_url: str | None = Field(None, alias="VncUrl", description="")


class InstanceTosMountPoint(ToolsBaseModel):
    """AgentKit 契约模型 InstanceTosMountPoint。"""

    bucket_name: str | None = Field(None, alias="BucketName", description="")
    bucket_path: str | None = Field(None, alias="BucketPath", description="")
    local_mount_path: str | None = Field(None, alias="LocalMountPath", description="")
    read_only: bool | None = Field(None, alias="ReadOnly", description="")


class EFSMountConfig(ToolsBaseModel):
    """AgentKit 契约模型 EFSMountConfig。"""

    filespace_name: str | None = Field(None, alias="FilespaceName", description="")
    local_mount_path: str | None = Field(None, alias="LocalMountPath", description="")
    read_only: bool | None = Field(None, alias="ReadOnly", description="")


class GetSessionRes(ToolsBaseModel):
    """AgentKit 契约模型 GetSessionRes。"""

    session_id: str | None = Field(None, alias="SessionId", description="")
    status: str | None = Field(None, alias="Status", description="")
    user_session_id: str | None = Field(None, alias="UserSessionId", description="")
    endpoint: str | None = Field(None, alias="Endpoint", description="")
    internal_endpoint: str | None = Field(
        None, alias="InternalEndpoint", description=""
    )
    tool_type: str | None = Field(None, alias="ToolType", description="")
    session_meta: SessionMeta | None = Field(None, alias="SessionMeta", description="")
    created_at: str | None = Field(None, alias="CreatedAt", description="")
    expire_at: str | None = Field(None, alias="ExpireAt", description="")
    tos_mount_points: list[InstanceTosMountPoint] | None = Field(
        None, alias="TosMountPoints", description=""
    )
    metadata: list[Tag] | None = Field(None, alias="Metadata", description="")
    efs_mount_configs: list[EFSMountConfig] | None = Field(
        None, alias="EfsMountConfigs", description=""
    )
    e2b_sandbox_id: str | None = Field(None, alias="E2BSandboxId", description="")


class ImageInfo(ToolsBaseModel):
    """AgentKit 契约模型 ImageInfo。"""

    port: int | None = Field(None, alias="Port", description="")
    image: str | None = Field(None, alias="Image", description="")
    command: str | None = Field(None, alias="Command", description="")


class SessionOutputStorage(ToolsBaseModel):
    """AgentKit 契约模型 SessionOutputStorage。"""

    bucket: str | None = Field(None, alias="Bucket", description="")
    prefix: str | None = Field(None, alias="Prefix", description="")
    local_output_path: str | None = Field(None, alias="LocalOutputPath", description="")


class SessionPathContract(ToolsBaseModel):
    """AgentKit 契约模型 SessionPathContract。"""

    input_path: str | None = Field(None, alias="InputPath", description="")
    output_path: str | None = Field(None, alias="OutputPath", description="")


class CreateSessionReq(ToolsBaseModel):
    """AgentKit 契约模型 CreateSessionReq。"""

    tool_id: str | None = Field(None, alias="ToolId", description="")
    ttl: int | None = Field(None, alias="Ttl", description="")
    user_session_id: str | None = Field(None, alias="UserSessionId", description="")
    ttl_unit: str | None = Field(None, alias="TtlUnit", description="")
    tos_mount_points: list[InstanceTosMountPoint] | None = Field(
        None, alias="TosMountPoints", description=""
    )
    envs: list[Env] | None = Field(None, alias="Envs", description="")
    image_info: ImageInfo | None = Field(None, alias="ImageInfo", description="")
    metadata: list[Tag] | None = Field(None, alias="Metadata", description="")
    output_storage_config: SessionOutputStorage | None = Field(
        None, alias="OutputStorageConfig", description=""
    )
    path_contract: SessionPathContract | None = Field(
        None, alias="PathContract", description=""
    )
    efs_mount_configs: list[EFSMountConfig] | None = Field(
        None, alias="EfsMountConfigs", description=""
    )


class CreateSessionRes(ToolsBaseModel):
    """AgentKit 契约模型 CreateSessionRes。"""

    session_id: str | None = Field(None, alias="SessionId", description="")
    user_session_id: str | None = Field(None, alias="UserSessionId", description="")
    endpoint: str | None = Field(None, alias="Endpoint", description="")
    internal_endpoint: str | None = Field(
        None, alias="InternalEndpoint", description=""
    )


class SetSessionTtlReq(ToolsBaseModel):
    """AgentKit 契约模型 SetSessionTtlReq。"""

    session_id: str | None = Field(None, alias="SessionId", description="")
    tool_id: str | None = Field(None, alias="ToolId", description="")
    ttl: int | None = Field(None, alias="Ttl", description="")
    ttl_unit: str | None = Field(None, alias="TtlUnit", description="")


class SetSessionTtlRes(ToolsBaseModel):
    """AgentKit 契约模型 SetSessionTtlRes。"""

    session_id: str | None = Field(None, alias="SessionId", description="")
    tool_id: str | None = Field(None, alias="ToolId", description="")
    expire_at: str | None = Field(None, alias="ExpireAt", description="")


class PauseSessionReq(ToolsBaseModel):
    """AgentKit 契约模型 PauseSessionReq。"""

    session_id: str | None = Field(None, alias="SessionId", description="")
    tool_id: str | None = Field(None, alias="ToolId", description="")


class PauseSessionRes(ToolsBaseModel):
    """AgentKit 契约模型 PauseSessionRes。"""

    session_id: str | None = Field(None, alias="SessionId", description="")
    status: str | None = Field(None, alias="Status", description="")


class ResumeSessionReq(ToolsBaseModel):
    """AgentKit 契约模型 ResumeSessionReq。"""

    session_id: str | None = Field(None, alias="SessionId", description="")
    tool_id: str | None = Field(None, alias="ToolId", description="")
    ttl: int | None = Field(None, alias="Ttl", description="")
    ttl_unit: str | None = Field(None, alias="TtlUnit", description="")


class ResumeSessionRes(ToolsBaseModel):
    """AgentKit 契约模型 ResumeSessionRes。"""

    session_id: str | None = Field(None, alias="SessionId", description="")
    status: str | None = Field(None, alias="Status", description="")
    expire_at: str | None = Field(None, alias="ExpireAt", description="")


class DeleteSessionReq(ToolsBaseModel):
    """AgentKit 契约模型 DeleteSessionReq。"""

    session_id: str | None = Field(None, alias="SessionId", description="")
    tool_id: str | None = Field(None, alias="ToolId", description="")


class DeleteSessionRes(ToolsBaseModel):
    """AgentKit 契约模型 DeleteSessionRes。"""

    session_id: str | None = Field(None, alias="SessionId", description="")


class SessionFilter(ToolsBaseModel):
    """AgentKit 契约模型 SessionFilter。"""

    name: str | None = Field(None, alias="Name", description="")
    name_contains: str | None = Field(None, alias="NameContains", description="")
    values: list[str] | None = Field(None, alias="Values", description="")


class ListSessionsReq(ToolsBaseModel):
    """AgentKit 契约模型 ListSessionsReq。"""

    create_time_before: str | None = Field(
        None, alias="CreateTimeBefore", description=""
    )
    create_time_after: str | None = Field(None, alias="CreateTimeAfter", description="")
    expire_time_before: str | None = Field(
        None, alias="ExpireTimeBefore", description=""
    )
    expire_time_after: str | None = Field(None, alias="ExpireTimeAfter", description="")
    tool_id: str | None = Field(None, alias="ToolId", description="")
    filters: list[SessionFilter] | None = Field(None, alias="Filters", description="")
    next_token: str | None = Field(None, alias="NextToken", description="")
    max_results: int | None = Field(None, alias="MaxResults", description="")
    page_number: int | None = Field(None, alias="PageNumber", description="")
    page_size: int | None = Field(None, alias="PageSize", description="")
    metadata: list[Tag] | None = Field(None, alias="Metadata", description="")
    source: str | None = Field(None, alias="Source", description="")


class SessionInfo(ToolsBaseModel):
    """AgentKit 契约模型 SessionInfo。"""

    session_id: str | None = Field(None, alias="SessionId", description="")
    status: str | None = Field(None, alias="Status", description="")
    user_session_id: str | None = Field(None, alias="UserSessionId", description="")
    endpoint: str | None = Field(None, alias="Endpoint", description="")
    internal_endpoint: str | None = Field(
        None, alias="InternalEndpoint", description=""
    )
    tool_type: str | None = Field(None, alias="ToolType", description="")
    session_meta: SessionMeta | None = Field(None, alias="SessionMeta", description="")
    created_at: str | None = Field(None, alias="CreatedAt", description="")
    expire_at: str | None = Field(None, alias="ExpireAt", description="")
    tos_mount_points: list[InstanceTosMountPoint] | None = Field(
        None, alias="TosMountPoints", description=""
    )
    metadata: list[Tag] | None = Field(None, alias="Metadata", description="")
    e2b_sandbox_id: str | None = Field(None, alias="E2BSandboxId", description="")
    source: str | None = Field(None, alias="Source", description="")
    assign_status: str | None = Field(None, alias="AssignStatus", description="")


class ListSessionsRes(ToolsBaseModel):
    """AgentKit 契约模型 ListSessionsRes。"""

    session_infos: list[SessionInfo] | None = Field(
        None, alias="SessionInfos", description=""
    )
    page_size: int | None = Field(None, alias="PageSize", description="")
    page_number: int | None = Field(None, alias="PageNumber", description="")
    total_count: int | None = Field(None, alias="TotalCount", description="")
    next_token: str | None = Field(None, alias="NextToken", description="")


class GetSessionLogsPatch(ToolsBaseModel):
    """AgentKit 契约模型 GetSessionLogsPatch。"""

    tool_id: str | None = Field(None, alias="ToolId", description="")
    session_id: str | None = Field(None, alias="SessionId", description="")
    limit: int | None = Field(None, alias="Limit", description="")


class GetSessionLogsRes(ToolsBaseModel):
    """AgentKit 契约模型 GetSessionLogsRes。"""

    logs: str | None = Field(None, alias="Logs", description="")


class ListSessionSnapshotsReq(ToolsBaseModel):
    """AgentKit 契约模型 ListSessionSnapshotsReq。"""

    tool_id: str | None = Field(None, alias="ToolId", description="")
    session_id: str | None = Field(None, alias="SessionId", description="")
    create_time_before: str | None = Field(
        None, alias="CreateTimeBefore", description=""
    )
    create_time_after: str | None = Field(None, alias="CreateTimeAfter", description="")
    next_token: str | None = Field(None, alias="NextToken", description="")
    max_results: int | None = Field(None, alias="MaxResults", description="")
    page_number: int | None = Field(None, alias="PageNumber", description="")
    page_size: int | None = Field(None, alias="PageSize", description="")
    user_session_id: str | None = Field(None, alias="UserSessionId", description="")
    snapshot_type: str | None = Field(None, alias="SnapshotType", description="")


class SessionMetadata(ToolsBaseModel):
    """AgentKit 契约模型 SessionMetadata。"""

    key: str | None = Field(None, alias="Key", description="")
    value: str | None = Field(None, alias="Value", description="")
    type: str | None = Field(None, alias="Type", description="")


class SessionSnapshot(ToolsBaseModel):
    """AgentKit 契约模型 SessionSnapshot。"""

    snapshot_id: str | None = Field(None, alias="SnapshotId", description="")
    session_id: str | None = Field(None, alias="SessionId", description="")
    tool_id: str | None = Field(None, alias="ToolId", description="")
    status: str | None = Field(None, alias="Status", description="")
    reason: str | None = Field(None, alias="Reason", description="")
    created_at: str | None = Field(None, alias="CreatedAt", description="")
    user_session_id: str | None = Field(None, alias="UserSessionId", description="")
    session_metadata: list[SessionMetadata] | None = Field(
        None, alias="SessionMetadata", description=""
    )
    snapshot_type: str | None = Field(None, alias="SnapshotType", description="")
    sandbox_id: str | None = Field(None, alias="SandboxId", description="")


class ListSessionSnapshotsRes(ToolsBaseModel):
    """AgentKit 契约模型 ListSessionSnapshotsRes。"""

    snapshots: list[SessionSnapshot] | None = Field(
        None, alias="Snapshots", description=""
    )
    page_size: int | None = Field(None, alias="PageSize", description="")
    page_number: int | None = Field(None, alias="PageNumber", description="")
    total_count: int | None = Field(None, alias="TotalCount", description="")
    next_token: str | None = Field(None, alias="NextToken", description="")


class CreateSessionSnapshotReq(ToolsBaseModel):
    """AgentKit 契约模型 CreateSessionSnapshotReq。"""

    session_id: str | None = Field(None, alias="SessionId", description="")
    tool_id: str | None = Field(None, alias="ToolId", description="")
    retention_count: int | None = Field(None, alias="RetentionCount", description="")


class CreateSessionSnapshotRes(ToolsBaseModel):
    """AgentKit 契约模型 CreateSessionSnapshotRes。"""

    snapshot_id: str | None = Field(None, alias="SnapshotId", description="")
    status: str | None = Field(None, alias="Status", description="")


class GetSessionSnapshotReq(ToolsBaseModel):
    """AgentKit 契约模型 GetSessionSnapshotReq。"""

    snapshot_id: str | None = Field(None, alias="SnapshotId", description="")
    tool_id: str | None = Field(None, alias="ToolId", description="")


class GetSessionSnapshotRes(ToolsBaseModel):
    """AgentKit 契约模型 GetSessionSnapshotRes。"""

    snapshot: SessionSnapshot | None = Field(None, alias="Snapshot", description="")


class DeleteSessionSnapshotReq(ToolsBaseModel):
    """AgentKit 契约模型 DeleteSessionSnapshotReq。"""

    snapshot_id: str | None = Field(None, alias="SnapshotId", description="")
    tool_id: str | None = Field(None, alias="ToolId", description="")


class DeleteSessionSnapshotRes(ToolsBaseModel):
    """AgentKit 契约模型 DeleteSessionSnapshotRes。"""

    snapshot_id: str | None = Field(None, alias="SnapshotId", description="")


class ResumeSessionFromSnapshotReq(ToolsBaseModel):
    """AgentKit 契约模型 ResumeSessionFromSnapshotReq。"""

    snapshot_id: str | None = Field(None, alias="SnapshotId", description="")
    tool_id: str | None = Field(None, alias="ToolId", description="")
    ttl: int | None = Field(None, alias="Ttl", description="")
    create_new_instance: bool | None = Field(
        None, alias="CreateNewInstance", description=""
    )


class ResumeSessionFromSnapshotRes(ToolsBaseModel):
    """AgentKit 契约模型 ResumeSessionFromSnapshotRes。"""

    session_id: str | None = Field(None, alias="SessionId", description="")


class CreateToolRequest(CreateToolReq):
    """CreateTool 的请求参数。"""


class CreateToolResponse(CreateToolRes):
    """CreateTool 的Result 返回值。"""


class UpdateToolRequest(UpdateToolPatch):
    """UpdateTool 的请求参数。"""


class UpdateToolResponse(UpdateToolRes):
    """UpdateTool 的Result 返回值。"""


class GetToolRequest(GetToolReq):
    """GetTool 的请求参数。"""


class GetToolResponse(GetToolRes):
    """GetTool 的Result 返回值。"""


class GetToolWebshellEndpointRequest(GetToolWebshellEndpointReq):
    """GetToolWebshellEndpoint 的请求参数。"""


class GetToolWebshellEndpointResponse(GetToolWebshellEndpointRes):
    """GetToolWebshellEndpoint 的Result 返回值。"""


class ListToolsRequest(ListToolsReq):
    """ListTools 的请求参数。"""


class ListToolsResponse(ListToolsRes):
    """ListTools 的Result 返回值。"""


class ListToolMonitorDimensionValuesRequest(ListToolMonitorDimensionValuesReq):
    """ListToolMonitorDimensionValues 的请求参数。"""


class ListToolMonitorDimensionValuesResponse(ListToolMonitorDimensionValuesRes):
    """ListToolMonitorDimensionValues 的Result 返回值。"""


class ListToolTypesRequest(ListToolTypesReq):
    """ListToolTypes 的请求参数。"""


class ListToolTypesResponse(ListToolTypesRes):
    """ListToolTypes 的Result 返回值。"""


class DeleteToolRequest(DeleteToolReq):
    """DeleteTool 的请求参数。"""


class DeleteToolResponse(DeleteToolRes):
    """DeleteTool 的Result 返回值。"""


class CreateE2BAPIKeyRequest(CreateE2BAPIKeyReq):
    """CreateE2BAPIKey 的请求参数。"""


class CreateE2BAPIKeyResponse(CreateE2BAPIKeyRes):
    """CreateE2BAPIKey 的Result 返回值。"""


class ListE2BAPIKeysRequest(ListE2BAPIKeysReq):
    """ListE2BAPIKeys 的请求参数。"""


class ListE2BAPIKeysResponse(ListE2BAPIKeysRes):
    """ListE2BAPIKeys 的Result 返回值。"""


class DeleteE2BAPIKeyRequest(DeleteE2BAPIKeyReq):
    """DeleteE2BAPIKey 的请求参数。"""


class DeleteE2BAPIKeyResponse(DeleteE2BAPIKeyRes):
    """DeleteE2BAPIKey 的Result 返回值。"""


class GetSessionRequest(GetSessionReq):
    """GetSession 的请求参数。"""


class GetSessionResponse(GetSessionRes):
    """GetSession 的Result 返回值。"""


class CreateSessionRequest(CreateSessionReq):
    """CreateSession 的请求参数。"""


class CreateSessionResponse(CreateSessionRes):
    """CreateSession 的Result 返回值。"""


class SetSessionTtlRequest(SetSessionTtlReq):
    """SetSessionTtl 的请求参数。"""


class SetSessionTtlResponse(SetSessionTtlRes):
    """SetSessionTtl 的Result 返回值。"""


class PauseSessionRequest(PauseSessionReq):
    """PauseSession 的请求参数。"""


class PauseSessionResponse(PauseSessionRes):
    """PauseSession 的Result 返回值。"""


class ResumeSessionRequest(ResumeSessionReq):
    """ResumeSession 的请求参数。"""


class ResumeSessionResponse(ResumeSessionRes):
    """ResumeSession 的Result 返回值。"""


class DeleteSessionRequest(DeleteSessionReq):
    """DeleteSession 的请求参数。"""


class DeleteSessionResponse(DeleteSessionRes):
    """DeleteSession 的Result 返回值。"""


class ListSessionsRequest(ListSessionsReq):
    """ListSessions 的请求参数。"""


class ListSessionsResponse(ListSessionsRes):
    """ListSessions 的Result 返回值。"""


class GetSessionLogsRequest(GetSessionLogsPatch):
    """GetSessionLogs 的请求参数。"""


class GetSessionLogsResponse(GetSessionLogsRes):
    """GetSessionLogs 的Result 返回值。"""


class ListSessionSnapshotsRequest(ListSessionSnapshotsReq):
    """ListSessionSnapshots 的请求参数。"""


class ListSessionSnapshotsResponse(ListSessionSnapshotsRes):
    """ListSessionSnapshots 的Result 返回值。"""


class CreateSessionSnapshotRequest(CreateSessionSnapshotReq):
    """CreateSessionSnapshot 的请求参数。"""


class CreateSessionSnapshotResponse(CreateSessionSnapshotRes):
    """CreateSessionSnapshot 的Result 返回值。"""


class GetSessionSnapshotRequest(GetSessionSnapshotReq):
    """GetSessionSnapshot 的请求参数。"""


class GetSessionSnapshotResponse(GetSessionSnapshotRes):
    """GetSessionSnapshot 的Result 返回值。"""


class DeleteSessionSnapshotRequest(DeleteSessionSnapshotReq):
    """DeleteSessionSnapshot 的请求参数。"""


class DeleteSessionSnapshotResponse(DeleteSessionSnapshotRes):
    """DeleteSessionSnapshot 的Result 返回值。"""


class ResumeSessionFromSnapshotRequest(ResumeSessionFromSnapshotReq):
    """ResumeSessionFromSnapshot 的请求参数。"""


class ResumeSessionFromSnapshotResponse(ResumeSessionFromSnapshotRes):
    """ResumeSessionFromSnapshot 的Result 返回值。"""


KeyAuth.model_rebuild()
CustomJWTAuthorizer.model_rebuild()
AuthorizerConfiguration.model_rebuild()
Env.model_rebuild()
Tag.model_rebuild()
VpcConfiguration.model_rebuild()
NetworkConfiguration.model_rebuild()
TlsConfiguration.model_rebuild()
Credentials.model_rebuild()
TosMountPoint.model_rebuild()
TosMountConfig.model_rebuild()
CreateToolReq.model_rebuild()
CreateToolRes.model_rebuild()
UpdateToolPatch.model_rebuild()
UpdateToolRes.model_rebuild()
GetToolReq.model_rebuild()
NetworkConfigurationRes.model_rebuild()
RuntimeInfo.model_rebuild()
GetToolRes.model_rebuild()
GetToolWebshellEndpointReq.model_rebuild()
GetToolWebshellEndpointRes.model_rebuild()
Filter.model_rebuild()
TagFilter.model_rebuild()
ListToolsReq.model_rebuild()
BuiltInToolForListTools.model_rebuild()
ListToolsRes.model_rebuild()
ListToolMonitorDimensionValuesReq.model_rebuild()
ToolMonitorDimensionValue.model_rebuild()
ListToolMonitorDimensionValuesRes.model_rebuild()
ListToolTypesReq.model_rebuild()
BuiltInToolImageForList.model_rebuild()
ListToolTypesRes.model_rebuild()
DeleteToolReq.model_rebuild()
DeleteToolRes.model_rebuild()
CreateE2BAPIKeyReq.model_rebuild()
CreateE2BAPIKeyRes.model_rebuild()
ListE2BAPIKeysReq.model_rebuild()
E2BAPIKeyForList.model_rebuild()
ListE2BAPIKeysRes.model_rebuild()
DeleteE2BAPIKeyReq.model_rebuild()
DeleteE2BAPIKeyRes.model_rebuild()
GetSessionReq.model_rebuild()
SessionMeta.model_rebuild()
InstanceTosMountPoint.model_rebuild()
EFSMountConfig.model_rebuild()
GetSessionRes.model_rebuild()
ImageInfo.model_rebuild()
SessionOutputStorage.model_rebuild()
SessionPathContract.model_rebuild()
CreateSessionReq.model_rebuild()
CreateSessionRes.model_rebuild()
SetSessionTtlReq.model_rebuild()
SetSessionTtlRes.model_rebuild()
PauseSessionReq.model_rebuild()
PauseSessionRes.model_rebuild()
ResumeSessionReq.model_rebuild()
ResumeSessionRes.model_rebuild()
DeleteSessionReq.model_rebuild()
DeleteSessionRes.model_rebuild()
SessionFilter.model_rebuild()
ListSessionsReq.model_rebuild()
SessionInfo.model_rebuild()
ListSessionsRes.model_rebuild()
GetSessionLogsPatch.model_rebuild()
GetSessionLogsRes.model_rebuild()
ListSessionSnapshotsReq.model_rebuild()
SessionMetadata.model_rebuild()
SessionSnapshot.model_rebuild()
ListSessionSnapshotsRes.model_rebuild()
CreateSessionSnapshotReq.model_rebuild()
CreateSessionSnapshotRes.model_rebuild()
GetSessionSnapshotReq.model_rebuild()
GetSessionSnapshotRes.model_rebuild()
DeleteSessionSnapshotReq.model_rebuild()
DeleteSessionSnapshotRes.model_rebuild()
ResumeSessionFromSnapshotReq.model_rebuild()
ResumeSessionFromSnapshotRes.model_rebuild()
