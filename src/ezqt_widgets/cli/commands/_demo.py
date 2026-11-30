# ///////////////////////////////////////////////////////////////
# CLI Demo Commands
# Project: ezqt_widgets
# ///////////////////////////////////////////////////////////////

"""
CLI commands for running and listing demo examples.
"""

from __future__ import annotations

# ///////////////////////////////////////////////////////////////
# IMPORTS
# ///////////////////////////////////////////////////////////////
# Standard library imports
import os
import runpy
import sys
from pathlib import Path
from typing import Annotated

# Third-party imports
import typer

# ///////////////////////////////////////////////////////////////
# CLASSES
# ///////////////////////////////////////////////////////////////


class ExampleRunner:
    """Handles running EzQt Widgets examples.

    Provides functionality to discover, list, and execute example files
    from the EzQt Widgets package.

    Args:
        verbose: Whether to enable verbose output (default: False).
    """

    # ///////////////////////////////////////////////////////////////
    # INIT
    # ///////////////////////////////////////////////////////////////

    def __init__(self, verbose: bool = False) -> None:
        """Initialize the example runner."""
        self.verbose: bool = verbose
        self.examples_dir: Path = self._find_examples_dir()

    # ------------------------------------------------
    # PRIVATE METHODS
    # ------------------------------------------------

    def _find_examples_dir(self) -> Path:
        """Find the examples directory relative to the package.

        Returns:
            Path to the examples directory.

        Raises:
            FileNotFoundError: If the examples directory cannot be found.
        """
        module_path = Path(__file__).resolve()
        candidates = (
            module_path.parents[2] / "examples",
            module_path.parents[4] / "examples",
            Path.cwd() / "examples",
        )
        for directory in candidates:
            if (directory / "run_all_examples.py").is_file():
                return directory

        raise FileNotFoundError("Examples directory not found")

    def _execute_example(self, example_path: Path) -> bool:
        """Execute a specific example file.

        Args:
            example_path: Path to the example file to execute.

        Returns:
            True if execution was successful, False otherwise.
        """
        if self.verbose:
            typer.echo(f"🚀 Running: {example_path.name}")

        try:
            # Change to the examples directory to ensure relative imports work
            original_cwd = Path.cwd()
            original_argv = sys.argv[:]
            original_sys_path = sys.path.copy()
            os.chdir(example_path.parent)
            sys.argv = [str(example_path)]
            example_dir = str(example_path.parent)
            if example_dir not in sys.path:
                sys.path.insert(0, example_dir)

            runpy.run_path(str(example_path), run_name="__main__")
            return True

        except SystemExit as exc:
            code = 0 if exc.code is None else exc.code
            if code != 0:
                typer.echo(f"❌ Error running {example_path.name}: exit {code}")
                return False
            return True
        except Exception as e:
            typer.echo(f"❌ Exception running {example_path.name}: {e}")
            return False
        finally:
            os.chdir(original_cwd)
            sys.argv = original_argv
            sys.path = original_sys_path

    # ///////////////////////////////////////////////////////////////
    # PUBLIC METHODS
    # ///////////////////////////////////////////////////////////////

    def get_available_examples(self) -> list[Path]:
        """Get list of available example files.

        Returns:
            List of paths to available example files.
        """
        examples: list[Path] = []
        for pattern in [
            "_button.py",
            "_input.py",
            "_label.py",
            "_misc.py",
            "run_all_examples.py",
        ]:
            examples.extend(self.examples_dir.glob(pattern))
        return sorted(examples)

    def run_example(self, example_name: str) -> bool:
        """Run a specific example by name.

        Args:
            example_name: Name of the example to run (without .py extension).

        Returns:
            True if execution was successful, False otherwise.
        """
        normalized_name = example_name.removesuffix(".py")
        candidates = (
            [normalized_name, normalized_name.lstrip("_")]
            if normalized_name.startswith("_")
            else [normalized_name, f"_{normalized_name}"]
        )

        for candidate in candidates:
            example_path = self.examples_dir / f"{candidate}.py"
            if example_path.exists():
                return self._execute_example(example_path)

        typer.echo(f"❌ Example not found: {example_name}")
        return False

    def run_all_examples(self, use_gui_launcher: bool = True) -> bool:
        """Run all examples or use the GUI launcher.

        Args:
            use_gui_launcher: Whether to use the GUI launcher if available
                (default: True).

        Returns:
            True if all examples ran successfully, False otherwise.
        """
        if use_gui_launcher:
            launcher_path = self.examples_dir / "run_all_examples.py"
            if launcher_path.exists():
                return self._execute_example(launcher_path)
            typer.echo("⚠️  GUI launcher not found, running examples sequentially")
            use_gui_launcher = False

        # Run each example sequentially
        examples = [
            "_button",
            "_input",
            "_label",
            "_misc",
        ]
        success_count = 0

        for example in examples:
            typer.echo(f"\n{'=' * 50}")
            typer.echo(f"🚀 Running: {example}")
            typer.echo(f"{'=' * 50}")

            if self.run_example(example):
                success_count += 1
            else:
                typer.echo(f"❌ Failed to run: {example}")

        typer.echo(f"\n✅ Successfully ran {success_count}/{len(examples)} examples")
        return success_count == len(examples)

    def list_examples(self) -> None:
        """List all available examples."""
        examples = self.get_available_examples()

        if not examples:
            typer.echo("❌ No examples found")
            return

        typer.echo("📋 Available examples:")
        typer.echo("=" * 40)

        for example in examples:
            status = "✅" if example.exists() else "❌"
            typer.echo(f"{status} {example.stem}")

        typer.echo(f"\nTotal: {len(examples)} examples found")


