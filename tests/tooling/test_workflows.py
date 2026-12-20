"""Exercise release gates and artifact checks without contacting a remote."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest
import yaml

WORKFLOWS = Path(__file__).resolve().parents[2] / ".github/workflows"


def _step(workflow: str, name: str) -> str:
    data = yaml.safe_load((WORKFLOWS / workflow).read_text(encoding="utf-8"))
    return next(
        step["run"]
        for job in data["jobs"].values()
        for step in job.get("steps", [])
        if step.get("name") == name
    )


@pytest.mark.parametrize(
    ("ref", "tag_exists", "action"),
    [
        ("refs/heads/main", False, "create"),
        ("refs/heads/main", True, "skip"),
        ("refs/heads/patch", False, "preview"),
        ("refs/heads/patch", True, "preview"),
    ],
)
def test_tag_gate(ref: str, tag_exists: bool, action: str, tmp_path: Path) -> None:
    script = _step("02-tag-sync.yml", "Determine tag action")
    script = script.replace("${{ steps.version.outputs.version }}", "1.2.3").replace(
        "${{ github.ref }}", ref
    )
    # Model git's tag lookup status; the real gate must never perform a push.
    script = f"git() {{ return {0 if tag_exists else 1}; }}\n" + script
    git = shutil.which("git")
    assert git
    bash = (
        str(Path(git).resolve().parents[1] / "bin/bash.exe")
        if sys.platform == "win32"
        else shutil.which("bash")
    )
    assert bash
    output = tmp_path / "output"
    result = subprocess.run(
        [bash, "-e", "-c", script],
        env={**os.environ, "GITHUB_OUTPUT": output.as_posix()},
        cwd=tmp_path,
        check=False,
        capture_output=True,
    )
    assert result.returncode == 0, result.stderr
    assert f"tag_action={action}" in output.read_text(encoding="utf-8")


@pytest.mark.parametrize("complete", [True, False])
def test_publish_checks_wheel_contents(complete: bool, tmp_path: Path) -> None:
    dist = tmp_path / "dist"
    dist.mkdir()
    with zipfile.ZipFile(dist / "package.whl", "w") as archive:
        archive.writestr("ezqt_widgets/__init__.py", "")
        if complete:
            for name in (
                "py.typed",
                "examples/run_all_examples.py",
                "examples/bin/theme.yaml",
                "examples/bin/main.qss",
            ):
                archive.writestr(f"ezqt_widgets/{name}", "")
    step = _step("03-publish.yml", "Verify package contents")
    script = step.split("python - <<'PY'\n", 1)[1].rsplit("\nPY", 1)[0]
    result = subprocess.run(
        [sys.executable, "-c", script], cwd=tmp_path, check=False, capture_output=True
    )
    assert result.returncode == (0 if complete else 1), result.stderr


def test_release_requires_matching_tag(tmp_path: Path) -> None:
    script = _step("03-publish.yml", "Verify the build commit matches the version tag")
    bash = shutil.which("bash")
    if not bash:
        pytest.skip("Bash unavailable")

    executable = shutil.which("git")
    assert executable

    def git(*args: str) -> None:
        subprocess.run(
            [
                executable,
                "-c",
                "user.name=Test",
                "-c",
                "user.email=test@example.org",
                *args,
            ],
            cwd=tmp_path,
            check=True,
        )

    def matches() -> bool:
        return (
            subprocess.run(
                [bash, "-ec", script],
                env={**os.environ, "TAG": "v1.2.3", "BUILD_REF": "refs/tags/v1.2.3"},
                cwd=tmp_path,
                check=False,
            ).returncode
            == 0
        )

    git("init")
    git("remote", "add", "origin", str(tmp_path))
    git("commit", "--allow-empty", "-m", "release")
    assert not matches()
    git("tag", "v1.2.3")
    assert matches()
    git("commit", "--allow-empty", "-m", "later")
    assert not matches()


@pytest.mark.parametrize("expected_sha", ["", "current", "stale"])
def test_dispatch_rejects_moved_ref(expected_sha: str, tmp_path: Path) -> None:
    script = _step("03-publish.yml", "Verify the dispatched commit")
    bash = shutil.which("bash")
    assert bash
    result = subprocess.run(
        [bash, "-ec", "git() { echo current; };\n" + script],
        env={**os.environ, "EXPECTED_SHA": expected_sha},
        cwd=tmp_path,
        check=False,
        capture_output=True,
    )
    assert result.returncode == (1 if expected_sha == "stale" else 0)


def test_publish_dispatch_and_docs_ownership() -> None:
    def workflow(name: str) -> dict:
        return yaml.safe_load((WORKFLOWS / name).read_text(encoding="utf-8"))

    orchestrator = workflow("02-tag-sync.yml")
    publisher = workflow("03-publish.yml")
    # PyYAML's YAML 1.1 parser reads the unquoted `on` key as True.
    triggers = publisher[True]
    assert "workflow_call" not in triggers
    assert triggers["workflow_dispatch"]["inputs"]["tag_action"]["default"] == "preview"
    dispatch = orchestrator["jobs"]["publish"]
    assert dispatch["permissions"] == {"actions": "write"}
    assert dispatch["if"] == "needs.tag-sync.outputs.tag_action != 'skip'"
    assert orchestrator["jobs"]["docs"]["with"]["tag_action"] == "skip"
    publish = publisher["jobs"]["publish"]
    assert publish["if"] == "inputs.tag_action == 'create'"
    upload = next(
        step for step in publish["steps"] if step.get("name") == "Publish (OIDC)"
    )
    assert upload["with"]["attestations"] is True
    assert upload["with"]["skip-existing"] is True
    assert "needs.publish.result == 'success'" in publisher["jobs"]["docs"]["if"]
