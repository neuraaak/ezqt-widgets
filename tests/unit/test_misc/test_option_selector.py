# ///////////////////////////////////////////////////////////////
# TEST_OPTION_SELECTOR - OptionSelector Widget Tests
# Project: ezqt_widgets
# ///////////////////////////////////////////////////////////////

"""
Unit tests for OptionSelector widget.

Tests for the option selector widget with animated selector.
"""

from __future__ import annotations

# ///////////////////////////////////////////////////////////////
# IMPORTS
# ///////////////////////////////////////////////////////////////
# Third-party imports
import pytest

# Local imports
from ezqt_widgets.widgets.misc.option_selector import OptionSelector

pytestmark = pytest.mark.unit

# ///////////////////////////////////////////////////////////////
# TEST CLASSES
# ///////////////////////////////////////////////////////////////


class TestOptionSelector:
    """Test cases for OptionSelector widget."""

    def test_should_have_default_properties_when_created(
        self, qt_widget_cleanup
    ) -> None:
        """Test OptionSelector creation with default parameters."""
        items = ["Option 1", "Option 2", "Option 3"]
        selector = OptionSelector(items)

        assert selector.value == "Option 1"  # Default selection
        assert selector.value_id == 0
        assert selector.options == items
        assert selector.default_id == 0
        assert selector.orientation == "horizontal"
        assert selector.animation_duration == 300

    def test_should_use_custom_options_when_created_with_parameters(
        self, qt_widget_cleanup
    ) -> None:
        """Test OptionSelector creation with custom parameters."""
        items = ["A", "B", "C", "D"]
        selector = OptionSelector(
            items=items,
            default_id=2,
            orientation="vertical",
            animation_duration=500,
        )

        assert selector.value == "C"  # Index 2
        assert selector.value_id == 2
        assert selector.options == items
        assert selector.default_id == 2
        assert selector.orientation == "vertical"
        assert selector.animation_duration == 500

    def test_should_add_option_when_add_option_is_called(
        self, qt_widget_cleanup
    ) -> None:
        """Test adding options to the selector."""
        items = ["Option 1", "Option 2"]
        selector = OptionSelector(items)

        # Add a new option
        selector.addOption(2, "Option 3")

        assert len(selector.options) == 3
        assert "Option 3" in selector.options

    def test_should_set_selection_by_id_when_set_value_id_is_called(
        self, qt_widget_cleanup
    ) -> None:
        """Test setting value by ID."""
        items = ["Option 1", "Option 2", "Option 3"]
        selector = OptionSelector(items)

        selector.value_id = 2
        assert selector.value == "Option 3"
        assert selector.value_id == 2

    def test_should_set_selection_by_value_when_set_value_is_called(
        self, qt_widget_cleanup
    ) -> None:
        """Test setting value by text."""
        items = ["Option 1", "Option 2", "Option 3"]
        selector = OptionSelector(items)

        selector.value = "Option 2"
        assert selector.value == "Option 2"
        assert selector.value_id == 1

    def test_should_emit_changed_signal_when_selection_changes(
        self, qt_widget_cleanup
    ) -> None:
        """Test option selector signals."""
        items = ["Option 1", "Option 2"]
        selector = OptionSelector(items)

        clicked_called = False
        value_changed_called = False
        value_id_changed_called = False

        def on_clicked() -> None:
            nonlocal clicked_called
            clicked_called = True

        def on_value_changed(_value: str) -> None:
            nonlocal value_changed_called
            value_changed_called = True

        def on_value_id_changed(_value_id: int) -> None:
            nonlocal value_id_changed_called
            value_id_changed_called = True

        selector.clicked.connect(on_clicked)
        selector.valueChanged.connect(on_value_changed)
        selector.valueIdChanged.connect(on_value_id_changed)

        # Change value
        selector.value = "Option 2"
        assert value_changed_called
        assert value_id_changed_called

    def test_should_update_properties_when_setters_are_called(
        self, qt_widget_cleanup
    ) -> None:
        """Test option selector properties."""
        items = ["Option 1", "Option 2"]
        selector = OptionSelector(items)

        # Test default_id setter
        selector.default_id = 1
        assert selector.default_id == 1

        # Test orientation setter
        selector.orientation = "vertical"
        assert selector.orientation == "vertical"

        # Test min_width setter
        selector.min_width = 200
        assert selector.min_width == 200

        # Test min_height setter
        selector.min_height = 100
        assert selector.min_height == 100

        # Test animation_duration setter
        selector.animation_duration = 400
        assert selector.animation_duration == 400

    def test_should_toggle_option_selection_when_toggle_is_called(
        self, qt_widget_cleanup
    ) -> None:
        """Test toggling selection."""
        items = ["Option 1", "Option 2", "Option 3"]
        selector = OptionSelector(items)

        # Toggle to option 2
        selector.toggleSelection(1)
        assert selector.value_id == 1
        assert selector.value == "Option 2"

    def test_should_return_selected_option_when_selected_option_is_queried(
        self, qt_widget_cleanup
    ) -> None:
        """Test getting the selected option widget."""
        items = ["Option 1", "Option 2"]
        selector = OptionSelector(items)

        selected_option = selector.selected_option
        assert selected_option is not None
        # FramedLabel.text is a property, not a method
        assert selected_option.text == "Option 1"

    def test_should_return_valid_size_hints_when_queried(
        self, qt_widget_cleanup
    ) -> None:
        """Test size hint methods."""
        items = ["Option 1", "Option 2"]
        selector = OptionSelector(items)

        size_hint = selector.sizeHint()
        assert size_hint.width() > 0
        assert size_hint.height() > 0

        min_size_hint = selector.minimumSizeHint()
        assert min_size_hint.width() > 0
        assert min_size_hint.height() > 0


@pytest.mark.usefixtures("qt_widget_cleanup")
def test_reorient_populated_selector() -> None:
    selector = OptionSelector(["a", "b"])
    selector.show()
    selector.toggleSelection(1)
    selector.orientation = "vertical"
    assert selector.value_id == 1
    assert selector._selector.geometry() == selector._selector_geometry_for_option(
        selector._options[1]
    )
    selector.addOption(2, "c")
    for index, option in selector._options.items():
        assert selector._grid.itemAtPosition(index, 0).widget() is option
    selector.close()
