# Choose a widget

Find the `ezqt-widgets` class that matches the interface element you need.

## 🖼️ Gallery

These pictures are captured from the real widgets each time this site is built,
with the theme of the [bundled demos](../examples/index.md). They follow the light
or dark mode of this page. To run a widget with your own options, use the
[example generator](../examples/index.md#build-your-own-example).

--8<-- "includes/widget-gallery.md"

## 🔧 Prerequisites

- `ezqt-widgets` installed — see [Getting started](../getting-started.md).

## 📝 Steps

1. Find your need in the first column of the table below.
2. Note the widget and the signal you will connect to.
3. Import the widget from the top-level package:

    ```python
    from ezqt_widgets import SearchInput
    ```

4. Open the linked reference section for its constructor parameters, properties and methods.

| I need to…                                      | Widget                                                               | Signal to connect       |
| ----------------------------------------------- | -------------------------------------------------------------------- | ----------------------- |
| Let the user pick a date                        | [`DateButton`](../api/reference/button.md#datebutton)                | `dateChanged(QDate)`    |
| Show a button with an icon and text             | [`IconButton`](../api/reference/button.md#iconbutton)                | `clicked()`             |
| Show progress on a button during an operation   | [`LoaderButton`](../api/reference/button.md#loaderbutton)            | `loadingFinished()`     |
| Suggest values while the user types             | [`AutoCompleteInput`](../api/reference/input.md#autocompleteinput)   | `textChanged(str)` (Qt) |
| Ask for a password and show its strength        | [`PasswordInput`](../api/reference/input.md#passwordinput)           | `strengthChanged(int)`  |
| Run a search and keep a history                 | [`SearchInput`](../api/reference/input.md#searchinput)               | `searchSubmitted(str)`  |
| Enter a whole number with − and + buttons       | [`SpinBoxInput`](../api/reference/input.md#spinboxinput)             | `valueChanged(int)`     |
| Pick a file or a folder                         | [`FilePickerInput`](../api/reference/input.md#filepickerinput)       | `fileSelected(str)`     |
| Paste spreadsheet cells as clean text           | [`TabReplaceTextEdit`](../api/reference/input.md#tabreplacetextedit) | `textChanged()` (Qt)    |
| Toggle a filter tag on and off                  | [`ClickableTagLabel`](../api/reference/label.md#clickabletaglabel)   | `stateChanged(bool)`    |
| Show a styled text block or section header      | [`FramedLabel`](../api/reference/label.md#framedlabel)               | `textChanged(str)`      |
| Show an action icon when the mouse is over text | [`HoverLabel`](../api/reference/label.md#hoverlabel)                 | `hoverIconClicked()`    |
| Show a status with a colored LED                | [`IndicatorLabel`](../api/reference/label.md#indicatorlabel)         | `statusChanged(str)`    |
| Switch a setting on or off                      | [`ToggleSwitch`](../api/reference/misc.md#toggleswitch)              | `toggled(bool)`         |
| Choose one option from a short list             | [`OptionSelector`](../api/reference/misc.md#optionselector)          | `valueChanged(str)`     |
| Let the user reorder or remove items            | [`DraggableList`](../api/reference/misc.md#draggablelist)            | `orderChanged(list)`    |
| Show a countdown or a repeating cycle           | [`CircularTimer`](../api/reference/misc.md#circulartimer)            | `cycleCompleted()`      |
| Show a temporary message at the top of a window | [`NotificationBanner`](../api/reference/misc.md#notificationbanner)  | `dismissed()`           |
| Hide optional settings behind a header          | [`CollapsibleSection`](../api/reference/misc.md#collapsiblesection)  | `expandedChanged(bool)` |
| Show an expand/collapse arrow                   | [`ToggleIcon`](../api/reference/misc.md#toggleicon)                  | `stateChanged(str)`     |
| Use one icon in both light and dark themes      | [`ThemeIcon`](../api/reference/misc.md#themeicon)                    | — (call `setTheme()`)   |
| Open a date picker dialog directly              | [`DatePickerDialog`](../api/reference/button.md#datepickerdialog)    | `accepted()` (Qt)       |
| Display one draggable, removable item           | [`DraggableItem`](../api/reference/misc.md#draggableitem)            | `itemRemoved(str)`      |

Signals marked "(Qt)" come from the PySide6 base class.

## ✅ Result

You know which widget to create and which signal carries the user's action.

## ➡️ Next steps

- [Read values from input widgets](read-input.md)
- [Show progress and notifications](show-feedback.md)
- Try every widget interactively in the [bundled demos](../examples/index.md).
