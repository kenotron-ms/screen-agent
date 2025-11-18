# Troubleshooting

Common issues and solutions for screen-agent.

---

## Permission Issues (macOS)

### Screen Recording Permission Denied

**Symptom:**

```
Error: Screen capture permission denied
```

**Solution:**

1. Open **System Preferences**
2. Navigate to **Security & Privacy** → **Privacy** → **Screen Recording**
3. Add your application to the allowed list:
    - For CLI: Add Terminal, iTerm2, or your shell app
    - For MCP: Add Claude Code
4. **Restart** the application after granting permission
5. Try capturing again

**Verify permission granted:**

```bash
screen-agent capture
```

If successful: `Screenshot saved to screenshot.png`

---

## Installation Issues

### "Command not found: screen-agent"

**Symptom:**

```bash
$ screen-agent capture
zsh: command not found: screen-agent
```

**Solutions:**

**Check installation:**

```bash
# Verify screen-agent is installed
uv pip list | grep screen-agent
```

If not listed, install:

```bash
cd ~/workspace/screen-agent
uv pip install -e .
```

**Check PATH:**

```bash
# Check where screen-agent is installed
which screen-agent

# If not found, check your PATH
echo $PATH
```

If uv's bin directory isn't in PATH, add to your shell config:

```bash
export PATH="$HOME/.local/bin:$PATH"
```

### Import Errors

**Symptom:**

```
ImportError: No module named 'mss'
```

**Solution:**

Dependencies missing. Reinstall with:

```bash
cd ~/workspace/screen-agent
uv pip install -e .
```

Or install dependencies explicitly:

```bash
uv pip install mss Pillow
```

---

## Capture Issues

### Invalid Region Format

**Symptom:**

```
Error: Invalid region format. Expected "x,y,width,height"
```

**Solution:**

Use correct format with quotes and commas:

```bash
# ✅ Correct
screen-agent capture -r "0,0,640,480"

# ❌ Wrong
screen-agent capture -r 0,0,640,480  # Missing quotes
screen-agent capture -r "0 0 640 480"  # Spaces instead of commas
screen-agent capture -r "0,0,640"  # Missing height
```

### Region Out of Bounds

**Symptom:**

```
Error: Region out of screen bounds
```

**Solution:**

Check your screen dimensions first:

```bash
screen-agent list-displays
```

Output:
```
Display 0: 1920x1080 (Primary)
```

Ensure region coordinates are within bounds:

- `x + width` must be ≤ screen width
- `y + height` must be ≤ screen height

**Example fix:**

```bash
# ❌ Out of bounds (x=1500, width=640 → 2140 > 1920)
screen-agent capture -r "1500,0,640,480"

# ✅ Within bounds
screen-agent capture -r "1280,0,640,480"
```

### Monitor Not Found

**Symptom:**

```
Error: Monitor 2 not found
```

**Solution:**

List available monitors:

```bash
screen-agent list-displays
```

Use valid monitor number:

```bash
# If you have 2 monitors (0 and 1)
screen-agent capture --monitor 0  # ✅ Primary
screen-agent capture --monitor 1  # ✅ Secondary
screen-agent capture --monitor 2  # ❌ Doesn't exist
```

---

## File Issues

### Cannot Save File

**Symptom:**

```
Error: Cannot write to /path/to/file.png
```

**Solutions:**

**Check directory exists:**

```bash
# Create directory if needed
mkdir -p ~/Screenshots

# Then capture
screen-agent capture -o ~/Screenshots/capture.png
```

**Check permissions:**

```bash
# Verify write permission
touch ~/Desktop/test.txt && rm ~/Desktop/test.txt
```

**Use absolute path:**

```bash
# Instead of relative path
screen-agent capture -o screenshot.png

# Use absolute path
screen-agent capture -o ~/Desktop/screenshot.png
```

### File Format Issues

**Symptom:**

```
Error: Unsupported format 'gif'
```

**Solution:**

screen-agent only supports PNG and JPEG:

