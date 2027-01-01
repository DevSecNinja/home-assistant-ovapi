"""Guard the advertised support floor using metadata, not duplicated literals."""

import json
import re
import subprocess
import sys
import tomllib
from importlib.metadata import PackageNotFoundError
from pathlib import Path

import pytest
import yaml

from scripts import check_compatibility as compatibility

DEV_FIXTURE, MINIMUM_FIXTURE = compatibility.FIXTURES

# The inherited workflow manager's regex, with Python-style named groups.
RENOVATE_WORKFLOW_VERSION = re.compile(
    r"# renovate: datasource=(?P<datasource>\S+) depName=(?P<depName>\S+)\n"
    r'\s+[\w-]*version: "?(?P<currentValue>[^\s"]+)"?'
)


def _calver(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in version.split("."))


def _mise_ci_pins(workflow: str) -> list[str]:
    pins = []
    for job in yaml.safe_load(workflow)["jobs"].values():
        if job.get("uses", "").startswith(
            "DevSecNinja/.github/.github/workflows/lint.yml@"
        ):
            pins.append(job["with"]["mise-version"])
        for step in job.get("steps", []):
            if step.get("uses", "").startswith("jdx/mise-action@"):
                pins.append(step["with"]["version"])
    return pins


def _check_mise_ci_versions(minimum: str, workflow: str) -> None:
    # The shared Renovate config keeps min_version 30 days behind the latest
    # mise release and the CI pins 14 days behind, so CI may lead the floor.
    pins = _mise_ci_pins(workflow)
    assert pins and len(set(pins)) == 1, (
        "CI mise installation pins must all be the same version"
    )
    assert _calver(pins[0]) >= _calver(minimum), (
        "CI mise installation pins must not be older than .mise.toml min_version"
    )
    tracked = [
        match["currentValue"]
        for match in RENOVATE_WORKFLOW_VERSION.finditer(workflow)
        if match["datasource"] == "github-releases" and match["depName"] == "jdx/mise"
    ]
    assert tracked == pins, (
        "Every CI mise installation pin must have a Renovate annotation"
    )


@pytest.fixture
def mise_ci():
    root = Path(__file__).resolve().parents[1]
    minimum = tomllib.loads((root / ".mise.toml").read_text())["min_version"]
    return minimum, (root / ".github/workflows/ci.yml").read_text()


def test_ci_mise_versions_tracked_by_renovate(mise_ci):
    _check_mise_ci_versions(*mise_ci)


def test_ci_checks_pull_requests_and_main_pushes(mise_ci):
    _, workflow = mise_ci
    triggers = yaml.load(workflow, Loader=yaml.BaseLoader)["on"]
    assert triggers["pull_request"] == ""
    assert triggers["push"] == {"branches": ["main"]}


@pytest.mark.parametrize(
    ("label", "valid"),
    [
        ("ubuntu-26.04", True),
        ("ubuntu-24.04", True),
        ("ubuntu-26.04-typo", False),
        ("ubuntu-99.04", False),
    ],
)
def test_actionlint_runner_labels(label, valid):
    root = Path(__file__).resolve().parents[1]
    config = root / ".github/actionlint.yaml"
    assert yaml.safe_load(config.read_text()) == {
        "self-hosted-runner": {"labels": ["ubuntu-26.04"]}
    }
    result = subprocess.run(
        ["actionlint", "-config-file", str(config), "-"],
        input=(
            "on: push\njobs:\n  check:\n"
            f"    runs-on: {label}\n"
            "    steps:\n      - run: echo ok\n"
        ),
        capture_output=True,
        text=True,
        check=False,
        timeout=10,
    )
    output = result.stdout + result.stderr
    if valid:
        assert result.returncode == 0, output
    else:
        assert result.returncode == 1, output
        assert f'label "{label}" is unknown' in output
        assert "[runner-label]" in output


