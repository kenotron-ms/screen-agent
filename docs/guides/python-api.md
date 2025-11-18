# Python API Guide

Use screen-agent as a Python library in your own projects.

---

## Overview

The screen-agent Python API provides programmatic access to screen capture functionality. Perfect for:

- Custom automation scripts
- Integration into existing Python projects
- Building tools on top of screen capture
- Automated testing and monitoring

---

## Installation

Install screen-agent as a Python package:

```bash
uv pip install -e ~/workspace/screen-agent
```

---

## Quick Start

```python
from screen_agent import ScreenCapture

# Create capture instance
capture = ScreenCapture()

# Capture full screen
image_bytes = capture.capture_full_screen()

# Save image
capture.save_image(image_bytes, "screenshot.png", format="png")
```

---

## Coming Soon

Detailed documentation for the Python API is under development. For now, see:

- **[API Reference](../reference/api.md)** - Complete API documentation
- **[CLI Guide](cli.md)** - CLI examples that translate to Python API
- **Source Code**: `screen_agent/capture.py` for implementation details

---

## Basic Examples

### Capture Full Screen

```python
from screen_agent import ScreenCapture

capture = ScreenCapture()
image_bytes = capture.capture_full_screen()
capture.save_image(image_bytes, "screenshot.png")
```

### Capture Region

```python
from screen_agent import ScreenCapture

capture = ScreenCapture()
image_bytes = capture.capture_region(x=0, y=0, width=640, height=480)
capture.save_image(image_bytes, "region.png")
```

### List Displays

```python
from screen_agent import ScreenCapture

capture = ScreenCapture()
displays = capture.list_displays()

for display in displays:
    print(f"Display {display['id']}: {display['width']}x{display['height']}")
```

### Resize Image

```python
from screen_agent import ScreenCapture

capture = ScreenCapture()
image_bytes = capture.capture_full_screen()

# Resize to max 1280px width
resized_bytes = capture.resize_image(image_bytes, max_width=1280)
capture.save_image(resized_bytes, "small.png")
```

---

## Next Steps

- **[API Reference](../reference/api.md)** - Complete API documentation
- **[CLI Guide](cli.md)** - Learn CLI usage patterns
- **[MCP Guide](mcp.md)** - Use with Claude Code

---

**Full documentation coming soon. Check back for detailed guides and examples.**
