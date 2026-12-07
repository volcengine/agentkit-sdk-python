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


class ApiKeysBaseModel(BaseModel):
    """AgentKit api_keys 接口的基础模型。"""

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


class ControlCreateAPIKeyRequest(ApiKeysBaseModel):
    """AgentKit 契约模型 ControlCreateAPIKeyRequest。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(
        ["description", "client_token"]
    )
    name: str = Field(..., alias="Name", description="名称")
    description: str | None = Field(None, alias="Description", description="描述")
    environment_id: str = Field(..., alias="EnvironmentId", description="环境 ID")
    endpoint_id: str = Field(..., alias="EndpointId", description="Endpoint 标识")
    client_token: str | None = Field(None, alias="ClientToken", description="幂等键")


class ControlAPIKeyResult(ApiKeysBaseModel):
    """AgentKit 契约模型 ControlAPIKeyResult。"""

    api_key_id: str = Field(..., alias="ApiKeyId", description="API Key 标识")
    name: str = Field(..., alias="Name", description="名称")
    description: str = Field(..., alias="Description", description="描述")
    key: str | None = Field(None, alias="Key", description="环境 API Key 明文")
    environment_id: str = Field(..., alias="EnvironmentId", description="环境 ID")
    endpoint_id: str = Field(..., alias="EndpointId", description="Endpoint 标识")
    replayed: bool | None = Field(None, alias="Replayed", description="是否幂等重放")


class ControlGetAPIKeyRequest(ApiKeysBaseModel):
    """AgentKit 契约模型 ControlGetAPIKeyRequest。"""

    api_key_id: str = Field(..., alias="ApiKeyId", description="API Key 标识")


class ControlListAPIKeysRequest(ApiKeysBaseModel):
    """AgentKit 契约模型 ControlListAPIKeysRequest。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(
        ["environment_id", "endpoint_id", "max_results", "next_token"]
    )
    environment_id: str | None = Field(
        None, alias="EnvironmentId", description="环境 ID"
    )
    endpoint_id: str | None = Field(
        None, alias="EndpointId", description="Endpoint 标识"
    )
    max_results: int | None = Field(None, alias="MaxResults", description="每页条数")
    next_token: str | None = Field(None, alias="NextToken", description="分页游标")


class ControlListApiKeysResult(ApiKeysBaseModel):
    """AgentKit 契约模型 ControlListApiKeysResult。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(["next_token"])
    items: list[ControlAPIKeyResult] = Field(
        ..., alias="Items", description="密钥元数据数组"
    )
    next_token: str | None = Field(..., alias="NextToken", description="下一页游标")


class ControlDeleteAPIKeyRequest(ApiKeysBaseModel):
    """AgentKit 契约模型 ControlDeleteAPIKeyRequest。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(["client_token"])
    api_key_id: str = Field(..., alias="ApiKeyId", description="API Key 标识")
    client_token: str | None = Field(None, alias="ClientToken", description="幂等键")


class ControlDeleteAPIKeyResult(ApiKeysBaseModel):
    """AgentKit 契约模型 ControlDeleteAPIKeyResult。"""

    api_key_id: str = Field(..., alias="ApiKeyId", description="API Key 标识")


class CreateAPIKeyRequest(ControlCreateAPIKeyRequest):
    """CreateAPIKey 的请求参数。"""


class CreateAPIKeyResponse(ControlAPIKeyResult):
    """CreateAPIKey 的Result 返回值。"""


class GetAPIKeyRequest(ControlGetAPIKeyRequest):
    """GetAPIKey 的请求参数。"""


class GetAPIKeyResponse(ControlAPIKeyResult):
    """GetAPIKey 的Result 返回值。"""


class ListAPIKeysRequest(ControlListAPIKeysRequest):
    """ListAPIKeys 的请求参数。"""


class ListAPIKeysResponse(ControlListApiKeysResult):
    """ListAPIKeys 的Result 返回值。"""


class DeleteAPIKeyRequest(ControlDeleteAPIKeyRequest):
    """DeleteAPIKey 的请求参数。"""


class DeleteAPIKeyResponse(ControlDeleteAPIKeyResult):
    """DeleteAPIKey 的Result 返回值。"""


ControlCreateAPIKeyRequest.model_rebuild()
ControlAPIKeyResult.model_rebuild()
ControlGetAPIKeyRequest.model_rebuild()
ControlListAPIKeysRequest.model_rebuild()
ControlListApiKeysResult.model_rebuild()
ControlDeleteAPIKeyRequest.model_rebuild()
ControlDeleteAPIKeyResult.model_rebuild()
