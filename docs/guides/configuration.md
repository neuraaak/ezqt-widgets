# How to style widgets with QSS

Apply custom Qt Style Sheet (QSS) rules to `ezqt-widgets` widgets.

## 🔧 Prerequisites

- `ezqt-widgets` installed:

    === "uv"

        ```bash
        uv add ezqt-widgets
        ```

    === "pip"

        ```bash
        pip install ezqt-widgets
        ```

- Basic familiarity with [Qt Style Sheets](https://doc.qt.io/qt-6/stylesheet.html)

## 📝 Steps

1. Apply a global stylesheet to the `QApplication` instance.

   ```python
   from PySide6.QtWidgets import QApplication
   from ezqt_widgets import SearchInput

   app = QApplication([])
   app.setStyleSheet("""
       SearchInput {
           background-color: #2d2d2d;
           border: 1px solid #444444;
           border-radius: 4px;
       }
       SearchInput:focus {
           border: 1px solid #0078d4;
       }
   """)

   widget = SearchInput()
   widget.show()
   app.exec()
   ```

2. Call `refreshStyle()` after changing a widget's stylesheet at runtime to force a re-paint.

   ```python
   widget.setStyleSheet("border: 2px solid #ff0000;")
   widget.refreshStyle()
   ```

## 🗂️ QSS selectors per widget category

| Widget class         | QSS selector         |
| -------------------- | -------------------- |
| `AutoCompleteInput`  | `AutoCompleteInput`  |
| `SearchInput`        | `SearchInput`        |
| `PasswordInput`      | `PasswordInput`      |
| `TabReplaceTextEdit` | `TabReplaceTextEdit` |
| `FilePickerInput`    | `FilePickerInput`    |
| `SpinBoxInput`       | `SpinBoxInput`       |
| `ClickableTagLabel`  | `ClickableTagLabel`  |
| `FramedLabel`        | `FramedLabel`        |
| `HoverLabel`         | `HoverLabel`         |
| `IndicatorLabel`     | `IndicatorLabel`     |
| `DateButton`         | `DateButton`         |
| `IconButton`         | `IconButton`         |
| `LoaderButton`       | `LoaderButton`       |

For complete per-widget CSS examples, see the [QSS style reference](style-guide.md).

!!! warning "What QSS does not change"
    Painted colors (`CircularTimer`, `ToggleSwitch`), icon colors, and the rules some
    widgets set on themselves are not controlled by your stylesheet. See
    [Styling limits](style-guide.md#styling-limits) and, for icons,
    [Apply a light or dark theme to icons](apply-theme.md).

## ✅ Result

Your widgets now render with the custom stylesheet applied.

If a rule has no visible effect, see
[Troubleshooting › A QSS rule has no effect](../troubleshooting.md#a-qss-rule-has-no-effect).

## ➡️ Next steps

- [QSS style reference](style-guide.md)
- [Styling and themes](../concepts/styling.md)
- [API reference](../api/index.md)
