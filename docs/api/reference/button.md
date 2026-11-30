# Button widgets

Specialized button widgets for date selection, icon display, and loading state management.

---

## DateButton

A `QToolButton` that displays the currently selected date and opens a calendar dialog when clicked.

::: ezqt_widgets.widgets.button.date_button.DateButton
    options:
      members_order: source

---

## DatePickerDialog

A `QDialog` containing a `QCalendarWidget` for date selection. Used internally by `DateButton` and available as a standalone dialog.

::: ezqt_widgets.widgets.button.date_button.DatePickerDialog
    options:
      members_order: source

---

## IconButton

A `QToolButton` that displays an icon from any supported source with an optional text label.

::: ezqt_widgets.widgets.button.icon_button.IconButton
    options:
      members_order: source

---

## LoaderButton

A `QToolButton` that transitions between a normal state, a loading state, a success state, and an error state.

::: ezqt_widgets.widgets.button.loader_button.LoaderButton
    options:
      members_order: source
