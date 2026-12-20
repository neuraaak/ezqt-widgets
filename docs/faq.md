# FAQ

## Which Python versions are supported?

Python 3.13 and newer. Python 3.13, 3.14 and 3.15 are tested. Older interpreters raise an error on import — see [Troubleshooting](troubleshooting.md#import-fails-with-requires-python-313-or-higher).

## Which Qt binding does it use?

PySide6, version 6.7.3 or newer and below 7.0. It is installed automatically with `ezqt-widgets`. PyQt5 and PyQt6 are not supported.

## Do I need a graphical desktop?

Yes, to display windows. For automated tests without a display, set `QT_QPA_PLATFORM=offscreen`. See [Troubleshooting](troubleshooting.md#qt-cannot-load-the-platform-plugin).

## Can I mix these widgets with standard Qt widgets?

Yes. Each class is a regular PySide6 widget, so it goes into any layout, connects with signals and slots, and accepts the usual Qt methods.

## Can I style the widgets with QSS?

Yes, through class selectors such as `SearchInput { … }`, with some limits: painted colors and some built-in rules are not controlled by QSS. See [How to style widgets with QSS](guides/configuration.md) and [Styling limits](guides/style-guide.md#styling-limits).

## Do icons follow dark mode automatically?

No. Call `setTheme("light")` or `setTheme("dark")` on the widgets when your application changes theme. See [Apply a light or dark theme to icons](guides/apply-theme.md).

## Is there a way to try the widgets without writing code?

Yes. Run `ezqt-widgets demo run --all` to open the demo launcher. See [Explore the bundled demos](examples/index.md).

## Is the API typed?

Yes. The package ships a `py.typed` marker, and its public type aliases are listed in the [API reference](api/index.md#type-aliases).

## Under which license is it distributed?

MIT. See the [license file](https://github.com/neuraaak/ezqt-widgets/blob/main/LICENSE).
