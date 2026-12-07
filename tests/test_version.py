import re
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover - Python 3.10 compatibility
    import tomli as tomllib

from importlib.metadata import PackageNotFoundError
from importlib.metadata import version as get_version

from agentkit.version import VERSION


ROOT = Path(__file__).parents[1]


def test_project_derives_version_from_git_tags():
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf8"))

    # No hardcoded release version: setuptools-scm derives it from the tag.
    assert "version" not in project["project"]
    assert "version" in project["project"]["dynamic"]
    assert any(
        requirement.startswith("setuptools-scm")
        for requirement in project["build-system"]["requires"]
    )
    assert "setuptools_scm" in project["tool"]


def test_version_module_has_no_hardcoded_release_version():
    source = (ROOT / "agentkit" / "version.py").read_text(encoding="utf8")

    literals = re.findall(
        r'^\s*VERSION\s*=\s*["\']([^"\']*)["\']', source, flags=re.MULTILINE
    )

    # Only the "not installed" sentinel may be a literal.
    assert all(value == "0.0.0+unknown" for value in literals)


def test_version_matches_installed_distribution():
    try:
        installed = get_version("agentkit-sdk-python")
    except PackageNotFoundError:
        installed = None

    if installed is None:
        assert VERSION == "0.0.0+unknown"
    else:
        assert VERSION == installed