```bash
# ✅ Supported
screen-agent capture -o image.png -f png
screen-agent capture -o image.jpg -f jpg

# ❌ Not supported
screen-agent capture -o image.gif -f gif
```

---

## MCP Integration Issues

### MCP Server Not Connecting

**Symptom:** Claude Code doesn't have `capture_screen` tool available

**Solutions:**

**1. Verify configuration:**

Check `~/.config/claude/config.json`:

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

**2. Test server directly:**

```bash
cd ~/workspace/screen-agent
uv run python -m screen_agent.server
```

Server should start without errors.

**3. Check logs:**

Look for MCP errors in Claude Code logs:

- macOS: `~/Library/Logs/ClaudeCode/`
- Linux: `~/.config/ClaudeCode/logs/`
- Windows: `%APPDATA%\ClaudeCode\logs\`

**4. Restart Claude Code:**

After configuration changes, always restart Claude Code.

### MCP Tools Not Working

**Symptom:** Tools available but return errors

**Solutions:**

**Check screen-agent version:**

```bash
cd ~/workspace/screen-agent
git pull  # Update to latest
uv pip install -e .
```

**Test directly:**

```bash
# Test capture works outside MCP
screen-agent capture
```

If CLI works but MCP doesn't, check MCP server logs.

---

## Performance Issues

### Slow Capture Times

**Symptom:** Capture takes > 5 seconds

**Solutions:**

**Use region capture:**

```bash
# Faster than full screen
screen-agent capture -r "0,0,1920,1080"
```

**Reduce image size:**

```bash
# Lower max width
screen-agent capture --max-width 1280
```

**Use JPEG:**

```bash
# Faster encoding for complex images
screen-agent capture -f jpg
```

**Check system resources:**

```bash
# Monitor CPU/memory usage
top
```

### Large File Sizes

**Symptom:** Screenshots are very large (> 5MB)

**Solutions:**

**Enable auto-resize (default):**

```bash
# Automatically resizes to max 1920px width
screen-agent capture
```

**Use JPEG:**

```bash
# Smaller file size with acceptable quality
screen-agent capture -f jpg
```

**Reduce max width:**

```bash
# Smaller images
screen-agent capture --max-width 1280
```

---

## Platform-Specific Issues

### macOS Catalina+ Security

**Issue:** Additional security prompts on macOS Catalina and later

**Solution:**

Grant both **Screen Recording** and **Accessibility** permissions if prompted.

### Linux Wayland

**Issue:** Screen capture may fail on Wayland

**Solution:**

Use X11 session, or check Wayland-specific screen capture permissions:

```bash
# Check if running Wayland
echo $XDG_SESSION_TYPE
```

If "wayland", consider using X11 or enabling Wayland screen capture:

```bash
# Enable screen sharing in GNOME
gnome-control-center sharing
```

### Windows High DPI

**Issue:** Coordinates don't match on high DPI displays

**Solution:**

Windows scales coordinates. Use actual pixel coordinates, not scaled:

```bash
# Check actual resolution
screen-agent list-displays

# Use actual pixels from output
screen-agent capture -r "0,0,1920,1080"
```

---

## Getting More Help

### Check Version

```bash
uv pip show screen-agent
```

### Enable Verbose Logging

```bash
# Set environment variable
export SCREEN_AGENT_DEBUG=1

# Then run command
screen-agent capture
```

### Collect Debug Info

When reporting issues, include:

1. **Operating system and version**
2. **screen-agent version**
3. **Full error message**
4. **Command that failed**
5. **Output of `screen-agent list-displays`**

### Report Issues

Open an issue on GitHub with debug information:

[github.com/yourusername/screen-agent/issues](https://github.com/yourusername/screen-agent/issues)

---

## Still Having Issues?

If you can't find a solution here:

1. **Check GitHub Issues**: [github.com/yourusername/screen-agent/issues](https://github.com/yourusername/screen-agent/issues)
2. **Read documentation**: [Getting Started](getting-started.md), [CLI Guide](guides/cli.md), [MCP Guide](guides/mcp.md)
3. **Ask for help**: Open a new GitHub issue with your debug information
