# ///////////////////////////////////////////////////////////////
# ICON_BUTTON - Icon Button Widget
# Project: ezqt_widgets
# ///////////////////////////////////////////////////////////////

"""
Icon button widget module.

Provides an enhanced button widget with icon and optional text support
for PySide6 applications.
"""

from __future__ import annotations

# ///////////////////////////////////////////////////////////////
# IMPORTS
# ///////////////////////////////////////////////////////////////
# Standard library imports
from typing import Any, override

# Third-party imports
from PySide6.QtCore import QSize, Qt, Signal
from PySide6.QtGui import QColor, QIcon, QPainter, QPixmap
from PySide6.QtWidgets import QHBoxLayout, QLabel, QSizePolicy, QToolButton

# Local imports
from ...types import IconSourceExtended, SizeType, WidgetParent
from ...utils._network_utils import UrlFetcher, fetch_url_bytes
from ..misc.theme_icon import ThemeIcon

# ///////////////////////////////////////////////////////////////
# FUNCTIONS
# ///////////////////////////////////////////////////////////////


def _colorize_pixmap(
    pixmap: QPixmap, color: str = "#FFFFFF", opacity: float = 0.5
) -> QPixmap:
    """Recolor a QPixmap with the given color and opacity.

    Args:
        pixmap: The pixmap to recolor.
        color: The color to apply (default: "#FFFFFF").
        opacity: The opacity level (default: 0.5).

    Returns:
        The recolored pixmap.
    """
    result = QPixmap(pixmap.size())
    result.fill(Qt.GlobalColor.transparent)
    painter = QPainter(result)
    painter.setOpacity(opacity)
    painter.drawPixmap(0, 0, pixmap)
    painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceIn)
    painter.fillRect(result.rect(), QColor(color))
    painter.end()
    return result


def _load_icon_from_source(source: IconSourceExtended) -> QIcon | None:
    """Load icon from various sources (ThemeIcon, QIcon, QPixmap, path, URL, etc.).

    Args:
        source: Icon source (ThemeIcon, QIcon, QPixmap, path, resource, URL, or SVG).

    Returns:
        Loaded icon or None if loading failed.
    """
    if source is None:
        return None
    elif isinstance(source, QPixmap):
        return QIcon(source)
    elif isinstance(source, QIcon):
        return source
    elif isinstance(source, bytes):
        from PySide6.QtCore import QByteArray
        from PySide6.QtSvg import QSvgRenderer

        renderer = QSvgRenderer(QByteArray(source))
        if not renderer.isValid():
            return None
        pixmap = QPixmap(QSize(16, 16))
        pixmap.fill(Qt.GlobalColor.transparent)
        painter = QPainter(pixmap)
        renderer.render(painter)
        painter.end()
        return QIcon(pixmap)
    elif isinstance(source, str):
        if source.startswith(("http://", "https://")):
            image_data = fetch_url_bytes(source)
            if not image_data:
                return None

            if source.lower().endswith(".svg"):
                from PySide6.QtCore import QByteArray
                from PySide6.QtSvg import QSvgRenderer

                renderer = QSvgRenderer(QByteArray(image_data))
                pixmap = QPixmap(QSize(16, 16))
                pixmap.fill(Qt.GlobalColor.transparent)
                painter = QPainter(pixmap)
                renderer.render(painter)
                painter.end()
                return QIcon(pixmap)
            else:
                pixmap = QPixmap()
                if not pixmap.loadFromData(image_data):
                    return None
                pixmap = _colorize_pixmap(pixmap, "#FFFFFF", 0.5)
                return QIcon(pixmap)

        elif source.lower().endswith(".svg"):
            try:
                from PySide6.QtCore import QFile
                from PySide6.QtSvg import QSvgRenderer

                file = QFile(source)
                if not file.open(QFile.OpenModeFlag.ReadOnly):
                    raise ValueError(f"Cannot open SVG file: {source}")
                svg_data = file.readAll()
                file.close()
                renderer = QSvgRenderer(svg_data)
                pixmap = QPixmap(QSize(16, 16))
                pixmap.fill(Qt.GlobalColor.transparent)
                painter = QPainter(pixmap)
                renderer.render(painter)
                painter.end()
                return QIcon(pixmap)
            except Exception:
                return None

        else:
            icon = QIcon(source)
            if icon.isNull():
                return None
            return icon
    return None


def _icon_from_url_data(url: str, data: bytes) -> QIcon | None:
    """Build a QIcon from raw URL fetch data.

    Args:
        url: The source URL (used to detect SVG by extension).
        data: Raw bytes fetched from the URL.

    Returns:
        The built QIcon, or None if loading failed.
    """
    if url.lower().endswith(".svg"):
        from PySide6.QtCore import QByteArray
        from PySide6.QtSvg import QSvgRenderer

        renderer = QSvgRenderer(QByteArray(data))
        pixmap = QPixmap(QSize(16, 16))
        pixmap.fill(Qt.GlobalColor.transparent)
        painter = QPainter(pixmap)
        renderer.render(painter)
        painter.end()
        return QIcon(pixmap)

    pixmap = QPixmap()
    if not pixmap.loadFromData(data):
        return None
    pixmap = _colorize_pixmap(pixmap, "#FFFFFF", 0.5)
    return QIcon(pixmap)