# ///////////////////////////////////////////////////////////////
# PUBLIC FUNCTIONS
# ///////////////////////////////////////////////////////////////


def run_example_by_category(category: str, verbose: bool = False) -> bool:
    """Run examples by category.

    Args:
        category: Category name (buttons, inputs, labels, misc).
        verbose: Whether to enable verbose output (default: False).

    Returns:
        True if execution was successful, False otherwise.
    """
    runner = ExampleRunner(verbose)

    category_mapping = {
        "buttons": "_button",
        "inputs": "_input",
        "labels": "_label",
        "misc": "_misc",
    }

    if category not in category_mapping:
        typer.echo(f"❌ Unknown category: {category}")
        typer.echo(f"Available categories: {', '.join(category_mapping.keys())}")
        return False

    return runner.run_example(category_mapping[category])


def run_all_examples(use_gui: bool = True, verbose: bool = False) -> bool:
    """Run all examples.

    Args:
        use_gui: Whether to use the GUI launcher if available (default: True).
        verbose: Whether to enable verbose output (default: False).

    Returns:
        True if all examples ran successfully, False otherwise.
    """
    runner = ExampleRunner(verbose)
    return runner.run_all_examples(use_gui)


def list_available_examples() -> None:
    """List all available examples."""
    runner = ExampleRunner()
    runner.list_examples()


# ///////////////////////////////////////////////////////////////
# COMMANDS
# ///////////////////////////////////////////////////////////////


demo_group = typer.Typer(help="Run and list demo examples", no_args_is_help=True)


@demo_group.command("run", help="Run widget examples")
def run_command(
    run_all: Annotated[
        bool, typer.Option("--all", "-a", help="Run all examples with GUI launcher")
    ] = False,
    buttons: Annotated[
        bool, typer.Option("--buttons", "-b", help="Run button examples")
    ] = False,
    inputs: Annotated[
        bool, typer.Option("--inputs", "-i", help="Run input examples")
    ] = False,
    labels: Annotated[
        bool, typer.Option("--labels", "-l", help="Run label examples")
    ] = False,
    misc: Annotated[
        bool, typer.Option("--misc", "-m", help="Run misc examples")
    ] = False,
    verbose: Annotated[
        bool, typer.Option("--verbose", "-v", help="Show detailed output")
    ] = False,
) -> None:
    """Run EzQt Widgets examples."""
    options_selected = any([run_all, buttons, inputs, labels, misc])

    if not options_selected:
        raise typer.BadParameter(
            "Choose --all, --buttons, --inputs, --labels or --misc."
        )

    if verbose:
        typer.echo("🔍 Verbose mode enabled")

    success = True

    if run_all:
        typer.echo("🎯 Running all examples...")
        success = run_all_examples(use_gui=True, verbose=verbose)

    elif buttons:
        typer.echo("🎛️  Running button examples...")
        success = run_example_by_category("buttons", verbose)

    elif inputs:
        typer.echo("⌨️  Running input examples...")
        success = run_example_by_category("inputs", verbose)

    elif labels:
        typer.echo("🏷️  Running label examples...")
        success = run_example_by_category("labels", verbose)

    elif misc:
        typer.echo("🔧 Running misc examples...")
        success = run_example_by_category("misc", verbose)

    if success:
        typer.echo("✅ Examples completed successfully!")
    else:
        typer.echo("❌ Some examples failed to run.")
        raise typer.Exit(1)


@demo_group.command("list", help="List available examples")
def list_command() -> None:
    """List available examples."""
    list_available_examples()
