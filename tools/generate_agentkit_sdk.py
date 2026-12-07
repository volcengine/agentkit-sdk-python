#!/usr/bin/env python3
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

"""按固定 AgentKit 提交生成客户端，覆盖对应模块的当前接口定义。"""

from __future__ import annotations

import argparse
import hashlib
import json
import keyword
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CONTRACT_PATH = "docs/harness-infra/api/top-registration.json"
MODULES = {
    "environment-api.md": "environments",
    "api-key-api.md": "api_keys",
    "environment-resource-api.md": "environment_resources",
    "package-image-api.md": "package_images",
    "harness-api.md": "agents",
    "endpoint-api.md": "endpoints",
    "memory-store-api.md": "memory_stores",
    "runtime-template-api.md": "runtime_templates",
    "deployment-api.md": "deployments",
}
PROTO_PATHS = [
    f"apis/openapi/{name}.proto"
    for name in ("common", "tool", "tool_session", "snapshot")
]
ROOT = Path(__file__).resolve().parents[1]
HEADER = "\n".join(Path(__file__).read_text().splitlines()[1:15]) + "\n"


def git_bytes(repo: Path, *args: str) -> bytes:
    """读取 Git 对象；仅访问指定提交，不使用 AgentKit 工作树中的未提交内容。"""
    return subprocess.check_output(["git", "-C", str(repo), *args])


def snake(name: str) -> str:
    """将接口标识转换为 Python 名称，保留缩写边界并避开关键字。"""
    name = name.replace("E2B", "E2b")
    name = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", name)
    name = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", name).lower()
    return name + "_" if keyword.iskeyword(name) else name


def python_type(name: str) -> str:
    """转换 TOP 类型语法；未知类型作为同模块的模型引用处理。"""
    primitives = {
        "string": "str",
        "integer": "int",
        "number": "float",
        "boolean": "bool",
        "object": "dict[str, Any]",
        "JSON": "Any",
        "null": "None",
    }
    if name in primitives:
        return primitives[name]
    if name.startswith("array<") and name.endswith(">"):
        return f"list[{python_type(name[6:-1])}]"
    if name.startswith("map<") and name.endswith(">"):
        key, value = name[4:-1].split(",", 1)
        return f"dict[{python_type(key.strip())}, {python_type(value.strip())}]"
    return name


def source_models(actions: list, types: dict) -> list[str]:
    """收集请求和 Result 的传递依赖，按依赖顺序输出所有嵌套模型。"""
    needed = set()
    ordered = []

    def visit(name):
        if name in needed:
            return
        if name not in types:
            raise ValueError(f"缺少模型定义：{name}")
        needed.add(name)
        for field in types[name].get("fields", {}).values():
            for token in re.findall(r"\w+", field["type"]):
                if token in types:
                    visit(token)
        ordered.append(name)

    for action in actions:
        visit(action["request"])
        visit(action["result"])
    return ordered


def write(path: Path, content: str) -> None:
    """完整写入生成物，避免保留旧接口或重复追加定义。"""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def normalize_contract(raw: bytes) -> bytes:
    """统一上游说明文字的产品名称，保留接口字段、类型和路由标识。"""
    contract = json.loads(raw)
    source_brand = contract.get("registrationNotes", "").split(" ", 1)[0]
    text_fields = {
        "description",
        "behavior",
        "constraints",
        "registrationNotes",
        "notes",
        "publicationStatus",
    }

    def visit(value):
        if isinstance(value, dict):
            for key, item in value.items():
                if key in text_fields and isinstance(item, str) and source_brand:
                    value[key] = (
                        item.replace(source_brand, "AgentKit")
                        .replace("控制面", "执行面")
                        .replace("control plane", "execution plane")
                        .replace("Control Plane", "Execution Plane")
                    )
                elif key == "ClientToken" and isinstance(item, str):
                    value[key] = "example-token"
                elif key == "example" and isinstance(item, str):
                    value[key] = re.sub(
                        r"\b10\.\d{1,3}\.\d{1,3}\.\d{1,3}\b", "192.0.2.2", item
                    )
                else:
                    visit(item)
        elif isinstance(value, list):
            for item in value:
                visit(item)

    visit(contract)
    return (json.dumps(contract, ensure_ascii=False, indent=2) + "\n").encode()


