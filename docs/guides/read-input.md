# Read values from input widgets

Build a small form, react while the user edits it, and read every value when they submit.

## 🔧 Prerequisites

- `ezqt-widgets` installed — see [Getting started](../getting-started.md).
- A graphical desktop session to display the window.

## 📝 Steps

1. Create the `QApplication`, then the input widgets inside a window.
2. Connect the signals you want to react to while the user edits the form.
3. Read the current values from the widget properties when the user submits.
4. Show the window and start the event loop.

```python
from PySide6.QtWidgets import QApplication, QFormLayout, QWidget

from ezqt_widgets import (
    AutoCompleteInput,
    DateButton,
    IconButton,
    OptionSelector,
    SpinBoxInput,
    ToggleSwitch,
)

app = QApplication([])  # (1)

window = QWidget()
form = QFormLayout(window)

language = AutoCompleteInput(suggestions=["Python", "Rust", "Go", "TypeScript"])
team_size = SpinBoxInput(value=3, minimum=1, maximum=50, suffix=" people")
start_date = DateButton(placeholder="Pick a start date")
plan = OptionSelector(items=["Free", "Pro", "Team"], default_id=0)
notify = ToggleSwitch(checked=True)
submit = IconButton(text="Save")

form.addRow("Language", language)
form.addRow("Team size", team_size)
form.addRow("Start date", start_date)
form.addRow("Plan", plan)
form.addRow("Email me", notify)
form.addRow(submit)

# React while the user edits the form
team_size.valueChanged.connect(lambda size: print(f"Team size: {size}"))
plan.valueChanged.connect(lambda name: print(f"Plan: {name}"))
notify.toggled.connect(lambda on: print(f"Notifications: {on}"))


def save() -> None:
    # Read the current values when the user submits
    print(
        {
            "language": language.text(),  # (2)
            "team_size": team_size.value,
            "start_date": start_date.date_string,  # (3)
            "plan": plan.value,
            "notify": notify.checked,
        }
    )


submit.clicked.connect(save)

window.setWindowTitle("Project settings")
window.show()
app.exec()
```

1. Create the `QApplication` before any widget.
2. `AutoCompleteInput` is a `QLineEdit`, so its text comes from the Qt method `text()`.
3. `date_string` is the date formatted with `date_format` (`dd/MM/yyyy` by default). Use `date` for the `QDate` object. Without a `date` argument, the button starts on today's date.

## ✅ Result

A window shows the form. Changing the team size, the plan or the switch prints the new value immediately; selecting **Save** prints all values as one dictionary.

If the window does not open, see [Troubleshooting](../troubleshooting.md#the-script-exits-without-showing-a-window).

## ➡️ Next steps

- [Show progress and notifications](show-feedback.md) after the user selects **Save**.
- Look up every property and signal in the [Input reference](../api/reference/input.md).
