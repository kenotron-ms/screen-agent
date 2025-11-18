# CLI Usage Guide

Complete guide to using screen-agent from the command line.

---

## Overview

The screen-agent CLI provides scriptable access to screen capture functionality. Perfect for:

- Automation and workflows
- Documentation generation
- Testing and QA
- Screenshot organization

---

## Basic Commands

### capture

Capture screenshots with flexible options.

```bash
screen-agent capture [OPTIONS]
```

**Options:**

- `-o, --output PATH` - Output file path (default: `screenshot.png`)
- `-f, --format [png|jpg]` - Image format (default: `png`)
- `-r, --region TEXT` - Region as `"x,y,width,height"`
- `--max-width INT` - Max width for resizing (default: 1920)
- `--monitor INT` - Monitor number (default: 0)

### list-displays

List available displays with resolution information.

```bash
screen-agent list-displays
```

---

## Examples

### Full Screen Capture

=== "Default"

    ```bash
    # Capture to screenshot.png
    screen-agent capture
    ```

=== "Custom Output"

    ```bash
    # Specify output path
    screen-agent capture -o ~/Desktop/capture.png
    ```

=== "JPEG Format"

    ```bash
    # Save as JPEG (smaller file size)
    screen-agent capture -o screenshot.jpg -f jpg
    ```

### Region Capture

Capture specific areas of your screen:

=== "Top-Left Corner"

    ```bash
    # 640x480 from origin
    screen-agent capture -r "0,0,640,480" -o corner.png
    ```

=== "Center Region"

    ```bash
    # Center of 1920x1080 screen
    screen-agent capture -r "640,300,640,480" -o center.png
    ```

=== "Custom Region"

    ```bash
    # Any region: x,y,width,height
    screen-agent capture -r "100,100,800,600" -o custom.png
    ```

!!! tip "Finding Coordinates"
    - Use macOS Screenshot app (Cmd+Shift+4) to see pixel coordinates
    - Format is `"x,y,width,height"` (not x1,y1,x2,y2)
    - Origin (0,0) is top-left corner

### Multi-Monitor

Work with multiple displays:

=== "List Displays"

    ```bash
    screen-agent list-displays
    ```

    Output:
    ```
    Display 0: 1920x1080 (Primary)
    Display 1: 2560x1440 (Secondary)
    ```

=== "Capture Specific Monitor"

    ```bash
    # Capture secondary display
    screen-agent capture --monitor 1 -o secondary.png
    ```

=== "All Monitors"

    ```bash
    # Capture each display separately
    screen-agent capture --monitor 0 -o primary.png
    screen-agent capture --monitor 1 -o secondary.png
    ```

### Image Resizing

Control output image size:

=== "Auto Resize (Default)"

    ```bash
    # Automatically resize to max 1920px width
    screen-agent capture -o screenshot.png
    ```

=== "Custom Max Width"

    ```bash
    # Resize to max 1280px width
    screen-agent capture --max-width 1280 -o small.png
    ```

=== "Full Resolution"

    ```bash
    # No resizing (full resolution)
    screen-agent capture --max-width 999999 -o fullres.png
    ```

---

## Common Workflows

### Quick Screenshot and View

=== "macOS"

    ```bash
    screen-agent capture && open screenshot.png
    ```

=== "Linux"

    ```bash
    screen-agent capture && xdg-open screenshot.png
    ```

=== "Windows"

    ```bash
    screen-agent capture && start screenshot.png
    ```

### Screenshot with Timestamp

Organize screenshots by date/time:

```bash
screen-agent capture -o "screenshot-$(date +%Y%m%d-%H%M%S).png"
```

Example output: `screenshot-20250118-143022.png`

### Batch Region Capture

Capture multiple regions in sequence:

```bash
#!/bin/bash
# capture-regions.sh

screen-agent capture -r "0,0,640,480" -o top-left.png
screen-agent capture -r "1280,0,640,480" -o top-right.png
screen-agent capture -r "0,600,640,480" -o bottom-left.png
screen-agent capture -r "1280,600,640,480" -o bottom-right.png

echo "All regions captured!"
```

### Documentation Screenshot Script

Automate screenshot capture for documentation:

