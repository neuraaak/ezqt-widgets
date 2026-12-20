"""CLI contracts for typed options, failures and packaged demonstrations."""

from __future__ import annotations

import importlib
import os
import subprocess
import sys
from pathlib import Path

import pytest
from typer.testing import CliRunner

from ezqt_widgets import __version__
from ezqt_widgets.cli.commands import _demo, _docs
from ezqt_widgets.cli.main import cli


@pytest.mark.parametrize(
    "args",
    [
        [],
        ["--help"],
        ["-h"],
        ["demo", "--help"],
        ["demo", "run", "--help"],
        ["docs", "--help"],
    ],
)
def test_help(args: list[str]) -> None:
    result = CliRunner().invoke(cli, args)
    assert result.exit_code == 0, result.output
    assert "Usage" in result.output


@pytest.mark.parametrize("option", ["--version", "-v"])
def test_version(option: str) -> None:
    result = CliRunner().invoke(cli, [option])
    assert result.exit_code == 0
    assert __version__ in result.output
    assert "Welcome" not in result.output


@pytest.mark.parametrize(
    "args", [["info"], ["version"], ["demo", "run"], ["demo", "run", "--unknown"]]
)
def test_usage_error(args: list[str]) -> None:
    assert CliRunner().invoke(cli, args).exit_code == 2


@pytest.mark.parametrize("opened", [True, False])
def test_docs(opened: bool, monkeypatch: pytest.MonkeyPatch) -> None:
    expected_url = f"https://neuraaak.github.io/ezqt-widgets/{__version__}/"
    calls = []

    def open_browser(url: str, *, new: int) -> bool:
        calls.append((url, new))
        return opened

    monkeypatch.setattr(_docs.webbrowser, "open", open_browser)
    result = CliRunner().invoke(cli, ["docs"])
    assert result.exit_code == 0
    assert expected_url in result.output
    assert calls == [(expected_url, 2)]


def test_docs_error(monkeypatch: pytest.MonkeyPatch) -> None:
    def fail(*_args, **_kwargs):
        raise OSError("browser unavailable")

    monkeypatch.setattr(_docs.webbrowser, "open", fail)
    result = CliRunner().invoke(cli, ["docs"])
    assert result.exit_code == 1
    assert "browser unavailable" in result.output
    assert "Traceback" not in result.output


@pytest.mark.parametrize(
    "option, category",
    [
        ("--buttons", "buttons"),
        ("-i", "inputs"),
        ("--labels", "labels"),
        ("-m", "misc"),
    ],
)
@pytest.mark.parametrize("success", [True, False])
def test_run_category(
    option: str, category: str, success: bool, monkeypatch: pytest.MonkeyPatch
) -> None:
    calls = []

    def run(name: str, verbose: bool) -> bool:
        calls.append((name, verbose))
        return success

    monkeypatch.setattr(_demo, "run_example_by_category", run)
    result = CliRunner().invoke(cli, ["demo", "run", option, "-v"])
    assert result.exit_code == (0 if success else 1)
    assert calls == [(category, True)]


def test_list_examples_outside_repository(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    result = CliRunner().invoke(cli, ["demo", "list"])
    assert result.exit_code == 0, result.output
    assert "_button" in result.output
    assert "_types" not in result.output


@pytest.mark.parametrize(
    "code, success", [(None, True), (0, True), (1, False), ("failed", False)]
)
def test_runner_restores_process_state(code, success: bool, tmp_path: Path) -> None:
    script = tmp_path / "example.py"
    script.write_text(f"raise SystemExit({code!r})", encoding="utf-8")
    runner = _demo.ExampleRunner()
    cwd, argv, path = Path.cwd(), sys.argv[:], sys.path[:]
    assert runner._execute_example(script) is success
    assert Path.cwd() == cwd
    assert sys.argv == argv
    assert sys.path == path


def test_main_handles_missing_examples(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    module = importlib.import_module("ezqt_widgets.cli.main")

    def fail():
        raise FileNotFoundError("Examples directory not found")

    monkeypatch.setattr(module, "cli", fail)
    with pytest.raises(SystemExit) as exc:
        module.main()
    assert exc.value.code == 1
    assert "Examples directory not found" in capsys.readouterr().out


def test_run_all(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(_demo, "run_all_examples", lambda **_kwargs: True)
    assert CliRunner().invoke(cli, ["demo", "run", "--all"]).exit_code == 0


def test_redirected_output_supports_windows_encoding() -> None:
    result = subprocess.run(
        [sys.executable, "-m", "ezqt_widgets.cli.main", "demo", "list"],
        env={**os.environ, "PYTHONIOENCODING": "cp1252:strict"},
        capture_output=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert b"_button" in result.stdout
