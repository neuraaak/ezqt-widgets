"""Non-blocking loading for one independently assignable icon."""

from PySide6.QtCore import QObject, Signal, Slot
from PySide6.QtGui import QPixmap

from ...types import IconSourceExtended
from ...utils._network_utils import UrlFetcher


class RemoteIcon(QObject):
    """Keep only the latest request, even when a URL is assigned twice."""

    ready = Signal(QPixmap)

    def __init__(self, parent: QObject) -> None:
        super().__init__(parent)
        self._pending: UrlFetcher | None = None

    def request(self, source: IconSourceExtended) -> bool:
        """Invalidate previous requests and return whether this source is remote."""
        if self._pending is not None:
            self._pending.deleteLater()
            self._pending = None
        if not isinstance(source, str) or not source.startswith(
            ("https://", "http://")
        ):
            return False

        self._pending = UrlFetcher(self)
        self._pending.fetched.connect(self._finished)
        self._pending.fetch(source)
        return True

    @Slot(str, object)
    def _finished(self, _url: str, data: bytes | None) -> None:
        if self._pending is None or self.sender() is not self._pending:
            return
        self._pending.deleteLater()
        self._pending = None
        pixmap = QPixmap()
        if data and pixmap.loadFromData(data):
            self.ready.emit(pixmap)