def render_module(module: str, actions: list, types: dict, commit: str) -> None:
    """沿用参考 SDK 的模块、BaseModel、Action 表及统一调用规范生成代码。"""
    stem = "".join(part.capitalize() for part in module.split("_"))
    base = f"{stem}BaseModel"
    client = f"Agentkit{stem}Client"
    prefix = (
        HEADER + f"\n# Generated from AgentKit {commit}\n"
        "# Do not edit manually; run tools/generate_agentkit_sdk.py.\n\n"
        "from __future__ import annotations\n\n"
    )
    names = source_models(actions, types)
    use_any = any(
        "Any" in python_type(field["type"])
        for name in names
        for field in types[name].get("fields", {}).values()
    )
    lines = [prefix, f"from typing import {'Any, ' if use_any else ''}ClassVar\n"]
    if any("enum" in types[name] for name in names):
        lines.append("from enum import Enum\n")
    lines.extend(
        [
            "from pydantic import BaseModel, Field, model_serializer\n\n",
            f"class {base}(BaseModel):",
            f'    """AgentKit {module} 接口的基础模型。"""\n',
            '    model_config = {"populate_by_name": True, "arbitrary_types_allowed": True}\n\n',
            "    _nullable_fields: ClassVar[frozenset[str]] = frozenset()\n",
            '    @model_serializer(mode="wrap")',
            "    def _serialize_nullable(self, handler, info):",
            '        """省略未设置字段，保留契约允许且调用方显式传入的 null。"""',
            "        result = handler(self)",
            "        if info.exclude_none:",
            "            for name in self.model_fields_set & self._nullable_fields:",
            "                if getattr(self, name) is None:",
            "                    field = type(self).model_fields[name]",
            "                    key = field.alias if info.by_alias else name",
            "                    result[key] = None",
            "        return result\n\n",
        ]
    )
    for name in names:
        if "enum" in types[name]:
            lines.extend([f"class {name}(str, Enum):", '    """工具契约枚举值。"""\n'])
            lines.extend(f"    {value} = {value!r}" for value in types[name]["enum"])
            lines.append("\n")
            continue
        lines.extend(
            [f"class {name}({base}):", f'    """AgentKit 契约模型 {name}。"""\n']
        )
        nullable = [
            snake(alias)
            for alias, field in types[name].get("fields", {}).items()
            if field.get("nullable") is True
        ]
        if nullable:
            lines.append(
                f"    _nullable_fields: ClassVar[frozenset[str]] = frozenset({nullable!r})"
            )
        for alias, field in types[name].get("fields", {}).items():
            annotation = python_type(field["type"])
            if field["type"] in types and "enum" in types[field["type"]]:
                annotation += " | int"
            required = field.get("required") is True
            # 页码分页及末页响应可省略游标；不能把缺省游标判为响应无效。
            if alias == "NextToken" and field.get("nullable") is True:
                required = False
            if (not required or field.get("nullable") is True) and annotation != "None":
                annotation += " | None"
            default = "..." if required else "None"
            description = field.get("description", "")
            lines.append(
                f"    {snake(alias)}: {annotation} = Field("
                f"{default}, alias={alias!r}, description={description!r})"
            )
        lines.append("\n")
    for action in actions:
        for suffix, parent, doc in (
            ("Request", action["request"], "请求参数"),
            ("Response", action["result"], "Result 返回值"),
        ):
            public = action["name"] + suffix
            if parent == public:
                continue
            lines.extend(
                [
                    f"class {public}({parent}):",
                    f'    """{action["name"]} 的{doc}。"""\n\n',
                ]
            )
    lines.extend(
        f"{name}.model_rebuild()" for name in names if "enum" not in types[name]
    )
    package = ROOT / "agentkit/sdk" / module
    write(package / "types.py", "\n".join(lines) + "\n")

    public_names = sorted(
        action["name"] + suffix
        for action in actions
        for suffix in ("Request", "Response")
    )
    enum_names = [name for name in names if "enum" in types[name]]
    lines = [
        prefix,
        "from typing import ClassVar\n",
        "from agentkit.client import BaseAgentkitClient\n",
        "from .types import (",
        *[f"    {name}," for name in public_names],
        ")\n\n",
        f"class {client}(BaseAgentkitClient):",
        f'    """AgentKit {module} 服务客户端。"""\n',
        "    API_ACTIONS: ClassVar[dict[str, str]] = {",
        *[f'        "{a["name"]}": "{a["name"]}",' for a in actions],
        "    }\n",
        "    def __init__(",
        '        self, access_key: str = "", secret_key: str = "",',
        '        region: str = "", session_token: str = "",',
        "    ) -> None:",
        '        """初始化凭据、地域及服务接口表。"""',
        "        super().__init__(",
        "            access_key=access_key, secret_key=secret_key,",
        "            region=region, session_token=session_token,",
        f'            service_name="{module}",',
        "        )\n",
    ]
    for action in actions:
        name = action["name"]
        lines.extend(
            [
                f"    def {snake(name)}(",
                f"        self, request: {name}Request",
                f"    ) -> {name}Response:",
                f'        """调用 {name}，返回解析后的 Result。"""',
                "        return self._invoke_api(",
                f'            api_action="{name}", request=request,',
                f"            response_type={name}Response,",
                "        )\n",
            ]
        )
    write(package / "client.py", "\n".join(lines) + "\n")
    lines = [
        HEADER,
        f"from .client import {client}",
        "from .types import (",
        *[f"    {name}," for name in [*public_names, *enum_names]],
        ")\n",
        "__all__ = [",
        *[f'    "{name}",' for name in [client, *public_names, *enum_names]],
        "]\n",
    ]
    write(package / "__init__.py", "\n".join(lines))
    # 使用与仓库 pre-commit 相同的 Ruff 规范，保证重复生成不产生格式差异。
    subprocess.run(
        [sys.executable, "-m", "ruff", "check", "--fix", str(package)],
        check=True,
        capture_output=True,
    )
    subprocess.run(
        [sys.executable, "-m", "ruff", "format", str(package)],
        check=True,
        capture_output=True,
    )


