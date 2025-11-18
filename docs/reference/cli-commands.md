# CLI Command Reference

Complete reference for all screen-agent CLI commands.

---

## Global Options

```bash
screen-agent [OPTIONS] COMMAND [ARGS]...
```

**Options:**

- `--help` - Show help message and exit
- `--version` - Show version and exit

---

## Commands

### capture

Capture a screenshot.

```bash
screen-agent capture [OPTIONS]
```

**Options:**

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `-o, --output` | PATH | `screenshot.png` | Output file path |
| `-f, --format` | `png`\|`jpg` | `png` | Image format |
| `-r, --region` | TEXT | None | Region as `"x,y,width,height"` |
| `--max-width` | INTEGER | `1920` | Maximum width for resizing |
| `--monitor` | INTEGER | `0` | Monitor number |
| `--help` | | | Show command help |

**Examples:**

```bash
# Basic capture
screen-agent capture

# Specify output
screen-agent capture -o ~/Desktop/capture.png

# Region capture
screen-agent capture -r "0,0,640,480"

# JPEG format
screen-agent capture -f jpg

# Secondary monitor
screen-agent capture --monitor 1

# Combined options
screen-agent capture -r "100,100,800,600" -f jpg --max-width 1280 -o custom.jpg
```

**Exit Codes:**

- `0` - Success
- `1` - Error (permission denied, invalid region, etc.)

---

### list-displays

List available displays with resolution information.

```bash
screen-agent list-displays [OPTIONS]
```

**Options:**

| Option | Description |
|--------|-------------|
| `--help` | Show command help |

**Output Format:**

```
Display <id>: <width>x<height> (Primary|Secondary)
```

**Example:**

```bash
$ screen-agent list-displays
Display 0: 1920x1080 (Primary)
Display 1: 2560x1440 (Secondary)
```

**Exit Codes:**

- `0` - Success
- `1` - Error

---

## Parameter Details

### region

Format: `"x,y,width,height"`

- `x` - X coordinate of top-left corner (pixels)
- `y` - Y coordinate of top-left corner (pixels)
- `width` - Width of region (pixels)
- `height` - Height of region (pixels)

**Coordinate System:**

- Origin (0,0) is top-left corner of screen
- X increases to the right
- Y increases downward

**Examples:**

```bash
# Top-left corner, 640x480
screen-agent capture -r "0,0,640,480"

# Center of 1920x1080 screen (640x480 region)
screen-agent capture -r "640,300,640,480"

# Custom region
screen-agent capture -r "100,100,800,600"
```

### format

Image format for output file.

**Options:**

- `png` - PNG format (lossless, larger files)
- `jpg` - JPEG format (lossy, smaller files)

**When to use:**

- **PNG**: UI screenshots, text, diagrams
- **JPEG**: Photos, complex images, when file size matters

### max-width

Maximum width for automatic resizing (pixels).

- Images wider than this are resized proportionally
- Images smaller than this are not upscaled
- Default: `1920` (standard HD width)
- Set very high (e.g., `999999`) to disable resizing

**Examples:**

```bash
# Standard resize (1920px)
screen-agent capture

# Smaller (1280px)
screen-agent capture --max-width 1280

# No resize (full resolution)
screen-agent capture --max-width 999999
```

### monitor

Monitor number to capture from (0-indexed).

- `0` - Primary monitor (default)
- `1` - Secondary monitor
- etc.

Use `screen-agent list-displays` to see available monitors.

---

## Environment Variables

Currently, screen-agent does not use environment variables for configuration.

---

## Configuration Files

Currently, screen-agent does not support configuration files. All options must be specified via command-line arguments.

---

## Exit Codes

| Code | Meaning |
|------|---------|
| `0` | Success |
| `1` | Error (see error message for details) |

---

## Examples by Use Case

### Documentation

```bash
# Capture full screen
screen-agent capture -o docs/screenshot.png

# Capture with timestamp
screen-agent capture -o "docs/screenshot-$(date +%Y%m%d-%H%M%S).png"
```

### Testing

```bash
# Capture before test
screen-agent capture -o before.png

# Capture after test
screen-agent capture -o after.png
```

### Specific UI Element

```bash
# Find element coordinates first, then capture
screen-agent capture -r "100,200,400,300" -o element.png
```

### All Monitors

```bash
# Capture each monitor separately
screen-agent list-displays
screen-agent capture --monitor 0 -o monitor1.png
screen-agent capture --monitor 1 -o monitor2.png
```

---

## Next Steps

- **[CLI Usage Guide](../guides/cli.md)** - Detailed usage examples and workflows
- **[Troubleshooting](../troubleshooting.md)** - Common issues and solutions
