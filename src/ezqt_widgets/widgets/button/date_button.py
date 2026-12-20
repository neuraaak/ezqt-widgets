# ///////////////////////////////////////////////////////////////
# DATE_BUTTON - Date Selection Button Widget
# Project: ezqt_widgets
# ///////////////////////////////////////////////////////////////

"""
Date button widget module.

Provides a button widget with integrated calendar dialog for date selection
in PySide6 applications.
"""

from __future__ import annotations

# ///////////////////////////////////////////////////////////////
# IMPORTS
# ///////////////////////////////////////////////////////////////
# Standard library imports
import base64
from typing import Any

# Third-party imports
from PySide6.QtCore import QByteArray, QDate, QSize, Qt, Signal
from PySide6.QtGui import QIcon, QMouseEvent, QPainter, QPixmap
from PySide6.QtSvg import QSvgRenderer
from PySide6.QtWidgets import (
    QCalendarWidget,
    QDialog,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSizePolicy,
    QToolButton,
    QVBoxLayout,
)

from ...types import SizeType, WidgetParent

# Local imports
from ..misc.theme_icon import ThemeIcon
from ..shared import SVG_CALENDAR

# ///////////////////////////////////////////////////////////////
# FUNCTIONS
# ///////////////////////////////////////////////////////////////


def _format_date(date: QDate, format_str: str = "dd/MM/yyyy") -> str:
    """Format a QDate object to string.

    Args:
        date: The date to format.
        format_str: Format string (default: "dd/MM/yyyy").

    Returns:
        Formatted date string, or empty string if date is invalid.
    """
    if not date.isValid():
        return ""
    return date.toString(format_str)


def _parse_date(date_str: str, format_str: str = "dd/MM/yyyy") -> QDate:
    """Parse a date string to QDate object.

    Args:
        date_str: The date string to parse.
        format_str: Format string (default: "dd/MM/yyyy").

    Returns:
        Parsed QDate object or invalid QDate if parsing fails.
    """
    return QDate.fromString(date_str, format_str)


def _get_calendar_icon() -> ThemeIcon:
    """Get a default calendar icon built from the shared SVG.

    Returns:
        Calendar ThemeIcon built from SVG_CALENDAR.

    Raises:
        ValueError: If SVG rendering fails or ThemeIcon cannot be created.
    """
    svg_bytes = base64.b64decode(base64.b64encode(SVG_CALENDAR))
    renderer = QSvgRenderer(QByteArray(svg_bytes))
    if not renderer.isValid():
        raise ValueError("SVG_CALENDAR could not be rendered.")

    pixmap = QPixmap(QSize(16, 16))
    pixmap.fill(Qt.GlobalColor.transparent)
    painter = QPainter(pixmap)
    renderer.render(painter)
    painter.end()

    themed_icon = ThemeIcon.from_source(QIcon(pixmap))
    if themed_icon is None:
        raise ValueError(
            "ThemeIcon.from_source returned None for a non-None QIcon source."
        )
    return themed_icon


# ///////////////////////////////////////////////////////////////
# CLASSES
# ///////////////////////////////////////////////////////////////


