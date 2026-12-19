from types import SimpleNamespace

import pytest

from agentkit.toolkit.config.region_resolver import RegionConfigResolver


def test_overrides_are_normalized_like_logical_region():
    resolver = RegionConfigResolver.from_dict(
        {
            "region": " CN-Beijing ",
            "region_overrides": {" TOS ": " CN-Shanghai ", "cr": "  ", "": "cn-guangzhou"},
        }
    )
    assert resolver.logical_region == "cn-beijing"
    assert resolver.resolve("tos") == "cn-shanghai"
    assert resolver.resolve("TOS") == "cn-shanghai"
    assert resolver.resolve("cr") == "cn-beijing"


def test_from_strategy_config_normalizes_overrides():
    config = SimpleNamespace(
        region="cn-beijing", region_overrides={"cp": " CN-Shanghai"}
    )
    resolver = RegionConfigResolver.from_strategy_config(config)
    assert resolver.resolve("cp") == "cn-shanghai"


def test_whitespace_only_region_is_rejected():
    with pytest.raises(ValueError):
        RegionConfigResolver.from_dict({"region": "   "})
