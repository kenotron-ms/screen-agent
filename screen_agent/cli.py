"""Command-line interface for screen-agent.

This module provides a CLI wrapper around the core screen capture library.
It uses Click for argument parsing and user-friendly error messages.

Example:
    $ screen-agent capture -o screenshot.png
    $ screen-agent capture -r "0,0,640,480" -f jpg -o region.jpg
    $ screen-agent list-displays
"""

import sys
from pathlib import Path
from typing import Literal, cast

import click

from screen_agent.capture import ScreenCapture


@click.group()
def main() -> None:
    """screen-agent: Screen capture tool for Claude Code.

    Capture screenshots from desktop or specific regions.
    Save as PNG or JPEG, resize automatically.
    """
    pass


@main.command()
@click.option(
    "--output",
    "-o",
    default="screenshot.png",
    type=click.Path(dir_okay=False),
    help="Output file path",
)
@click.option(
    "--format",
    "-f",
    type=click.Choice(["png", "jpg"], case_sensitive=False),
    default="png",
    help="Image format",
)
@click.option(
    "--region",
    "-r",
    help="Region as 'x,y,width,height' (e.g., '0,0,1920,1080')",
)
@click.option(
    "--max-width",
    type=int,
    default=1920,
    help="Maximum width for resizing (maintains aspect ratio)",
)
@click.option(
    "--monitor",
    type=int,
    default=1,
    help="Monitor number (0=all monitors, 1=primary, 2+=secondary)",
)
def capture(output: str, format: str, region: str | None, max_width: int, monitor: int) -> None:
    """Capture a screenshot and save to file.

    Examples:
        # Capture full screen to PNG
        $ screen-agent capture -o screenshot.png

        # Capture specific region as JPEG
        $ screen-agent capture -r "0,0,1920,1080" -f jpg -o region.jpg

        # Capture with resizing
        $ screen-agent capture --max-width 1280 -o small.png

        # Capture secondary monitor
        $ screen-agent capture --monitor 2 -o monitor2.png
    """
    try:
        capture_obj = ScreenCapture()

        # Parse region if provided
        if region:
            try:
                parts = region.split(",")
                if len(parts) != 4:
                    raise ValueError("Region must have exactly 4 values")
                x, y, width, height = map(int, parts)
            except ValueError as e:
                click.echo(
                    f"Error: Invalid region format '{region}'. "
                    f"Expected 'x,y,width,height' (e.g., '0,0,1920,1080'). {e}",
                    err=True,
                )
                sys.exit(1)

            # Capture region
            click.echo(f"Capturing region ({x}, {y}, {width}×{height})...")
            image_bytes = capture_obj.capture_region(x, y, width, height)
        else:
            # Capture full screen
            click.echo(f"Capturing monitor {monitor}...")
            image_bytes = capture_obj.capture_full_screen(monitor=monitor)

        # Resize if needed
        if max_width > 0:
            image_bytes = capture_obj.resize_image(image_bytes, max_width=max_width)

        # Save to file
        output_path = Path(output)
        # Cast format to Literal type for type checker
        format_literal = cast(Literal["png", "jpg"], format.lower())
        capture_obj.save_image(image_bytes, str(output_path), format=format_literal)

        # Report success
        click.echo(f"✓ Screenshot saved to {output_path.absolute()}")

    except PermissionError as e:
        click.echo(f"Permission denied: {e}", err=True)
        click.echo(
            "\nOn macOS: System Preferences → Security & Privacy → Screen Recording",
            err=True,
        )
        sys.exit(1)
    except ValueError as e:
        click.echo(f"Invalid input: {e}", err=True)
        sys.exit(1)
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


@main.command()
def list_displays() -> None:
    """List available displays with resolution info.

    Shows all connected monitors and their dimensions.
    Use the display ID with the --monitor option.

    Example:
        $ screen-agent list-displays
        Display 0: 3840×1080 at (0, 0)     [All monitors combined]
        Display 1: 1920×1080 at (0, 0)     [Primary monitor]
        Display 2: 1920×1080 at (1920, 0)  [Secondary monitor]
    """
    try:
        capture_obj = ScreenCapture()
        displays = capture_obj.list_displays()

        if not displays:
            click.echo("No displays found")
            return

        click.echo("Available displays:")
        for display in displays:
            display_id = display["id"]
            width = display["width"]
            height = display["height"]
            left = display["left"]
            top = display["top"]

            # Add helpful labels
            label = ""
            if display_id == 0:
                label = "  [All monitors combined]"
            elif display_id == 1:
                label = "  [Primary monitor]"
            else:
                label = f"  [Secondary monitor #{display_id}]"

            click.echo(f"  Display {display_id}: {width}×{height} at ({left}, {top}){label}")

    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