def test_mise_min_version_tracked_by_renovate():
    # Mirrors the "Process min_version in .mise.toml" custom manager in
    # DevSecNinja/.github .renovate/customManagers.json5.
    root = Path(__file__).resolve().parents[1]
    assert re.search(
        r"# renovate: datasource=github-releases depName=jdx/mise\r?\n"
        r'min_version = "[^"]+"',
        (root / ".mise.toml").read_text(),
    )


@pytest.mark.parametrize("bumped", ["minimum", "ci"])
def test_coherent_mise_version_bump(mise_ci, bumped):
    minimum, workflow = mise_ci
    pin = _mise_ci_pins(workflow)[0]
    if bumped == "minimum":
        minimum = pin
    workflow = workflow.replace(f'"{pin}"', '"2099.1.0"')
    _check_mise_ci_versions(minimum, workflow)


@pytest.mark.parametrize("field", ["mise-version", "version"])
@pytest.mark.parametrize("failure", ["mismatch", "older", "unannotated"])
def test_ci_mise_version_drift_rejected(mise_ci, field, failure):
    minimum, workflow = mise_ci
    pin = _mise_ci_pins(workflow)[0]
    lines = workflow.splitlines(keepends=True)
    index = next(
        index
        for index, line in enumerate(lines)
        if line.strip().startswith(f"{field}:")
    )
    if failure == "mismatch":
        lines[index] = lines[index].replace(pin, "2099.1.0")
        message = "must all be the same version"
    elif failure == "older":
        lines = [line.replace(f'"{pin}"', '"2000.1.0"') for line in lines]
        message = "must not be older than .mise.toml min_version"
    else:
        lines[index - 1] = ""
        message = "must have a Renovate annotation"
    with pytest.raises(AssertionError, match=re.escape(message)):
        _check_mise_ci_versions(minimum, "".join(lines))


@pytest.fixture
def compatibility_project(tmp_path, monkeypatch):
    """Small metadata-only project, independent of the active test runtime."""
    (tmp_path / "hacs.json").write_text(json.dumps({"homeassistant": "2026.10.0"}))
    (tmp_path / "pyproject.toml").write_text(
        "[dependency-groups]\n"
        'dev = ["pytest-homeassistant==2026.12.4"]\n'
        'minimum = ["pytest-homeassistant-custom-component==0.13.371"]\n'
    )
    installed = {"homeassistant": "2026.12.4", DEV_FIXTURE: "2026.12.4"}
    dependencies = ["homeassistant==2026.12.4", "pytest>=9"]

    def installed_version(name: str) -> str:
        if name not in installed:
            raise PackageNotFoundError(name)
        return installed[name]

    monkeypatch.setattr(compatibility, "version", installed_version)
    monkeypatch.setattr(compatibility, "requires", lambda _: dependencies)
    return tmp_path, installed, dependencies


@pytest.mark.parametrize(
    "value",
    [
        None,
        2026.10,
        "",
        "2026.10",
        "2026.10.0b1",
        "2026.10.0.dev1",
        ">=2026.10.0",
        "v2026.10.0",
        "2026.13.0",
        "2026.0.0",
        "2026.010.0",
        "2026.10.00",
        "2026.10.-1",
        " 2026.10.0",
        "2026.10.0\n",
    ],
)
def test_malformed_minimum(compatibility_project, value):
    root, _, _ = compatibility_project
    (root / "hacs.json").write_text(json.dumps({"homeassistant": value}))
    with pytest.raises(ValueError, match="stable Home Assistant"):
        compatibility.check_compatibility(root=root)


def test_current_runtime_can_be_newer(compatibility_project, capsys):
    root, _, _ = compatibility_project
    compatibility.check_compatibility(root=root)
    assert (
        "declared minimum 2026.10.0, installed HA 2026.12.4, "
        "fixture pytest-homeassistant 2026.12.4"
    ) in capsys.readouterr().out


def test_matching_minimum(compatibility_project, capsys):
    root, installed, dependencies = compatibility_project
    del installed[DEV_FIXTURE]
    installed.update({"homeassistant": "2026.10.0", MINIMUM_FIXTURE: "0.13.371"})
    dependencies[0] = "homeassistant==2026.10.0"
    compatibility.check_compatibility("minimum", root)
    assert f"fixture {MINIMUM_FIXTURE} 0.13.371" in capsys.readouterr().out


