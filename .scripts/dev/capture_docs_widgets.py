#!/usr/bin/env python3
# ///////////////////////////////////////////////////////////////
# CAPTURE_DOCS_WIDGETS - Pictures of the real widgets for the docs
# ///////////////////////////////////////////////////////////////

"""Capture the widgets shown in the documentation.

Runs the code of the gallery entries and ``docs/examples/export_window.py``, and
saves what Qt really paints to ``docs/assets/widgets/``, once per theme. The dark
theme is the one of the bundled demos; the light one is the same stylesheet with
the palette below.

The pictures are not committed: they are an input of the documentation build,
like the coverage report, so they always match the sources.

Usage:
    uv run poe docs-captures
"""

from __future__ import annotations

# ///////////////////////////////////////////////////////////////
# IMPORTS
# ///////////////////////////////////////////////////////////////
# Standard library imports
import ast
import os
import runpy
import sys
from pathlib import Path
from typing import Any

# A build machine has no display. Windows and macOS keep their own platform, the
# only one that finds the system fonts there.
if sys.platform == "linux":
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

# Third-party imports
import yaml
from PySide6.QtCore import QEventLoop, QPointF, QRect, Qt, QTimer
from PySide6.QtGui import QEnterEvent, QFont, QFontDatabase, QImage, QPixmap
from PySide6.QtWidgets import QApplication, QVBoxLayout, QWidget

# ///////////////////////////////////////////////////////////////
# CONSTANTS
# ///////////////////////////////////////////////////////////////

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "docs" / "assets" / "widgets"
WIDGETS = runpy.run_path(str(ROOT / ".scripts" / "dev" / "generate_docs_widgets.py"))
THEME = runpy.run_path(str(ROOT / "examples" / "utils" / "theme.py"))

SCALE = 2  # Pixels per point, for high-density screens.
FRAME_MS = 60
# Long enough for the 300 ms animations of the widgets.
SETTLE_MS = 400

# Small widgets of the other families, not made to fill a row.
CENTRED = {"CircularTimer", "ToggleIcon", "ToggleSwitch"}

# Same keys as examples/bin/theme.yaml.
LIGHT_PALETTE = {
    "surface_sunken": "rgb(238, 240, 244)",
    "surface_base": "rgb(255, 255, 255)",
    "surface_raised": "rgb(248, 249, 251)",
    "surface_overlay": "rgb(228, 232, 239)",
    "surface_floating": "rgb(214, 220, 230)",
    "border_subtle": "rgb(200, 207, 219)",
    "accent_brand": "#5b9a10",
    "text_primary": "rgb(38, 44, 56)",
    "text_secondary": "rgb(94, 106, 128)",
    "text_on_accent": "rgb(255, 255, 255)",
    "transparent": "rgba(255, 255, 255, 0)",
    "overlay_scrim": "rgba(38, 44, 56, 0.88)",
    "semantic_success": "#15803d",
    "semantic_warning": "#b45309",
    "semantic_error": "#b91c1c",
    "semantic_info": "#1d4ed8",
}

# ///////////////////////////////////////////////////////////////
# HELPERS
# ///////////////////////////////////////////////////////////////


def wait(milliseconds: int) -> None:
    """Let Qt run timers, animations and paint events."""
    loop = QEventLoop()
    QTimer.singleShot(milliseconds, loop.quit)
    loop.exec()


def hover(widget: QWidget) -> None:
    """Behave as if the mouse had entered a widget."""
    centre = QPointF(widget.rect().center())
    QApplication.sendEvent(widget, QEnterEvent(centre, centre, centre))


def read_palettes() -> dict[str, dict[str, str]]:
    """Return the palette of each theme."""
    config = (ROOT / "examples" / "bin" / "theme.yaml").read_text(encoding="utf-8")
    dark = yaml.safe_load(config)["palette"]
    if dark.keys() != LIGHT_PALETTE.keys():
        raise ValueError("theme.yaml and LIGHT_PALETTE no longer have the same keys")
    return {"light": LIGHT_PALETTE, "dark": dark}


def build_stylesheet(palette: dict[str, str]) -> str:
    """Return the stylesheet of the bundled demos with a palette."""
    qss = (ROOT / "examples" / "bin" / "main.qss").read_text(encoding="utf-8")
    window = "#capture { background-color: var(--surface_raised); }\n"
    return THEME["_replace_css_vars"](qss + window, palette)


def prepare(window: QWidget, theme: str, palette: dict[str, str]) -> None:
    """Give a window the look of a theme without showing it on screen."""
    window.setObjectName("capture")
    window.setAttribute(Qt.WidgetAttribute.WA_StyledBackground)
    window.setAttribute(Qt.WidgetAttribute.WA_DontShowOnScreen)
    window.setProperty("captureTheme", theme)
    window.setStyleSheet(build_stylesheet(palette))


def set_icon_theme(window: QWidget) -> None:
    """Recolour the icons of every widget of a window."""
    for child in window.findChildren(QWidget):
        if hasattr(child, "setTheme"):
            child.setTheme(window.property("captureTheme"))


def save(window: QWidget, path: Path) -> None:
    """Save what a window paints."""
    pixmap = QPixmap(window.size() * SCALE)
    pixmap.setDevicePixelRatio(SCALE)
    pixmap.fill(Qt.GlobalColor.transparent)
    window.render(pixmap)
    if not pixmap.save(str(path)):
        raise OSError(f"Cannot write {path}")


