"""MCP server for screen-agent.

This module exposes screen capture tools to Claude Code via Model Context Protocol.
It uses FastMCP to provide a simple decorator-based API.

Tools:
    - capture_screen: Capture screenshot and return as base64-encoded image
    - list_displays: List available displays with resolution info

Example:
    # Run the server
    $ python -m screen_agent.server

    # Or use via Claude Code's MCP configuration
"""

import base64
import io
from typing import Literal

from fastmcp import FastMCP
from PIL import Image

from screen_agent.capture import ScreenCapture

mcp = FastMCP("screen-agent")


def _capture_screen_impl(
    region: str | None = None,
    format: Literal["png", "jpg"] = "png",
    max_width: int = 1920,
    monitor: int = 1,
) -> str:
    """Capture a screenshot and return as base64-encoded image.

    This tool captures the screen and returns the image data encoded as base64
    with a data URI prefix for direct display in Claude Code.

    Args:
        region: Optional region as "x,y,width,height" (e.g., "0,0,1920,1080").
                If not provided, captures the full screen.
        format: Image format - "png" (lossless) or "jpg" (smaller file size).
        max_width: Maximum width for resizing. Images wider than this will be
                  scaled down while maintaining aspect ratio.
        monitor: Monitor number to capture. 0=all monitors combined,
                1=primary monitor, 2+=secondary monitors.
                Use list_displays() to see available monitors.

    Returns:
        Base64-encoded image with data URI prefix (data:image/png;base64,...)
        that can be directly displayed in Claude Code.

    Raises:
        ValueError: If region format is invalid or parameters are out of bounds.
        PermissionError: If screen recording permission is denied (macOS).
        RuntimeError: If capture fails for other reasons.

    Example:
        >>> # Capture full screen
        >>> image = capture_screen()
        >>> # Capture specific region
        >>> image = capture_screen(region="0,0,1920,1080")
        >>> # Capture as JPEG with smaller size
        >>> image = capture_screen(format="jpg", max_width=1280)
    """
    try:
        capture_obj = ScreenCapture()

        # Parse region if provided
        if region:
            try:
                parts = region.split(",")
                if len(parts) != 4:
                    raise ValueError(f"Region must have 4 values, got {len(parts)}")
                x, y, width, height = map(int, parts)
            except ValueError as e:
                raise ValueError(
                    f"Invalid region format: '{region}'. "
                    f"Expected 'x,y,width,height' (e.g., '0,0,1920,1080'). {e}"
                )

            # Capture region
            image_bytes = capture_obj.capture_region(x, y, width, height)
        else:
            # Capture full screen
            image_bytes = capture_obj.capture_full_screen(monitor=monitor)

        # Resize if needed
        if max_width > 0:
            image_bytes = capture_obj.resize_image(image_bytes, max_width=max_width)

        # Convert to specified format if JPEG requested
        # (core library returns PNG, we may need to convert)
        if format == "jpg":
            # Save and reload as JPEG to get proper encoding
            img = Image.open(io.BytesIO(image_bytes))
            # Convert RGBA to RGB if needed (JPEG doesn't support transparency)
            if img.mode in ("RGBA", "LA", "P"):
                background = Image.new("RGB", img.size, (255, 255, 255))
                if img.mode == "P":
                    img = img.convert("RGBA")
                background.paste(img, mask=img.split()[-1] if img.mode == "RGBA" else None)
                img = background

            buffer = io.BytesIO()
            img.save(buffer, format="JPEG", quality=95, optimize=True)
            image_bytes = buffer.getvalue()

        # Encode to base64
        b64_image = base64.b64encode(image_bytes).decode("utf-8")

        # Return with data URI prefix for Claude
        return f"data:image/{format};base64,{b64_image}"

    except PermissionError as e:
        raise PermissionError(
            f"Screen recording permission denied. {e}\n"
            "On macOS: System Preferences → Security & Privacy → Screen Recording"
        )
    except ValueError:
        # Re-raise validation errors with original message
        raise
    except Exception as e:
        raise RuntimeError(f"Failed to capture screen: {e}")


@mcp.tool()
def capture_screen(
    region: str | None = None,
    format: Literal["png", "jpg"] = "png",
    max_width: int = 1920,
    monitor: int = 1,
) -> str:
    """Capture a screenshot and return as base64-encoded image.

    See _capture_screen_impl for full documentation.
    """
    return _capture_screen_impl(region=region, format=format, max_width=max_width, monitor=monitor)


def _list_displays_impl() -> list[dict]:
    """List available displays with resolution info.

    Returns information about all connected monitors including their
    dimensions and position in the virtual screen space.

    Returns:
        List of display dictionaries, each containing:
        - id: Monitor index (use with capture_screen's monitor parameter)
        - width: Width in pixels
        - height: Height in pixels
        - left: Left position in virtual screen space
        - top: Top position in virtual screen space

    Example:
        >>> displays = list_displays()
        >>> for display in displays:
        ...     print(f"Display {display['id']}: {display['width']}x{display['height']}")
        Display 0: 3840x1080  # All monitors combined
        Display 1: 1920x1080  # Primary monitor
        Display 2: 1920x1080  # Secondary monitor
    """
    try:
        capture_obj = ScreenCapture()
        return capture_obj.list_displays()
    except Exception as e:
        raise RuntimeError(f"Failed to list displays: {e}")


@mcp.tool()
def list_displays() -> list[dict]:
    """List available displays with resolution info.

    See _list_displays_impl for full documentation.
    """
    return _list_displays_impl()


if __name__ == "__main__":
    mcp.run()