```bash
#!/bin/bash
# demo-capture.sh - Interactive demo screenshot capture

echo "Demo Screenshot Capture"
echo "Press Enter after each step..."

# Initial state
read -p "Step 1: Show initial state..."
screen-agent capture -o docs/step1-start.png

# After action
read -p "Step 2: After clicking button..."
screen-agent capture -o docs/step2-action.png

# Final state
read -p "Step 3: Final result..."
screen-agent capture -o docs/step3-result.png

echo "✅ Demo screenshots saved to docs/"
```

### Automated Test Screenshots

Capture screenshots during automated tests:

```bash
#!/bin/bash
# test-capture.sh - Capture test execution

# Start test
echo "Running tests..."

# Capture before
screen-agent capture -o test-screenshots/before.png

# Run your test command
./run-tests.sh

# Capture after
screen-agent capture -o test-screenshots/after.png

echo "Test screenshots saved"
```

---

## Tips and Best Practices

### Format Selection

**When to use PNG:**

- UI screenshots (text, sharp edges)
- Screenshots for analysis
- When you need lossless quality
- Default choice for most cases

**When to use JPEG:**

- Photos or complex images
- When file size matters
- Screenshots with many colors/gradients
- When "good enough" quality is fine

### Region Coordinates

!!! info "Coordinate System"
    - **Origin**: (0,0) is top-left corner
    - **Format**: `"x,y,width,height"`
    - **Not**: x1,y1,x2,y2 (common mistake)

**Finding coordinates:**

1. Use built-in screenshot tools to see pixel positions
2. Calculate: `width = x2 - x1`, `height = y2 - y1`
3. Verify with `list-displays` to ensure within bounds

### File Paths

All path types work:

```bash
# Relative path (current directory)
screen-agent capture -o screenshot.png

# Absolute path
screen-agent capture -o /Users/you/Desktop/screenshot.png

# Home directory
screen-agent capture -o ~/Desktop/screenshot.png

# Subdirectory (creates if needed)
screen-agent capture -o screenshots/capture.png
```

### Performance

Typical timings:

- **Full screen capture**: ~500ms (1080p)
- **Region capture**: ~200ms (typical region)
- **Image resize**: ~100ms (to 1920px width)
- **Total**: Usually < 1 second

For batch operations, region capture is faster than full screen.

---

## Advanced Usage

### Screenshot on Error

Capture screen when command fails:

```bash
#!/bin/bash
# run-with-screenshot.sh

if ! ./my-command; then
    echo "Command failed! Capturing screenshot..."
    screen-agent capture -o error-$(date +%s).png
    exit 1
fi
```

### Periodic Capture

Take screenshots at intervals (manual loop):

```bash
#!/bin/bash
# periodic-capture.sh - Capture every 30 seconds

for i in {1..10}; do
    screen-agent capture -o "capture-$i.png"
    echo "Captured #$i"
    sleep 30
done
```

### Compare Before/After

Script for capturing before/after states:

```bash
#!/bin/bash
# compare-workflow.sh

echo "Capture BEFORE state"
read -p "Press Enter when ready..."
screen-agent capture -o before.png

echo "Make your changes now"
read -p "Press Enter when done..."
screen-agent capture -o after.png

echo "Screenshots saved: before.png and after.png"
```

---

## Command Reference

### capture

```
screen-agent capture [OPTIONS]

Options:
  -o, --output PATH          Output file path [default: screenshot.png]
  -f, --format [png|jpg]     Image format [default: png]
  -r, --region TEXT          Region as "x,y,width,height"
  --max-width INTEGER        Max width for resizing [default: 1920]
  --monitor INTEGER          Monitor number [default: 0]
  --help                     Show this message and exit
```

### list-displays

```
screen-agent list-displays

Options:
  --help  Show this message and exit
```

---

## Troubleshooting

**Permission denied (macOS)**

```
Error: Screen capture permission denied
```

Fix: Grant Screen Recording permission in System Preferences → Security & Privacy → Privacy → Screen Recording

**Invalid region**

```
Error: Invalid region format
```

Fix: Use format `"x,y,width,height"` with quotes and commas

**Monitor not found**

```
Error: Monitor 2 not found
```

Fix: Run `screen-agent list-displays` to see available monitors

**File cannot be saved**

```
Error: Cannot write to /path/to/file
```

Fix: Check directory exists and you have write permission

For more help, see [Troubleshooting](../troubleshooting.md).

---

## Next Steps

- **[MCP Integration](mcp.md)** - Use screen-agent with Claude Code
- **[Python API](python-api.md)** - Integrate into your Python projects
- **[API Reference](../reference/api.md)** - Detailed API documentation