def test_minimum_newer_than_tested_runtime(compatibility_project):
    root, _, _ = compatibility_project
    (root / "hacs.json").write_text('{"homeassistant": "2027.1.0"}')
    with pytest.raises(ValueError, match="newer than tested HA"):
        compatibility.check_compatibility(root=root)


def test_minimum_must_be_exactly_exercised(compatibility_project):
    root, _, _ = compatibility_project
    with pytest.raises(ValueError, match="must equal hacs.json"):
        compatibility.check_compatibility("minimum", root)


def test_changed_minimum_cannot_leave_stale_fixture(compatibility_project):
    root, installed, dependencies = compatibility_project
    (root / "hacs.json").write_text('{"homeassistant": "2026.9.0"}')
    installed.update({"homeassistant": "2026.10.0", MINIMUM_FIXTURE: "0.13.371"})
    dependencies[0] = "homeassistant==2026.10.0"
    with pytest.raises(ValueError, match="must equal hacs.json"):
        compatibility.check_compatibility("minimum", root)


def test_stale_lock(compatibility_project):
    root, installed, _ = compatibility_project
    installed[DEV_FIXTURE] = "2026.12.3"
    with pytest.raises(ValueError, match="does not match the exact dev group pin"):
        compatibility.check_compatibility(root=root)


def test_wrong_group_environment(compatibility_project):
    root, installed, _ = compatibility_project
    del installed[DEV_FIXTURE]
    installed[MINIMUM_FIXTURE] = "0.13.371"
    with pytest.raises(ValueError, match="not installed.*exact dev group pin"):
        compatibility.check_compatibility(root=root)


@pytest.mark.parametrize(
    "requirements",
    [[], ["homeassistant==2026.10.0"], ["homeassistant>=2026.10.0"]],
)
def test_fixture_dependency_must_not_be_overridden(compatibility_project, requirements):
    root, _, dependencies = compatibility_project
    dependencies[:] = requirements
    with pytest.raises(ValueError, match="do not override fixture dependencies"):
        compatibility.check_compatibility(root=root)


@pytest.mark.parametrize(
    "group",
    [
        '["pytest"]',
        f'["{DEV_FIXTURE}==2026.12.4", "{MINIMUM_FIXTURE}==0.13.371"]',
    ],
)
def test_group_must_pin_one_fixture(compatibility_project, group):
    root, _, _ = compatibility_project
    (root / "pyproject.toml").write_text(f"[dependency-groups]\ndev = {group}\n")
    with pytest.raises(ValueError, match="must pin exactly one HA test fixture"):
        compatibility.check_compatibility(root=root)


def test_order_is_numeric_not_lexical():
    assert compatibility.stable_version("2026.10.0") > compatibility.stable_version(
        "2026.9.12"
    )
    assert compatibility.stable_version("2026.10.10") > compatibility.stable_version(
        "2026.10.2"
    )


def test_prerelease_test_runtime_is_not_stable_evidence(compatibility_project):
    root, installed, _ = compatibility_project
    installed["homeassistant"] = "2026.12.4b1"
    with pytest.raises(ValueError, match="stable Home Assistant"):
        compatibility.check_compatibility(root=root)


def test_cli_reports_selected_runtime(compatibility_project, monkeypatch, capsys):
    root, _, _ = compatibility_project
    monkeypatch.chdir(root)
    monkeypatch.setattr(sys, "argv", ["check_compatibility.py", "dev"])
    compatibility.main()
    assert "Compatibility (dev)" in capsys.readouterr().out


def test_cli_exits_on_metadata_drift(compatibility_project, monkeypatch):
    root, _, _ = compatibility_project
    monkeypatch.chdir(root)
    monkeypatch.setattr(sys, "argv", ["check_compatibility.py", "minimum"])
    with pytest.raises(SystemExit, match="must equal hacs.json"):
        compatibility.main()
