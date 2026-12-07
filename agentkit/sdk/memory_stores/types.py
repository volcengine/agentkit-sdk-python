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


class MemoryStoresBaseModel(BaseModel):
    """AgentKit memory_stores 接口的基础模型。"""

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


class ControlMemoryStorePeer(MemoryStoresBaseModel):
    """AgentKit 契约模型 ControlMemoryStorePeer。"""

    mode: str = Field(..., alias="Mode", description="OpenViking peer 模式")
    peer_id: str = Field(..., alias="PeerId", description="OpenViking peer 标识")


class ControlMemoryStoreCredentialRef(MemoryStoresBaseModel):
    """AgentKit 契约模型 ControlMemoryStoreCredentialRef。"""

    type: str = Field(..., alias="Type", description="凭据引用类型")
    name: str = Field(..., alias="Name", description="Identity key 名称")
    pool_name: str = Field(..., alias="PoolName", description="Identity pool 名称")


class ControlMemoryStoreOpenVikingContextInput(MemoryStoresBaseModel):
    """AgentKit 契约模型 ControlMemoryStoreOpenVikingContextInput。"""

    context_id: str = Field(..., alias="ContextId", description="OpenViking Context ID")
    peer: ControlMemoryStorePeer = Field(
        ..., alias="Peer", description="OpenViking peer 输入"
    )
    credential_ref: ControlMemoryStoreCredentialRef = Field(
        ..., alias="CredentialRef", description="Identity provider 引用"
    )


class ControlCreateMemoryStoreRequest(MemoryStoresBaseModel):
    """AgentKit 契约模型 ControlCreateMemoryStoreRequest。"""

    name: str = Field(..., alias="Name", description="名称")
    description: str | None = Field(None, alias="Description", description="描述")
    metadata: dict[str, str] | None = Field(
        None, alias="Metadata", description="元数据"
    )
    open_viking_context: ControlMemoryStoreOpenVikingContextInput = Field(
        ..., alias="OpenVikingContext", description="OpenViking 定位输入"
    )
    client_token: str | None = Field(None, alias="ClientToken", description="幂等令牌")
    project_name: str | None = Field(
        None, alias="ProjectName", description="资源归属项目"
    )


class ControlMemoryStoreOpenVikingContext(MemoryStoresBaseModel):
    """AgentKit 契约模型 ControlMemoryStoreOpenVikingContext。"""

    context_id: str = Field(..., alias="ContextId", description="OpenViking Context ID")
    path: str = Field(..., alias="Path", description="记忆内容路径类型")
    store_path: str = Field(..., alias="StorePath", description="Store 子路径")
    root_uri: str = Field(..., alias="RootUri", description="OpenViking 根 URI")
    peer: ControlMemoryStorePeer = Field(
        ..., alias="Peer", description="OpenViking peer 快照"
    )
    credential_ref: ControlMemoryStoreCredentialRef = Field(
        ..., alias="CredentialRef", description="Identity provider 引用"
    )


class ControlMemoryStoreResult(MemoryStoresBaseModel):
    """AgentKit 契约模型 ControlMemoryStoreResult。"""

    type: str = Field(..., alias="Type", description="资源类型")
    memory_store_id: str = Field(
        ..., alias="MemoryStoreId", description="MemoryStore ID"
    )
    workspace_id: str | None = Field(
        None, alias="WorkspaceId", description="兼容可选字段"
    )
    name: str = Field(..., alias="Name", description="名称")
    description: str = Field(..., alias="Description", description="描述")
    metadata: dict[str, str] = Field(..., alias="Metadata", description="元数据")
    open_viking_context: ControlMemoryStoreOpenVikingContext = Field(
        ..., alias="OpenVikingContext", description="运行时定位快照"
    )
    created_at: str = Field(..., alias="CreatedAt", description="创建时间")
    updated_at: str = Field(..., alias="UpdatedAt", description="更新时间")
    archived_at: str | None = Field(None, alias="ArchivedAt", description="归档时间")


class ControlListMemoryStoresRequest(MemoryStoresBaseModel):
    """AgentKit 契约模型 ControlListMemoryStoresRequest。"""

    max_results: int | None = Field(None, alias="MaxResults", description="每页数量")
    next_token: str | None = Field(None, alias="NextToken", description="分页游标")
    include_archived: bool | None = Field(
        None, alias="IncludeArchived", description="是否包含已归档 Store"
    )
    project_name: str | None = Field(
        None, alias="ProjectName", description="资源归属项目"
    )


