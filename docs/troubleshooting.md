# Troubleshooting

Find the symptom you see, then apply the fix.

## Import fails with "requires Python 3.13 or higher"

**Symptom** — `import ezqt_widgets` raises `RuntimeError: ezqt_widgets … requires Python 3.13 or higher`.

**Cause** — The interpreter running your script is older than Python 3.13.

**Fix**

1. Check the interpreter: `python --version`.
2. Install Python 3.13 or newer, then reinstall the package in an environment that uses it: `uv add ezqt-widgets` or `pip install ezqt-widgets`.

## The script exits without showing a window

**Symptom** — The script ends at once, with no window. Qt may print `QWidget: Must construct a QApplication before a QWidget`, or the process may stop silently.

**Cause** — One of the following:

- A widget was created before the `QApplication`.
- `app.exec()` is never called, so the event loop does not run.
- The window is a local variable of a function that has returned, so Python deleted it.

**Fix**

1. Create `app = QApplication([])` before any widget.
2. Call `window.show()`, then `app.exec()` at the end of the script.
3. Keep a reference to the window, for example at module level or as an attribute of another object.

## Qt cannot load the platform plugin

**Symptom** — Starting a script or `ezqt-widgets demo run` fails with `qt.qpa.plugin: Could not load the Qt platform plugin "xcb"` (Linux) or a similar platform plugin error.

**Cause** — The machine has no graphical session, or system libraries needed by Qt are missing.

**Fix**

1. On a desktop, run the script from a graphical session, not from a plain SSH or container shell.
2. On Debian or Ubuntu, install the libraries the project's CI uses:

    ```bash
    sudo apt-get install -y --no-install-recommends libegl1 libopengl0 libgl1 libxkbcommon0 libdbus-1-3
    ```

3. For automated tests without a display, set `QT_QPA_PLATFORM=offscreen`. No window is shown in this mode.

## `ezqt-widgets demo run` reports "Invalid value"

**Symptom** — The command prints `Invalid value: Choose --all, --buttons, --inputs, --labels or --misc.` and exits with code 2.

**Cause** — No demonstration category was given.

**Fix** — Add one category, for example `ezqt-widgets demo run --buttons`, or `--all` for the launcher. See [Explore the bundled demos](examples/index.md).

## A keyword argument is rejected

**Symptom** — Creating a widget fails with an error such as `'completions' is not a Qt property or a signal` or `missing 1 required positional argument: 'items'`.

**Cause** — The code uses a parameter name that the current API does not have.

**Fix** — Use the current names:

| Widget              | Use                            | Instead of                                    |
| ------------------- | ------------------------------ | --------------------------------------------- |
| `AutoCompleteInput` | `suggestions=[...]`            | `completions=[...]`                           |
| `OptionSelector`    | `items=[...]`                  | `options=[...]`                               |
| `CircularTimer`     | `start()`, `stop()`, `reset()` | `startTimer()`, `stopTimer()`, `resetTimer()` |

Check other parameters in the [API reference](api/index.md).

## Icons are invisible on a light background

**Symptom** — Icons in `IconButton`, `SearchInput`, `DateButton` or other widgets are not visible on a light window.

**Cause** — Icons start in the `"dark"` theme and are drawn in white.

**Fix** — Call `setTheme("light")` on each icon-bearing widget, and again whenever your application changes theme. See [Apply a light or dark theme to icons](guides/apply-theme.md).

## An icon loaded from a URL does not appear

**Symptom** — A widget given an `http://` or `https://` icon shows no icon.

**Cause** — URL icons are downloaded in the background after the widget is created. The download fails when the machine is offline, the proxy blocks it, or it takes longer than five seconds.

**Fix**

1. Check that the URL opens in a browser on the same machine.
2. For `IconButton`, connect `iconLoadFailed(str)` to log the failing URL.
3. For offline or packaged applications, use a local file, a Qt resource path or SVG bytes instead of a URL.

## A QSS rule has no effect

**Symptom** — A rule in your stylesheet does not change the widget.

**Cause** — The property is not controlled by QSS: the color is painted in code, the widget sets its own stylesheet for that element, or the widget is a plain `QWidget` subclass whose background is not painted from a class selector.

**Fix**

1. Look up the widget in [Styling limits](guides/style-guide.md#styling-limits).
2. Use the constructor parameter or property it lists, such as `ring_color` for `CircularTimer` or `status_color` for `ClickableTagLabel`.
3. After changing a dynamic property used in a selector, call the widget's `refreshStyle()`.

## The notification banner does not appear

**Symptom** — `showNotification()` runs but no banner is visible, or `NotificationBanner(None)` raises `AttributeError`.

**Cause** — The banner needs a parent widget, and it is drawn over the top edge of that parent only. In the current release, the banner also keeps a fixed height of 0, so it stays invisible even with a parent; see the known issue in [Show progress and notifications](guides/show-feedback.md).

**Fix**

1. Create the banner with the window as its parent: `NotificationBanner(window)`.
2. Show the window: the banner is visible only inside a visible parent.
