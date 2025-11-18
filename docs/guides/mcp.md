# MCP Integration Guide

Enable Claude Code to capture your screen during conversations using the Model Context Protocol (MCP).

---

## What is MCP?

**Model Context Protocol (MCP)** is a standard for connecting AI assistants with external tools and data sources.

With screen-agent's MCP server, Claude Code can:

- Capture your screen on request
- Analyze UI layouts and designs
- Help debug by seeing error messages
- Assist with documentation by viewing your screens
- Compare before/after states

---

## Setup

### 1. Install screen-agent

First, install screen-agent if you haven't already:

=== "Using uv"

    ```bash
    cd ~/workspace/screen-agent
    uv pip install -e .
    ```

=== "Using pip"

    ```bash
    pip install -e ~/workspace/screen-agent
    ```

### 2. Configure Claude Code

Add screen-agent to your Claude Code MCP servers.

=== "Via Settings UI"

    1. Open Claude Code settings
    2. Navigate to **MCP Servers**
    3. Click **Add Server**
    4. Enter:
        - Name: `screen-agent`
        - Command: `uv`
        - Args: `["run", "python", "-m", "screen_agent.server"]`
        - Working Directory: `/Users/ken/workspace/screen-agent`

=== "Edit Config Directly"

    Edit `~/.config/claude/config.json`:

    ```json
    {
      "mcpServers": {
        "screen-agent": {
          "command": "uv",
          "args": ["run", "python", "-m", "screen_agent.server"],
          "cwd": "/Users/ken/workspace/screen-agent"
        }
      }
    }
    ```

!!! tip "Path to screen-agent"
    Replace `/Users/ken/workspace/screen-agent` with your actual screen-agent installation path.

### 3. Restart Claude Code

After configuration, restart Claude Code for changes to take effect.

### 4. Verify Tools Available

In a Claude Code conversation, ask:

```
What tools do you have available?
```

Claude should mention `capture_screen` and `list_displays` tools.

---

## Usage in Conversations

### Basic Screenshot

Simply ask Claude to capture your screen:

=== "Natural Language"

    ```
    User: Can you see my screen? Please capture it.

    Claude: I'll capture your screen now.
    [Uses capture_screen tool]

    I can see your screen. It shows...
    ```

=== "Direct Request"

    ```
    User: Capture my screen and analyze the layout.

    Claude: [Captures screen automatically]

    Your screen shows a web application with:
    - Navigation bar at the top
    - Sidebar on the left
    - Main content area...
    ```

### Region Capture

Ask Claude to capture specific areas:

```
User: Capture just the top-left corner of my screen (640x480 pixels).

Claude: I'll capture that region.
[Calls capture_screen with region="0,0,640,480"]

I've captured the top-left corner showing...
```

### Format Selection

Request specific image formats:

```
User: Take a screenshot as JPEG to save bandwidth.

Claude: [Captures as JPEG]

Screenshot captured in JPEG format. I can see...
```

### Multi-Monitor

Work with multiple displays:

```
User: I have two monitors. Show me which displays you see, then capture my secondary monitor.

Claude: Let me check your displays first.
[Calls list_displays]

You have:
- Display 0: 1920x1080 (Primary)
- Display 1: 2560x1440 (Secondary)

Now capturing your secondary monitor...
[Calls capture_screen with monitor=1]

Your secondary display shows...
```

---

## Use Cases

### UI/UX Analysis

Get design feedback from Claude:

```
User: I'm working on a web app design. Can you review it?

Claude: [Captures screen]

Looking at your design:

**Layout**: Clean organization with clear hierarchy
**Typography**: Good readability, consistent sizing
**Color**: High contrast, accessible
**Spacing**: Generous whitespace around elements

**Suggestions**:
1. Increase button size for better touch targets
2. Add more contrast to secondary text
3. Consider mobile responsive behavior
```

### Debugging

Show Claude errors for help:

```
User: I'm getting an error. Let me show you.

Claude: [Captures screen]

I can see the error message:
"TypeError: Cannot read property 'map' of undefined"

This error typically means...
To fix it:
1. Check that data is loaded before mapping
2. Add a null check...
```

### Documentation Generation

Create docs from your interface:

```
User: Help me write documentation for this feature. Here's my screen.

Claude: [Captures screen]

Based on your interface, here's documentation:

## User Profile Settings

This feature allows users to manage their account settings.

### Accessing Settings
1. Click the profile icon in the top-right corner
2. Select "Settings" from the dropdown menu
3. The settings panel will display...

### Available Options
- **Profile Information**: Update name, email...
```

### Design Comparison

Compare before/after changes:

```
User: I'm about to make design changes. Capture the current state first.

Claude: [Captures screen]
Current state captured. I can see the interface with blue buttons and left-aligned navigation.

User: [makes changes] Okay, capture again and compare.

Claude: [Captures screen again]

Comparing the two versions:

**Changes I notice**:
1. Buttons changed from blue to green
2. Navigation moved from left to top
3. Typography increased in size
4. More whitespace added

**Impact**:
- Green buttons stand out more
- Top navigation saves horizontal space
- Larger text improves readability
```

---

## Tool Reference

### capture_screen

Capture a screenshot and return as base64-encoded image.

**Parameters:**