# ///////////////////////////////////////////////////////////////
# CLASSES
# ///////////////////////////////////////////////////////////////


class IconButton(QToolButton):
    """Enhanced button widget with icon and optional text support.

    Features:
        - Icon support from various sources (ThemeIcon, QIcon, QPixmap, path, URL, SVG)
        - Optional text display with configurable visibility
        - Customizable icon size and spacing
        - Qt-style icon()/setIcon() and text()/setText() accessors
        - Signals for icon and text changes
        - Hover and click effects

    Args:
        parent: The parent widget (default: None).
        icon: The icon to display (ThemeIcon, QIcon, QPixmap, path, resource, URL, or SVG).
        text: The button text (default: "").
        icon_size: Size of the icon (default: QSize(20, 20)).
        text_visible: Whether the text is initially visible (default: True).
        spacing: Spacing between icon and text in pixels (default: 10).
        min_width: Minimum width of the button (default: None, auto-calculated).
        min_height: Minimum height of the button (default: None, auto-calculated).
        *args: Additional arguments passed to QToolButton.
        **kwargs: Additional keyword arguments passed to QToolButton.

    Signals:
        iconChanged(QIcon): Emitted when the icon changes.
        textChanged(str): Emitted when the text changes.
        iconLoadFailed(str): Emitted when an icon URL fetch fails, with the URL.

    Example:
        >>> from ezqt_widgets import IconButton
        >>> btn = IconButton(icon="path/to/icon.png", text="Open", icon_size=(20, 20))
        >>> btn.iconChanged.connect(lambda icon: print("icon changed"))
        >>> btn.text_visible = False
        >>> btn.show()
    """

    iconChanged = Signal(QIcon)
    textChanged = Signal(str)
    iconLoadFailed = Signal(str)

    # ///////////////////////////////////////////////////////////////
    # INIT
    # ///////////////////////////////////////////////////////////////

    def __init__(
        self,
        parent: WidgetParent = None,
        icon: IconSourceExtended = None,
        text: str = "",
        icon_size: SizeType = QSize(20, 20),
        text_visible: bool = True,
        spacing: int = 10,
        min_width: int | None = None,
        min_height: int | None = None,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        """Initialize the icon button."""
        super().__init__(parent, *args, **kwargs)
        self.setProperty("type", "IconButton")

        # Initialize properties
        self._icon_size: QSize = (
            QSize(*icon_size)
            if isinstance(icon_size, (tuple, list))
            else QSize(icon_size)
        )
        self._text_visible: bool = text_visible
        self._spacing: int = spacing
        self._current_icon: QIcon | None = None
        self._min_width: int | None = min_width
        self._min_height: int | None = min_height
        self._pending_icon_url: str | None = None
        self._url_fetcher: UrlFetcher | None = None

        # Setup UI components
        self._icon_label = QLabel()
        self._text_label = QLabel()

        # Configure text label
        self._text_label.setAlignment(
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter
        )
        self._text_label.setWordWrap(True)
        self._text_label.setStyleSheet("background-color: transparent;")

        # Setup layout
        layout = QHBoxLayout(self)
        layout.setContentsMargins(8, 2, 8, 2)
        layout.setSpacing(spacing)
        layout.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        layout.addWidget(self._icon_label)
        layout.addWidget(self._text_label)

        # Configure size policy
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

        # Set initial values
        if icon:
            self.setIcon(icon)
        if text:
            self.setText(text)
        self.text_visible = text_visible

    # ------------------------------------------------
    # PRIVATE METHODS
    # ------------------------------------------------

    def _start_icon_url_fetch(self, url: str) -> None:
        if self._url_fetcher is None:
            self._url_fetcher = UrlFetcher(self)
            self._url_fetcher.fetched.connect(self._on_icon_url_fetched)
        self._url_fetcher.fetch(url)

    def _on_icon_url_fetched(self, url: str, data: bytes | None) -> None:
        if url != self._pending_icon_url:
            return
        if data is None:
            self.iconLoadFailed.emit(url)
            return

        icon = _icon_from_url_data(url, data)
        if icon is None:
            return

        themed_icon = ThemeIcon.from_source(icon)
        if themed_icon is None:
            raise ValueError(
                "ThemeIcon.from_source returned None for a non-None icon source."
            )
        self._current_icon = themed_icon
        self._icon_label.setPixmap(themed_icon.pixmap(self._icon_size))
        self._icon_label.setFixedSize(self._icon_size)
        self._icon_label.setStyleSheet("background-color: transparent;")
        self.iconChanged.emit(themed_icon)

    # ///////////////////////////////////////////////////////////////
    # PROPERTIES
    # ///////////////////////////////////////////////////////////////

    @override
    def icon(self) -> QIcon:
        """Get the button icon.

        Returns:
            The current icon, or a null ``QIcon`` if no icon is set.
        """
        return self._current_icon if self._current_icon is not None else QIcon()

    @override
    def setIcon(self, icon: IconSourceExtended) -> None:
        """Set the button icon from various sources.

        Args:
            icon: The icon source (ThemeIcon, QIcon, QPixmap, path, URL, or SVG).
        """
        if isinstance(icon, str) and icon.startswith(("http://", "https://")):
            self._pending_icon_url = icon
            self._start_icon_url_fetch(icon)
            return

        loaded = _load_icon_from_source(icon)
        if loaded:
            themed_icon = ThemeIcon.from_source(loaded)
            if themed_icon is None:
                raise ValueError(
                    "ThemeIcon.from_source returned None for a non-None icon source."
                )
            self._current_icon = themed_icon
            self._icon_label.setPixmap(themed_icon.pixmap(self._icon_size))
            self._icon_label.setFixedSize(self._icon_size)
            self._icon_label.setStyleSheet("background-color: transparent;")
            self.iconChanged.emit(themed_icon)

    @override
    def text(self) -> str:
        """Get the button text.

        Returns:
            The current button text.
        """
        return self._text_label.text()

    @override
    def setText(self, text: str) -> None:
        """Set the button text.

        Args:
            text: The new button text.
        """
        if text != self._text_label.text():
            self._text_label.setText(str(text))
            self.textChanged.emit(str(text))

    @property
    def icon_size(self) -> QSize:
        """Get or set the icon size.

        Returns:
            The current icon size.
        """
        return self._icon_size

    @icon_size.setter
    def icon_size(self, value: SizeType) -> None:
        """Set the icon size.

        Args:
            value: The new icon size (QSize or tuple).
        """
        self._icon_size = (
            QSize(*value) if isinstance(value, (tuple, list)) else QSize(value)
        )
        if self._current_icon:
            self._icon_label.setPixmap(self._current_icon.pixmap(self._icon_size))
            self._icon_label.setFixedSize(self._icon_size)

    @property
    def text_visible(self) -> bool:
        """Get or set text visibility.

        Returns:
            True if text is visible, False otherwise.
        """
        return self._text_visible

    @text_visible.setter
    def text_visible(self, value: bool) -> None:
        """Set text visibility.

        Args:
            value: Whether to show the text.
        """
        self._text_visible = bool(value)
        if self._text_visible:
            self._text_label.show()
        else:
            self._text_label.hide()

    @property
    def spacing(self) -> int:
        """Get or set spacing between icon and text.

        Returns:
            The current spacing in pixels.
        """
        return self._spacing

    @spacing.setter
    def spacing(self, value: int) -> None:
        """Set spacing between icon and text.

        Args:
            value: The new spacing in pixels.
        """
        self._spacing = int(value)
        layout = self.layout()
        if layout:
            layout.setSpacing(self._spacing)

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

    # ///////////////////////////////////////////////////////////////
    # PUBLIC METHODS
    # ///////////////////////////////////////////////////////////////

    def setTheme(self, theme: str) -> None:
        """Update the icon color for the given theme.

        Can be connected directly to a theme-change signal to keep
        the icon in sync with the application's color scheme.

        Args:
            theme: The new theme (``"dark"`` or ``"light"``).
        """
        if isinstance(self._current_icon, ThemeIcon):
            self._current_icon.setTheme(theme)
            self._icon_label.setPixmap(self._current_icon.pixmap(self._icon_size))

    def clearIcon(self) -> None:
        """Remove the current icon."""
        self._current_icon = None
        self._icon_label.clear()
        self.iconChanged.emit(QIcon())

    def clearText(self) -> None:
        """Clear the button text."""
        self.setText("")

    def toggleTextVisibility(self) -> None:
        """Toggle text visibility."""
        self.text_visible = not self.text_visible

    def setIconColor(self, color: str = "#FFFFFF", opacity: float = 0.5) -> None:
        """Apply color and opacity to the current icon.

        Args:
            color: The color to apply (default: "#FFFFFF").
            opacity: The opacity level (default: 0.5).
        """
        if self._current_icon:
            pixmap = self._current_icon.pixmap(self._icon_size)
            colored_pixmap = _colorize_pixmap(pixmap, color, opacity)
            self._icon_label.setPixmap(colored_pixmap)

    # ///////////////////////////////////////////////////////////////
    # OVERRIDE METHODS
    # ///////////////////////////////////////////////////////////////

    def sizeHint(self) -> QSize:
        """Get the recommended size for the button.

        Returns:
            The recommended size.
        """
        return QSize(100, 40)

    def minimumSizeHint(self) -> QSize:
        """Get the minimum size hint for the button.

        Returns:
            The minimum size hint.
        """
        base_size = super().minimumSizeHint()

        icon_width = self._icon_size.width() if self._current_icon else 0

        text_width = 0
        if self._text_visible and self.text():
            text_width = self._text_label.fontMetrics().horizontalAdvance(self.text())

        total_width = icon_width + text_width + self._spacing + 20  # margins

        min_width = self._min_width if self._min_width is not None else total_width
        min_height = (
            self._min_height
            if self._min_height is not None
            else max(base_size.height(), self._icon_size.height() + 8)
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

__all__ = ["IconButton"]
