# EzQt-Widgets

[![PyPI version](https://img.shields.io/pypi/v/ezqt-widgets?style=flat&logo=pypi&logoColor=white&cacheSeconds=900)](https://pypi.org/project/ezqt-widgets/)
[![Python versions](https://img.shields.io/pypi/pyversions/ezqt-widgets?style=flat&logo=python&logoColor=white&cacheSeconds=900)](https://pypi.org/project/ezqt-widgets/)
[![PyPI status](https://img.shields.io/pypi/status/ezqt-widgets?style=flat&logo=pypi&logoColor=white&cacheSeconds=900)](https://pypi.org/project/ezqt-widgets/)
[![License](https://img.shields.io/badge/license-MIT-green?style=flat&logo=github&logoColor=white&cacheSeconds=900)](LICENSE)
[![CI](https://img.shields.io/github/actions/workflow/status/neuraaak/ezqt-widgets/01-ci.yml?style=flat&label=CI&logo=githubactions&logoColor=white&cacheSeconds=900)](https://github.com/neuraaak/ezqt-widgets/actions/workflows/01-ci.yml)
[![Docs](https://img.shields.io/badge/docs-Github%20Pages-blue?style=flat&logo=materialformkdocs&logoColor=white&cacheSeconds=900)](https://neuraaak.github.io/ezqt-widgets/)
[![uv](https://img.shields.io/badge/package%20manager-uv-DE5FE9?style=flat&logo=uv&logoColor=white&cacheSeconds=900)](https://github.com/astral-sh/uv)
[![linter](https://img.shields.io/badge/linter-ruff-orange?style=flat&logo=ruff&logoColor=white&cacheSeconds=900)](https://github.com/astral-sh/ruff)
[![type checker](https://img.shields.io/badge/type%20checker-ty-orange?style=flat&logo=astral&logoColor=white&cacheSeconds=900)](https://github.com/astral-sh/ty)

![EzQt-Widgets Logo](docs/assets/logo-min.png)

**EzQt-Widgets** provides ready-made, typed **PySide6** widgets for desktop applications: date pickers, loading buttons, search and password fields, toggle switches, notification banners and more, all usable like standard Qt widgets.

## 📦 Installation

Requires Python 3.13 or newer; Python 3.13 and 3.14 are tested.

```bash
uv add ezqt-widgets
```

Or with pip:

```bash
pip install ezqt-widgets
```

Or from source:

```bash
git clone https://github.com/neuraaak/ezqt-widgets.git
cd ezqt-widgets && uv sync --group dev
```

## 🚀 Quick Start

```python
from ezqt_widgets import DateButton, IconButton, ToggleSwitch, AutoCompleteInput
from PySide6.QtWidgets import QApplication, QVBoxLayout, QWidget

app = QApplication([])
window = QWidget()
layout = QVBoxLayout()

# Create widgets
date_button = DateButton(placeholder="Select a date")
icon_button = IconButton(icon="path/to/icon.png", text="Click me")
toggle = ToggleSwitch(checked=True)
auto_input = AutoCompleteInput(suggestions=["Option 1", "Option 2", "Option 3"])

# Connect signals
date_button.dateChanged.connect(lambda date: print(f"Date: {date}"))
icon_button.clicked.connect(lambda: print("Button clicked"))
toggle.toggled.connect(lambda checked: print(f"Toggle: {checked}"))

# Add to layout
layout.addWidget(date_button)
layout.addWidget(icon_button)
layout.addWidget(toggle)
layout.addWidget(auto_input)

window.setLayout(layout)
window.show()
app.exec()
```

## 🎯 Key Features

- **✅ Standard PySide6 Widgets**: Every class works in Qt layouts, signals and slots
- **✅ Typed API**: Type hints and a `py.typed` marker for IDEs and type checkers
- **✅ QSS Styling**: Class selectors for application stylesheets, with documented limits
- **✅ Light and Dark Icons**: One `setTheme()` call recolors a widget's icons
- **✅ Animated Feedback**: Loading states, sliding toggles, banners and collapsible sections
- **✅ Interactive Demos**: `ezqt-widgets demo run --all` opens every widget category

## 📚 Documentation

Full documentation is available online: **[neuraaak.github.io/ezqt-widgets](https://neuraaak.github.io/ezqt-widgets/)**

- **[📖 Getting Started](https://neuraaak.github.io/ezqt-widgets/getting-started/)** – Installation and first steps
- **[🧭 Guides](https://neuraaak.github.io/ezqt-widgets/guides/)** – Choose a widget, read input, show feedback, style and theme
- **[🎯 API Reference](https://neuraaak.github.io/ezqt-widgets/api/)** – Parameters, properties, methods and signals of every widget
- **[🎨 QSS Style Reference](https://neuraaak.github.io/ezqt-widgets/guides/style-guide/)** – Selectors and styling limits per widget
- **[💡 Demos](https://neuraaak.github.io/ezqt-widgets/examples/)** – Explore the bundled demonstrations
- **[🖥️ CLI](https://neuraaak.github.io/ezqt-widgets/cli/)** – Command-line reference
- **[🩺 Troubleshooting](https://neuraaak.github.io/ezqt-widgets/troubleshooting/)** and **[❓ FAQ](https://neuraaak.github.io/ezqt-widgets/faq/)** – Fixes and short answers
- **[🧪 Testing](https://neuraaak.github.io/ezqt-widgets/guides/testing/)** – Test suite documentation
- **[🔧 Development](https://neuraaak.github.io/ezqt-widgets/guides/development/)** – Environment setup and contribution

## 🧪 Testing

The test suite covers widgets, CLI contracts and development tooling on Python 3.13 and 3.14.

```bash
# Install dev dependencies
uv sync --group dev

# Run all tests
uv run poe test

# Run specific test types
uv run poe test-unit

# With coverage
uv run poe test-ci

# Full quality gate
uv run poe check
```

See the **[Testing Guide](https://neuraaak.github.io/ezqt-widgets/guides/testing/)** for complete details.

## 🛠️ Development Setup

For contributors and developers:

```bash
# Clone and install in development mode
git clone https://github.com/neuraaak/ezqt-widgets.git
cd ezqt-widgets
uv sync --group dev

# Install pre-commit hooks
uv run pre-commit install

# Verify CLI installation
uv run ezqt-widgets --version
```

See the **[Development Guide](https://neuraaak.github.io/ezqt-widgets/guides/development/)** for detailed setup instructions.

## 🎨 Available Widgets

### 🎛️ Button Widgets (4)

| Widget               | Description                                 |
| -------------------- | ------------------------------------------- |
| **DateButton**       | Date picker button with integrated calendar |
| **DatePickerDialog** | Modal calendar dialog for date selection    |
| **IconButton**       | Button with icon support and optional text  |
| **LoaderButton**     | Button with integrated loading animation    |

### ⌨️ Input Widgets (6)

| Widget                 | Description                                              |
| ---------------------- | -------------------------------------------------------- |
| **AutoCompleteInput**  | Text field with autocompletion                           |
| **FilePickerInput**    | Field with folder button opening a file/directory dialog |
| **PasswordInput**      | Password field with strength bar and visibility toggle   |
| **SearchInput**        | Search field with history management                     |
| **SpinBoxInput**       | Numeric spin box with − and + buttons                    |
| **TabReplaceTextEdit** | Text editor with tab replacement                         |

### 🏷️ Label Widgets (4)

| Widget                | Description                       |
| --------------------- | --------------------------------- |
| **ClickableTagLabel** | Clickable tag with toggle state   |
| **FramedLabel**       | Framed label for advanced styling |
| **HoverLabel**        | Label with hover icon display     |
| **IndicatorLabel**    | Status indicator with colored LED |

### 🔧 Miscellaneous Widgets (9)

| Widget                 | Description                                                       |
| ---------------------- | ----------------------------------------------------------------- |
| **CircularTimer**      | Animated circular timer                                           |
| **CollapsibleSection** | Accordion-style section with expand/collapse animation            |
| **DraggableItem**      | Draggable list item component                                     |
| **DraggableList**      | List with draggable and reorderable items                         |
| **NotificationBanner** | Animated slide-down banner with INFO/WARNING/ERROR/SUCCESS levels |
| **OptionSelector**     | Option selector with animated selector                            |
| **ThemeIcon**          | QIcon that adapts color to the active dark/light theme            |
| **ToggleIcon**         | Toggleable icon (open/closed states)                              |
| **ToggleSwitch**       | Modern toggle switch with animation                               |

## 📦 Dependencies

- **PySide6>=6.11,<7** – Qt for Python framework
- **ezplog>=2.5.0,<3** – Logging framework and CLI dependencies
- **typer>=0.29.3,<0.30** – Typed command-line interface
- **rich>=14.0,<16** – Terminal formatting and output
- **PyYAML>=6.0.2,<7** – YAML configuration support

## 🔧 Quick API Reference

```python
from ezqt_widgets import (
    # Button widgets
    DateButton, DatePickerDialog, IconButton, LoaderButton,
    # Input widgets
    AutoCompleteInput, FilePickerInput, PasswordInput,
    SearchInput, SpinBoxInput, TabReplaceTextEdit,
    # Label widgets
    ClickableTagLabel, FramedLabel, HoverLabel, IndicatorLabel,
    # Misc widgets
    CircularTimer, CollapsibleSection, DraggableItem, DraggableList,
    NotificationBanner, OptionSelector, ThemeIcon, ToggleIcon, ToggleSwitch,
)

# Button examples
date_btn = DateButton(placeholder="Select date")
icon_btn = IconButton(icon="path/to/icon.png", text="Click")
loader_btn = LoaderButton(loading_text="Loading...")

# Input examples
auto_input = AutoCompleteInput(suggestions=["A", "B", "C"])
search_input = SearchInput(max_history=20)
spin_box = SpinBoxInput(minimum=0, maximum=100, value=50)

# Misc examples
timer = CircularTimer(duration=5000, loop=True)
switch = ToggleSwitch(checked=True)
selector = OptionSelector(items=["Small", "Medium", "Large"])
```

## 📄 License

MIT License – See [LICENSE](LICENSE) file for details.

## 🔗 Links

- **Repository**: [https://github.com/neuraaak/ezqt-widgets](https://github.com/neuraaak/ezqt-widgets)
- **Issues**: [GitHub Issues](https://github.com/neuraaak/ezqt-widgets/issues)
- **Documentation**: [neuraaak.github.io/ezqt-widgets](https://neuraaak.github.io/ezqt-widgets/)
- **PyPI**: [pypi.org/project/ezqt-widgets](https://pypi.org/project/ezqt-widgets/)
- **Release notes**: [neuraaak.github.io/ezqt-widgets/changelog](https://neuraaak.github.io/ezqt-widgets/changelog/)

---

**EzQt-Widgets** – Modern, typed, and beautiful Qt widgets for Python. 🎨