- `region` (string, optional) - Region to capture as `"x,y,width,height"`
- `format` (string, optional) - Image format: `"png"` or `"jpg"` (default: `"png"`)
- `max_width` (int, optional) - Maximum width for resizing (default: `1920`)
- `monitor` (int, optional) - Monitor number to capture (default: `0`)

**Returns:** Base64-encoded image string

**Examples:**

```python
# Full screen (primary monitor)
capture_screen()

# Specific region
capture_screen(region="0,0,640,480")

# JPEG format
capture_screen(format="jpg")

# Secondary monitor
capture_screen(monitor=1)

# Combined options
capture_screen(region="100,100,800,600", format="jpg", max_width=1280)
```

### list_displays

List available displays with resolution information.

**Parameters:** None

**Returns:** List of display information dictionaries

**Example response:**

```json
[
  {"id": 0, "width": 1920, "height": 1080},
  {"id": 1, "width": 2560, "height": 1440}
]
```

---

## Advanced Workflows

### Periodic Monitoring

Ask Claude to monitor changes over time:

```
User: Capture my screen every minute for the next 5 minutes and track what changes.

Claude: I'll monitor your screen. Starting now...

[Capture 1 at 0:00]
Initial state: Browser showing code editor

[Capture 2 at 1:00]
Change detected: New file opened in editor

[Capture 3 at 2:00]
Change detected: Terminal window appeared

[Captures continue...]

Summary of changes over 5 minutes:
1. 0:00 - Started with code editor
2. 1:00 - Opened new file
3. 2:00 - Ran terminal command
...
```

### Multi-Step Testing

Guide Claude through test workflows:

```
User: I'm going to test this form. Help me capture each step.

Claude: I'll capture each step. Ready for the first screenshot.

User: [shows initial form]

Claude: [Captures]
Step 1 captured: Empty form with all fields visible.

User: [fills in name field]

Claude: [Captures]
Step 2 captured: Name field populated with "John Doe".

User: [submits form]

Claude: [Captures]
Step 3 captured: Success message displayed.

Complete workflow:
1. Initial state → 2. Data entry → 3. Submission → 4. Confirmation
```

### Accessibility Review

Get accessibility feedback:

```
User: Review my interface for accessibility issues.

Claude: [Captures screen]

**Accessibility Analysis**:

✅ **Good**:
- High contrast text (7:1 ratio)
- Proper heading hierarchy
- Semantic HTML structure

⚠️ **Needs Attention**:
- Button text too small (10px, should be 16px+)
- Focus indicators not visible
- Color-only information (red/green status)

🔧 **Recommendations**:
1. Increase button text to 16px minimum
2. Add visible focus outlines (2px solid)
3. Add icons alongside color indicators
4. Ensure touch targets are 44x44px minimum
```

---

## Tips and Best Practices

### Privacy Considerations

!!! warning "Screen Contents"
    Screenshots capture **everything** visible on screen, including:
    - Personal information
    - Open tabs and windows
    - Notifications
    - System information

    Be mindful of sensitive content before asking Claude to capture.

### Performance

**Capture times:**

- Full screen: ~500ms
- Region capture: ~200ms
- Large images: Auto-resized to < 2MB
- JPEG encoding: Faster for complex images

**For best performance:**

- Use region capture for specific areas
- Use JPEG for photos or complex screens
- Reduce max_width for faster processing

### Image Quality

**PNG vs JPEG:**

| Format | Best For | Quality | Size |
|--------|----------|---------|------|
| PNG | UI, text, screenshots | Lossless | Larger |
| JPEG | Photos, complex images | Lossy | Smaller |

**Default:** PNG for best quality

### Region Coordinates

!!! info "Coordinate System"
    - **Origin**: (0,0) is top-left corner
    - **Format**: `"x,y,width,height"`
    - **Units**: Pixels

**Finding coordinates:**

1. Use built-in screenshot tools
2. Ask Claude to list displays first
3. Calculate regions based on screen size

---

## Troubleshooting

### Tool Not Available

**Symptom:** Claude says "I don't have access to screen capture tools"

**Solutions:**

1. Check MCP server is configured in Claude Code settings
2. Verify screen-agent is installed: `screen-agent --help`
3. Restart Claude Code after configuration changes
4. Check Claude Code logs for MCP connection errors

### Permission Errors

**Symptom:** "Screen capture permission denied"

**Solution (macOS):**

1. Open **System Preferences**
2. Go to **Security & Privacy** → **Privacy** → **Screen Recording**
3. Add Claude Code or your terminal to allowed apps
4. Restart the application

### Invalid Region

**Symptom:** "Invalid region format" or "Region out of bounds"

**Solutions:**

1. Check region syntax: `"x,y,width,height"` (with quotes, with commas)
2. Verify coordinates are within screen bounds
3. Ask Claude to `list_displays` first to see screen dimensions
4. Remember: origin (0,0) is top-left corner

### Image Too Large

**Symptom:** Long processing time or memory errors

**Solutions:**

1. Capture smaller regions instead of full screen
2. Use lower max_width: `max_width=1280` or `max_width=1024`
3. Use JPEG format for smaller file sizes
4. Update screen-agent to latest version

---

## Next Steps

- **[CLI Usage](cli.md)** - Learn command-line interface
- **[Python API](python-api.md)** - Integrate into your projects
- **[Troubleshooting](../troubleshooting.md)** - Common issues and solutions
- **[API Reference](../reference/api.md)** - Detailed API documentation
