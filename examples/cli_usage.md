# CLI Usage Examples

## Installation

```bash
cd ~/workspace/screen-agent
uv pip install -e .
```

## Basic Usage

### Capture Full Screen

```bash
# Capture primary display to screenshot.png (default)
screen-agent capture

# Specify output file
screen-agent capture -o ~/Desktop/capture.png

# Save as JPEG (smaller file size)
screen-agent capture -o screenshot.jpg -f jpg
```

### Capture Region

```bash
# Capture specific region (x,y,width,height)
screen-agent capture -r "0,0,1920,1080" -o region.png

# Top-left corner, 640x480
screen-agent capture -r "0,0,640,480" -o corner.png

# Center region (assuming 1920x1080 screen)
screen-agent capture -r "640,300,640,480" -o center.png
```

### Multi-Monitor

```bash
# List available displays
screen-agent list-displays

# Output:
# Display 0: 1920x1080 (Primary)
# Display 1: 2560x1440 (Secondary)

# Capture from specific monitor
screen-agent capture --monitor 1 -o secondary.png
```

### Resizing

```bash
# Automatically resize to max 1920px width (default)
screen-agent capture -o screenshot.png

# Custom max width
screen-agent capture --max-width 1280 -o small.png

# No resizing (full resolution)
screen-agent capture --max-width 999999 -o fullres.png
```

## Common Workflows

### Quick Screenshot

```bash
# Take screenshot and open it
screen-agent capture && open screenshot.png
```

### Screenshot with Timestamp

```bash
# Add timestamp to filename
screen-agent capture -o "screenshot-$(date +%Y%m%d-%H%M%S).png"
```

### Batch Capture

```bash
# Capture multiple regions
screen-agent capture -r "0,0,640,480" -o top-left.png
screen-agent capture -r "1280,0,640,480" -o top-right.png
screen-agent capture -r "0,600,640,480" -o bottom-left.png
screen-agent capture -r "1280,600,640,480" -o bottom-right.png
```

### Script Integration

```bash
#!/bin/bash
# capture-demo.sh - Capture screenshots during demo

echo "Starting demo capture..."

# Capture initial state
screen-agent capture -o demo-01-start.png

echo "Press Enter after each step..."
read

# Capture after step 1
screen-agent capture -o demo-02-step1.png
read

# Capture after step 2
screen-agent capture -o demo-03-step2.png
read

echo "Demo captures complete!"
```

## Help

```bash
# Show all commands
screen-agent --help

# Show capture options
screen-agent capture --help

# Show list-displays help
screen-agent list-displays --help
```

## Tips

1. **Format Selection**:
   - Use PNG for UI/text (lossless, larger files)
   - Use JPEG for photos/screenshots (smaller, good enough quality)

2. **Region Capture**:
   - Use a tool like macOS's built-in screenshot app to find coordinates
   - Remember: region is "x,y,width,height" not "x1,y1,x2,y2"

3. **File Paths**:
   - Relative paths work: `screenshot.png` saves to current directory
   - Absolute paths: `/Users/you/Desktop/screenshot.png`
   - Home directory: `~/Desktop/screenshot.png`

4. **Performance**:
   - Full screen capture: ~500ms
   - Region capture: ~200ms
   - Resizing adds ~100ms

5. **Troubleshooting**:
   - **Permission denied**: Grant Screen Recording permission in System Preferences → Security & Privacy → Privacy → Screen Recording
   - **Monitor not found**: Run `screen-agent list-displays` to see available monitors
   - **Invalid region**: Check coordinates are within monitor bounds
