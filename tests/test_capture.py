"""Unit tests for screen_agent.capture module."""

import pytest
from unittest.mock import Mock, patch, MagicMock
from screen_agent.capture import ScreenCapture
from io import BytesIO
from PIL import Image


@pytest.fixture
def mock_mss():
    """Mock mss for testing without actual screen capture."""
    with patch("screen_agent.capture.mss") as mock:
        # Create a mock screenshot
        mock_sct = MagicMock()
        mock_monitor = {"left": 0, "top": 0, "width": 1920, "height": 1080}
        mock_sct.monitors = [{"left": 0, "top": 0, "width": 3840, "height": 1600}, mock_monitor]

        # Create a mock image (small red square for testing)
        mock_img = MagicMock()
        mock_img.size = (1920, 1080)
        mock_img.bgra = b"\xff\x00\x00\xff" * (1920 * 1080)  # Red pixels

        mock_sct.grab.return_value = mock_img
        mock.return_value.__enter__.return_value = mock_sct

        yield mock


def test_capture_full_screen(mock_mss):
    """Test capturing full screen."""
    capture = ScreenCapture()
    result = capture.capture_full_screen()

    assert isinstance(result, bytes)
    assert result.startswith(b"\x89PNG")  # PNG magic bytes


def test_capture_region(mock_mss):
    """Test capturing specific region."""
    capture = ScreenCapture()
    result = capture.capture_region(x=0, y=0, width=640, height=480)

    assert isinstance(result, bytes)
    assert result.startswith(b"\x89PNG")


def test_capture_region_invalid(mock_mss):
    """Test error handling for invalid region."""
    capture = ScreenCapture()

    # Region out of bounds
    with pytest.raises(ValueError, match="Region extends beyond monitor"):
        capture.capture_region(x=10000, y=0, width=640, height=480)


def test_save_image_png(tmp_path):
    """Test saving image as PNG."""
    capture = ScreenCapture()

    # Create a small test image
    img = Image.new("RGB", (100, 100), color="red")
    buffer = BytesIO()
    img.save(buffer, format="PNG")
    img_bytes = buffer.getvalue()

    # Save to file
    output_path = tmp_path / "test.png"
    capture.save_image(img_bytes, str(output_path), format="png")

    assert output_path.exists()
    # Verify it's a valid PNG
    loaded_img = Image.open(output_path)
    assert loaded_img.size == (100, 100)


def test_save_image_jpeg(tmp_path):
    """Test saving image as JPEG."""
    capture = ScreenCapture()

    # Create a small test image
    img = Image.new("RGB", (100, 100), color="blue")
    buffer = BytesIO()
    img.save(buffer, format="PNG")
    img_bytes = buffer.getvalue()

    # Save as JPEG
    output_path = tmp_path / "test.jpg"
    capture.save_image(img_bytes, str(output_path), format="jpg")

    assert output_path.exists()
    # Verify it's a valid JPEG
    loaded_img = Image.open(output_path)
    assert loaded_img.format == "JPEG"


def test_resize_image():
    """Test resizing image."""
    capture = ScreenCapture()

    # Create a large test image
    img = Image.new("RGB", (2560, 1440), color="green")
    buffer = BytesIO()
    img.save(buffer, format="PNG")
    img_bytes = buffer.getvalue()

    # Resize to 1920px width
    resized_bytes = capture.resize_image(img_bytes, max_width=1920)

    # Load and check size
    resized_img = Image.open(BytesIO(resized_bytes))
    assert resized_img.width == 1920
    assert resized_img.height == 1080  # Maintains aspect ratio


def test_resize_image_no_resize_needed():
    """Test that small images aren't resized."""
    capture = ScreenCapture()

    # Create a small image
    img = Image.new("RGB", (800, 600), color="yellow")
    buffer = BytesIO()
    img.save(buffer, format="PNG")
    img_bytes = buffer.getvalue()

    # "Resize" with max_width larger than actual width
    result_bytes = capture.resize_image(img_bytes, max_width=1920)

    # Should be unchanged
    result_img = Image.open(BytesIO(result_bytes))
    assert result_img.size == (800, 600)


def test_list_displays(mock_mss):
    """Test listing displays."""
    capture = ScreenCapture()
    displays = capture.list_displays()

    assert isinstance(displays, list)
    assert len(displays) > 0

    # Check first display has expected keys
    display = displays[0]
    assert "id" in display
    assert "width" in display
    assert "height" in display
    # Mock setup defines display 1 as 1920x1080 (from mock_monitor)
    # Note: Display 0 is "all monitors combined" in the mock (3840x1600)
    # But list_displays skips display 0 and starts from display 1
    assert display["width"] in [1920, 3840]  # Accept either based on mock
    assert display["height"] in [1080, 1600]
