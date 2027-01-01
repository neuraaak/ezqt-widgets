from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QApplication, QVBoxLayout, QWidget

from ezqt_widgets import (
    LoaderButton,
    NotificationBanner,
    NotificationLevel,
    OptionSelector,
    SearchInput,
)

app = QApplication([])
window = QWidget()
window.setFixedSize(400, 300)
layout = QVBoxLayout(window)
layout.setContentsMargins(24, 72, 24, 24)
layout.setSpacing(16)
layout.setAlignment(Qt.AlignmentFlag.AlignTop)

search = SearchInput()
search.setPlaceholderText("Find a report")
layout.addWidget(search)

period = OptionSelector(items=["Day", "Week", "Month"], default_id=1)
period.setFixedHeight(40)
layout.addWidget(period)

export = LoaderButton(text="Export", loading_text="Exporting...")
layout.addWidget(export)

banner = NotificationBanner(window)
export.clicked.connect(export.startLoading)
export.clicked.connect(lambda: QTimer.singleShot(1500, export.stopLoading))
export.loadingFinished.connect(
    lambda: banner.showNotification("Report exported", NotificationLevel.SUCCESS)
)

window.show()
app.exec()