def painted_area(image: QImage) -> QRect:
    """Return the part of a picture that differs from its bottom right corner."""
    width, height = image.width(), image.height()
    background = image.pixel(width - 1, height - 1)
    points = [
        (x, y)
        for y in range(height)
        for x in range(width)
        if image.pixel(x, y) != background
    ]
    if not points:
        return QRect()
    left, right = min(x for x, _ in points), max(x for x, _ in points)
    return QRect(left, points[0][1], right - left + 1, points[-1][1] - points[0][1] + 1)


# ///////////////////////////////////////////////////////////////
# CAPTURES
# ///////////////////////////////////////////////////////////////


def capture_entry(
    entry: dict[str, str], theme: str, palette: dict[str, str], folder: Path
) -> None:
    """Run the code of a gallery entry and save its widget."""
    window = QWidget()
    window.setFixedSize(*WIDGETS["GALLERY_SIZE"])
    prepare(window, theme, palette)
    layout = QVBoxLayout(window)
    layout.setContentsMargins(32, 24, 32, 24)
    window.show()

    scope: dict[str, Any] = {"window": window, "hover": hover}
    exec(WIDGETS["gallery_source"](entry), scope)  # noqa: S102
    widget = next(v for v in scope.values() if type(v).__name__ == entry["name"])
    if widget.parent() is None:
        layout.addWidget(widget, alignment=Qt.AlignmentFlag.AlignVCenter)
        # A widget as wide as its text would be lost in the middle of the picture.
        if entry["family"] in ("button", "label") or entry["name"] in CENTRED:
            layout.setAlignment(widget, Qt.AlignmentFlag.AlignCenter)
    set_icon_theme(window)
    wait(SETTLE_MS)
    if "action" in entry:
        exec(entry["action"], scope)  # noqa: S102
        wait(SETTLE_MS)
    save(window, folder / f"{WIDGETS['slug'](entry['name'])}-{theme}.png")
    window.close()
    window.deleteLater()


def capture_demo(theme: str, palette: dict[str, str], folder: Path) -> None:
    """Run the demo script and save its window at each step."""
    steps = WIDGETS["demo_steps"]()
    *building, clicking, done = steps
    source = WIDGETS["DEMO_SCRIPT"].read_text(encoding="utf-8")
    scope: dict[str, Any] = {}

    def picture(step: dict[str, Any], frame: int) -> None:
        name = f"demo-{steps.index(step)}-{frame}-{theme}.png"
        save(scope["window"], folder / name)

    for statement in ast.parse(source).body:
        code = ast.get_source_segment(source, statement) or ""
        # The application already runs, and its event loop is driven from here.
        if "QApplication([])" in code or code == "app.exec()":
            continue
        exec(code, scope)  # noqa: S102
        if code == "window = QWidget()":
            prepare(scope["window"], theme, palette)
            scope["window"].show()
        for step in building:
            if step["line"] == statement.end_lineno:
                set_icon_theme(scope["window"])
                wait(SETTLE_MS)
                picture(step, 0)

    finished: list[bool] = []
    scope["export"].loadingFinished.connect(lambda: finished.append(True))
    scope["export"].click()
    for frame in range(clicking["frames"]):
        wait(FRAME_MS)
        picture(clicking, frame)
    for _ in range(100):
        if finished:
            break
        wait(FRAME_MS // 2)
    else:
        raise RuntimeError("The demo never finished exporting")
    for frame in range(done["frames"]):
        wait(FRAME_MS if frame < done["frames"] - 1 else SETTLE_MS)
        picture(done, frame)
    scope["window"].close()
    scope["window"].deleteLater()


def capture_all(folder: Path = OUTPUT) -> list[Path]:
    """Save every picture and return their paths."""
    app = QApplication.instance() or QApplication(sys.argv[:1])
    if not isinstance(app, QApplication):
        raise TypeError("The captures need a QApplication")
    app.setStyle("Fusion")
    QFont.insertSubstitutions("Segoe UI", ["Inter", "Noto Sans", "DejaVu Sans"])

    folder.mkdir(parents=True, exist_ok=True)
    for old in folder.glob("*.png"):
        old.unlink()
    for theme, palette in read_palettes().items():
        for entry in WIDGETS["GALLERY"]:
            capture_entry(entry, theme, palette, folder)
        capture_demo(theme, palette, folder)
    return sorted(folder.glob("*.png"))


# ///////////////////////////////////////////////////////////////
# MAIN
# ///////////////////////////////////////////////////////////////


def main() -> None:
    """Write the pictures to ``docs/assets/widgets/``."""
    app = QApplication(sys.argv[:1])
    if not QFontDatabase.families():
        raise SystemExit("No font found: the pictures would have no text.")
    pictures = capture_all()
    for path in pictures:
        area = painted_area(QImage(str(path)))
        print(
            f"{path.name}: {area.width()} x {area.height()} at {area.x()}, {area.y()}"
        )
    print(f"Wrote {len(pictures)} pictures to {OUTPUT.relative_to(ROOT).as_posix()}")
    app.quit()


if __name__ == "__main__":
    main()
