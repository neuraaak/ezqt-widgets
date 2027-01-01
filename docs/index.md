---
hide:
  - navigation
  - toc
---

<div class="ez-hero" markdown>

![](assets/branding/logo.svg){ .ez-hero__logo width="128" }

# EzQt Widgets

Ready-made PySide6 widgets: drop one in your window, connect its signal, done.
{ .ez-hero__tagline }

[Get started](getting-started.md){ .md-button .md-button--primary }
[See the widgets](guides/choose-widget.md){ .md-button }

<div class="ez-hero__flow" markdown>

1. [`SearchInput()`](guides/choose-widget.md)
2. [`searchSubmitted`](guides/read-input.md)
3. [Your function](examples/index.md#build-your-own-example)

</div>

</div>

--8<-- "includes/window-demo.md"

The window is captured from a real run of this script, with the theme of the bundled demos.
{ .ez-demo__caption }

**EzQt Widgets** — ready-made, typed PySide6 widgets for desktop applications: date pickers, loading buttons, search and password fields, toggle switches, notification banners and more, all usable like standard Qt widgets.

[![PyPI version](https://img.shields.io/pypi/v/ezqt-widgets?style=flat&logo=pypi&logoColor=white&cacheSeconds=900)](https://pypi.org/project/ezqt-widgets/)
[![Python versions](https://img.shields.io/pypi/pyversions/ezqt-widgets?style=flat&logo=python&logoColor=white&cacheSeconds=900)](https://pypi.org/project/ezqt-widgets/)
[![PyPI status](https://img.shields.io/pypi/status/ezqt-widgets?style=flat&logo=pypi&logoColor=white&cacheSeconds=900)](https://pypi.org/project/ezqt-widgets/)
[![License](https://img.shields.io/badge/license-MIT-green?style=flat&logo=github&logoColor=white&cacheSeconds=900)](https://github.com/neuraaak/ezqt-widgets/blob/main/LICENSE)
[![CI](https://img.shields.io/github/actions/workflow/status/neuraaak/ezqt-widgets/01-ci.yml?style=flat&label=CI&logo=githubactions&logoColor=white&cacheSeconds=900)](https://github.com/neuraaak/ezqt-widgets/actions/workflows/01-ci.yml)
[![Docs](https://img.shields.io/badge/docs-Github%20Pages-blue?style=flat&logo=materialformkdocs&logoColor=white&cacheSeconds=900)](https://neuraaak.github.io/ezqt-widgets/)
[![uv](https://img.shields.io/badge/package%20manager-uv-DE5FE9?style=flat&logo=uv&logoColor=white&cacheSeconds=900)](https://github.com/astral-sh/uv)
[![linter](https://img.shields.io/badge/linter-ruff-orange?style=flat&logo=ruff&logoColor=white&cacheSeconds=900)](https://github.com/astral-sh/ruff)
[![type checker](https://img.shields.io/badge/type%20checker-ty-orange?style=flat&logo=astral&logoColor=white&cacheSeconds=900)](https://github.com/astral-sh/ty)
[![tests](https://img.shields.io/badge/tests-pytest-0A9EDC?style=flat&logo=pytest&logoColor=white&cacheSeconds=900)](https://github.com/pytest-dev/pytest)

## 🚀 Quick start

Install from PyPI, then follow [Getting started](getting-started.md) to open your first window in a few minutes.

=== "uv"

    ```bash
    uv add ezqt-widgets
    ```

=== "pip"

    ```bash
    pip install ezqt-widgets
    ```

```python
from PySide6.QtWidgets import QApplication

from ezqt_widgets import ToggleSwitch

app = QApplication([])

switch = ToggleSwitch(checked=True)
switch.toggled.connect(lambda on: print(f"On: {on}"))
switch.show()

app.exec()
```

To try every widget without writing code, run `ezqt-widgets demo run --all`.

## ✨ Key features

- **Buttons** — date picker, icon button with text, button with loading, success and error states
- **Inputs** — auto-complete, password with strength bar, search with history, file picker, spin box, tab-cleaning text editor
- **Labels** — clickable tags, framed labels, labels with a hover action icon, LED status indicators
- **Utilities** — circular timer, reorderable list, option selector, toggle switch and icon, notification banner, collapsible section
- **Light and dark icons** — one call to `setTheme()` recolors a widget's icons
- **Typed API** — every public class is importable from `ezqt_widgets` and ships type hints (`py.typed`)

See them all in the [widget gallery](guides/choose-widget.md).

## 📚 Documentation

<div class="grid cards" markdown>

- :material-rocket-launch: **[Getting started](getting-started.md)**

    ---

    Install the package and open a first window.

- :material-lightbulb-on: **[Concepts](concepts/index.md)**

    ---

    How the widgets fit into a Qt application, styling and themes.

- :material-view-grid-outline: **[Widget gallery](guides/choose-widget.md)**

    ---

    Every widget, in light and dark, with its code.

- :material-map: **[User guides](guides/index.md)**

    ---

    One page per task: reading input, feedback, styling, themes.

- :material-api: **[API reference](api/index.md)**

    ---

    Parameters, properties, methods and signals of each widget.

- :material-console: **[CLI reference](cli/index.md)**

    ---

    The `ezqt-widgets` command: demos, documentation, version.

- :material-code-braces: **[Examples](examples/index.md)**

    ---

    An example generator and the bundled demos.

- :material-graph: **[Architecture](architecture.md)**

    ---

    Import graph of the package, generated from code.

- :material-shield-check: **[Coverage](coverage.md)**

    ---

    Test coverage report of the package.

- :material-history: **[Changelog](changelog.md)**

    ---

    Released versions and their changes.

</div>

## 📋 Requirements

- Python >= 3.13
- PySide6 >= 6.11, < 7
- A graphical desktop session to display windows

## ⚖️ License

[MIT](https://github.com/neuraaak/ezqt-widgets/blob/main/LICENSE)
