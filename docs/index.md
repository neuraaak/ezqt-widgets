# EzQt Widgets

[![PyPI version](https://img.shields.io/pypi/v/ezqt-widgets?style=flat&logo=pypi&logoColor=white&cacheSeconds=900)](https://pypi.org/project/ezqt-widgets/)
[![Python versions](https://img.shields.io/pypi/pyversions/ezqt-widgets?style=flat&logo=python&logoColor=white&cacheSeconds=900)](https://pypi.org/project/ezqt-widgets/)
[![PyPI status](https://img.shields.io/pypi/status/ezqt-widgets?style=flat&logo=pypi&logoColor=white&cacheSeconds=900)](https://pypi.org/project/ezqt-widgets/)
[![License](https://img.shields.io/badge/license-MIT-green?style=flat&logo=github&logoColor=white&cacheSeconds=900)](https://github.com/neuraaak/ezqt-widgets/blob/main/LICENSE)
[![CI](https://img.shields.io/github/actions/workflow/status/neuraaak/ezqt-widgets/01-ci.yml?style=flat&label=CI&logo=githubactions&logoColor=white&cacheSeconds=900)](https://github.com/neuraaak/ezqt-widgets/actions/workflows/01-ci.yml)
[![Docs](https://img.shields.io/badge/docs-Github%20Pages-blue?style=flat&logo=materialformkdocs&logoColor=white&cacheSeconds=900)](https://neuraaak.github.io/ezqt-widgets/)
[![uv](https://img.shields.io/badge/package%20manager-uv-DE5FE9?style=flat&logo=uv&logoColor=white&cacheSeconds=900)](https://github.com/astral-sh/uv)
[![linter](https://img.shields.io/badge/linter-ruff-orange?style=flat&logo=ruff&logoColor=white&cacheSeconds=900)](https://github.com/astral-sh/ruff)
[![type checker](https://img.shields.io/badge/type%20checker-ty-orange?style=flat&logo=astral&logoColor=white&cacheSeconds=900)](https://github.com/astral-sh/ty)

**EzQt Widgets** — ready-made, typed PySide6 widgets for desktop applications: date pickers, loading buttons, search and password fields, toggle switches, notification banners and more, all usable like standard Qt widgets.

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

## 🧭 Common tasks

- [Choose a widget](guides/choose-widget.md) for the interface element you need
- [Read values from input widgets](guides/read-input.md) in a form
- [Show progress and notifications](guides/show-feedback.md) during an operation
- [Style widgets with QSS](guides/configuration.md) and [apply a light or dark theme to icons](guides/apply-theme.md)

## 📚 Documentation

| Section                               | What you will find                                                    |
| ------------------------------------- | --------------------------------------------------------------------- |
| [Get started](getting-started.md)     | Install the package and open a first window                           |
| [Guides](guides/index.md)             | One page per task: choosing, reading input, feedback, styling, themes |
| [Concepts](concepts/index.md)         | How the widgets fit into a Qt application, styling and themes         |
| [API reference](api/index.md)         | Every widget's parameters, properties, methods and signals            |
| [CLI reference](cli/index.md)         | The `ezqt-widgets` command: demos, documentation, version             |
| [Troubleshooting](troubleshooting.md) | Symptoms, causes and fixes for common problems                        |
| [FAQ](faq.md)                         | Short answers about versions, Qt, styling and demos                   |
| [Release notes](changelog.md)         | What changed in each version                                          |

Contributing to the project? See the [development guide](guides/development.md).

## 📋 Requirements

- Python >= 3.13
- PySide6 >= 6.11, < 7
- A graphical desktop session to display windows

## ⚖️ License

[MIT](https://github.com/neuraaak/ezqt-widgets/blob/main/LICENSE)
