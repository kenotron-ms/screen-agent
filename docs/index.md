# screen-agent

**Screen capture tool and MCP server for Claude Code** - Enable AI to see your screen during conversations.

---

## What is screen-agent?

screen-agent provides three ways to capture and share screenshots with Claude Code:

<div class="grid cards" markdown>

-   :material-server-network:{ .lg .middle } **MCP Server**

    ---

    Native integration with Claude Code - AI can capture your screen during conversations

    [:octicons-arrow-right-24: MCP Guide](guides/mcp.md)

-   :material-console:{ .lg .middle } **CLI Tool**

    ---

    Scriptable command-line interface for automation and workflows

    [:octicons-arrow-right-24: CLI Guide](guides/cli.md)

-   :material-language-python:{ .lg .middle } **Python Library**

    ---

    Import and use in your own projects and scripts

    [:octicons-arrow-right-24: Python API](guides/python-api.md)

</div>

All three interfaces share the same robust core implementation.

---

## Quick Install

=== "Using uv (recommended)"

    ```bash
    cd ~/workspace/screen-agent
    uv pip install -e .
    ```

=== "Using pip"

    ```bash
    pip install -e ~/workspace/screen-agent
    ```

!!! warning "macOS Users"
    First use will prompt for **Screen Recording permission**. Grant it in:
    System Preferences → Security & Privacy → Privacy → Screen Recording

---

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

---

## Use Cases

### UI/UX Analysis
Show Claude Code your app interface for design feedback and accessibility analysis.

### Debugging
Capture error messages and stack traces to help Claude Code diagnose issues.

### Documentation
Generate documentation by showing Claude Code your app screens.

### Testing
Automate screenshot capture during test workflows.

---

## Privacy & Security

- **Local-only**: All processing happens on your machine
- **No telemetry**: No data sent to external services
- **Explicit capture**: Screenshots only taken when you request
- **Temporary files**: Cleaned up immediately after use
- **Permissions**: Requires Screen Recording permission on macOS

---

## Next Steps

<div class="grid cards" markdown>

-   :material-clock-fast:{ .lg .middle } **Get Started**

    ---

    5-minute guide to installation and first screenshot

    [:octicons-arrow-right-24: Getting Started](getting-started.md)

-   :material-server:{ .lg .middle } **MCP Integration**

    ---

    Enable AI screen capture in Claude Code conversations

    [:octicons-arrow-right-24: MCP Setup](guides/mcp.md)

-   :material-console-line:{ .lg .middle } **CLI Usage**

    ---

    Learn command-line options and workflows

    [:octicons-arrow-right-24: CLI Guide](guides/cli.md)

-   :material-code-braces:{ .lg .middle } **Python API**

    ---

    Integrate screen capture into your projects

    [:octicons-arrow-right-24: API Reference](reference/api.md)

</div>

---

## Philosophy

screen-agent embodies the amplifier project philosophy:

- **Ruthless Simplicity**: One core implementation, multiple interfaces
- **Modular Design**: Clear contracts, regeneratable components
- **Progressive Enhancement**: Start minimal (screenshots), grow as needed (video later)
- **User Control**: Explicit invocation, no background activity

---

**Built with the amplifier philosophy: Simple, modular, and powerful.**