def tool_contract(repo: Path, commit: str) -> tuple[list, dict, dict]:
    """编译工具 Proto，按 HTTP body 和实际 JSON 序列化规则建立公开契约。"""
    from google.protobuf.descriptor_pb2 import FileDescriptorSet, FieldDescriptorProto

    raw_files = {
        path: git_bytes(repo, "show", f"{commit}:{path}") for path in PROTO_PATHS
    }
    api = git_bytes(repo, "show", f"{commit}:apis/openapi/api.proto").decode()
    with tempfile.TemporaryDirectory(prefix="agentkit-proto-") as directory:
        root = Path(directory)
        for path, raw in raw_files.items():
            destination = root / path
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(raw)
        descriptor = root / "tool.pb"
        subprocess.run(
            [
                "protoc",
                f"--proto_path={root}",
                f"--descriptor_set_out={descriptor}",
                "--include_imports",
                *PROTO_PATHS,
            ],
            check=True,
            cwd=root,
            capture_output=True,
        )
        files = FileDescriptorSet.FromString(descriptor.read_bytes())
    types = {}
    enum_names = {}
    for file in files.file:
        for enum in file.enum_type:
            name = "CredentialType" if enum.name == "TosCredentialType" else enum.name
            enum_names[enum.name] = name
            types[name] = {"enum": {value.name: value.number for value in enum.value}}
    for file in files.file:
        if file.name not in PROTO_PATHS:
            continue
        for message in file.message_type:
            fields = {}
            for field in message.field:
                if field.type == FieldDescriptorProto.TYPE_MESSAGE:
                    name = field.type_name.rsplit(".", 1)[-1]
                elif field.type == FieldDescriptorProto.TYPE_ENUM:
                    name = enum_names[field.type_name.rsplit(".", 1)[-1]]
                elif field.type == FieldDescriptorProto.TYPE_STRING:
                    name = "string"
                elif field.type == FieldDescriptorProto.TYPE_BOOL:
                    name = "boolean"
                elif field.type in (
                    FieldDescriptorProto.TYPE_DOUBLE,
                    FieldDescriptorProto.TYPE_FLOAT,
                ):
                    name = "number"
                else:
                    name = "integer"
                if field.label == FieldDescriptorProto.LABEL_REPEATED:
                    name = f"array<{name}>"
                fields[field.name] = {"type": name, "required": False}
            types[message.name] = {"fields": fields}
    # 保留公开 SDK 的快照响应字段；Proto 中的 Tag 仅描述基础键值结构。
    types["SessionMetadata"] = {
        "fields": {
            **types["Tag"]["fields"],
            "Type": {"type": "string", "required": False},
        }
    }
    types["SessionSnapshot"]["fields"]["SessionMetadata"]["type"] = (
        "array<SessionMetadata>"
    )
    types["SessionSnapshot"]["fields"]["SandboxId"] = {
        "type": "string",
        "required": False,
    }
    actions = []
    for match in re.finditer(
        r"rpc\s+(\w+)\((\w+)\)\s+returns\s+\((\w+)\)\s*\{([^}]+)", api
    ):
        name, request, result, body = match.groups()
        body_match = re.search(r'body:\s*"([^"]+)"', body)
        if not body_match:
            raise ValueError(f"{name} 缺少 HTTP body 定义")
        if body_match[1] == "patch":
            request = types[request]["fields"]["Patch"]["type"]
        # AgentKit 对分页 oneof 结果进行内联，Result 直接包含 Tools/Sessions 等字段。
        result_fields = types[result]["fields"]
        if result_fields and all(alias.startswith(result) for alias in result_fields):
            flattened = {}
            for field in result_fields.values():
                flattened.update(types[field["type"]]["fields"])
            types[result] = {"fields": flattened}
        actions.append({"name": name, "request": request, "result": result})
    if not actions:
        raise ValueError("没有找到工具 OpenAPI Action")
    hashes = {path: hashlib.sha256(raw).hexdigest() for path, raw in raw_files.items()}
    hashes["apis/openapi/api.proto"] = hashlib.sha256(api.encode()).hexdigest()
    return actions, types, hashes


