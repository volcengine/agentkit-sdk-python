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


class PackageImagesBaseModel(BaseModel):
    """AgentKit package_images 接口的基础模型。"""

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


class ControlPackages(PackageImagesBaseModel):
    """AgentKit 契约模型 ControlPackages。"""

    apt: list[str] | None = Field(None, alias="Apt", description="apt 安装规格")
    cargo: list[str] | None = Field(None, alias="Cargo", description="cargo 安装规格")
    gem: list[str] | None = Field(None, alias="Gem", description="gem 安装规格")
    go: list[str] | None = Field(None, alias="Go", description="go 安装规格")
    npm: list[str] | None = Field(None, alias="Npm", description="npm 安装规格")
    pip: list[str] | None = Field(None, alias="Pip", description="pip 安装规格")
    type: str | None = Field(None, alias="Type", description="历史依赖声明标识")


class ControlCreatePackageImageRequest(PackageImagesBaseModel):
    """AgentKit 契约模型 ControlCreatePackageImageRequest。"""

    _nullable_fields: ClassVar[frozenset[str]] = frozenset(
        ["client_token", "pre_build_script", "post_build_script"]
    )
    packages: ControlPackages = Field(..., alias="Packages", description="软件包声明")
    client_token: str | None = Field(None, alias="ClientToken", description="幂等键")
    pre_build_script: str | None = Field(
        None, alias="PreBuildScript", description="镜像构建阶段、安装软件包前执行的脚本"
    )
    post_build_script: str | None = Field(
        None,
        alias="PostBuildScript",
        description="镜像构建阶段、安装软件包后执行的脚本",
    )


class ControlPackageImageResult(PackageImagesBaseModel):
    """AgentKit 契约模型 ControlPackageImageResult。"""

    operation_id: str = Field(..., alias="OperationId", description="异步操作 ID")
    status: str = Field(..., alias="Status", description="状态")
    image_url: str | None = Field(None, alias="ImageUrl", description="容器镜像地址")
    error_code: str | None = Field(None, alias="ErrorCode", description="错误代码")


class ControlGetPackageImageRequest(PackageImagesBaseModel):
    """AgentKit 契约模型 ControlGetPackageImageRequest。"""

    operation_id: str = Field(..., alias="OperationId", description="异步操作 ID")


class CreatePackageImageRequest(ControlCreatePackageImageRequest):
    """CreatePackageImage 的请求参数。"""


class CreatePackageImageResponse(ControlPackageImageResult):
    """CreatePackageImage 的Result 返回值。"""


class GetPackageImageRequest(ControlGetPackageImageRequest):
    """GetPackageImage 的请求参数。"""


class GetPackageImageResponse(ControlPackageImageResult):
    """GetPackageImage 的Result 返回值。"""


ControlPackages.model_rebuild()
ControlCreatePackageImageRequest.model_rebuild()
ControlPackageImageResult.model_rebuild()
ControlGetPackageImageRequest.model_rebuild()
