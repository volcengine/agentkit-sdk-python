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


class EnvironmentsBaseModel(BaseModel):
    """AgentKit environments 接口的基础模型。"""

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


class ControlCloudResources(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlCloudResources。"""

    cpu_milli: int | None = Field(None, alias="CpuMilli", description="CPU 毫核数")
    memory_mb: int | None = Field(None, alias="MemoryMb", description="内存容量（MiB）")
    disk_size: str | None = Field(None, alias="DiskSize", description="磁盘容量")


class ControlVpcConfiguration(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlVpcConfiguration。"""

    vpc_id: str = Field(..., alias="VpcId", description="VPC ID")
    subnet_ids: list[str] = Field(..., alias="SubnetIds", description="子网 ID")
    security_group_ids: list[str] | None = Field(
        None, alias="SecurityGroupIds", description="安全组 ID"
    )
    enable_shared_internet_access: bool | None = Field(
        None, alias="EnableSharedInternetAccess", description="共享公网访问"
    )


class ControlAgentKitNetworking(EnvironmentsBaseModel):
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


class ControlToolTag(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlToolTag。"""

    key: str | None = Field(None, alias="Key", description="标签键")
    value: str | None = Field(None, alias="Value", description="标签值")
    type: str | None = Field(None, alias="Type", description="标签类型")


class ControlToolDns(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlToolDns。"""

    nameservers: list[str] | None = Field(
        None, alias="Nameservers", description="DNS 服务器"
    )


class ControlToolTls(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlToolTls。"""

    enable_log: bool | None = Field(None, alias="EnableLog", description="启用日志")
    tls_project_id: str | None = Field(
        None, alias="TlsProjectId", description="日志项目"
    )
    tls_topic_id: str | None = Field(None, alias="TlsTopicId", description="日志主题")


class ControlToolKeyAuth(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlToolKeyAuth。"""

    api_key: str | None = Field(
        None, alias="ApiKey", description="可选的入站密钥，查询时省略"
    )
    api_key_name: str | None = Field(None, alias="ApiKeyName", description="密钥参数名")
    api_key_location: str | None = Field(
        None, alias="ApiKeyLocation", description="密钥位置"
    )


class ControlRuntimeCustomJwtAuthorizer(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlRuntimeCustomJwtAuthorizer。"""

    discovery_url: str = Field(
        ..., alias="DiscoveryUrl", description="用于获取令牌验证配置的 OIDC 发现地址"
    )
    allowed_clients: list[str] | None = Field(
        None, alias="AllowedClients", description="允许调用运行时的客户端 ID 列表"
    )


class ControlToolAuthorizer(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlToolAuthorizer。"""

    key_auth: ControlToolKeyAuth | None = Field(
        None, alias="KeyAuth", description="密钥认证"
    )
    custom_jwt_authorizer: ControlRuntimeCustomJwtAuthorizer | None = Field(
        None, alias="CustomJwtAuthorizer", description="JWT 认证"
    )


class ControlEnvironmentAgentKitConfig(EnvironmentsBaseModel):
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


class ControlEnvironmentPackages(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlEnvironmentPackages。"""

    apt: list[str] | None = Field(None, alias="Apt", description="apt 安装规格")
    cargo: list[str] | None = Field(None, alias="Cargo", description="cargo 安装规格")
    gem: list[str] | None = Field(None, alias="Gem", description="gem 安装规格")
    go: list[str] | None = Field(None, alias="Go", description="go 安装规格")
    npm: list[str] | None = Field(None, alias="Npm", description="npm 安装规格")
    pip: list[str] | None = Field(None, alias="Pip", description="pip 安装规格")
    type: str | None = Field(None, alias="Type", description="历史依赖声明标识")


class ControlToolEfsPoint(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlToolEfsPoint。"""

    filespace_name: str = Field(..., alias="FilespaceName", description="文件空间名称")
    local_mount_path: str | None = Field(
        None, alias="LocalMountPath", description="本地挂载路径"
    )
    read_only: bool | None = Field(None, alias="ReadOnly", description="只读挂载")


class ControlToolTosPoint(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlToolTosPoint。"""

    endpoint: str | None = Field(None, alias="Endpoint", description="端点")
    bucket_name: str | None = Field(None, alias="BucketName", description="桶名")
    bucket_path: str | None = Field(None, alias="BucketPath", description="桶内路径")
    local_mount_path: str | None = Field(
        None, alias="LocalMountPath", description="本地路径"
    )
    read_only: bool | None = Field(None, alias="ReadOnly", description="只读挂载")


class ControlToolTosCredentials(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlToolTosCredentials。"""

    access_key_id: str | None = Field(
        None, alias="AccessKeyId", description="访问密钥 ID"
    )
    secret_access_key: str | None = Field(
        None, alias="SecretAccessKey", description="访问密钥"
    )


class ControlToolTos(EnvironmentsBaseModel):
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


class ControlEnvironmentStorage(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlEnvironmentStorage。"""

    efs_mount_configs: list[ControlToolEfsPoint] | None = Field(
        None, alias="EfsMountConfigs", description="创建实例时转发的默认 EFS 挂载点"
    )
    tos_mount_config: ControlToolTos | None = Field(
        None, alias="TosMountConfig", description="云端环境 TOS 挂载配置"
    )


class ControlCloudIam(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlCloudIam。"""

    role_arn: str | None = Field(None, alias="RoleArn", description="Tool IAM 角色 ARN")


class ControlEnvironmentLifecycleHook(EnvironmentsBaseModel):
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


class ControlEnvironmentLifecycle(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlEnvironmentLifecycle。"""

    pre_up: ControlEnvironmentLifecycleHook | None = Field(
        None, alias="PreUp", description="Compose 启动前 Hook"
    )
    post_up: ControlEnvironmentLifecycleHook | None = Field(
        None, alias="PostUp", description="Compose 首次健康后 Hook"
    )


class ControlEnvironmentConfig(EnvironmentsBaseModel):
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


class ControlCreateEnvironmentRequest(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlCreateEnvironmentRequest。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(
        ["description", "config", "metadata", "client_token"]
    )
    name: str = Field(..., alias="Name", description="名称")
    description: str | None = Field(None, alias="Description", description="描述")
    config: ControlEnvironmentConfig | None = Field(
        None, alias="Config", description="Sandbox 环境配置"
    )
    metadata: dict[str, Any] | None = Field(
        None, alias="Metadata", description="业务元数据"
    )
    client_token: str | None = Field(None, alias="ClientToken", description="幂等键")
    project_name: str | None = Field(
        None, alias="ProjectName", description="资源归属项目"
    )


class ControlEnvironmentViewCloudResources(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlEnvironmentViewCloudResources。"""

    cpu_milli: int = Field(..., alias="CpuMilli", description="CPU 毫核数")
    memory_mb: int = Field(..., alias="MemoryMb", description="内存容量（MiB）")
    disk_size: str | None = Field(None, alias="DiskSize", description="磁盘容量")


class ControlEnvironmentViewVpcConfiguration(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlEnvironmentViewVpcConfiguration。"""

    vpc_id: str | None = Field(None, alias="VpcId", description="VPC ID")
    subnet_ids: list[str] | None = Field(None, alias="SubnetIds", description="子网 ID")
    security_group_ids: list[str] | None = Field(
        None, alias="SecurityGroupIds", description="安全组 ID"
    )
    enable_shared_internet_access: bool | None = Field(
        None, alias="EnableSharedInternetAccess", description="共享公网访问"
    )


class ControlEnvironmentViewAgentKitNetworking(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlEnvironmentViewAgentKitNetworking。"""

    enable_public_network: bool | None = Field(
        None, alias="EnablePublicNetwork", description="启用公网"
    )
    enable_private_network: bool | None = Field(
        None, alias="EnablePrivateNetwork", description="启用私网"
    )
    vpc_configuration: ControlEnvironmentViewVpcConfiguration | None = Field(
        None, alias="VpcConfiguration", description="私网配置"
    )


class ControlRuntimeKeyAuth(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlRuntimeKeyAuth。"""

    api_key_name: str = Field(
        ..., alias="ApiKeyName", description="接收 API Key 的参数名"
    )
    api_key_location: str | None = Field(
        None, alias="ApiKeyLocation", description="调用运行时时传递 API Key 的位置"
    )


class ControlRuntimeAuthorizerConfiguration(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlRuntimeAuthorizerConfiguration。"""

    key_auth: ControlRuntimeKeyAuth | None = Field(
        None, alias="KeyAuth", description="API Key 认证"
    )
    custom_jwt_authorizer: ControlRuntimeCustomJwtAuthorizer | None = Field(
        None, alias="CustomJwtAuthorizer", description="自定义 JWT 认证"
    )


class ControlEnvironmentViewAgentKitConfig(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlEnvironmentViewAgentKitConfig。"""

    networking: ControlEnvironmentViewAgentKitNetworking | None = Field(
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
    authorizer_configuration: ControlRuntimeAuthorizerConfiguration | None = Field(
        None, alias="AuthorizerConfiguration", description="入站认证"
    )
    tool: dict[str, Any] | None = Field(
        None, alias="Tool", description="专属 AppO Tool 的公开观测信息"
    )


class ControlEnvironmentViewEnvironmentPackages(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlEnvironmentViewEnvironmentPackages。"""

    apt: list[str] | None = Field(None, alias="Apt", description="apt 安装规格")
    cargo: list[str] | None = Field(None, alias="Cargo", description="cargo 安装规格")
    gem: list[str] | None = Field(None, alias="Gem", description="gem 安装规格")
    go: list[str] | None = Field(None, alias="Go", description="go 安装规格")
    npm: list[str] | None = Field(None, alias="Npm", description="npm 安装规格")
    pip: list[str] | None = Field(None, alias="Pip", description="pip 安装规格")
    type: str | None = Field(None, alias="Type", description="历史依赖声明标识")


class ControlToolTosView(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlToolTosView。"""

    enable_tos: bool | None = Field(None, alias="EnableTos", description="启用挂载")
    credential_type: int | None = Field(
        None, alias="CredentialType", description="凭据类型"
    )
    mount_points: list[ControlToolTosPoint] | None = Field(
        None, alias="MountPoints", description="挂载点"
    )


class ControlEnvironmentViewEnvironmentStorage(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlEnvironmentViewEnvironmentStorage。"""

    efs_mount_configs: list[ControlToolEfsPoint] | None = Field(
        None, alias="EfsMountConfigs", description="创建实例时转发的默认 EFS 挂载点"
    )
    tos_mount_config: ControlToolTosView | None = Field(
        None, alias="TosMountConfig", description="云端环境 TOS 挂载配置"
    )


class ControlEnvironmentViewCloudIam(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlEnvironmentViewCloudIam。"""

    role_arn: str | None = Field(None, alias="RoleArn", description="Tool IAM 角色 ARN")


class ControlEnvironmentConfigView(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlEnvironmentConfigView。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(["resources"])
    type: str = Field(..., alias="Type", description="类型标识")
    image_url: str | None = Field(
        None, alias="ImageUrl", description="Sandbox 容器镜像地址"
    )
    resources: ControlEnvironmentViewCloudResources | None = Field(
        None, alias="Resources", description="Sandbox 资源配置"
    )
    env_vars: dict[str, str] | None = Field(
        None, alias="EnvVars", description="Sandbox 环境变量字典"
    )
    agent_kit: ControlEnvironmentViewAgentKitConfig | None = Field(
        None, alias="AgentKit", description="AgentKit 工具配置"
    )
    packages: ControlEnvironmentViewEnvironmentPackages | None = Field(
        None, alias="Packages", description="软件包声明"
    )
    init_script: str | None = Field(
        None, alias="InitScript", description="Sandbox 初始化脚本"
    )
    storage: ControlEnvironmentViewEnvironmentStorage | None = Field(
        None, alias="Storage", description="Sandbox 存储配置"
    )
    iam: ControlEnvironmentViewCloudIam | None = Field(
        None, alias="Iam", description="IAM 角色配置"
    )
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
    key_pair_name: str | None = Field(
        None, alias="KeyPairName", description="已有 ECS KeyPair 名称"
    )


class ControlEnvironmentResult(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlEnvironmentResult。"""

    environment_id: str = Field(..., alias="EnvironmentId", description="环境 ID")
    name: str = Field(..., alias="Name", description="名称")
    description: str | None = Field(None, alias="Description", description="描述")
    config: ControlEnvironmentConfigView = Field(
        ..., alias="Config", description="Sandbox 环境配置"
    )
    metadata: dict[str, Any] | None = Field(
        None, alias="Metadata", description="业务元数据"
    )
    status: str = Field(..., alias="Status", description="状态")
    tool_id: str | None = Field(None, alias="ToolId", description="云 Tool ID")
    created_at: str = Field(..., alias="CreatedAt", description="创建时间")
    updated_at: str = Field(..., alias="UpdatedAt", description="最后更新时间")
    archived_at: str | None = Field(
        None, alias="ArchivedAt", description="首次归档时间"
    )
    replayed: bool | None = Field(None, alias="Replayed", description="是否幂等重放")
    workspace_id: str | None = Field(
        None, alias="WorkspaceId", description="兼容可选字段"
    )
    status_message: str | None = Field(
        None, alias="StatusMessage", description="最近一次资源准备失败的安全诊断"
    )


class ControlCreateEnvironmentWithImageBuildRequest(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlCreateEnvironmentWithImageBuildRequest。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(["description", "metadata"])
    name: str = Field(..., alias="Name", description="目标 Environment 名称")
    description: str | None = Field(
        None, alias="Description", description="目标 Environment 描述"
    )
    config: ControlEnvironmentConfig = Field(
        ..., alias="Config", description="镜像构建源配置"
    )
    metadata: dict[str, Any] | None = Field(
        None, alias="Metadata", description="业务元数据"
    )
    architecture: str | None = Field(None, alias="Architecture", description="镜像架构")
    client_token: str | None = Field(None, alias="ClientToken", description="幂等令牌")
    project_name: str | None = Field(
        None, alias="ProjectName", description="资源归属项目"
    )


class ControlEnvironmentImageBuildCreateResult(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlEnvironmentImageBuildCreateResult。"""

    environment_id: str = Field(
        ..., alias="EnvironmentId", description="预分配 Environment ID"
    )


class ControlGetEnvironmentBuildStatusRequest(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlGetEnvironmentBuildStatusRequest。"""

    environment_id: str = Field(
        ..., alias="EnvironmentId", description="Environment ID"
    )


class ControlEnvironmentImageBuildResult(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlEnvironmentImageBuildResult。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(["image_id", "error_code"])
    environment_id: str = Field(
        ..., alias="EnvironmentId", description="Environment ID"
    )
    status: str = Field(..., alias="Status", description="构建状态")
    step: str = Field(..., alias="Step", description="当前步骤")
    region: str = Field(..., alias="Region", description="构建地域")
    architecture: str = Field(..., alias="Architecture", description="镜像架构")
    image_id: str | None = Field(None, alias="ImageId", description="构建后的镜像 ID")
    compose_image_preload_status: str = Field(
        ..., alias="ComposeImagePreloadStatus", description="Compose 镜像预热状态"
    )
    compose_image_count: int = Field(
        ..., alias="ComposeImageCount", description="Compose 镜像数量"
    )
    error_code: str | None = Field(None, alias="ErrorCode", description="稳定错误码")
    create_time: str = Field(..., alias="CreateTime", description="创建时间")
    update_time: str = Field(..., alias="UpdateTime", description="更新时间")


class ControlCreateDevboxInstanceRequest(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlCreateDevboxInstanceRequest。"""

    name: str = Field(..., alias="Name", description="实例名称")
    environment_id: str = Field(
        ..., alias="EnvironmentId", description="Cloud-ECS Environment ID"
    )
    client_token: str | None = Field(None, alias="ClientToken", description="幂等令牌")


class ControlDevboxInstanceIDResult(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlDevboxInstanceIDResult。"""

    devbox_instance_id: str = Field(
        ..., alias="DevboxInstanceId", description="Devbox 实例 ID"
    )


class ControlExecuteDevboxInstanceCommandRequest(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlExecuteDevboxInstanceCommandRequest。"""

    devbox_instance_id: str = Field(
        ..., alias="DevboxInstanceId", description="Devbox 实例 ID"
    )
    command: str = Field(..., alias="Command", description="Shell 命令正文")
    timeout_seconds: int | None = Field(
        None, alias="TimeoutSeconds", description="命令超时秒数"
    )
    client_token: str | None = Field(
        None, alias="ClientToken", description="可选幂等令牌"
    )


class ControlCommandExecutionIDResult(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlCommandExecutionIDResult。"""

    command_execution_id: str = Field(
        ..., alias="CommandExecutionId", description="命令执行 ID"
    )


class ControlGetDevboxInstanceCommandResultRequest(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlGetDevboxInstanceCommandResultRequest。"""

    command_execution_id: str = Field(
        ..., alias="CommandExecutionId", description="命令执行 ID"
    )


class ControlDevboxInstanceCommandResult(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlDevboxInstanceCommandResult。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(
        ["exit_code", "output", "error_code", "start_time", "end_time"]
    )
    command_execution_id: str = Field(
        ..., alias="CommandExecutionId", description="命令执行 ID"
    )
    devbox_instance_id: str = Field(
        ..., alias="DevboxInstanceId", description="关联 Devbox 实例 ID"
    )
    status: str = Field(..., alias="Status", description="归一化执行状态")
    exit_code: int | None = Field(None, alias="ExitCode", description="进程退出码")
    output: str | None = Field(
        None, alias="Output", description="命令标准输出与标准错误合并结果"
    )
    output_truncated: bool = Field(
        ..., alias="OutputTruncated", description="输出是否被接口截断"
    )
    error_code: str | None = Field(
        None, alias="ErrorCode", description="稳定错误码或云助手错误码"
    )
    start_time: str | None = Field(None, alias="StartTime", description="命令开始时间")
    end_time: str | None = Field(None, alias="EndTime", description="命令结束时间")


class ControlGetDevboxInstanceRequest(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlGetDevboxInstanceRequest。"""

    devbox_instance_id: str = Field(
        ..., alias="DevboxInstanceId", description="Devbox 实例 ID"
    )
    workspace_id: str | None = Field(
        None, alias="WorkspaceId", description="Workspace 标识"
    )
    project_name: str | None = Field(
        None, alias="ProjectName", description="未指定 Workspace 时的项目名"
    )


class ControlDevboxInstanceResult(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlDevboxInstanceResult。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(
        ["provider_instance_id", "endpoint", "expire_time", "error_code"]
    )
    devbox_instance_id: str = Field(
        ..., alias="DevboxInstanceId", description="Devbox 实例 ID"
    )
    name: str = Field(..., alias="Name", description="名称")
    user_id: str = Field(..., alias="UserId", description="创建用户")
    workspace_id: str = Field(..., alias="WorkspaceId", description="Workspace")
    environment_id: str = Field(
        ..., alias="EnvironmentId", description="Environment ID"
    )
    image_id: str = Field(..., alias="ImageId", description="ECS 镜像 ID")
    region: str = Field(..., alias="Region", description="地域")
    zone_id: str = Field(..., alias="ZoneId", description="可用区")
    subnet_id: str = Field(..., alias="SubnetId", description="子网")
    instance_type_id: str = Field(..., alias="InstanceTypeId", description="ECS 规格")
    cpu_milli: int = Field(..., alias="CpuMilli", description="CPU 毫核")
    memory_mb: int = Field(..., alias="MemoryMb", description="内存 MiB")
    mapping_id: str = Field(..., alias="MappingId", description="映射 ID")
    mapping_version: int = Field(..., alias="MappingVersion", description="映射版本")
    provider_instance_id: str | None = Field(
        None, alias="ProviderInstanceId", description="云实例 ID"
    )
    status: str = Field(..., alias="Status", description="公开状态")
    desired_state: str = Field(..., alias="DesiredState", description="期望状态")
    observed_state: str = Field(
        ..., alias="ObservedState", description="Provider 观测状态"
    )
    revision: int = Field(..., alias="Revision", description="并发版本")
    generation: int = Field(..., alias="Generation", description="期望代次")
    observed_generation: int = Field(
        ..., alias="ObservedGeneration", description="已观测代次"
    )
    endpoint: str | None = Field(None, alias="Endpoint", description="脱敏连接入口")
    expire_time: str | None = Field(None, alias="ExpireTime", description="到期时间")
    error_code: str | None = Field(None, alias="ErrorCode", description="稳定错误码")
    startup_stage: str = Field(..., alias="StartupStage", description="首次启动阶段")
    package_install_status: str = Field(
        ..., alias="PackageInstallStatus", description="软件包安装状态"
    )
    package_count: int = Field(
        ..., alias="PackageCount", description="冻结的软件包数量"
    )
    create_time: str = Field(..., alias="CreateTime", description="创建时间")
    update_time: str = Field(..., alias="UpdateTime", description="更新时间")


class ControlListDevboxInstancesRequest(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlListDevboxInstancesRequest。"""

    environment_id: str | None = Field(
        None, alias="EnvironmentId", description="Environment 筛选"
    )
    image_id: str | None = Field(None, alias="ImageId", description="镜像筛选")
    user_id: str | None = Field(None, alias="UserId", description="创建用户筛选")
    region: str | None = Field(None, alias="Region", description="地域筛选")
    status: list[str] | None = Field(None, alias="Status", description="状态筛选")
    workspace_id: str | None = Field(
        None, alias="WorkspaceId", description="Workspace 精确筛选"
    )
    max_results: int | None = Field(None, alias="MaxResults", description="每页数量")
    next_token: str | None = Field(None, alias="NextToken", description="分页游标")
    project_name: str | None = Field(
        None, alias="ProjectName", description="未指定 Workspace 时的项目名"
    )


class ControlListDevboxInstancesResult(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlListDevboxInstancesResult。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(["next_token"])
    items: list[ControlDevboxInstanceResult] = Field(
        ..., alias="Items", description="实例列表"
    )
    next_token: str | None = Field(None, alias="NextToken", description="下一页游标")


class ControlMutateDevboxInstanceRequest(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlMutateDevboxInstanceRequest。"""

    devbox_instance_id: str = Field(
        ..., alias="DevboxInstanceId", description="Devbox 实例 ID"
    )
    expected_revision: int | None = Field(
        None, alias="ExpectedRevision", description="期望 revision"
    )
    client_token: str | None = Field(None, alias="ClientToken", description="幂等令牌")


class ControlDeleteDevboxInstanceRequest(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlDeleteDevboxInstanceRequest。"""

    devbox_instance_id: str = Field(
        ..., alias="DevboxInstanceId", description="Devbox 实例 ID"
    )
    force: bool | None = Field(None, alias="Force", description="强制提交删除意图")
    expected_revision: int | None = Field(
        None, alias="ExpectedRevision", description="期望 revision"
    )
    client_token: str | None = Field(None, alias="ClientToken", description="幂等令牌")


class ControlGetEnvironmentRequest(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlGetEnvironmentRequest。"""

    environment_id: str = Field(..., alias="EnvironmentId", description="环境 ID")


class ControlListFilter(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlListFilter。"""

    name: str | None = Field(None, alias="Name", description="过滤字段名")
    values: list[str] | None = Field(None, alias="Values", description="匹配值")


class ControlListEnvironmentsRequest(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlListEnvironmentsRequest。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(
        ["max_results", "next_token", "include_archived"]
    )
    max_results: int | None = Field(None, alias="MaxResults", description="每页条数")
    next_token: str | None = Field(None, alias="NextToken", description="分页游标")
    include_archived: bool | None = Field(
        None, alias="IncludeArchived", description="包含归档对象"
    )
    type: list[str] | None = Field(None, alias="Type", description="环境类型")
    metadata: dict[str, Any] | None = Field(
        None, alias="Metadata", description="元数据筛选"
    )
    filters: list[ControlListFilter] | None = Field(
        None, alias="Filters", description="过滤条件"
    )
    project_name: str | None = Field(
        None, alias="ProjectName", description="资源归属项目"
    )
    page_number: int | None = Field(
        None, alias="PageNumber", description="仅 Console 场景使用的分页字段"
    )
    page_size: int | None = Field(
        None, alias="PageSize", description="仅 Console 场景使用的分页字段"
    )


class ControlListEnvironmentsResult(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlListEnvironmentsResult。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(["next_token"])
    items: list[ControlEnvironmentResult] = Field(
        ..., alias="Items", description="环境数组"
    )
    next_token: str | None = Field(..., alias="NextToken", description="下一页游标")
    page_number: int | None = Field(
        None, alias="PageNumber", description="仅 Console 场景使用的分页字段"
    )
    page_size: int | None = Field(
        None, alias="PageSize", description="仅 Console 场景使用的分页字段"
    )
    total_count: int | None = Field(
        None, alias="TotalCount", description="仅 Console 场景使用的分页字段"
    )


class ControlUpdateEnvironmentRequest(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlUpdateEnvironmentRequest。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(
        ["name", "description", "config", "metadata", "client_token"]
    )
    environment_id: str = Field(..., alias="EnvironmentId", description="环境 ID")
    name: str | None = Field(None, alias="Name", description="名称")
    description: str | None = Field(None, alias="Description", description="描述")
    config: ControlEnvironmentConfig | None = Field(
        None, alias="Config", description="Sandbox 环境配置"
    )
    metadata: dict[str, Any] | None = Field(
        None, alias="Metadata", description="业务元数据"
    )
    status: str | None = Field(None, alias="Status", description="状态")
    client_token: str | None = Field(None, alias="ClientToken", description="幂等键")


class ControlDeleteEnvironmentRequest(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlDeleteEnvironmentRequest。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(["client_token"])
    environment_id: str = Field(..., alias="EnvironmentId", description="环境 ID")
    client_token: str | None = Field(None, alias="ClientToken", description="幂等键")


class ControlEnvironmentDeleteResult(EnvironmentsBaseModel):
    """AgentKit 契约模型 ControlEnvironmentDeleteResult。"""

    environment_id: str = Field(..., alias="EnvironmentId", description="环境 ID")
    workspace_id: str | None = Field(
        None, alias="WorkspaceId", description="兼容可选字段"
    )


class CreateEnvironmentRequest(ControlCreateEnvironmentRequest):
    """CreateEnvironment 的请求参数。"""


class CreateEnvironmentResponse(ControlEnvironmentResult):
    """CreateEnvironment 的Result 返回值。"""


class CreateEnvironmentWithImageBuildRequest(
    ControlCreateEnvironmentWithImageBuildRequest
):
    """CreateEnvironmentWithImageBuild 的请求参数。"""


class CreateEnvironmentWithImageBuildResponse(ControlEnvironmentImageBuildCreateResult):
    """CreateEnvironmentWithImageBuild 的Result 返回值。"""


class GetEnvironmentBuildStatusRequest(ControlGetEnvironmentBuildStatusRequest):
    """GetEnvironmentBuildStatus 的请求参数。"""


class GetEnvironmentBuildStatusResponse(ControlEnvironmentImageBuildResult):
    """GetEnvironmentBuildStatus 的Result 返回值。"""


class CreateDevboxInstanceRequest(ControlCreateDevboxInstanceRequest):
    """CreateDevboxInstance 的请求参数。"""


class CreateDevboxInstanceResponse(ControlDevboxInstanceIDResult):
    """CreateDevboxInstance 的Result 返回值。"""


class ExecuteDevboxInstanceCommandRequest(ControlExecuteDevboxInstanceCommandRequest):
    """ExecuteDevboxInstanceCommand 的请求参数。"""


class ExecuteDevboxInstanceCommandResponse(ControlCommandExecutionIDResult):
    """ExecuteDevboxInstanceCommand 的Result 返回值。"""


class GetDevboxInstanceCommandResultRequest(
    ControlGetDevboxInstanceCommandResultRequest
):
    """GetDevboxInstanceCommandResult 的请求参数。"""


class GetDevboxInstanceCommandResultResponse(ControlDevboxInstanceCommandResult):
    """GetDevboxInstanceCommandResult 的Result 返回值。"""


class GetDevboxInstanceRequest(ControlGetDevboxInstanceRequest):
    """GetDevboxInstance 的请求参数。"""


class GetDevboxInstanceResponse(ControlDevboxInstanceResult):
    """GetDevboxInstance 的Result 返回值。"""


class ListDevboxInstancesRequest(ControlListDevboxInstancesRequest):
    """ListDevboxInstances 的请求参数。"""


class ListDevboxInstancesResponse(ControlListDevboxInstancesResult):
    """ListDevboxInstances 的Result 返回值。"""


class StartDevboxInstanceRequest(ControlMutateDevboxInstanceRequest):
    """StartDevboxInstance 的请求参数。"""


class StartDevboxInstanceResponse(ControlDevboxInstanceIDResult):
    """StartDevboxInstance 的Result 返回值。"""


class StopDevboxInstanceRequest(ControlMutateDevboxInstanceRequest):
    """StopDevboxInstance 的请求参数。"""


class StopDevboxInstanceResponse(ControlDevboxInstanceIDResult):
    """StopDevboxInstance 的Result 返回值。"""


class RebootDevboxInstanceRequest(ControlMutateDevboxInstanceRequest):
    """RebootDevboxInstance 的请求参数。"""


class RebootDevboxInstanceResponse(ControlDevboxInstanceIDResult):
    """RebootDevboxInstance 的Result 返回值。"""


class DeleteDevboxInstanceRequest(ControlDeleteDevboxInstanceRequest):
    """DeleteDevboxInstance 的请求参数。"""


class DeleteDevboxInstanceResponse(ControlDevboxInstanceIDResult):
    """DeleteDevboxInstance 的Result 返回值。"""


class GetEnvironmentRequest(ControlGetEnvironmentRequest):
    """GetEnvironment 的请求参数。"""


class GetEnvironmentResponse(ControlEnvironmentResult):
    """GetEnvironment 的Result 返回值。"""


class ListEnvironmentsRequest(ControlListEnvironmentsRequest):
    """ListEnvironments 的请求参数。"""


class ListEnvironmentsResponse(ControlListEnvironmentsResult):
    """ListEnvironments 的Result 返回值。"""


class UpdateEnvironmentRequest(ControlUpdateEnvironmentRequest):
    """UpdateEnvironment 的请求参数。"""


class UpdateEnvironmentResponse(ControlEnvironmentResult):
    """UpdateEnvironment 的Result 返回值。"""


class DeleteEnvironmentRequest(ControlDeleteEnvironmentRequest):
    """DeleteEnvironment 的请求参数。"""


class DeleteEnvironmentResponse(ControlEnvironmentDeleteResult):
    """DeleteEnvironment 的Result 返回值。"""


ControlCloudResources.model_rebuild()
ControlVpcConfiguration.model_rebuild()
ControlAgentKitNetworking.model_rebuild()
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
ControlCreateEnvironmentRequest.model_rebuild()
ControlEnvironmentViewCloudResources.model_rebuild()
ControlEnvironmentViewVpcConfiguration.model_rebuild()
ControlEnvironmentViewAgentKitNetworking.model_rebuild()
ControlRuntimeKeyAuth.model_rebuild()
ControlRuntimeAuthorizerConfiguration.model_rebuild()
ControlEnvironmentViewAgentKitConfig.model_rebuild()
ControlEnvironmentViewEnvironmentPackages.model_rebuild()
ControlToolTosView.model_rebuild()
ControlEnvironmentViewEnvironmentStorage.model_rebuild()
ControlEnvironmentViewCloudIam.model_rebuild()
ControlEnvironmentConfigView.model_rebuild()
ControlEnvironmentResult.model_rebuild()
ControlCreateEnvironmentWithImageBuildRequest.model_rebuild()
ControlEnvironmentImageBuildCreateResult.model_rebuild()
ControlGetEnvironmentBuildStatusRequest.model_rebuild()
ControlEnvironmentImageBuildResult.model_rebuild()
ControlCreateDevboxInstanceRequest.model_rebuild()
ControlDevboxInstanceIDResult.model_rebuild()
ControlExecuteDevboxInstanceCommandRequest.model_rebuild()
ControlCommandExecutionIDResult.model_rebuild()
ControlGetDevboxInstanceCommandResultRequest.model_rebuild()
ControlDevboxInstanceCommandResult.model_rebuild()
ControlGetDevboxInstanceRequest.model_rebuild()
ControlDevboxInstanceResult.model_rebuild()
ControlListDevboxInstancesRequest.model_rebuild()
ControlListDevboxInstancesResult.model_rebuild()
ControlMutateDevboxInstanceRequest.model_rebuild()
ControlDeleteDevboxInstanceRequest.model_rebuild()
ControlGetEnvironmentRequest.model_rebuild()
ControlListFilter.model_rebuild()
ControlListEnvironmentsRequest.model_rebuild()
ControlListEnvironmentsResult.model_rebuild()
ControlUpdateEnvironmentRequest.model_rebuild()
ControlDeleteEnvironmentRequest.model_rebuild()
ControlEnvironmentDeleteResult.model_rebuild()
