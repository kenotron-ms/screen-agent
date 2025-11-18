# MCP Server Usage Examples

## Setup

### 1. Install screen-agent

```bash
cd ~/workspace/screen-agent
uv pip install -e .
```

### 2. Configure Claude Code

Add to your Claude Code settings (`~/.config/claude/config.json` or via Settings UI):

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

### 3. Restart Claude Code

The `capture_screen` and `list_displays` tools will now be available in conversations.

## Usage in Conversations

### Basic Screenshot

```
User: Please capture my screen and show me what you see.

Claude: I'll capture your screen now.
[Calls capture_screen tool]

Claude: I can see your screen shows [analysis of screenshot]...
```

### Region Capture

```
User: Capture just the top-left corner of my screen (640x480).

Claude: I'll capture that region.
[Calls capture_screen with region="0,0,640,480"]

Claude: I've captured the top-left corner. I can see...
```

### Format Selection

```
User: Take a screenshot as JPEG to save space.

Claude: I'll capture as JPEG.
[Calls capture_screen with format="jpg"]

Claude: Screenshot captured in JPEG format...
```

### Multi-Monitor

```
User: List my displays first, then capture my secondary monitor.

Claude: Let me check your displays.
[Calls list_displays]

Claude: You have 2 displays:
- Display 0: 1920x1080 (Primary)
- Display 1: 2560x1440 (Secondary)

Now I'll capture your secondary monitor.
[Calls capture_screen with monitor=1]

Claude: I've captured your secondary display...
```

## Use Cases

### UI/UX Analysis

```
User: Take a screenshot of my app and analyze the UI layout.

Claude: [Captures screen, analyzes]

I see your app has:
- Navigation bar at the top
- Sidebar on the left
- Main content area in center
- The color scheme is...
- Suggestions for improvement:
  1. Increase button contrast
  2. Add more whitespace
  ...
```

### Debugging

```
User: I'm getting an error. Let me show you my screen.

Claude: Please allow me to capture your screen.
[Calls capture_screen]

I can see the error message says: [transcribes error]
This error typically means...
To fix it, try...
```

### Design Review

```
User: I'm working on a mockup. Can you review it?

Claude: [Captures screen]

Looking at your mockup:
- Layout: Clean and well-organized
- Typography: Good hierarchy
- Color: Consider increasing contrast for accessibility
- Suggestions:
  - Move CTA button higher
  - Increase padding around elements
  ...
```

### Documentation

```
User: Capture my screen and help me write docs for this feature.

Claude: [Captures screen, sees interface]

Based on what I see, here's documentation:

## Feature Name
This feature allows users to...

### How to Use
1. Click the [button visible in screenshot]
2. Enter your...
3. ...
```

## Tool Parameters

### capture_screen

```python
capture_screen(
    region: str | None = None,      # "x,y,width,height"
    format: "png" | "jpg" = "png",  # Image format
    max_width: int = 1920,          # Max width for resizing
    monitor: int = 0                # Monitor number
) -> str  # Returns base64-encoded image
```

**Examples**:

```python
# Full screen (primary monitor)
capture_screen()

# Specific region
capture_screen(region="0,0,640,480")

# JPEG format
capture_screen(format="jpg")

# Secondary monitor
capture_screen(monitor=1)

# Combined
capture_screen(region="100,100,800,600", format="jpg", max_width=1280)
```

### list_displays

```python
list_displays() -> list[dict]
```

Returns:
```python
[
    {"id": 0, "width": 1920, "height": 1080},
    {"id": 1, "width": 2560, "height": 1440}
]
```

## Tips

1. **Privacy**: Screenshots capture everything on screen. Be mindful of sensitive information.

2. **Performance**:
   - Full screen: ~500ms
   - Large images auto-resize to < 2MB
   - JPEG is faster for complex images

3. **Permissions**: On first use, macOS will prompt for Screen Recording permission. Grant it in System Preferences.

4. **Image Quality**:
   - PNG: Lossless, best for UI/text
   - JPEG: Lossy, good for photos/complex images

5. **Region Coordinates**:
   - Origin (0,0) is top-left corner
   - Format: "x,y,width,height"
   - Use list_displays to see screen sizes

## Troubleshooting

**Tool not available**:
- Check MCP server is configured in Claude Code settings
- Restart Claude Code
- Verify screen-agent is installed: `screen-agent --help`

**Permission errors**:
- macOS: System Preferences → Security & Privacy → Privacy → Screen Recording
- Add terminal or Claude Code app to allowed apps

**Invalid region**:
- Check region syntax: "x,y,width,height" (commas, no spaces)
- Verify coordinates are within screen bounds (use list_displays)

**Image too large**:
- Images auto-resize to max_width (default 1920px)
- Use JPEG format for smaller size
- Specify smaller max_width

## Advanced Usage

### Periodic Monitoring

```
User: Capture my screen every 30 seconds for the next 5 minutes and track changes.

Claude: I'll capture periodically. Let me know when to stop.
[Multiple capture_screen calls over time]

I've tracked the following changes:
1. At 0:30 - Window opened
2. At 1:00 - New tab created
...
```

### Comparison

```
User: Capture my screen now, then again after I make changes.

Claude: [First capture]
I've captured the current state.

User: [makes changes] Okay, capture again and compare.

Claude: [Second capture, compares]

Changes I notice:
- Button moved from left to right
- Color changed from blue to green
- Text updated from "Submit" to "Continue"
```

### Multi-Step Workflows

```
User: Help me test this UI. I'll show you each step.

Claude: Please capture the initial state.
[capture_screen]

Now click the button and capture again.
[capture_screen]

Great, now enter text in the field and capture.
[capture_screen]

Based on these captures, the workflow is:
1. Initial state shows...
2. After clicking...
3. After entering text...
```
