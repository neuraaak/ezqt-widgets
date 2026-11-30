# ///////////////////////////////////////////////////////////////
# EZQT_WIDGETS - CLI Main Entry Point
# Project: ezqt_widgets
# ///////////////////////////////////////////////////////////////

"""
Main CLI entry point for EzQt Widgets.

Launch widget demonstrations and open the online documentation.
"""

from __future__ import annotations

# ///////////////////////////////////////////////////////////////
# IMPORTS
# ///////////////////////////////////////////////////////////////
# Standard library imports
import sys
from io import TextIOWrapper
from typing import Annotated

# Third-party imports
import typer
from rich.panel import Panel
from rich.text import Text

# Local imports
from .._version import __version__
from ._console import console
from .commands import demo_group, docs_command

# ///////////////////////////////////////////////////////////////
# CLI GROUP
# ///////////////////////////////////////////////////////////////


cli = typer.Typer(
    name="ezqt-widgets",
    invoke_without_command=True,
    context_settings={"help_option_names": ["-h", "--help"]},
    add_completion=False,
    pretty_exceptions_enable=False,
    pretty_exceptions_show_locals=False,
)


def _version_callback(value: bool) -> None:
    if value:
        typer.echo(f"EzQt Widgets CLI version {__version__}")
        raise typer.Exit()


def _cli_callback(
    ctx: typer.Context,
    _version: Annotated[
        bool,
        typer.Option(
            "--version",
            "-v",
            callback=_version_callback,
            is_eager=True,
            help="Show the version and exit.",
            metavar="",
        ),
    ] = False,
) -> None:
    """EzQt Widgets CLI - Launch examples and utilities.

    Use 'ezqt-widgets <command> --help' for command details.
    """
    # If no subcommand is invoked, display the welcome screen and help
    if ctx.invoked_subcommand is None:
        _display_welcome()
        typer.echo(ctx.get_help())


cli.callback()(_cli_callback)


def _display_welcome() -> None:
    """Display welcome message with Rich."""
    try:
        welcome_text = Text()
        welcome_text.append("EzQt Widgets CLI", style="bold cyan")
        welcome_text.append("\nQt Widgets Toolkit", style="dim")

        panel = Panel(
            welcome_text,
            title="Welcome",
            title_align="left",
            border_style="dim",
            padding=(0, 1),
        )
        console.print(panel)
    except (OSError, RuntimeError, ValueError):
        # Keep help usable if terminal rendering fails.
        typer.echo("EzQt Widgets CLI - Qt Widgets Toolkit")


# ///////////////////////////////////////////////////////////////
# COMMAND GROUPS
# ///////////////////////////////////////////////////////////////


# Register commands and groups
cli.add_typer(demo_group, name="demo")
cli.command("docs", help="Open the online documentation")(docs_command)


# ///////////////////////////////////////////////////////////////
# MAIN ENTRY POINT
# ///////////////////////////////////////////////////////////////


def main() -> None:
    """
    Main entry point for the CLI.

    This function is called when the CLI is invoked from the command line.
    """
    # Redirected Windows streams may use an encoding without emoji support.
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, TextIOWrapper):
            stream.reconfigure(errors="replace")
    try:
        cli()
    except SystemExit as e:
        if e.code == 130:
            console.print("\n[yellow]Interrupted by user[/yellow]")
            raise SystemExit(1) from e
        raise
    except KeyboardInterrupt as e:
        console.print("\n[yellow]Interrupted by user[/yellow]")
        raise SystemExit(1) from e
    except (OSError, RuntimeError, ValueError) as e:
        console.print(f"[bold red]Error:[/bold red] {e}")
        raise SystemExit(1) from e


if __name__ == "__main__":
    main()
