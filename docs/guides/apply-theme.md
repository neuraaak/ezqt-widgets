# Apply a light or dark theme to icons

Keep widget icons readable when your application switches between a light and a dark theme.

Icons are not styled by QSS. Each icon-bearing widget recolors its icons only when you call its `setTheme()` method. To change backgrounds, borders and text, use a stylesheet as described in [How to style widgets with QSS](configuration.md).

## 🔧 Prerequisites

- `ezqt-widgets` installed — see [Getting started](../getting-started.md).
- One light and one dark stylesheet for your application, if you also restyle the widgets.

## 📝 Steps

1. Create the widgets that show icons. Icons start in the `"dark"` theme: they are white, for dark backgrounds.
2. Keep a list of the widgets and icons that support `setTheme()`.
3. When the theme changes, apply your stylesheet and call `setTheme("light")` or `setTheme("dark")` on each item.

```python
from PySide6.QtWidgets import QApplication, QVBoxLayout, QWidget

from ezqt_widgets import DateButton, IconButton, SearchInput, ThemeIcon, ToggleSwitch
from ezqt_widgets.widgets.shared import SVG_SEARCH

app = QApplication([])

window = QWidget()
layout = QVBoxLayout(window)

search = SearchInput(search_icon=SVG_SEARCH)
date_button = DateButton()
search_button = IconButton(icon=ThemeIcon(SVG_SEARCH), text="Search")
dark_mode = ToggleSwitch(checked=False)

for widget in (search, date_button, search_button, dark_mode):
    layout.addWidget(widget)

themed_widgets = [search, date_button, search_button]

LIGHT_QSS = "QWidget { background-color: #f5f5f5; color: #202020; }"
DARK_QSS = "QWidget { background-color: #1e1e1e; color: #f0f0f0; }"


def apply_theme(dark: bool) -> None:
    theme = "dark" if dark else "light"
    app.setStyleSheet(DARK_QSS if dark else LIGHT_QSS)
    for widget in themed_widgets:
        widget.setTheme(theme)


dark_mode.toggled.connect(apply_theme)
apply_theme(dark_mode.checked)  # (1)

window.show()
app.exec()
```

1. Apply the starting theme once. Without this call, icons stay white on the light background.

Widgets with `setTheme()`: `CollapsibleSection`, `DateButton`, `FilePickerInput`, `HoverLabel`, `IconButton`, `LoaderButton`, `PasswordInput`, `SearchInput` and `ToggleIcon`. A standalone `ThemeIcon` also has `setTheme()`.

To use other colors than white and black, create the icon yourself and pass it to the widget:

```python
from ezqt_widgets import ThemeIcon
from ezqt_widgets.widgets.shared import SVG_SEARCH

icon = ThemeIcon(SVG_SEARCH, theme="light", dark_color="#e0e0e0", light_color="#0078d4")
```

## ✅ Result

Turning the switch on darkens the window and turns the icons white; turning it off lightens the window and turns the icons black.

`ToggleIcon` without custom icons draws its arrow with `icon_color`, and `ToggleSwitch` and `CircularTimer` paint fixed or property-based colors: `setTheme()` and QSS do not change them. See [Styling and themes](../concepts/styling.md).

If icons stay invisible, see [Troubleshooting › Icons are invisible](../troubleshooting.md#icons-are-invisible-on-a-light-background).
