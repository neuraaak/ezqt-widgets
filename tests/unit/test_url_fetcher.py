"""Check the lifetime of asynchronous icon requests."""

import pytest
from PySide6.QtCore import QCoreApplication, QEvent
from PySide6.QtTest import QSignalSpy

from ezqt_widgets.utils._network_utils import UrlFetcher


@pytest.mark.usefixtures("qt_widget_cleanup")
def test_pending_reply_dies_with_fetcher() -> None:
    fetcher = UrlFetcher()
    fetcher.fetch("data:text/plain,ok")
    reply = next(iter(fetcher._pending))
    destroyed = QSignalSpy(reply.destroyed)
    fetcher.deleteLater()
    QCoreApplication.sendPostedEvents(fetcher, QEvent.Type.DeferredDelete)
    assert destroyed.count() == 1
    QCoreApplication.processEvents()
