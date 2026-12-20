# ///////////////////////////////////////////////////////////////
# TEST_TOGGLE_ICON - ToggleIcon Widget Tests
# Project: ezqt_widgets
# ///////////////////////////////////////////////////////////////

"""
Unit tests for ToggleIcon widget.

Tests for the label widget with toggleable icons.
"""

from __future__ import annotations

# ///////////////////////////////////////////////////////////////
# IMPORTS
# ///////////////////////////////////////////////////////////////
# Third-party imports
import pytest
from PySide6.QtGui import QColor

# Local imports
from ezqt_widgets.widgets.misc.toggle_icon import ToggleIcon

pytestmark = pytest.mark.unit

# ///////////////////////////////////////////////////////////////
# TEST CLASSES
# ///////////////////////////////////////////////////////////////


class TestToggleIcon:
    """Test cases for ToggleIcon widget."""

    def test_should_have_default_properties_when_created(self, qt_application) -> None:
        """Test ToggleIcon creation with default parameters."""
        icon = ToggleIcon()

        assert icon.state == "closed"  # Default state
        assert icon.icon_size == 16
        assert icon.icon_color == QColor(255, 255, 255, 128)  # White with 0.5 opacity
        assert icon.min_width is None
        assert icon.min_height is None

    def test_should_use_custom_icons_and_state_when_created_with_parameters(
        self, qt_application
    ) -> None:
        """Test ToggleIcon creation with custom parameters."""
        icon = ToggleIcon(
            opened_icon="path/to/opened.png",
            closed_icon="path/to/closed.png",
            icon_size=24,
            icon_color="#ff0000",
            initial_state="opened",
            min_width=50,
            min_height=30,
        )

        assert icon.state == "opened"
        assert icon.icon_size == 24
        assert icon.icon_color == QColor("#ff0000")
        assert icon.min_width == 50
        assert icon.min_height == 30

    def test_should_store_icons_when_set_icons_is_called(self, qt_application) -> None:
        """Test setting icons."""
        icon = ToggleIcon()

        # Set opened icon
        icon.opened_icon = "path/to/new_opened.png"
        assert icon.opened_icon is not None

        # Set closed icon
        icon.closed_icon = "path/to/new_closed.png"
        assert icon.closed_icon is not None

    def test_should_switch_icon_when_toggle_is_called(self, qt_application) -> None:
        """Test toggling the icon state."""
        icon = ToggleIcon(initial_state="closed")

        # Toggle from closed to opened
        icon.toggleState()
        assert icon.state == "opened"

        # Toggle from opened to closed
        icon.toggleState()
        assert icon.state == "closed"

    def test_should_set_active_icon_when_set_state_is_called_with_true(
        self, qt_application
    ) -> None:
        """Test setting state directly."""
        icon = ToggleIcon()

        # Set to opened
        icon.state = "opened"
        assert icon.state == "opened"
        assert icon.isOpened()

        # Set to closed
        icon.state = "closed"
        assert icon.state == "closed"
        assert icon.isClosed()

    def test_should_report_correct_state_when_state_query_methods_are_called(
        self, qt_application
    ) -> None:
        """Test state checking methods."""
        icon = ToggleIcon(initial_state="closed")

        assert icon.isClosed()
        assert not icon.isOpened()

        icon.state = "opened"
        assert icon.isOpened()
        assert not icon.isClosed()

    def test_should_emit_toggled_signal_when_state_changes(
        self, qt_application
    ) -> None:
        """Test toggle icon signals."""
        icon = ToggleIcon()

        state_changed_called = False
        clicked_called = False

        def on_state_changed(_state: str) -> None:
            nonlocal state_changed_called
            state_changed_called = True

        def on_clicked() -> None:
            nonlocal clicked_called
            clicked_called = True

        icon.stateChanged.connect(on_state_changed)
        icon.clicked.connect(on_clicked)

        # Change state
        icon.state = "opened"
        assert state_changed_called

    def test_should_update_icon_size_when_set_icon_size_is_called(
        self, qt_application
    ) -> None:
        """Test setting icon size."""
        icon = ToggleIcon()

        icon.icon_size = 32
        assert icon.icon_size == 32

    def test_should_update_icon_color_when_set_icon_color_is_called(
        self, qt_application
    ) -> None:
        """Test setting icon color."""
        icon = ToggleIcon()

        icon.icon_color = "#00ff00"
        assert icon.icon_color == QColor("#00ff00")

    def test_should_set_minimum_size_when_set_min_size_is_called(
        self, qt_application
    ) -> None:
        """Test setting minimum size."""
        icon = ToggleIcon()

        icon.min_width = 100
        icon.min_height = 50

        assert icon.min_width == 100
        assert icon.min_height == 50

    def test_should_return_valid_size_hints_when_queried(self, qt_application) -> None:
        """Test size hint methods."""
        icon = ToggleIcon()

        min_size_hint = icon.minimumSizeHint()
        assert min_size_hint.width() > 0
        assert min_size_hint.height() > 0

    def test_should_update_state_correctly_when_set_active_or_set_inactive_is_called(
        self, qt_application
    ) -> None:
        """Test set state methods."""
        icon = ToggleIcon(initial_state="closed")

        # Set to opened
        icon.setStateOpened()
        assert icon.state == "opened"

        # Set to closed
        icon.setStateClosed()
        assert icon.state == "closed"


@pytest.mark.usefixtures("qt_widget_cleanup")
def test_remote_icons_load_independently() -> None:
    from unittest.mock import patch

    from PySide6.QtGui import QPixmap

    url = "https://example.com/icon.svg"
    data = b'<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16"><circle cx="8" cy="8" r="6"/></svg>'
    with patch(
        "ezqt_widgets.utils._network_utils.UrlFetcher.fetch", autospec=True
    ) as fetch:
        widget = ToggleIcon(opened_icon=url, closed_icon=url)
        assert fetch.call_count == 2
        opened, closed = (call.args[0] for call in fetch.call_args_list)
        assert not widget._use_custom_icons
        closed.fetched.emit(url, data)
        assert widget.closed_icon and widget._use_custom_icons
        previous = widget.closed_icon
        widget.closed_icon = url
        assert widget.closed_icon is previous
        widget.opened_icon = QPixmap(16, 16)
        local = widget.opened_icon
        opened.fetched.emit(url, data)
        assert widget.opened_icon is local
