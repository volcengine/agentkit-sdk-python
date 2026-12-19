from agentkit.toolkit.config.dataclass_utils import _sanitize_dict, _sanitize_diff


def test_sanitize_dict_masks_nested_sensitive_fields():
    data = {
        "name": "demo",
        "runtime_apikey": "top-secret",
        "nested": {"runtime_apikey": "nested-secret", "region": "cn-beijing"},
        "items": [{"runtime_envs": {"TOKEN": "abc"}}],
    }
    sanitized = _sanitize_dict(data)
    assert sanitized["runtime_apikey"] == "******"
    assert sanitized["nested"] == {"runtime_apikey": "******", "region": "cn-beijing"}
    assert sanitized["items"] == [{"runtime_envs": "******"}]
    assert sanitized["name"] == "demo"
    # the original data is not modified
    assert data["nested"]["runtime_apikey"] == "nested-secret"


def test_sanitize_diff_masks_nested_sensitive_fields():
    diff = {
        "runtime_apikey": ("old", "new"),
        "nested": ({"runtime_apikey": "old"}, {"runtime_apikey": "new"}),
    }
    sanitized = _sanitize_diff(diff)
    assert sanitized["runtime_apikey"] == ("******", "******")
    assert sanitized["nested"] == (
        {"runtime_apikey": "******"},
        {"runtime_apikey": "******"},
    )