class DatePickerDialog(QDialog):
    """Dialog for date selection with calendar widget.

    Provides a modal dialog with a calendar widget for selecting dates.
    The dialog emits accepted signal when a date is selected and confirmed.

    Args:
        parent: The parent widget (default: None).
        current_date: The current selected date (default: None).
        min_date: The minimum selectable date (default: None).
        max_date: The maximum selectable date (default: None).

    Example:
        >>> from ezqt_widgets import DatePickerDialog
        >>> from PySide6.QtCore import QDate
        >>> dialog = DatePickerDialog(current_date=QDate.currentDate())
        >>> if dialog.exec():
        ...     date = dialog.selected_date()
        ...     print(date.toString("dd/MM/yyyy"))
    """

    def __init__(
        self,
        parent: WidgetParent = None,
        current_date: QDate | None = None,
        min_date: QDate | None = None,
        max_date: QDate | None = None,
    ) -> None:
        """Initialize the date picker dialog."""
        super().__init__(parent)

        # ///////////////////////////////////////////////////////////////
        # INIT
        # ///////////////////////////////////////////////////////////////

        self._selected_date: QDate | None = current_date
        self._min_date: QDate | None = min_date
        self._max_date: QDate | None = max_date

        # ///////////////////////////////////////////////////////////////
        # SETUP UI
        # ///////////////////////////////////////////////////////////////

        self._setup_ui()

        # Set current date if provided
        if current_date and current_date.isValid():
            self._calendar.setSelectedDate(current_date)

    # ------------------------------------------------
    # PRIVATE METHODS
    # ------------------------------------------------

    def _setup_ui(self) -> None:
        """Setup the user interface."""
        self.setWindowTitle("Select a date")
        self.setModal(True)
        self.setFixedSize(300, 250)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)

        self._calendar = QCalendarWidget(self)
        self._calendar.clicked.connect(self._on_date_selected)

        # Apply date range constraints if provided
        if self._min_date and self._min_date.isValid():
            self._calendar.setMinimumDate(self._min_date)
        if self._max_date and self._max_date.isValid():
            self._calendar.setMaximumDate(self._max_date)

        layout.addWidget(self._calendar)

        button_layout = QHBoxLayout()
        button_layout.setSpacing(10)

        ok_button = QPushButton("OK", self)
        ok_button.clicked.connect(self.accept)
        cancel_button = QPushButton("Cancel", self)
        cancel_button.clicked.connect(self.reject)

        button_layout.addStretch()
        button_layout.addWidget(cancel_button)
        button_layout.addWidget(ok_button)
        layout.addLayout(button_layout)

        self._initial_selection = self._calendar.selectedDate()
        self._calendar.activated.connect(self.accept)

    def accept(self) -> None:
        """Confirm the calendar selection, preserving an untouched empty date."""
        date = self._calendar.selectedDate()
        if self._selected_date is not None or date != self._initial_selection:
            self._selected_date = date
        super().accept()

    def _on_date_selected(self, date: QDate) -> None:
        """Handle date selection from calendar.

        Args:
            date: The selected date from the calendar.
        """
        self._selected_date = date

    # ------------------------------------------------
    # PUBLIC METHODS
    # ------------------------------------------------

    def selectedDate(self) -> QDate | None:
        """Get the selected date.

        Returns:
            The selected date, or None if no date was selected.
        """
        return self._selected_date


