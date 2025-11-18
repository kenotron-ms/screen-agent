# API Reference

Complete Python API reference for screen-agent.

---

## Module: `screen_agent`

The main module exports the core `ScreenCapture` class.

```python
from screen_agent import ScreenCapture
```

---

## Class: `ScreenCapture`

Main interface for screen capture operations.

### Constructor

```python
ScreenCapture()
```

Create a new screen capture instance.

**Parameters:** None

**Example:**

```python
from screen_agent import ScreenCapture

capture = ScreenCapture()
```

---

### Methods

#### `capture_full_screen`

Capture entire screen.

```python
def capture_full_screen(self, monitor: int = 0) -> bytes
```

**Parameters:**

- `monitor` (int, optional) - Monitor number to capture (default: 0)

**Returns:** `bytes` - PNG image data

**Raises:**

- `PermissionError` - Screen recording permission denied (macOS)
- `ValueError` - Invalid monitor number

**Example:**

```python
capture = ScreenCapture()
image_bytes = capture.capture_full_screen()
```

---

#### `capture_region`

Capture specific region of screen.

```python
def capture_region(self, x: int, y: int, width: int, height: int, monitor: int = 0) -> bytes
```

**Parameters:**

- `x` (int) - X coordinate of top-left corner
- `y` (int) - Y coordinate of top-left corner
- `width` (int) - Width of region in pixels
- `height` (int) - Height of region in pixels
- `monitor` (int, optional) - Monitor number (default: 0)

**Returns:** `bytes` - PNG image data

**Raises:**

- `ValueError` - Invalid coordinates or region out of bounds
- `PermissionError` - Screen recording permission denied

**Example:**

```python
capture = ScreenCapture()
image_bytes = capture.capture_region(x=0, y=0, width=640, height=480)
```

---

#### `save_image`

Save image bytes to file.

```python
def save_image(self, image_bytes: bytes, path: str, format: str = "png") -> None
```

**Parameters:**

- `image_bytes` (bytes) - Image data to save
- `path` (str) - Output file path
- `format` (str, optional) - Image format: `"png"` or `"jpg"` (default: `"png"`)

**Returns:** None

**Raises:**

- `ValueError` - Unsupported format
- `IOError` - Cannot write to file

**Example:**

```python
capture = ScreenCapture()
image_bytes = capture.capture_full_screen()
capture.save_image(image_bytes, "screenshot.png", format="png")
```

---

#### `resize_image`

Resize image if width exceeds maximum.

```python
def resize_image(self, image_bytes: bytes, max_width: int = 1920) -> bytes
```

**Parameters:**

- `image_bytes` (bytes) - Image data to resize
- `max_width` (int, optional) - Maximum width in pixels (default: 1920)

**Returns:** `bytes` - Resized image data (or original if already smaller)

**Raises:**

- `ValueError` - Invalid image data

**Notes:**

- Maintains aspect ratio
- Does not upscale images smaller than max_width
- Always returns PNG format

**Example:**

```python
capture = ScreenCapture()
image_bytes = capture.capture_full_screen()
resized = capture.resize_image(image_bytes, max_width=1280)
```

---

#### `list_displays`

List available displays.

```python
def list_displays(self) -> list[dict]
```

**Parameters:** None

**Returns:** `list[dict]` - List of display information dictionaries

Each dictionary contains:

- `id` (int) - Display number
- `width` (int) - Display width in pixels
- `height` (int) - Display height in pixels

**Example:**

```python
capture = ScreenCapture()
displays = capture.list_displays()

for display in displays:
    print(f"Display {display['id']}: {display['width']}x{display['height']}")

# Output:
# Display 0: 1920x1080
# Display 1: 2560x1440
```

---

## Type Hints

All methods include type hints for parameters and return values:

```python
from screen_agent import ScreenCapture

capture: ScreenCapture = ScreenCapture()
image_bytes: bytes = capture.capture_full_screen()
displays: list[dict] = capture.list_displays()
```

---

