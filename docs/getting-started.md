# Getting Started

Get screen-agent up and running in 5 minutes.

---

## Installation

=== "Using uv (recommended)"

    ```bash
    cd ~/workspace/screen-agent
    uv pip install -e .
    ```

=== "Using pip"

    ```bash
    pip install -e ~/workspace/screen-agent
    ```

=== "From source"

    ```bash
    git clone https://github.com/yourusername/screen-agent.git
    cd screen-agent
    uv pip install -e .
    ```

---

## Verify Installation

Check that screen-agent is installed correctly:

```bash
screen-agent --help
```

You should see:

```
Usage: screen-agent [OPTIONS] COMMAND [ARGS]...

  Screen capture tool and MCP server

Commands:
  capture        Capture screenshot
  list-displays  List available displays
```

---

## Permissions (macOS Only)

!!! warning "Required on macOS"
    On first use, macOS will prompt for **Screen Recording permission**.

**To grant permission:**

1. Open **System Preferences**
2. Go to **Security & Privacy** → **Privacy** → **Screen Recording**
3. Add your terminal app (Terminal, iTerm2, etc.) or Claude Code
4. Restart your terminal/app after granting permission

**To verify permission is granted:**

```bash
screen-agent capture
```

If successful, you'll see: `Screenshot saved to screenshot.png`

If permission denied, you'll see an error and instructions.

---

## Your First Screenshot

### Capture Full Screen

```bash
screen-agent capture
```

This captures your primary display and saves to `screenshot.png`.

### View the Screenshot

=== "macOS"

    ```bash
    open screenshot.png
    ```

=== "Linux"

    ```bash
    xdg-open screenshot.png
    ```

=== "Windows"

    ```bash
    start screenshot.png
    ```

### Specify Output Location

```bash
screen-agent capture -o ~/Desktop/my-screenshot.png
```

### Save as JPEG (Smaller File Size)

```bash
screen-agent capture -o screenshot.jpg -f jpg
```

---

## Check Your Displays

If you have multiple monitors, list them:

```bash
screen-agent list-displays
```

Output:
```
Display 0: 1920x1080 (Primary)
Display 1: 2560x1440 (Secondary)
```

Capture from specific monitor:

```bash
screen-agent capture --monitor 1 -o secondary.png
```

---

## Capture a Region

Capture just a portion of your screen using `--region "x,y,width,height"`:

```bash
# Top-left corner, 640x480
screen-agent capture -r "0,0,640,480" -o corner.png

# Center of 1920x1080 screen
screen-agent capture -r "640,300,640,480" -o center.png
```

!!! tip "Finding Coordinates"
    - Origin (0,0) is the **top-left corner**
    - Format: `"x,y,width,height"` (not x1,y1,x2,y2)
    - Use macOS Screenshot app (Cmd+Shift+4) or similar to find coordinates

---

## Next Steps

Now that you have screen-agent working, explore the different ways to use it:

<div class="grid cards" markdown>

-   :material-server:{ .lg .middle } **MCP Integration**

    ---

    Enable AI to capture your screen in Claude Code

    [:octicons-arrow-right-24: MCP Setup](guides/mcp.md)

-   :material-console:{ .lg .middle } **CLI Guide**

    ---

    Learn advanced CLI options and workflows

    [:octicons-arrow-right-24: CLI Usage](guides/cli.md)

-   :material-code-braces:{ .lg .middle } **Python API**

    ---

    Use screen-agent in your Python scripts

    [:octicons-arrow-right-24: API Guide](guides/python-api.md)

</div>

---

## Common Issues

**"Permission denied" on macOS**

- Grant Screen Recording permission in System Preferences
- Restart your terminal after granting permission

**"Command not found: screen-agent"**

- Make sure you installed with `-e` flag: `uv pip install -e .`
- Check your PATH includes the installation directory

**"Invalid region" error**

- Verify region syntax: `"x,y,width,height"` (with quotes)
- Check coordinates are within screen bounds using `list-displays`

For more help, see [Troubleshooting](troubleshooting.md).