class DateButton(QToolButton):
    """Button widget for date selection with integrated calendar.

    Features:
        - Displays current selected date
        - Opens calendar dialog on click
        - Configurable date format
        - Placeholder text when no date selected
        - Calendar icon with customizable appearance
        - Date validation and parsing
        - Optional minimum and maximum date constraints

    Args:
        parent: The parent widget (default: None).
        date: Initial date (QDate, date string, or None for current date).
        date_format: Format for displaying the date (default: "dd/MM/yyyy").
        placeholder: Text to display when no date is selected
            (default: "Select a date").
        show_calendar_icon: Whether to show calendar icon (default: True).
        icon_size: Size of the calendar icon (default: QSize(16, 16)).
        minimum_date: Minimum selectable date (default: None, no constraint).
        maximum_date: Maximum selectable date (default: None, no constraint).
        min_width: Minimum width of the button (default: None, auto-calculated).
        min_height: Minimum height of the button (default: None, auto-calculated).
        *args: Additional arguments passed to QToolButton.
        **kwargs: Additional keyword arguments passed to QToolButton.

    Signals:
        dateChanged(QDate): Emitted when the date changes.
        dateSelected(QDate): Emitted when a date is selected from calendar.

    Example:
        >>> from ezqt_widgets import DateButton
        >>> btn = DateButton(date_format="dd/MM/yyyy", placeholder="Pick a date")
        >>> btn.dateChanged.connect(lambda d: print(d.toString("dd/MM/yyyy")))
        >>> btn.setToday()
        >>> btn.show()
    """

    dateChanged = Signal(QDate)
    dateSelected = Signal(QDate)

    # ///////////////////////////////////////////////////////////////
    # INIT
    # ///////////////////////////////////////////////////////////////

    def __init__(
        self,
        parent: WidgetParent = None,
        date: QDate | str | None = None,
        date_format: str = "dd/MM/yyyy",
        placeholder: str = "Select a date",
        show_calendar_icon: bool = True,
        icon_size: SizeType = QSize(16, 16),
        minimum_date: QDate | None = None,
        maximum_date: QDate | None = None,
        min_width: int | None = None,
        min_height: int | None = None,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        """Initialize the date button."""
        super().__init__(parent, *args, **kwargs)
        self.setProperty("type", "DateButton")

        # Initialize properties
        self._date_format: str = date_format
        self._placeholder: str = placeholder
        self._show_calendar_icon: bool = show_calendar_icon
        self._icon_size: QSize = (
            QSize(*icon_size)
            if isinstance(icon_size, (tuple, list))
            else QSize(icon_size)
        )
        self._minimum_date: QDate | None = minimum_date
        self._maximum_date: QDate | None = maximum_date
        self._min_width: int | None = min_width
        self._min_height: int | None = min_height
        self._current_date: QDate = QDate()
        self._calendar_icon: ThemeIcon = _get_calendar_icon()

        # Setup UI components
        self._date_label = QLabel()
        self._icon_label = QLabel()

        # Configure labels
        self._date_label.setAlignment(
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter
        )
        self._date_label.setStyleSheet("background-color: transparent;")

        # Setup layout
        layout = QHBoxLayout(self)
        layout.setContentsMargins(8, 2, 8, 2)
        layout.setSpacing(8)
        layout.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        layout.addWidget(self._date_label)
        layout.addStretch()  # Push icon to the right
        layout.addWidget(self._icon_label)

        # Configure size policy
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)

        # Set initial values
        if date:
            self.date = date
        else:
            self.date = QDate.currentDate()

        self.show_calendar_icon = show_calendar_icon
        self._update_display()

    # ///////////////////////////////////////////////////////////////
    # PROPERTIES
    # ///////////////////////////////////////////////////////////////

    @property
    def date(self) -> QDate:
        """Get or set the selected date.

        Returns:
            The current selected date.
        """
        return self._current_date

    @date.setter
    def date(self, value: QDate | str | None) -> None:
        """Set the date from QDate, string, or None.

        Dates outside the [minimum_date, maximum_date] range are silently
        rejected (the current date is left unchanged).

        Args:
            value: The date to set (QDate, string, or None).
        """
        if isinstance(value, str):
            new_date = _parse_date(value, self._date_format)
        elif isinstance(value, QDate):
            new_date = value
        elif value is None:
            new_date = QDate()

        # Silently reject dates outside the configured range
        if new_date.isValid():
            if (
                self._minimum_date
                and self._minimum_date.isValid()
                and new_date < self._minimum_date
            ):
                return
            if (
                self._maximum_date
                and self._maximum_date.isValid()
                and new_date > self._maximum_date
            ):
                return

        if new_date != self._current_date:
            self._current_date = new_date
            self._update_display()
            self.dateChanged.emit(self._current_date)

    @property
    def date_string(self) -> str:
        """Get or set the date as formatted string.

        Returns:
            The formatted date string.
        """
        return _format_date(self._current_date, self._date_format)

    @date_string.setter
    def date_string(self, value: str) -> None:
        """Set the date from a formatted string.

        Args:
            value: The formatted date string.
        """
        self.date = value

    @property
    def date_format(self) -> str:
        """Get or set the date format.

        Returns:
            The current date format string.
        """
        return self._date_format

    @date_format.setter
    def date_format(self, value: str) -> None:
        """Set the date format.

        Args:
            value: The new date format string.
        """
        self._date_format = str(value)
        self._update_display()

    @property
    def placeholder(self) -> str:
        """Get or set the placeholder text.

        Returns:
            The current placeholder text.
        """
        return self._placeholder

    @placeholder.setter
    def placeholder(self, value: str) -> None:
        """Set the placeholder text.

        Args:
            value: The new placeholder text.
        """
        self._placeholder = str(value)
        self._update_display()

    @property
    def show_calendar_icon(self) -> bool:
        """Get or set calendar icon visibility.

        Returns:
            True if calendar icon is visible, False otherwise.
        """
        return self._show_calendar_icon

    @show_calendar_icon.setter
    def show_calendar_icon(self, value: bool) -> None:
        """Set calendar icon visibility.

        Args:
            value: Whether to show the calendar icon.
        """
        self._show_calendar_icon = bool(value)
        if self._show_calendar_icon:
            self._icon_label.show()
            self._icon_label.setPixmap(self._calendar_icon.pixmap(self._icon_size))
            self._icon_label.setFixedSize(self._icon_size)
        else:
            self._icon_label.hide()

    @property
    def icon_size(self) -> QSize:
        """Get or set the icon size.

        Returns:
            The current icon size.
        """
        return self._icon_size

    @icon_size.setter
    def icon_size(self, value: QSize | tuple[int, int]) -> None:
        """Set the icon size.

        Args:
            value: The new icon size (QSize or tuple).
        """
        self._icon_size = (
            QSize(*value) if isinstance(value, (tuple, list)) else QSize(value)
        )
        if self._show_calendar_icon:
            self._icon_label.setPixmap(self._calendar_icon.pixmap(self._icon_size))
            self._icon_label.setFixedSize(self._icon_size)

    @property
    def minimum_date(self) -> QDate | None:
        """Get or set the minimum selectable date.

        Returns:
            The minimum date, or None if no constraint is set.
        """
        return self._minimum_date

    @minimum_date.setter
    def minimum_date(self, value: QDate | None) -> None:
        """Set the minimum selectable date.

        Args:
            value: The minimum date, or None to remove the constraint.
        """
        self._minimum_date = value

    @property
    def maximum_date(self) -> QDate | None:
        """Get or set the maximum selectable date.

        Returns:
            The maximum date, or None if no constraint is set.
        """
        return self._maximum_date

    @maximum_date.setter
    def maximum_date(self, value: QDate | None) -> None:
        """Set the maximum selectable date.

        Args:
            value: The maximum date, or None to remove the constraint.
        """
        self._maximum_date = value

    @property
    def min_width(self) -> int | None:
        """Get or set the minimum width of the button.

        Returns:
            The minimum width, or None if not set.
        """
        return self._min_width

    @min_width.setter
    def min_width(self, value: int | None) -> None:
        """Set the minimum width of the button.

        Args:
            value: The minimum width, or None to auto-calculate.
        """
        self._min_width = value
        self.updateGeometry()

    @property
    def min_height(self) -> int | None:
        """Get or set the minimum height of the button.

        Returns:
            The minimum height, or None if not set.
        """
        return self._min_height

    @min_height.setter
    def min_height(self, value: int | None) -> None:
        """Set the minimum height of the button.

        Args:
            value: The minimum height, or None to auto-calculate.
        """
        self._min_height = value
        self.updateGeometry()

    # ------------------------------------------------
    # PRIVATE METHODS
    # ------------------------------------------------

    def _update_display(self) -> None:
        """Update the display text."""
        if self._current_date.isValid():
            display_text = _format_date(self._current_date, self._date_format)
        else:
            display_text = self._placeholder

        self._date_label.setText(display_text)

    # ///////////////////////////////////////////////////////////////
    # PUBLIC METHODS
    # ///////////////////////////////////////////////////////////////

    def clearDate(self) -> None:
        """Clear the selected date."""
        self.date = None

    def setToday(self) -> None:
        """Set the date to today."""
        self.date = QDate.currentDate()

    def openCalendar(self) -> None:
        """Open the calendar dialog."""
        dialog = DatePickerDialog(
            self,
            self._current_date,
            min_date=self._minimum_date,
            max_date=self._maximum_date,
        )
        if dialog.exec() == QDialog.DialogCode.Accepted:
            selected_date = dialog.selectedDate()
            if selected_date and selected_date.isValid():
                self.date = selected_date
                self.dateSelected.emit(selected_date)

    def setTheme(self, theme: str) -> None:
        """Update the calendar icon color for the given theme.

        Can be connected directly to a theme-change signal to keep
        the icon in sync with the application's color scheme.

        Args:
            theme: The new theme (``"dark"`` or ``"light"``).
        """
        self._calendar_icon.setTheme(theme)
        if self._show_calendar_icon:
            self._icon_label.setPixmap(self._calendar_icon.pixmap(self._icon_size))

    # ///////////////////////////////////////////////////////////////
    # EVENT HANDLERS
    # ///////////////////////////////////////////////////////////////

    def mousePressEvent(self, event: QMouseEvent) -> None:
        """Handle mouse press events.

        The left-button press opens the calendar dialog directly. The
        ``clicked`` signal is emitted only after the user confirms a date
        (inside ``openCalendar``), not unconditionally on press.

        Args:
            event: The mouse event.
        """
        if event.button() == Qt.MouseButton.LeftButton:
            self.openCalendar()
            event.accept()  # absorb — do not forward to QToolButton
        else:
            super().mousePressEvent(event)

    # ///////////////////////////////////////////////////////////////
    # OVERRIDE METHODS
    # ///////////////////////////////////////////////////////////////

    def sizeHint(self) -> QSize:
        """Get the recommended size for the button.

        Returns:
            The recommended size.
        """
        return QSize(150, 30)

    def minimumSizeHint(self) -> QSize:
        """Get the minimum size hint for the button.

        Returns:
            The minimum size hint.
        """
        base_size = super().minimumSizeHint()

        text_width = self._date_label.fontMetrics().horizontalAdvance(
            self.date_string if self._current_date.isValid() else self._placeholder
        )

        icon_width = self._icon_size.width() if self._show_calendar_icon else 0

        total_width = text_width + icon_width + 16 + 8  # margins + spacing

        min_width = self._min_width if self._min_width is not None else total_width
        min_height = (
            self._min_height
            if self._min_height is not None
            else max(base_size.height(), 30)
        )

        return QSize(max(min_width, total_width), min_height)

    # ///////////////////////////////////////////////////////////////
    # STYLE METHODS
    # ///////////////////////////////////////////////////////////////

    def refreshStyle(self) -> None:
        """Refresh the widget's style.

        Useful after dynamic stylesheet changes.
        """
        self.style().unpolish(self)
        self.style().polish(self)
        self.update()


# ///////////////////////////////////////////////////////////////
# PUBLIC API
# ///////////////////////////////////////////////////////////////

__all__ = ["DateButton", "DatePickerDialog"]
