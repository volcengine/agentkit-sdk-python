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


class EnvironmentResourcesBaseModel(BaseModel):
    """AgentKit environment_resources 接口的基础模型。"""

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


class ControlResourceTarget(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlResourceTarget。"""

    type: str | None = Field(None, alias="Type", description="类型标识")
    environment_id: str = Field(..., alias="EnvironmentId", description="环境 ID")
    base_url: str | None = Field(None, alias="BaseUrl", description="API 根地址")
    environment_key: str | None = Field(
        None, alias="EnvironmentKey", description="环境访问密钥"
    )


class ControlResourceSandboxResources(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlResourceSandboxResources。"""

    cpu_milli: int | None = Field(
        None, alias="CpuMilli", description="CPU 规格，单位 milli CPU"
    )
    memory_mb: int | None = Field(
        None, alias="MemoryMb", description="内存规格，单位 MiB"
    )
    disk_size: str | None = Field(None, alias="DiskSize", description="磁盘容量声明")


class ControlVpcConfiguration(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlVpcConfiguration。"""

    vpc_id: str = Field(..., alias="VpcId", description="VPC ID")
    subnet_ids: list[str] = Field(..., alias="SubnetIds", description="子网 ID")
    security_group_ids: list[str] | None = Field(
        None, alias="SecurityGroupIds", description="安全组 ID"
    )
    enable_shared_internet_access: bool | None = Field(
        None, alias="EnableSharedInternetAccess", description="共享公网访问"
    )


class ControlAgentKitNetworking(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlAgentKitNetworking。"""

    enable_public_network: bool | None = Field(
        None, alias="EnablePublicNetwork", description="启用公网"
    )
    enable_private_network: bool | None = Field(
        None, alias="EnablePrivateNetwork", description="启用私网"
    )
    vpc_configuration: ControlVpcConfiguration | None = Field(
        None, alias="VpcConfiguration", description="私网配置"
    )


class ControlAgentKitConfig(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlAgentKitConfig。"""

    networking: ControlAgentKitNetworking | None = Field(
        None, alias="Networking", description="Tool 网络配置"
    )


class ControlResourceSandbox(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlResourceSandbox。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(["resources"])
    image_url: str | None = Field(None, alias="ImageUrl", description="容器镜像地址")
    env_vars: dict[str, str] | None = Field(
        None, alias="EnvVars", description="环境变量字典"
    )
    resources: ControlResourceSandboxResources | None = Field(
        None, alias="Resources", description="资源配置或引用"
    )
    agent_kit: ControlAgentKitConfig | None = Field(
        None, alias="AgentKit", description="AgentKit 工具配置"
    )


class ControlResourceRuntimeResources(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlResourceRuntimeResources。"""

    cpu_milli: int | None = Field(
        None, alias="CpuMilli", description="CPU 规格，单位 milli CPU"
    )
    memory_mb: int | None = Field(
        None, alias="MemoryMb", description="内存规格，单位 MiB"
    )


class ControlResourceRuntime(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlResourceRuntime。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(["resources"])
    image_url: str | None = Field(None, alias="ImageUrl", description="容器镜像地址")
    resources: ControlResourceRuntimeResources | None = Field(
        None, alias="Resources", description="Ark dispatcher Runtime 资源规格"
    )


class ControlCreateEnvironmentResourceRequest(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlCreateEnvironmentResourceRequest。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(
        ["client_token", "description", "region", "sandbox", "role_name"]
    )
    client_token: str | None = Field(None, alias="ClientToken", description="幂等键")
    name: str = Field(..., alias="Name", description="名称")
    description: str | None = Field(None, alias="Description", description="描述")
    region: str | None = Field(None, alias="Region", description="地域")
    target: ControlResourceTarget = Field(..., alias="Target", description="目标环境")
    sandbox: ControlResourceSandbox | None = Field(
        None, alias="Sandbox", description="Sandbox 规格"
    )
    runtime: ControlResourceRuntime | None = Field(
        None, alias="Runtime", description="Runtime 规格"
    )
    role_name: str | None = Field(
        None, alias="RoleName", description="Runtime 执行角色"
    )
    project_name: str | None = Field(
        None, alias="ProjectName", description="资源归属项目"
    )


class ControlCloudResources(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlCloudResources。"""

    cpu_milli: int | None = Field(None, alias="CpuMilli", description="CPU 毫核数")
    memory_mb: int | None = Field(None, alias="MemoryMb", description="内存容量（MiB）")
    disk_size: str | None = Field(None, alias="DiskSize", description="磁盘容量")


class ControlToolTag(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlToolTag。"""

    key: str | None = Field(None, alias="Key", description="标签键")
    value: str | None = Field(None, alias="Value", description="标签值")
    type: str | None = Field(None, alias="Type", description="标签类型")


class ControlToolDns(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlToolDns。"""

    nameservers: list[str] | None = Field(
        None, alias="Nameservers", description="DNS 服务器"
    )


class ControlToolTls(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlToolTls。"""

    enable_log: bool | None = Field(None, alias="EnableLog", description="启用日志")
    tls_project_id: str | None = Field(
        None, alias="TlsProjectId", description="日志项目"
    )
    tls_topic_id: str | None = Field(None, alias="TlsTopicId", description="日志主题")


class ControlToolKeyAuth(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlToolKeyAuth。"""

    api_key: str | None = Field(
        None, alias="ApiKey", description="可选的入站密钥，查询时省略"
    )
    api_key_name: str | None = Field(None, alias="ApiKeyName", description="密钥参数名")
    api_key_location: str | None = Field(
        None, alias="ApiKeyLocation", description="密钥位置"
    )


class ControlRuntimeCustomJwtAuthorizer(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlRuntimeCustomJwtAuthorizer。"""

    discovery_url: str = Field(
        ..., alias="DiscoveryUrl", description="用于获取令牌验证配置的 OIDC 发现地址"
    )
    allowed_clients: list[str] | None = Field(
        None, alias="AllowedClients", description="允许调用运行时的客户端 ID 列表"
    )


class ControlToolAuthorizer(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlToolAuthorizer。"""

    key_auth: ControlToolKeyAuth | None = Field(
        None, alias="KeyAuth", description="密钥认证"
    )
    custom_jwt_authorizer: ControlRuntimeCustomJwtAuthorizer | None = Field(
        None, alias="CustomJwtAuthorizer", description="JWT 认证"
    )


class ControlEnvironmentAgentKitConfig(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlEnvironmentAgentKitConfig。"""

    networking: ControlAgentKitNetworking | None = Field(
        None, alias="Networking", description="Tool 网络配置"
    )
    tool_type: str | None = Field(
        None, alias="ToolType", description="预置或自定义类型"
    )
    command: str | None = Field(None, alias="Command", description="启动命令")
    model_agent_name: str | None = Field(
        None, alias="ModelAgentName", description="模型接入点"
    )
    lark_app_id: str | None = Field(None, alias="LarkAppId", description="飞书应用 ID")
    skill_space_id: str | None = Field(
        None, alias="SkillSpaceId", description="技能空间"
    )
    port: int | None = Field(None, alias="Port", description="监听端口")
    max_instance: int | None = Field(None, alias="MaxInstance", description="实例上限")
    idle_instance: int | None = Field(
        None, alias="IdleInstance", description="预热实例数"
    )
    apmplus_enable: bool | None = Field(
        None, alias="ApmplusEnable", description="应用监控"
    )
    use_coding_plan: bool | None = Field(
        None, alias="UseCodingPlan", description="编码计划"
    )
    enable_object_set_isolation: bool | None = Field(
        None, alias="EnableObjectSetIsolation", description="对象集隔离"
    )
    enable_security: bool | None = Field(
        None, alias="EnableSecurity", description="助手安全"
    )
    enable_snapshot: bool | None = Field(
        None, alias="EnableSnapshot", description="快照"
    )
    enable_mcp: bool | None = Field(None, alias="EnableMcp", description="MCP 路由")
    enable_e2b: bool | None = Field(None, alias="EnableE2B", description="E2B 能力")
    enable_efs: bool | None = Field(None, alias="EnableEfs", description="EFS 模板能力")
    tags: list[ControlToolTag] | None = Field(
        None, alias="Tags", description="用户标签"
    )
    dns_config: ControlToolDns | None = Field(
        None, alias="DnsConfig", description="DNS 配置"
    )
    tls_configuration: ControlToolTls | None = Field(
        None, alias="TlsConfiguration", description="日志配置"
    )
    authorizer_configuration: ControlToolAuthorizer | None = Field(
        None, alias="AuthorizerConfiguration", description="入站认证"
    )
    lark_app_secret: str | None = Field(
        None, alias="LarkAppSecret", description="飞书应用密钥"
    )


class ControlEnvironmentPackages(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlEnvironmentPackages。"""

    apt: list[str] | None = Field(None, alias="Apt", description="apt 安装规格")
    cargo: list[str] | None = Field(None, alias="Cargo", description="cargo 安装规格")
    gem: list[str] | None = Field(None, alias="Gem", description="gem 安装规格")
    go: list[str] | None = Field(None, alias="Go", description="go 安装规格")
    npm: list[str] | None = Field(None, alias="Npm", description="npm 安装规格")
    pip: list[str] | None = Field(None, alias="Pip", description="pip 安装规格")
    type: str | None = Field(None, alias="Type", description="历史依赖声明标识")


class ControlToolEfsPoint(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlToolEfsPoint。"""

    filespace_name: str = Field(..., alias="FilespaceName", description="文件空间名称")
    local_mount_path: str | None = Field(
        None, alias="LocalMountPath", description="本地挂载路径"
    )
    read_only: bool | None = Field(None, alias="ReadOnly", description="只读挂载")


class ControlToolTosPoint(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlToolTosPoint。"""

    endpoint: str | None = Field(None, alias="Endpoint", description="端点")
    bucket_name: str | None = Field(None, alias="BucketName", description="桶名")
    bucket_path: str | None = Field(None, alias="BucketPath", description="桶内路径")
    local_mount_path: str | None = Field(
        None, alias="LocalMountPath", description="本地路径"
    )
    read_only: bool | None = Field(None, alias="ReadOnly", description="只读挂载")


class ControlToolTosCredentials(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlToolTosCredentials。"""

    access_key_id: str | None = Field(
        None, alias="AccessKeyId", description="访问密钥 ID"
    )
    secret_access_key: str | None = Field(
        None, alias="SecretAccessKey", description="访问密钥"
    )


class ControlToolTos(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlToolTos。"""

    enable_tos: bool | None = Field(None, alias="EnableTos", description="启用挂载")
    credential_type: int | None = Field(
        None, alias="CredentialType", description="凭据类型"
    )
    mount_points: list[ControlToolTosPoint] | None = Field(
        None, alias="MountPoints", description="挂载点"
    )
    credentials: ControlToolTosCredentials | None = Field(
        None, alias="Credentials", description="挂载凭据"
    )


class ControlEnvironmentStorage(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlEnvironmentStorage。"""

    efs_mount_configs: list[ControlToolEfsPoint] | None = Field(
        None, alias="EfsMountConfigs", description="创建实例时转发的默认 EFS 挂载点"
    )
    tos_mount_config: ControlToolTos | None = Field(
        None, alias="TosMountConfig", description="云端环境 TOS 挂载配置"
    )


class ControlCloudIam(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlCloudIam。"""

    role_arn: str | None = Field(None, alias="RoleArn", description="Tool IAM 角色 ARN")


class ControlEnvironmentLifecycleHook(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlEnvironmentLifecycleHook。"""

    script: str | None = Field(None, alias="Script", description="内联脚本")
    script_ref: str | None = Field(
        None, alias="ScriptRef", description="可版本化脚本引用"
    )
    shell: str | None = Field(None, alias="Shell", description="脚本解释器")
    working_directory: str | None = Field(
        None, alias="WorkingDirectory", description="工作目录"
    )
    timeout_seconds: int | None = Field(
        None, alias="TimeoutSeconds", description="超时秒数"
    )
    failure_policy: str | None = Field(
        None, alias="FailurePolicy", description="失败策略"
    )
    environment: dict[str, str] | None = Field(
        None, alias="Environment", description="Hook 专用非敏感环境变量"
    )


class ControlEnvironmentLifecycle(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlEnvironmentLifecycle。"""

    pre_up: ControlEnvironmentLifecycleHook | None = Field(
        None, alias="PreUp", description="Compose 启动前 Hook"
    )
    post_up: ControlEnvironmentLifecycleHook | None = Field(
        None, alias="PostUp", description="Compose 首次健康后 Hook"
    )


class ControlEnvironmentConfig(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlEnvironmentConfig。"""

    type: str = Field(..., alias="Type", description="类型标识")
    image_url: str | None = Field(
        None, alias="ImageUrl", description="Sandbox 容器镜像地址"
    )
    resources: ControlCloudResources | None = Field(
        None, alias="Resources", description="Sandbox 资源配置"
    )
    env_vars: dict[str, str] | None = Field(
        None, alias="EnvVars", description="Sandbox 环境变量字典"
    )
    agent_kit: ControlEnvironmentAgentKitConfig | None = Field(
        None, alias="AgentKit", description="AgentKit 工具配置"
    )
    packages: ControlEnvironmentPackages | None = Field(
        None, alias="Packages", description="软件包声明"
    )
    init_script: str | None = Field(
        None, alias="InitScript", description="Sandbox 初始化脚本"
    )
    storage: ControlEnvironmentStorage | None = Field(
        None, alias="Storage", description="Sandbox 存储配置"
    )
    iam: ControlCloudIam | None = Field(None, alias="Iam", description="IAM 角色配置")
    networking: dict[str, Any] | None = Field(
        None, alias="Networking", description="网络配置"
    )
    image_id: str | None = Field(None, alias="ImageId", description="ECS 镜像 ID")
    docker_compose_payload: str | None = Field(
        None,
        alias="DockerComposePayload",
        description="Docker Compose YAML 的标准 Base64 编码",
    )
    lifecycle: ControlEnvironmentLifecycle | None = Field(
        None, alias="Lifecycle", description="Devbox 首次创建生命周期"
    )
    pre_build_script: str | None = Field(
        None, alias="PreBuildScript", description="安装和构建前执行的脚本"
    )
    post_build_script: str | None = Field(
        None, alias="PostBuildScript", description="构建成功后、制镜像前执行的脚本"
    )
    key_pair_name: str | None = Field(
        None, alias="KeyPairName", description="已有 ECS KeyPair 名称"
    )


class ControlEnvironmentResourceResult(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlEnvironmentResourceResult。"""

    resource_id: str = Field(..., alias="ResourceId", description="资源组 ID")
    environment_id: str = Field(..., alias="EnvironmentId", description="环境 ID")
    name: str = Field(..., alias="Name", description="名称")
    description: str | None = Field(None, alias="Description", description="描述")
    region: str = Field(..., alias="Region", description="地域")
    status: str = Field(..., alias="Status", description="状态")
    revision: int = Field(..., alias="Revision", description="乐观并发版本")
    desired_generation: int = Field(
        ..., alias="DesiredGeneration", description="期望规格代次"
    )
    observed_generation: int | None = Field(
        None, alias="ObservedGeneration", description="生效规格代次"
    )
    tool_id: str | None = Field(None, alias="ToolId", description="云 Tool ID")
    runtime_id: str | None = Field(None, alias="RuntimeId", description="云 Runtime ID")
    created_at: str = Field(..., alias="CreatedAt", description="创建时间")
    updated_at: str = Field(..., alias="UpdatedAt", description="最后更新时间")
    workspace_id: str | None = Field(
        None, alias="WorkspaceId", description="兼容可选字段"
    )
    status_message: str | None = Field(
        None, alias="StatusMessage", description="最近一次资源准备失败的安全诊断"
    )
    config: ControlEnvironmentConfig = Field(
        ..., alias="Config", description="Sandbox 环境配置"
    )
    error_code: str | None = Field(
        None, alias="ErrorCode", description="最近一次操作的脱敏错误码"
    )


class ControlGetEnvironmentResourceRequest(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlGetEnvironmentResourceRequest。"""

    resource_id: str = Field(..., alias="ResourceId", description="资源组 ID")


class ControlListEnvironmentResourcesRequest(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlListEnvironmentResourcesRequest。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(
        [
            "target_type",
            "environment_id",
            "status",
            "include_deleted",
            "max_results",
            "next_token",
        ]
    )
    target_type: str | None = Field(
        None, alias="TargetType", description="目标资源类型"
    )
    environment_id: str | None = Field(
        None, alias="EnvironmentId", description="环境 ID"
    )
    status: str | None = Field(None, alias="Status", description="状态")
    include_deleted: bool | None = Field(
        None, alias="IncludeDeleted", description="包含删除对象"
    )
    max_results: int | None = Field(None, alias="MaxResults", description="每页条数")
    next_token: str | None = Field(None, alias="NextToken", description="分页游标")
    project_name: str | None = Field(
        None, alias="ProjectName", description="资源归属项目"
    )


class ControlListEnvironmentResourcesResult(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlListEnvironmentResourcesResult。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(["next_token"])
    items: list[ControlEnvironmentResourceResult] = Field(
        ..., alias="Items", description="资源组数组"
    )
    next_token: str | None = Field(..., alias="NextToken", description="下一页游标")


class ControlResourceUpdateTarget(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlResourceUpdateTarget。"""

    type: str | None = Field(None, alias="Type", description="类型标识")
    environment_id: str | None = Field(
        None, alias="EnvironmentId", description="环境 ID"
    )
    base_url: str | None = Field(None, alias="BaseUrl", description="API 根地址")
    environment_key: str | None = Field(
        None, alias="EnvironmentKey", description="环境访问密钥"
    )


class ControlUpdateEnvironmentResourceRequest(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlUpdateEnvironmentResourceRequest。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(
        [
            "client_token",
            "name",
            "description",
            "region",
            "target",
            "sandbox",
            "runtime",
            "role_name",
        ]
    )
    resource_id: str = Field(..., alias="ResourceId", description="资源组 ID")
    expected_revision: int = Field(
        ..., alias="ExpectedRevision", description="预期资源版本"
    )
    client_token: str | None = Field(None, alias="ClientToken", description="幂等键")
    update_mask: list[str] = Field(..., alias="UpdateMask", description="更新字段路径")
    name: str | None = Field(None, alias="Name", description="名称")
    description: str | None = Field(None, alias="Description", description="描述")
    region: str | None = Field(None, alias="Region", description="地域")
    target: ControlResourceUpdateTarget | None = Field(
        None, alias="Target", description="目标环境"
    )
    sandbox: ControlResourceSandbox | None = Field(
        None, alias="Sandbox", description="Sandbox 规格"
    )
    runtime: ControlResourceRuntime | None = Field(
        None, alias="Runtime", description="Runtime 规格"
    )
    role_name: str | None = Field(
        None, alias="RoleName", description="Runtime 执行角色"
    )


class ControlDeleteEnvironmentResourceRequest(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlDeleteEnvironmentResourceRequest。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(["client_token"])
    resource_id: str = Field(..., alias="ResourceId", description="资源组 ID")
    client_token: str | None = Field(None, alias="ClientToken", description="幂等键")


class ControlDeleteEnvironmentResourceResult(EnvironmentResourcesBaseModel):
    """AgentKit 契约模型 ControlDeleteEnvironmentResourceResult。"""

    resource_id: str = Field(
        ..., alias="ResourceId", description="已受理删除的资源组 ID"
    )
    workspace_id: str | None = Field(
        None, alias="WorkspaceId", description="兼容可选字段"
    )


class CreateEnvironmentResourceRequest(ControlCreateEnvironmentResourceRequest):
    """CreateEnvironmentResource 的请求参数。"""


class CreateEnvironmentResourceResponse(ControlEnvironmentResourceResult):
    """CreateEnvironmentResource 的Result 返回值。"""


class GetEnvironmentResourceRequest(ControlGetEnvironmentResourceRequest):
    """GetEnvironmentResource 的请求参数。"""


class GetEnvironmentResourceResponse(ControlEnvironmentResourceResult):
    """GetEnvironmentResource 的Result 返回值。"""


class ListEnvironmentResourcesRequest(ControlListEnvironmentResourcesRequest):
    """ListEnvironmentResources 的请求参数。"""


class ListEnvironmentResourcesResponse(ControlListEnvironmentResourcesResult):
    """ListEnvironmentResources 的Result 返回值。"""


class UpdateEnvironmentResourceRequest(ControlUpdateEnvironmentResourceRequest):
    """UpdateEnvironmentResource 的请求参数。"""


class UpdateEnvironmentResourceResponse(ControlEnvironmentResourceResult):
    """UpdateEnvironmentResource 的Result 返回值。"""


class DeleteEnvironmentResourceRequest(ControlDeleteEnvironmentResourceRequest):
    """DeleteEnvironmentResource 的请求参数。"""


class DeleteEnvironmentResourceResponse(ControlDeleteEnvironmentResourceResult):
    """DeleteEnvironmentResource 的Result 返回值。"""


ControlResourceTarget.model_rebuild()
ControlResourceSandboxResources.model_rebuild()
ControlVpcConfiguration.model_rebuild()
ControlAgentKitNetworking.model_rebuild()
ControlAgentKitConfig.model_rebuild()
ControlResourceSandbox.model_rebuild()
ControlResourceRuntimeResources.model_rebuild()
ControlResourceRuntime.model_rebuild()
ControlCreateEnvironmentResourceRequest.model_rebuild()
ControlCloudResources.model_rebuild()
ControlToolTag.model_rebuild()
ControlToolDns.model_rebuild()
ControlToolTls.model_rebuild()
ControlToolKeyAuth.model_rebuild()
ControlRuntimeCustomJwtAuthorizer.model_rebuild()
ControlToolAuthorizer.model_rebuild()
ControlEnvironmentAgentKitConfig.model_rebuild()
ControlEnvironmentPackages.model_rebuild()
ControlToolEfsPoint.model_rebuild()
ControlToolTosPoint.model_rebuild()
ControlToolTosCredentials.model_rebuild()
ControlToolTos.model_rebuild()
ControlEnvironmentStorage.model_rebuild()
ControlCloudIam.model_rebuild()
ControlEnvironmentLifecycleHook.model_rebuild()
ControlEnvironmentLifecycle.model_rebuild()
ControlEnvironmentConfig.model_rebuild()
ControlEnvironmentResourceResult.model_rebuild()
ControlGetEnvironmentResourceRequest.model_rebuild()
ControlListEnvironmentResourcesRequest.model_rebuild()
ControlListEnvironmentResourcesResult.model_rebuild()
ControlResourceUpdateTarget.model_rebuild()
ControlUpdateEnvironmentResourceRequest.model_rebuild()
ControlDeleteEnvironmentResourceRequest.model_rebuild()
ControlDeleteEnvironmentResourceResult.model_rebuild()