class ControlListMemoryStoresResult(MemoryStoresBaseModel):
    """AgentKit 契约模型 ControlListMemoryStoresResult。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(["next_token"])
    items: list[ControlMemoryStoreResult] = Field(
        ..., alias="Items", description="MemoryStore 列表"
    )
    next_token: str | None = Field(None, alias="NextToken", description="下一页游标")


class ControlGetMemoryStoreRequest(MemoryStoresBaseModel):
    """AgentKit 契约模型 ControlGetMemoryStoreRequest。"""

    memory_store_id: str = Field(
        ..., alias="MemoryStoreId", description="MemoryStore ID"
    )


class ControlUpdateMemoryStoreRequest(MemoryStoresBaseModel):
    """AgentKit 契约模型 ControlUpdateMemoryStoreRequest。"""

    memory_store_id: str = Field(
        ..., alias="MemoryStoreId", description="MemoryStore ID"
    )
    name: str | None = Field(None, alias="Name", description="新名称")
    description: str | None = Field(None, alias="Description", description="新描述")
    metadata: dict[str, Any] | None = Field(
        None, alias="Metadata", description="元数据补丁"
    )


class ControlArchiveMemoryStoreRequest(MemoryStoresBaseModel):
    """AgentKit 契约模型 ControlArchiveMemoryStoreRequest。"""

    memory_store_id: str = Field(
        ..., alias="MemoryStoreId", description="MemoryStore ID"
    )


class ControlDeleteMemoryStoreRequest(MemoryStoresBaseModel):
    """AgentKit 契约模型 ControlDeleteMemoryStoreRequest。"""

    memory_store_id: str = Field(
        ..., alias="MemoryStoreId", description="MemoryStore ID"
    )
    delete_open_viking_content: bool | None = Field(
        None,
        alias="DeleteOpenVikingContent",
        description="是否删除底层 OpenViking 内容",
    )


class ControlDeleteMemoryStoreResult(MemoryStoresBaseModel):
    """AgentKit 契约模型 ControlDeleteMemoryStoreResult。"""

    memory_store_id: str = Field(
        ..., alias="MemoryStoreId", description="MemoryStore ID"
    )
    type: str = Field(..., alias="Type", description="资源类型")


class CreateMemoryStoreRequest(ControlCreateMemoryStoreRequest):
    """CreateMemoryStore 的请求参数。"""


class CreateMemoryStoreResponse(ControlMemoryStoreResult):
    """CreateMemoryStore 的Result 返回值。"""


class ListMemoryStoresRequest(ControlListMemoryStoresRequest):
    """ListMemoryStores 的请求参数。"""


class ListMemoryStoresResponse(ControlListMemoryStoresResult):
    """ListMemoryStores 的Result 返回值。"""


class GetMemoryStoreRequest(ControlGetMemoryStoreRequest):
    """GetMemoryStore 的请求参数。"""


class GetMemoryStoreResponse(ControlMemoryStoreResult):
    """GetMemoryStore 的Result 返回值。"""


class UpdateMemoryStoreRequest(ControlUpdateMemoryStoreRequest):
    """UpdateMemoryStore 的请求参数。"""


class UpdateMemoryStoreResponse(ControlMemoryStoreResult):
    """UpdateMemoryStore 的Result 返回值。"""


class ArchiveMemoryStoreRequest(ControlArchiveMemoryStoreRequest):
    """ArchiveMemoryStore 的请求参数。"""


class ArchiveMemoryStoreResponse(ControlMemoryStoreResult):
    """ArchiveMemoryStore 的Result 返回值。"""


class DeleteMemoryStoreRequest(ControlDeleteMemoryStoreRequest):
    """DeleteMemoryStore 的请求参数。"""


class DeleteMemoryStoreResponse(ControlDeleteMemoryStoreResult):
    """DeleteMemoryStore 的Result 返回值。"""


ControlMemoryStorePeer.model_rebuild()
ControlMemoryStoreCredentialRef.model_rebuild()
ControlMemoryStoreOpenVikingContextInput.model_rebuild()
ControlCreateMemoryStoreRequest.model_rebuild()
ControlMemoryStoreOpenVikingContext.model_rebuild()
ControlMemoryStoreResult.model_rebuild()
ControlListMemoryStoresRequest.model_rebuild()
ControlListMemoryStoresResult.model_rebuild()
ControlGetMemoryStoreRequest.model_rebuild()
ControlUpdateMemoryStoreRequest.model_rebuild()
ControlArchiveMemoryStoreRequest.model_rebuild()
ControlDeleteMemoryStoreRequest.model_rebuild()
ControlDeleteMemoryStoreResult.model_rebuild()
