# screen-agent

**Screen capture tool and MCP server for Claude Code** - Enable AI to see your screen during conversations.

## What is screen-agent?

screen-agent provides three ways to capture and share screenshots with Claude Code:

1. **MCP Server** - Native integration with Claude Code (recommended)
2. **CLI Tool** - Scriptable command-line interface
3. **Python Library** - Import and use in your own projects

All three interfaces share the same robust core implementation.

## Quick Start

### Installation

```bash
# Using uv (recommended)
cd ~/workspace/screen-agent
uv pip install -e .

# Or using pip
pip install -e ~/workspace/screen-agent
```

### Usage

#### As MCP Server (Claude Code Integration)

1. Add to your Claude Code settings:

```json
{
  "mcpServers": {
    "screen-agent": {
      "command": "uv",
      "args": ["run", "python", "-m", "screen_agent.server"]
    }
  }
}
```

2. In Claude Code conversations, use the `capture_screen` tool:

```
Please capture my screen and analyze the UI layout.
```

#### As CLI Tool

```bash
# Capture entire screen
screen-agent capture --output screenshot.png

# Capture with region (x,y,width,height)
screen-agent capture --region "0,0,1920,1080" --output region.png

# Save as JPEG (smaller file size)
screen-agent capture --format jpg --output screenshot.jpg

# List available displays
screen-agent list-displays
```

#### As Python Library

```python
from screen_agent import ScreenCapture

capture = ScreenCapture()

# Capture full screen
image_bytes = capture.capture_full_screen()

# Capture specific region
image_bytes = capture.capture_region(x=0, y=0, width=1920, height=1080)

# Save image
capture.save_image(image_bytes, "screenshot.png", format="png")

# Resize large images
resized = capture.resize_image(image_bytes, max_width=1920)
```

## Features

### Current (v0.1)

- ✅ Desktop screenshot capture (full screen)
- ✅ Region-based capture
- ✅ Automatic image resizing (< 2MB)
- ✅ PNG and JPEG format support
- ✅ Cross-platform (macOS, Windows, Linux)
- ✅ MCP server for Claude Code
- ✅ CLI tool for scripting
- ✅ Python library for integration

### Planned (v0.2+)

- 🔲 Window-specific capture
- 🔲 Multi-monitor support
- 🔲 Periodic capture (monitoring mode)
- 🔲 Video recording
- 🔲 Image annotation

## Architecture

screen-agent follows the "bricks and studs" modular design philosophy:

```
Core Library (capture.py)
    ↓
    ├─→ MCP Server (server.py)     [MCP tools]
    ├─→ CLI Tool (cli.py)            [Click commands]
    └─→ Python API                   [Direct import]
```

All interfaces share the same implementation, making the codebase maintainable and testable.

## Privacy & Security

- **Local-only**: All processing happens on your machine
- **No telemetry**: No data sent to external services
- **Explicit capture**: Screenshots only taken when you request
- **Temporary files**: Cleaned up immediately after use
- **Permissions**: Requires Screen Recording permission on macOS

## Development

### Setup

```bash
# Install with dev dependencies
uv pip install -e ".[dev]"

# Run tests
pytest

# Format and lint
ruff format .
ruff check . --fix

# Type check
pyright
```

### Project Structure

```
screen-agent/
├── screen_agent/
│   ├── __init__.py       # Package exports
│   ├── capture.py        # Core library (the "brick")
│   ├── cli.py            # CLI interface
│   └── server.py         # MCP server
├── tests/
│   ├── test_capture.py   # Unit tests
│   ├── test_cli.py       # CLI tests
│   └── test_server.py    # MCP tests
├── examples/
│   ├── mcp_usage.md      # MCP examples
│   └── cli_usage.md      # CLI examples
└── docs/
    └── ARCHITECTURE.md   # Design decisions
```

## Philosophy

screen-agent embodies the amplifier project philosophy:

- **Ruthless Simplicity**: One core implementation, multiple interfaces
- **Modular Design**: Clear contracts, regeneratable components
- **Progressive Enhancement**: Start minimal (screenshots), grow as needed (video later)
- **User Control**: Explicit invocation, no background activity

## Contributing

Contributions welcome! Please:

1. Follow the existing code style (ruff + pyright)
2. Add tests for new features
3. Update documentation
4. Keep it simple (YAGNI principle)

## License

MIT License - See LICENSE file for details

## Related Projects

- [Claude Code](https://claude.com/claude-code) - AI coding assistant
- [Playwright MCP](https://github.com/anthropics/mcp-playwright) - Browser automation
- [amplifier](https://github.com/microsoft/amplifier) - Dev environment and tools

---

**Built with the amplifier philosophy: Simple, modular, and powerful.**
