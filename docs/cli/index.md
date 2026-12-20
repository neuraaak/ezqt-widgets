# Command-line interface

The Typer CLI runs the bundled widget demonstrations and opens the documentation.
It is installed with `ezqt-widgets` and is available outside the source checkout.

## Help and version

```bash
ezqt-widgets
ezqt-widgets --help
ezqt-widgets --version
```

`-h` and `-v` are aliases for `--help` and `--version` at the root.
Running without a command displays the welcome panel and help.

## Demonstrations

```bash
ezqt-widgets demo list
ezqt-widgets demo run --all
ezqt-widgets demo run --buttons
ezqt-widgets demo run --inputs
ezqt-widgets demo run --labels
ezqt-widgets demo run --misc
```

| Option      | Alias | Action                            |
| ----------- | ----- | --------------------------------- |
| `--all`     | `-a`  | Open the graphical launcher       |
| `--buttons` | `-b`  | Run button examples               |
| `--inputs`  | `-i`  | Run input examples                |
| `--labels`  | `-l`  | Run label examples                |
| `--misc`    | `-m`  | Run miscellaneous widget examples |
| `--verbose` | `-v`  | Show detailed runner output       |

Choose one category per invocation. Close its window to return to the shell.
The demonstrations require a graphical desktop and include their theme assets.

## Documentation

```bash
ezqt-widgets docs
```

Opens the documentation for the installed package version in the default
browser (`https://neuraaak.github.io/ezqt-widgets/<version>/`). If a browser
cannot be opened, the command prints the same versioned URL.

## Exit codes

- `0`: successful command or demonstration.
- `1`: execution failure or interrupted command.
- `2`: invalid command or options, including a missing demonstration category.