## Error Handling

### Common Exceptions

**PermissionError** - macOS screen recording permission denied

```python
try:
    image_bytes = capture.capture_full_screen()
except PermissionError as e:
    print(f"Permission denied: {e}")
    print("Grant Screen Recording permission in System Preferences")
```

**ValueError** - Invalid parameters

```python
try:
    image_bytes = capture.capture_region(x=-100, y=0, width=640, height=480)
except ValueError as e:
    print(f"Invalid parameters: {e}")
```

**IOError** - File operation failed

```python
try:
    capture.save_image(image_bytes, "/readonly/path/file.png")
except IOError as e:
    print(f"Cannot save file: {e}")
```

---

## Usage Examples

### Basic Capture and Save

```python
from screen_agent import ScreenCapture

capture = ScreenCapture()
image_bytes = capture.capture_full_screen()
capture.save_image(image_bytes, "screenshot.png")
```

### Capture with Error Handling

```python
from screen_agent import ScreenCapture

capture = ScreenCapture()

try:
    image_bytes = capture.capture_full_screen()
    capture.save_image(image_bytes, "screenshot.png")
    print("Screenshot saved successfully")
except PermissionError:
    print("Error: Screen recording permission denied")
except Exception as e:
    print(f"Error: {e}")
```

### Capture All Monitors

```python
from screen_agent import ScreenCapture

capture = ScreenCapture()
displays = capture.list_displays()

for display in displays:
    display_id = display['id']
    image_bytes = capture.capture_full_screen(monitor=display_id)
    capture.save_image(image_bytes, f"monitor_{display_id}.png")
```

### Capture and Resize

```python
from screen_agent import ScreenCapture

capture = ScreenCapture()
image_bytes = capture.capture_full_screen()

# Resize to max 1280px width
small = capture.resize_image(image_bytes, max_width=1280)
capture.save_image(small, "small.png")

# Save original too
capture.save_image(image_bytes, "full.png")
```

### Region Capture Loop

```python
from screen_agent import ScreenCapture
import time

capture = ScreenCapture()

# Capture same region 10 times, 1 second apart
for i in range(10):
    image_bytes = capture.capture_region(x=0, y=0, width=640, height=480)
    capture.save_image(image_bytes, f"capture_{i:02d}.png")
    time.sleep(1)
```

---

## Integration Examples

### With Pillow (PIL)

```python
from screen_agent import ScreenCapture
from PIL import Image
import io

capture = ScreenCapture()
image_bytes = capture.capture_full_screen()

# Convert to PIL Image
image = Image.open(io.BytesIO(image_bytes))

# Now use PIL methods
width, height = image.size
print(f"Image size: {width}x{height}")
```

### With NumPy/OpenCV

```python
from screen_agent import ScreenCapture
import numpy as np
from PIL import Image
import io

capture = ScreenCapture()
image_bytes = capture.capture_full_screen()

# Convert to numpy array
image = Image.open(io.BytesIO(image_bytes))
array = np.array(image)

print(f"Array shape: {array.shape}")
```

### Custom Processing Pipeline

```python
from screen_agent import ScreenCapture
from PIL import Image, ImageEnhance
import io

def process_screenshot(image_bytes: bytes) -> bytes:
    """Apply custom processing to screenshot."""
    # Load image
    image = Image.open(io.BytesIO(image_bytes))

    # Enhance contrast
    enhancer = ImageEnhance.Contrast(image)
    image = enhancer.enhance(1.5)

    # Convert back to bytes
    output = io.BytesIO()
    image.save(output, format='PNG')
    return output.getvalue()

capture = ScreenCapture()
image_bytes = capture.capture_full_screen()
processed = process_screenshot(image_bytes)
capture.save_image(processed, "enhanced.png")
```

---

## Next Steps

- **[Python API Guide](../guides/python-api.md)** - Detailed usage guide
- **[CLI Commands](cli-commands.md)** - CLI reference
- **Source Code**: `screen_agent/capture.py` - Implementation details
