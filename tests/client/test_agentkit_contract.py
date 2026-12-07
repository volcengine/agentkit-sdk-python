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

"""验证公开接口覆盖、真实序列化流程及最新字段的类型约束。"""

import ast
import hashlib
import importlib
import json
import re
from pathlib import Path

import pytest
from pydantic import ValidationError

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = json.loads((ROOT / "agentkit/sdk/agentkit_contract.json").read_text())
EXECUTION = json.loads((ROOT / "api_jsons/agentkit_execution_plane.json").read_text())
TOOLS = json.loads((ROOT / "api_jsons/agentkit_tools.json").read_text())
HARNESS_ACTIONS = {
    "CreateHarness",
    "GetHarness",
    "ListHarnesses",
    "UpdateHarness",
    "ArchiveHarness",
    "DeleteHarness",
    "ListHarnessVersions",
}
EXECUTION_ACTIONS = [
    action for action in EXECUTION["actions"] if action["name"] not in HARNESS_ACTIONS
]
ACTION_MODULE = {
    action: module
    for module, actions in MANIFEST["modules"].items()
    for action in actions
}


def method_name(action):
    """依据公开方法命名约定转换 Action，包含 E2B 缩写。"""
    action = action.replace("E2B", "E2b")
    action = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", action)
    return re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", action).lower()


def test_contract_fingerprints():
    """输入快照必须与生成记录一致，避免源码更新后继续使用旧接口。"""
    assert MANIFEST["agentkitCommit"] == "bdbe4710f3c6d9d306fd787b960f55373de9ee3e"
    assert (
        hashlib.sha256(
            (ROOT / "api_jsons/agentkit_execution_plane.json").read_bytes()
        ).hexdigest()
        == MANIFEST["contractSha256"]
    )
    assert (
        hashlib.sha256(
            (ROOT / "api_jsons/agentkit_tools.json").read_bytes()
        ).hexdigest()
        == MANIFEST["toolContractSha256"]
    )
    assert set(ACTION_MODULE) == {
        a["name"] for a in [*EXECUTION_ACTIONS, *TOOLS["actions"]]
    }
    assert MANIFEST["actionCount"] == 54
    assert MANIFEST["toolActionCount"] == 24
    assert set(MANIFEST["excludedActions"]) == HARNESS_ACTIONS


@pytest.mark.parametrize(
    "action", [*EXECUTION_ACTIONS, *TOOLS["actions"]], ids=lambda a: a["name"]
)
def test_actions_use_unified_transport_and_result(action, monkeypatch):
    """逐接口经过 BaseServiceClient 序列化和 Result 解析，核对分派及 wire 名称。"""
    name = action["name"]
    module = ACTION_MODULE[name]
    package = importlib.import_module(f"agentkit.sdk.{module}")
    stem = "".join(part.capitalize() for part in module.split("_"))
    client_type = getattr(package, f"Agentkit{stem}Client")
    client = object.__new__(client_type)
    request_type = getattr(package, name + "Request")
    response_type = getattr(package, name + "Response")
    calls = []

    def transport(*, api, params, body):
        calls.append((api, params, json.loads(body)))
        return json.dumps(
            action.get(
                "responseExample",
                {"ResponseMetadata": {"RequestId": "req-test"}, "Result": {}},
            )
        )

    monkeypatch.setattr(
        client, "_refresh_credentials_if_needed", lambda **kwargs: False
    )
    monkeypatch.setattr(client, "json", transport)
    example = action.get("requestExample", {})
    request = request_type.model_validate(example)
    result = getattr(client, method_name(name))(request)
    assert isinstance(result, response_type)
    assert calls == [(name, {}, example)]
    assert client_type.API_ACTIONS[name] == name


@pytest.mark.parametrize("action", EXECUTION_ACTIONS, ids=lambda a: a["name"])
def test_execution_requests_preserve_documented_fields(action):
    """官方请求示例经模型验证后不得静默丢失字段。"""
    package = importlib.import_module(f"agentkit.sdk.{ACTION_MODULE[action['name']]}")
    request_type = getattr(package, action["name"] + "Request")
    example = action["requestExample"]
    request = request_type.model_validate(example)
    assert request.model_dump(by_alias=True, exclude_none=True) == example


def test_agent_nested_settings_and_required_fields():
    """Agent 保存模型、MCP、Skill 及资源绑定，必填项由契约决定。"""
    from agentkit.sdk.agents import CreateAgentRequest

    with pytest.raises(ValidationError):
        CreateAgentRequest()
    request = CreateAgentRequest.model_validate(
        next(a for a in EXECUTION["actions"] if a["name"] == "CreateAgent")[
            "requestExample"
        ]
    )
    assert request.model_dump(by_alias=True, exclude_none=True)["Name"]


def test_agents_module_exposes_only_agent_actions():
    """Agent 模块仅导出七个 Agent 接口，旧 Harness 客户端不再存在。"""
    from agentkit.sdk import agents
    from agentkit.sdk.agents import AgentkitAgentsClient

    expected = {
        "CreateAgent",
        "GetAgent",
        "ListAgents",
        "UpdateAgent",
        "ArchiveAgent",
        "DeleteAgent",
        "ListAgentVersions",
    }
    assert set(AgentkitAgentsClient.API_ACTIONS) == expected
    assert not (ROOT / "agentkit/sdk/harnesses").exists()
    for action in HARNESS_ACTIONS:
        assert not hasattr(AgentkitAgentsClient, method_name(action))
        assert not hasattr(agents, action + "Request")
        assert not hasattr(agents, action + "Response")