def main() -> None:
    """加载固定版本契约，生成全部模块并记录源码指纹及 Action 清单。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agentkit-root", type=Path)
    parser.add_argument("--revision", default="origin/master")
    parser.add_argument("--module", choices=[*MODULES.values(), "tools"])
    args = parser.parse_args()
    if args.agentkit_root:
        commit = (
            git_bytes(args.agentkit_root, "rev-parse", f"{args.revision}^{{commit}}")
            .decode()
            .strip()
        )
        source_raw = git_bytes(args.agentkit_root, "show", f"{commit}:{CONTRACT_PATH}")
        source_hash = hashlib.sha256(source_raw).hexdigest()
        raw = normalize_contract(source_raw)
        tools, tool_types, hashes = tool_contract(args.agentkit_root, commit)
    else:
        manifest = json.loads(
            (ROOT / "agentkit/sdk/agentkit_contract.json").read_text()
        )
        commit = manifest["agentkitCommit"]
        source_hash = manifest["sourceContractSha256"]
        raw = (ROOT / "api_jsons/agentkit_execution_plane.json").read_bytes()
        if hashlib.sha256(raw).hexdigest() != manifest["contractSha256"]:
            raise ValueError("执行面输入与版本指纹不一致")
        snapshot = json.loads((ROOT / "api_jsons/agentkit_tools.json").read_text())
        if (
            hashlib.sha256(
                (ROOT / "api_jsons/agentkit_tools.json").read_bytes()
            ).hexdigest()
            != manifest["toolContractSha256"]
        ):
            raise ValueError("工具输入与版本指纹不一致")
        tools, tool_types = snapshot["actions"], snapshot["types"]
        hashes = manifest["toolSourceSha256"]
    contract = json.loads(raw)
    if contract.get("formatVersion") != 1:
        raise ValueError("不支持的 AgentKit 契约版本")
    grouped = {module: [] for module in MODULES.values()}
    excluded = []
    for action in contract["actions"]:
        if action["document"] == "harness-api.md" and "Harness" in action["name"]:
            excluded.append(action["name"])
            continue
        result = contract["types"][action["response"]]["fields"]["Result"]["type"]
        grouped[MODULES[action["document"]]].append({**action, "result": result})
    for module, actions in grouped.items():
        if args.module in (None, module):
            render_module(module, actions, contract["types"], commit)
    if args.module in (None, "agents"):
        obsolete = ROOT / "agentkit/sdk/harnesses"
        if obsolete.exists():
            unexpected = {p.name for p in obsolete.iterdir()} - {
                "client.py",
                "types.py",
                "__init__.py",
                "__pycache__",
            }
            if unexpected:
                raise ValueError(f"旧生成目录存在额外文件：{sorted(unexpected)}")
            shutil.rmtree(obsolete)
    if args.module in (None, "tools"):
        render_module("tools", tools, tool_types, commit)
    grouped["tools"] = tools
    write(ROOT / "api_jsons/agentkit_execution_plane.json", raw.decode())
    write(
        ROOT / "api_jsons/agentkit_tools.json",
        json.dumps(
            {"actions": tools, "types": tool_types}, ensure_ascii=False, indent=2
        )
        + "\n",
    )
    manifest = {
        "agentkitCommit": commit,
        "sourceContractSha256": source_hash,
        "contractPath": CONTRACT_PATH,
        "contractSha256": hashlib.sha256(raw).hexdigest(),
        "formatVersion": 1,
        "apiVersion": sorted({a["version"] for a in contract["actions"]}),
        "actionCount": sum(len(actions) for actions in grouped.values()) - len(tools),
        "excludedActions": excluded,
        "toolActionCount": len(tools),
        "publicationStatus": contract.get("publicationStatus", ""),
        "toolSourceSha256": hashes,
        "toolContractSha256": hashlib.sha256(
            (ROOT / "api_jsons/agentkit_tools.json").read_bytes()
        ).hexdigest(),
        "modules": {
            module: [a["name"] for a in actions] for module, actions in grouped.items()
        },
    }
    write(
        ROOT / "agentkit/sdk/agentkit_contract.json",
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
    )
    print(
        f"生成 {manifest['actionCount']} 个执行面及 {len(tools)} 个工具 Action，AgentKit {commit}"
    )


if __name__ == "__main__":
    main()
