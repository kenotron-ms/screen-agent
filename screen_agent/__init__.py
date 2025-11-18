"""
screen-agent: Screen capture tool and MCP server for Claude Code

Provides three interfaces sharing a single implementation:
- MCP Server: Native Claude Code integration
- CLI Tool: Command-line interface for scripting
- Python Library: Direct import for custom projects
"""

from screen_agent.capture import ScreenCapture

__version__ = "0.1.0"
__all__ = ["ScreenCapture"]
