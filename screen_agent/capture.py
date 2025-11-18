"""
Core screen capture and image processing functionality.

This module provides the foundational "brick" that all interfaces (MCP, CLI, Python)
build upon. It handles screen capture using mss and image processing using Pillow.

Philosophy:
- Ruthless simplicity: Direct use of mss and Pillow, no unnecessary wrappers
- Clear contracts: Exact API specified, implementation hidden
- Error visibility: Clear error messages, fail fast

Example:
    >>> from screen_agent.capture import ScreenCapture
    >>> capture = ScreenCapture()
    >>> # Capture full screen
    >>> img_bytes = capture.capture_full_screen()
    >>> # Capture specific region
    >>> img_bytes = capture.capture_region(x=0, y=0, width=1920, height=1080)
    >>> # Save to file
    >>> capture.save_image(img_bytes, "screenshot.png", format="png")
    >>> # Resize large image
    >>> resized = capture.resize_image(img_bytes, max_width=1920)
    >>> # List available displays
    >>> displays = capture.list_displays()
"""

import io
from typing import Literal

from mss import mss
from PIL import Image


class ScreenCapture:
    """Screen capture and image processing.

    This class provides methods for capturing screenshots and processing images.
    All captures return PNG bytes by default for lossless quality.

    The class is stateless - each method call is independent. This makes it
    safe to use from multiple threads/contexts.
    """

    def capture_full_screen(self: "ScreenCapture", monitor: int = 0) -> bytes:
        """Capture entire screen.

        Args:
            monitor: Monitor index. 0 = all monitors combined, 1+ = specific monitor.
                    Use list_displays() to see available monitors.

        Returns:
            PNG-encoded image as bytes.

        Raises:
            ValueError: If monitor index is invalid.
            PermissionError: If screen recording permission denied (macOS).
            RuntimeError: If capture fails for other reasons.

        Example:
            >>> capture = ScreenCapture()
            >>> # Capture primary monitor
            >>> img_bytes = capture.capture_full_screen(monitor=1)
            >>> # Capture all monitors combined
            >>> img_bytes = capture.capture_full_screen(monitor=0)
        """
        try:
            with mss() as sct:
                # Validate monitor index
                if monitor < 0 or monitor >= len(sct.monitors):
                    raise ValueError(
                        f"Invalid monitor index {monitor}. Valid range: 0-{len(sct.monitors)-1}. "
                        f"Use list_displays() to see available monitors."
                    )

                # Capture the monitor
                monitor_config = sct.monitors[monitor]
                sct_img = sct.grab(monitor_config)

                # Convert to PIL Image for processing
                # mss returns BGRA, convert to RGB
                img = Image.frombytes("RGB", sct_img.size, sct_img.bgra, "raw", "BGRX")

                # Convert to PNG bytes
                buffer = io.BytesIO()
                img.save(buffer, format="PNG")
                return buffer.getvalue()

        except PermissionError as e:
            raise PermissionError(
                "Screen recording permission denied. "
                "On macOS: System Preferences → Security & Privacy → Screen Recording. "
                f"Original error: {e}"
            ) from e
        except ValueError:
            # Re-raise validation errors as-is
            raise
        except Exception as e:
            raise RuntimeError(f"Failed to capture screen: {e}") from e

    def capture_region(self: "ScreenCapture", x: int, y: int, width: int, height: int) -> bytes:
        """Capture specific screen region.

        Args:
            x: Left edge of region in pixels (from left edge of primary monitor).
            y: Top edge of region in pixels (from top edge of primary monitor).
            width: Width of region in pixels.
            height: Height of region in pixels.

        Returns:
            PNG-encoded image as bytes.

        Raises:
            ValueError: If region parameters are invalid or out of bounds.
            PermissionError: If screen recording permission denied (macOS).
            RuntimeError: If capture fails for other reasons.

        Example:
            >>> capture = ScreenCapture()
            >>> # Capture top-left corner (1920x1080)
            >>> img_bytes = capture.capture_region(x=0, y=0, width=1920, height=1080)
            >>> # Capture center region
            >>> img_bytes = capture.capture_region(x=480, y=270, width=960, height=540)
        """
        # Validate parameters
        if width <= 0 or height <= 0:
            raise ValueError(f"Width and height must be positive. Got: {width}x{height}")
        if x < 0 or y < 0:
            raise ValueError(f"X and Y coordinates must be non-negative. Got: ({x}, {y})")

        try:
            with mss() as sct:
                # Get primary monitor bounds for validation
                # Monitor 0 is all monitors, monitor 1 is primary
                primary = sct.monitors[1] if len(sct.monitors) > 1 else sct.monitors[0]

                # Check if region extends beyond monitor bounds
                if x + width > primary["width"]:
                    raise ValueError(
                        f"Region extends beyond monitor width. "
                        f"Right edge: {x + width}, monitor width: {primary['width']}"
                    )
                if y + height > primary["height"]:
                    raise ValueError(
                        f"Region extends beyond monitor height. "
                        f"Bottom edge: {y + height}, monitor height: {primary['height']}"
                    )

                # Define capture region
                region = {"left": x, "top": y, "width": width, "height": height}

                # Capture the region
                sct_img = sct.grab(region)

                # Convert to PIL Image
                img = Image.frombytes("RGB", sct_img.size, sct_img.bgra, "raw", "BGRX")

                # Convert to PNG bytes
                buffer = io.BytesIO()
                img.save(buffer, format="PNG")
                return buffer.getvalue()

        except PermissionError as e:
            raise PermissionError(
                "Screen recording permission denied. "
                "On macOS: System Preferences → Security & Privacy → Screen Recording. "
                f"Original error: {e}"
            ) from e
        except ValueError:
            # Re-raise validation errors as-is
            raise
        except Exception as e:
            raise RuntimeError(f"Failed to capture region: {e}") from e

    def save_image(
        self: "ScreenCapture", image_bytes: bytes, path: str, format: Literal["png", "jpg"] = "png"
    ) -> None:
        """Save image bytes to file.

        Args:
            image_bytes: Image data as bytes (from capture methods).
            path: File path where image should be saved.
            format: Output format - "png" (lossless) or "jpg" (smaller).

        Raises:
            ValueError: If format is invalid or image_bytes is not valid image data.
            OSError: If file cannot be written (permission, disk space, etc.).

        Example:
            >>> capture = ScreenCapture()
            >>> img_bytes = capture.capture_full_screen()
            >>> # Save as PNG (lossless, larger)
            >>> capture.save_image(img_bytes, "screenshot.png", format="png")
            >>> # Save as JPEG (lossy, smaller)
            >>> capture.save_image(img_bytes, "screenshot.jpg", format="jpg")
        """
        if format not in ("png", "jpg"):
            raise ValueError(f"Invalid format: {format}. Must be 'png' or 'jpg'.")

        try:
            # Load image from bytes
            img = Image.open(io.BytesIO(image_bytes))

            # Save with appropriate settings
            if format == "jpg":
                # Convert RGBA to RGB if needed (JPEG doesn't support transparency)
                if img.mode in ("RGBA", "LA", "P"):
                    # Create white background
                    background = Image.new("RGB", img.size, (255, 255, 255))
                    if img.mode == "P":
                        img = img.convert("RGBA")
                    background.paste(img, mask=img.split()[-1] if img.mode == "RGBA" else None)
                    img = background

                # Save as JPEG with high quality
                img.save(path, format="JPEG", quality=95, optimize=True)
            else:
                # Save as PNG with compression
                img.save(path, format="PNG", optimize=True)

        except Exception as e:
            if "cannot identify image file" in str(e):
                raise ValueError(f"Invalid image data provided: {e}") from e
            raise OSError(f"Failed to save image to {path}: {e}") from e

    def resize_image(self: "ScreenCapture", image_bytes: bytes, max_width: int = 1920) -> bytes:
        """Resize image if width exceeds max_width.

        Maintains aspect ratio. If image is already smaller than max_width,
        returns original bytes unchanged.

        Args:
            image_bytes: Image data as bytes (from capture methods).
            max_width: Maximum width in pixels. Image will be scaled down if wider.

        Returns:
            PNG-encoded image as bytes (resized if needed).

        Raises:
            ValueError: If max_width is invalid or image_bytes is not valid image data.

        Example:
            >>> capture = ScreenCapture()
            >>> img_bytes = capture.capture_full_screen()
            >>> # Resize to max 1920px width (maintains aspect ratio)
            >>> resized = capture.resize_image(img_bytes, max_width=1920)
            >>> # Resize to smaller thumbnail
            >>> thumbnail = capture.resize_image(img_bytes, max_width=640)
        """
        if max_width <= 0:
            raise ValueError(f"max_width must be positive. Got: {max_width}")

        try:
            # Load image
            img = Image.open(io.BytesIO(image_bytes))

            # Check if resize needed
            if img.width <= max_width:
                # Already small enough, return original
                return image_bytes

            # Calculate new dimensions maintaining aspect ratio
            ratio = max_width / img.width
            new_height = int(img.height * ratio)

            # Resize with high-quality Lanczos filter
            img = img.resize((max_width, new_height), Image.Resampling.LANCZOS)

            # Convert to PNG bytes
            buffer = io.BytesIO()
            img.save(buffer, format="PNG", optimize=True)
            return buffer.getvalue()

        except Exception as e:
            if "cannot identify image file" in str(e):
                raise ValueError(f"Invalid image data provided: {e}") from e
            raise RuntimeError(f"Failed to resize image: {e}") from e

    def list_displays(self: "ScreenCapture") -> list[dict]:
        """List available displays with resolution information.

        Returns:
            List of display information dictionaries. Each dict contains:
            - id: Monitor index (use with capture methods)
            - width: Width in pixels
            - height: Height in pixels
            - left: Left position (for multi-monitor setups)
            - top: Top position (for multi-monitor setups)

        Example:
            >>> capture = ScreenCapture()
            >>> displays = capture.list_displays()
            >>> for display in displays:
            ...     print(f"Display {display['id']}: {display['width']}x{display['height']}")
            Display 0: 3840x1080  # All monitors combined
            Display 1: 1920x1080  # Primary monitor
            Display 2: 1920x1080  # Secondary monitor
        """
        try:
            with mss() as sct:
                displays = []
                for idx, monitor in enumerate(sct.monitors):
                    displays.append(
                        {
                            "id": idx,
                            "width": monitor["width"],
                            "height": monitor["height"],
                            "left": monitor.get("left", 0),
                            "top": monitor.get("top", 0),
                        }
                    )
                return displays
        except Exception as e:
            raise RuntimeError(f"Failed to list displays: {e}") from e
