# Show progress and notifications

Show that an operation is running on the button that started it, then report the outcome in a banner at the top of the window.

## 🔧 Prerequisites

- `ezqt-widgets` installed — see [Getting started](../getting-started.md).
- A parent window for the banner: `NotificationBanner` requires a parent widget.

## 📝 Steps

1. Create a `LoaderButton` and a `NotificationBanner` whose parent is the window.
2. When the button is clicked, call `startLoading()` and start the operation.
3. When the operation ends, call `stopLoading(success=...)`.
4. Connect `loadingFinished` and `loadingFailed` to `showNotification()`.

```python
from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QVBoxLayout, QWidget

from ezqt_widgets import LoaderButton, NotificationBanner, NotificationLevel

app = QApplication([])

window = QWidget()
window.resize(480, 240)
layout = QVBoxLayout(window)

export_button = LoaderButton(
    text="Export",
    loading_text="Exporting...",
    success_text="Exported",
    error_text="Export failed",
)
layout.addWidget(export_button)

banner = NotificationBanner(window)  # (1)


def finish_export() -> None:
    # Replace with the real outcome of your operation
    export_button.stopLoading(success=True)


def start_export() -> None:
    export_button.startLoading()  # (2)
    QTimer.singleShot(2000, finish_export)  # (3)


export_button.clicked.connect(start_export)
export_button.loadingFinished.connect(
    lambda: banner.showNotification("Report exported.", NotificationLevel.SUCCESS)
)
export_button.loadingFailed.connect(
    lambda message: banner.showNotification(
        message or "Export failed.", NotificationLevel.ERROR, duration=0
    )
)

window.show()
app.exec()
```

1. The banner overlays the top edge of its parent and follows its width when the window is resized.
2. While loading, the button shows a spinner with `loading_text` and is disabled, so a second click does nothing.
3. `QTimer.singleShot` stands in for the real work. Keep long work off the GUI thread and call `stopLoading()` from the GUI thread when it ends.

To report a failure, call `stopLoading(success=False, error_message="Disk full")`: the button shows **Export failed: Disk full**, and `loadingFailed` carries the message.

## ✅ Result

Selecting **Export** shows **Exporting...** with a spinner for two seconds, then **Exported**. `showNotification()` receives "Report exported." at the `SUCCESS` (green) level and dismisses it after three seconds; see the known issue below about its visibility. The button returns to **Export** on its own, because `auto_reset` is `True` by default.

An error banner created with `duration=0` stays until the user closes it with its **×** button.

!!! warning "Known issue in the current release"
    `NotificationBanner` fixes its own height to 0 when it is created, so the slide-in
    animation cannot open it and the banner stays invisible. The message, the
    auto-dismiss timer and `dismissed()` still run. Until this is fixed, the button's
    own `success_text` and `error_text` are the visible feedback.

If the banner never appears, see [Troubleshooting](../troubleshooting.md#the-notification-banner-does-not-appear).

## ➡️ Next steps

- [`LoaderButton` reference](../api/reference/button.md#loaderbutton) — display times, icons and `resetLoading()`.
- [`NotificationBanner` reference](../api/reference/misc.md#notificationbanner) — levels and durations.
