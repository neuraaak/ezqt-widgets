# Widgets in a Qt application

Every `ezqt-widgets` class is an ordinary PySide6 widget. It follows the same rules as `QPushButton` or `QLineEdit`, and those rules explain most of what you see when you use it.

## 🧩 The application and its event loop

A Qt program has exactly one `QApplication`. It must exist before the first widget is created, and nothing is drawn or clicked until `app.exec()` starts the event loop. The loop then delivers mouse and keyboard events, runs timers and animations, and repaints widgets until the last window closes. Animated widgets such as `LoaderButton`, `CircularTimer`, `ToggleSwitch` and `NotificationBanner` rely on that loop: without it they never move.

## 🌳 Parents and lifetime

A widget created with a parent, or added to a layout, belongs to that parent and is destroyed with it. A widget without a parent becomes its own window when shown. Python also deletes an object when its last reference disappears, so a window kept only in a local variable vanishes as soon as the function returns. `NotificationBanner` is the one widget that requires a parent: it draws itself over the top edge of that parent.

## 📡 Signals and properties

Widgets report what the user does through Qt signals, such as `toggled(bool)` on `ToggleSwitch` or `valueChanged(int)` on `SpinBoxInput`. You connect a function to a signal and Qt calls it each time the signal is emitted. Each widget also inherits the signals of its Qt base class: `AutoCompleteInput` is a `QLineEdit`, so it also emits `textChanged(str)`.

Current values are exposed as Python properties with snake_case names, such as `switch.checked` or `selector.value`. Methods that act on the widget use camelCase, like the rest of Qt: `startLoading()`, `addSuggestion()`, `setTheme()`. Setting a property usually emits the matching signal when the value changes.

## 🧵 The GUI thread

Widgets may only be created and changed from the thread that runs the `QApplication`. Long work, such as a download or an export, should run elsewhere, for example in a `QThread` or a thread pool, and report back through a signal. The widget update, such as `LoaderButton.stopLoading()`, then happens on the GUI thread. Blocking the GUI thread freezes every widget, including spinners and timers.

## ➡️ Next steps

- [Read values from input widgets](../guides/read-input.md)
- [Show progress and notifications](../guides/show-feedback.md)
- [Troubleshooting › The script exits without showing a window](../troubleshooting.md#the-script-exits-without-showing-a-window)
