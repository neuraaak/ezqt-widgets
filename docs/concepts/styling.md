# Styling and themes

The look of an `ezqt-widgets` widget comes from three separate sources: Qt Style Sheets, colors painted by the widget itself, and theme-aware icons. Knowing which one controls an element tells you where to change it.

## 🎨 Qt Style Sheets

QSS works as in any Qt application. Each widget class is a selector, so `SearchInput { … }` or `IconButton:hover { … }` style all instances, and several widgets set dynamic properties, such as `type` or `status` on `ClickableTagLabel`, that you can target with attribute selectors. A stylesheet set on the `QApplication` applies everywhere; one set on a widget applies to it and its children and wins over the application stylesheet.

That last rule creates the main limit: some widgets set a stylesheet on themselves or on an internal child. `FramedLabel` sets its background, `ClickableTagLabel` its text color, `PasswordInput` its strength bar and `NotificationBanner` its whole appearance. Your application rules for those elements are overridden. Widgets derived directly from `QWidget`, such as `CollapsibleSection` or `SpinBoxInput`, also do not paint a background or border from a class selector when placed in a layout; their child widgets can still be styled.

## 🖌️ Painted colors

Some widgets draw themselves with `QPainter`, and QSS never reaches those pixels. `CircularTimer` takes its colors from `ring_color` and `node_color`, `ToggleIcon` draws its default arrow with `icon_color`, and the hover icon of `HoverLabel` uses `icon_color` and `opacity`. `ToggleSwitch` paints a fixed track, circle and border, with no public setting for them.

## 🌓 Theme-aware icons

Icons are wrapped in `ThemeIcon`, a `QIcon` that redraws its source in one color per theme: white for `"dark"` and black for `"light"` by default, or any pair you pass as `dark_color` and `light_color`. The library does not detect the application theme or the operating system's dark mode. The application decides when the theme changes and calls `setTheme()` on each widget that shows icons, which forwards the theme to its `ThemeIcon` instances. A light stylesheet without that call leaves white icons on a light background.

## ➡️ Next steps

- [How to style widgets with QSS](../guides/configuration.md)
- [Apply a light or dark theme to icons](../guides/apply-theme.md)
- [QSS style reference › Styling limits](../guides/style-guide.md#styling-limits)
