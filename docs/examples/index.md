# Examples

Write a first window around a widget, or open the demonstrations shipped with `ezqt-widgets`.

## 🧩 Build your own example

Pick what you need and adjust the options, then copy the code and run it. The
defaults are the ones of the widgets, so the code only shows what you change.

--8<-- "includes/example-generator.md"

## 🎬 Explore the bundled demos

Open the interactive demonstrations to try each widget category before writing code.

### 🔧 Prerequisites

- `ezqt-widgets` installed — see [Getting started](../getting-started.md). The demos and their theme files are included in the package.
- A graphical desktop session.

### 📝 Steps

1. List the available demonstrations:

    ```bash
    ezqt-widgets demo list
    ```

2. Open the launcher, which lets you start any category from one window:

    ```bash
    ezqt-widgets demo run --all
    ```

3. Or open one category directly:

    ```bash
    ezqt-widgets demo run --buttons
    ezqt-widgets demo run --inputs
    ezqt-widgets demo run --labels
    ezqt-widgets demo run --misc
    ```

4. Close the demo window to return to the shell.

Each run takes one category. All options are listed in the [CLI reference](../cli/index.md).

| Category    | Widgets shown                                                                    |
| ----------- | -------------------------------------------------------------------------------- |
| `--buttons` | `DateButton`, `IconButton`, `LoaderButton`                                       |
| `--inputs`  | `AutoCompleteInput`, `SearchInput`, `TabReplaceTextEdit`                         |
| `--labels`  | `ClickableTagLabel`, `FramedLabel`, `HoverLabel`, `IndicatorLabel`               |
| `--misc`    | `CircularTimer`, `DraggableList`, `OptionSelector`, `ToggleIcon`, `ToggleSwitch` |

The demos do not cover `PasswordInput`, `FilePickerInput`, `SpinBoxInput`, `NotificationBanner` or `CollapsibleSection`. Their usage appears in the guides below and in the [API reference](../api/index.md).

### ✅ Result

A themed window shows the widgets of the chosen category, ready to click, type into and drag.

If no window opens, see [Troubleshooting › Qt cannot load the platform plugin](../troubleshooting.md#qt-cannot-load-the-platform-plugin) or [`demo run` reports "Invalid value"](../troubleshooting.md#ezqt-widgets-demo-run-reports-invalid-value).

## ➡️ Next steps

- [Choose a widget](../guides/choose-widget.md)
- [Read values from input widgets](../guides/read-input.md)
- [Show progress and notifications](../guides/show-feedback.md)
