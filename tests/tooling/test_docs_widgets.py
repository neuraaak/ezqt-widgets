"""Check what the gallery, the demo and the example generator of the docs show.

The committed fragments must match the sources, the generated examples must run,
and the pictures must show something.
"""

from __future__ import annotations

import ast
import json
import re
import runpy
import shutil
import subprocess
from pathlib import Path
from typing import Any
from unittest.mock import patch

import pytest
from PySide6.QtGui import QImage
from PySide6.QtWidgets import QApplication, QWidget

import ezqt_widgets

ROOT = Path(__file__).resolve().parents[2]
WIDGETS = runpy.run_path(str(ROOT / ".scripts/dev/generate_docs_widgets.py"))
TASKS: dict[str, dict[str, Any]] = {t["id"]: t for t in WIDGETS["build_tasks"]()}
HOSTILE = "C:\\new\\\"</script><img src=x>${a}{checked}\n\u2028'é😀"


def _changes(field: dict[str, Any]) -> list[Any]:
    """List the values a reader can give to a field."""
    if "choices" in field:
        return [choice["value"] for choice in field["choices"]]
    if isinstance(field["value"], bool):
        return [True, False]
    return ["", "Text", HOSTILE]


CASES = [(task_id, {}) for task_id in TASKS] + [
    (task_id, {field["name"]: value})
    for task_id, task in TASKS.items()
    for field in task["fields"]
    for value in _changes(field)
]


def test_should_match_the_committed_fragments_when_regenerated() -> None:
    for path, expected in WIDGETS["render_all"]().items():
        assert path.read_text(encoding="utf-8") == expected, (
            f"{path.name} is out of date: run `uv run poe docs-widgets`"
        )


def test_should_show_every_public_widget_in_the_gallery() -> None:
    public = {
        name
        for name in ezqt_widgets.__all__
        if isinstance(value := getattr(ezqt_widgets, name), type)
        and issubclass(value, QWidget)
    }
    # Shown by DateButton and DraggableList.
    parts = {"DatePickerDialog", "DraggableItem"}

    assert {entry["name"] for entry in WIDGETS["GALLERY"]} == public - parts


@pytest.mark.parametrize("entry", WIDGETS["GALLERY"], ids=lambda entry: entry["name"])
def test_should_name_an_existing_signal_and_reference(entry: dict[str, str]) -> None:
    widget = getattr(ezqt_widgets, entry["name"])
    signal = entry["signal"].split("(")[0]
    reference = ROOT / f"docs/api/reference/{entry['family']}.md"

    assert hasattr(widget, signal)
    assert f".{entry['name']}\n" in reference.read_text(encoding="utf-8")


@pytest.mark.parametrize(("task_id", "answers"), CASES)
def test_should_open_a_window_when_an_example_runs(
    task_id: str, answers: dict[str, Any], qt_application: QApplication
) -> None:
    source = WIDGETS["render_example"](TASKS[task_id], answers)
    scope: dict[str, Any] = {}

    with (
        patch("PySide6.QtWidgets.QApplication", return_value=qt_application),
        patch.object(qt_application, "exec", create=True),
    ):
        exec(compile(source, "example.py", "exec"), scope)  # noqa: S102

    try:
        assert scope["window"].isVisible()
        assert scope["widget"].parent() is scope["window"]
        title = answers.get("title") or "My application"
        assert scope["window"].windowTitle() == title
        for name, value in answers.items():
            if value != "" and isinstance(
                getattr(type(scope["widget"]), name, None), property
            ):
                assert getattr(scope["widget"], name) == value
    finally:
        scope["window"].close()
        scope["window"].deleteLater()


@pytest.mark.skipif(shutil.which("node") is None, reason="requires Node.js")
def test_should_render_the_same_example_when_using_the_browser_script() -> None:
    script = ROOT / "docs/javascripts/example-generator.js"
    harness = """
        const { readFileSync } = require("node:fs");
        const { runInThisContext } = require("node:vm");
        globalThis.document$ = { subscribe() {} };
        runInThisContext(readFileSync(process.argv[1], "utf8"));
        const cases = JSON.parse(readFileSync(0, "utf8"));
        const rendered = cases.map(([task, answers]) => renderExample(task, answers));
        process.stdout.write(JSON.stringify(rendered));
    """
    cases = [(TASKS[task_id], answers) for task_id, answers in CASES]

    result = subprocess.run(
        ["node", "-e", harness, str(script)],  # noqa: S607
        input=json.dumps(cases),
        capture_output=True,
        encoding="utf-8",
        check=True,
    )

    expected = [WIDGETS["render_example"](*case) for case in cases]
    assert json.loads(result.stdout) == expected


@pytest.mark.slow
@pytest.mark.usefixtures("qt_application")
def test_should_capture_every_picture_of_the_pages(tmp_path: Path) -> None:
    captures = runpy.run_path(str(ROOT / ".scripts/dev/capture_docs_widgets.py"))
    fragments = "".join(WIDGETS["render_all"]().values())
    expected = set(re.findall(r"assets/widgets/([\w-]+\.png)", fragments))

    pictures = {
        path.name: QImage(str(path)) for path in captures["capture_all"](tmp_path)
    }

    assert pictures.keys() == expected
    for name, image in pictures.items():
        size = WIDGETS["DEMO_SIZE" if name.startswith("demo-") else "GALLERY_SIZE"]
        assert (image.width(), image.height()) == tuple(2 * side for side in size)
        area = captures["painted_area"](image)
        assert min(area.width(), area.height()) >= 16, f"{name} shows no widget"
        # The banner covers the top edge of its window; the others are not cut.
        if not name.startswith(("demo-", "notification-banner")):
            inside = image.rect().adjusted(8, 8, -8, -8)
            assert inside.contains(area), f"{name} is cut: {area}"
        if "-light" in name:
            assert image != pictures[name.replace("-light", "-dark")]
    # Each step of the demo changes the window.
    steps = [pictures[f"demo-{number}-0-dark.png"] for number in range(5)]
    assert all(a != b for a, b in zip(steps, steps[1:], strict=False))
    assert steps[-1] != pictures["demo-4-4-dark.png"]


def test_should_keep_the_demo_script_runnable() -> None:
    source = WIDGETS["DEMO_SCRIPT"].read_text(encoding="utf-8")
    steps = WIDGETS["demo_steps"]()

    assert ast.unparse(ast.parse(source).body[-1]) == "app.exec()"
    assert [step["line"] for step in steps] == sorted(step["line"] for step in steps)