def test_tools_latest_fields_and_false_values():
    """工具新增能力及会话挂载字段完整保存，False、空列表不能被过滤。"""
    from agentkit.sdk.tools import CreateSessionRequest, CreateToolRequest

    tool = CreateToolRequest(
        Name="sandbox",
        ToolType="sandbox",
        EnableE2B=False,
        MaxInstance=4,
        IdleInstance=0,
        WorkspaceId="workspace-example",
        AuthorizerConfiguration={
            "CustomJwtAuthorizer": {
                "DiscoveryUrl": "https://example.com/.well-known/openid-configuration"
            }
        },
        TosMountConfig={"CredentialType": 2},
    )
    wire = tool.model_dump(by_alias=True, exclude_none=True)
    assert wire["EnableE2B"] is False
    assert wire["IdleInstance"] == 0
    assert wire["TosMountConfig"]["CredentialType"] == 2
    assert wire["AuthorizerConfiguration"]["CustomJwtAuthorizer"]["DiscoveryUrl"]
    session = CreateSessionRequest(
        ToolId="tool-example",
        Metadata=[],
        EfsMountConfigs=[
            {
                "FilespaceName": "filespace-example",
                "LocalMountPath": "/workspace",
                "ReadOnly": False,
            }
        ],
        OutputStorageConfig={"Bucket": "bucket-example", "LocalOutputPath": "/output"},
        PathContract={"InputPath": "/input", "OutputPath": "/output"},
    )
    wire = session.model_dump(by_alias=True, exclude_none=True)
    assert wire["Metadata"] == []
    assert wire["EfsMountConfigs"][0]["ReadOnly"] is False
    assert wire["PathContract"]["InputPath"] == "/input"


def test_tool_patch_requests_and_inline_pagination():
    """公开 TOP 请求采用扁平 Patch 参数，分页 Result 同时支持两种模式。"""
    from agentkit.sdk.tools import (
        GetSessionLogsRequest,
        ListSessionsResponse,
        ListSessionSnapshotsResponse,
        ListToolsResponse,
        UpdateToolRequest,
    )

    request = UpdateToolRequest(ToolId="tool-example", EnableE2B=False, Envs=[])
    assert request.model_dump(by_alias=True, exclude_none=True) == {
        "ToolId": "tool-example",
        "EnableE2B": False,
        "Envs": [],
    }
    assert GetSessionLogsRequest(
        ToolId="tool-example", SessionId="session-example"
    ).tool_id
    for model, field in (
        (ListToolsResponse, "Tools"),
        (ListSessionsResponse, "SessionInfos"),
        (ListSessionSnapshotsResponse, "Snapshots"),
    ):
        for pagination in (
            {"NextToken": "next"},
            {"PageNumber": 1, "PageSize": 10, "TotalCount": 0},
        ):
            wire = {field: [], **pagination}
            assert (
                model.model_validate(wire).model_dump(by_alias=True, exclude_none=True)
                == wire
            )


def test_update_preserves_explicit_null_and_omits_unset_fields():
    """更新请求区分未提供与显式清空，不能被基础客户端的 exclude_none 吞掉。"""
    from agentkit.sdk.environments import UpdateEnvironmentRequest

    omitted = UpdateEnvironmentRequest(EnvironmentId="env-example")
    cleared = UpdateEnvironmentRequest(EnvironmentId="env-example", Description=None)
    assert "Description" not in omitted.model_dump(by_alias=True, exclude_none=True)
    assert cleared.model_dump(by_alias=True, exclude_none=True)["Description"] is None


def test_cli_references_resolve_to_current_tool_types():
    """更新 SDK 后，CLI 的嵌套模型引用必须全部指向当前定义。"""
    from agentkit.sdk.tools import types

    missing = []
    for path in (ROOT / "agentkit/toolkit/cli").rglob("*.py"):
        for node in ast.walk(ast.parse(path.read_text())):
            if (
                isinstance(node, ast.Attribute)
                and isinstance(node.value, ast.Name)
                and node.value.id == "tools_types"
                and not hasattr(types, node.attr)
            ):
                missing.append((str(path.relative_to(ROOT)), node.attr))
    assert not missing


def test_session_filter_accepts_current_nested_type():
    """会话查询使用 SessionFilter，而工具查询使用 Filter。"""
    from agentkit.sdk.tools.types import ListSessionsRequest, SessionFilter

    request = ListSessionsRequest(
        ToolId="tool-example",
        Filters=[SessionFilter(Name="UserSessionId", Values=["session-example"])],
    )
    assert request.model_dump(by_alias=True, exclude_none=True)["Filters"] == [
        {"Name": "UserSessionId", "Values": ["session-example"]}
    ]


def test_agent_pagination_accepts_omitted_cursor():
    """线上页码分页和版本末页可不返回 NextToken。"""
    from agentkit.sdk.agents import ListAgentsResponse, ListAgentVersionsResponse

    page = ListAgentsResponse.model_validate(
        {"Items": [], "PageNumber": 1, "PageSize": 5, "TotalCount": 0}
    )
    assert page.next_token is None
    assert page.total_count == 0
    versions = ListAgentVersionsResponse.model_validate({"Items": []})
    assert versions.next_token is None
