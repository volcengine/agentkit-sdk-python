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


class EndpointsBaseModel(BaseModel):
    """AgentKit endpoints 接口的基础模型。"""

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


class ControlRouteCreate(EndpointsBaseModel):
    """AgentKit 契约模型 ControlRouteCreate。"""

    apig_gateway_id: str = Field(..., alias="ApigGatewayId", description="APIG 网关 ID")
    user_id: str | None = Field(None, alias="UserId", description="业务关联用户标识")
    custom_domain: str | None = Field(
        None, alias="CustomDomain", description="自定义域名声明"
    )


class ControlCreateRouteResult(EndpointsBaseModel):
    """AgentKit 契约模型 ControlCreateRouteResult。"""

    endpoint_id: str = Field(..., alias="EndpointId", description="资源标识")
    domain: str = Field(..., alias="Domain", description="访问域名")
    base_url: str = Field(..., alias="BaseUrl", description="API 根地址")
    user_id: str = Field(..., alias="UserId", description="业务关联用户标识")
    status: str = Field(..., alias="Status", description="状态")
    created_at: str = Field(..., alias="CreatedAt", description="创建时间")


class ControlEndpointDeleteInput(EndpointsBaseModel):
    """AgentKit 契约模型 ControlEndpointDeleteInput。"""

    apig_gateway_id: str = Field(..., alias="ApigGatewayId", description="APIG 网关 ID")


class ControlDeleteEndpointResponse(EndpointsBaseModel):
    """AgentKit 契约模型 ControlDeleteEndpointResponse。"""

    endpoint_id: str = Field(..., alias="EndpointId", description="删除的 Endpoint ID")
    type: str = Field(..., alias="Type", description="删除结果类型")


class ControlEndpointListInput(EndpointsBaseModel):
    """AgentKit 契约模型 ControlEndpointListInput。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(
        ["max_results", "next_token"]
    )
    max_results: int | None = Field(None, alias="MaxResults", description="每页条数")
    next_token: str | None = Field(None, alias="NextToken", description="分页游标")


class ControlListEndpointItem(EndpointsBaseModel):
    """AgentKit 契约模型 ControlListEndpointItem。"""

    endpoint_id: str = Field(..., alias="EndpointId", description="资源标识")
    domain: str = Field(..., alias="Domain", description="访问域名")
    base_url: str = Field(..., alias="BaseUrl", description="API 根地址")
    user_id: str = Field(..., alias="UserId", description="业务关联用户标识")
    status: str = Field(..., alias="Status", description="状态")
    created_at: str = Field(..., alias="CreatedAt", description="创建时间")
    updated_at: str = Field(..., alias="UpdatedAt", description="最后更新时间")


class ControlListEndpointsResult(EndpointsBaseModel):
    """AgentKit 契约模型 ControlListEndpointsResult。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(["next_token"])
    items: list[ControlListEndpointItem] = Field(
        ..., alias="Items", description="访问端点列表"
    )
    next_token: str | None = Field(..., alias="NextToken", description="下一页游标")


class CreateRouteRequest(ControlRouteCreate):
    """CreateRoute 的请求参数。"""


class CreateRouteResponse(ControlCreateRouteResult):
    """CreateRoute 的Result 返回值。"""


class DeleteEndpointRequest(ControlEndpointDeleteInput):
    """DeleteEndpoint 的请求参数。"""


class DeleteEndpointResponse(ControlDeleteEndpointResponse):
    """DeleteEndpoint 的Result 返回值。"""


class ListEndpointsRequest(ControlEndpointListInput):
    """ListEndpoints 的请求参数。"""


class ListEndpointsResponse(ControlListEndpointsResult):
    """ListEndpoints 的Result 返回值。"""


ControlRouteCreate.model_rebuild()
ControlCreateRouteResult.model_rebuild()
ControlEndpointDeleteInput.model_rebuild()
ControlDeleteEndpointResponse.model_rebuild()
ControlEndpointListInput.model_rebuild()
ControlListEndpointItem.model_rebuild()
ControlListEndpointsResult.model_rebuild()
