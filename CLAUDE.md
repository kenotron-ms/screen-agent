# CLAUDE.md

This file provides guidance to Claude Code when working with code in this repository.

## Project Overview

**screen-agent** is a screen capture tool and MCP server that enables Claude Code to capture and analyze screenshots during conversations. It provides three interfaces (MCP server, CLI tool, Python library) sharing a single core implementation.

This project uses shared context from the amplifier project (`~/amplifier`) for common guidelines. Always refer to those guidelines unless overridden here.

## Core Project Documents

Reference these key documents:

- @README.md - Project overview and usage guide
- @docs/ARCHITECTURE.md - Design decisions and technical architecture
- @~/amplifier/AGENTS.md - Shared development guidelines
- @~/amplifier/DISCOVERIES.md - Lessons learned
- @~/amplifier/ai_context/IMPLEMENTATION_PHILOSOPHY.md - Core philosophy
- @~/amplifier/ai_context/MODULAR_DESIGN_PHILOSOPHY.md - Modular design approach

## Project-Specific Philosophy

### Ruthless Simplicity Applied

screen-agent follows the "do one thing well" principle:

**What's IN Scope**:
- Screen capture (desktop, region)
- Image processing (resize, compress)
- MCP server interface
- CLI tool interface
- Cross-platform support

**What's OUT Scope** (deferred to v2+):
- Window-specific capture (OS-specific complexity)
- Video recording (separate concern, use existing tools)
- Real-time streaming (YAGNI - screenshot on demand is sufficient)
- Image annotation (separate tool)
- Cloud storage (local-only for privacy)

### Modular Architecture ("Bricks & Studs")

The project follows the modular design philosophy from @~/amplifier/ai_context/MODULAR_DESIGN_PHILOSOPHY.md:

```
Core Library (capture.py)  ← The "brick"
    ↓ (studs: clean Python API)
    ├─→ MCP Server (server.py)     [MCP protocol studs]
    ├─→ CLI Tool (cli.py)           [Click command studs]
    └─→ Direct Import               [Python import studs]
```

**Key principle**: One implementation, multiple interfaces. If you change the core, both MCP and CLI automatically benefit.

### Component Contracts

Each module has a clear contract (see module docstrings):

**capture.py** (Core Library):
- Purpose: Screen capture and image processing
- Inputs: Capture type, region, format options
- Outputs: Image bytes or file paths
- Side effects: May create temporary files
- Dependencies: mss, Pillow

**cli.py** (CLI Interface):
- Purpose: Command-line access to core library
- Inputs: Click command arguments
- Outputs: File paths or stdout
- Dependencies: Click, core library

**server.py** (MCP Server):
- Purpose: MCP tool access to core library
- Inputs: MCP tool call parameters
- Outputs: Base64 images in MCP responses
- Dependencies: FastMCP, core library

## Development Guidelines

### Code Style

- Follow amplifier standards: @~/amplifier/AGENTS.md
- Line length: 120 characters
- Type hints on all functions (including self)
- Docstrings for public API
- Use `ruff` for formatting/linting
- Use `pyright` for type checking

### Testing Strategy

- **Unit tests**: Core library (capture.py) with mocked mss
- **Integration tests**: CLI tool with Click's CliRunner
- **MCP tests**: Server with FastMCP test utilities
- Target: 80% code coverage minimum

### Adding New Features

When adding features (e.g., window-specific capture):

1. **Update core library first** (capture.py)
2. **Add unit tests** for new core functionality
3. **Update both interfaces** (CLI + MCP) - they should expose the same capability
4. **Document** in README and examples
5. **Consider platform differences** (macOS/Windows/Linux)

### Privacy & Security

- **Never** persist images without explicit user consent
- **Always** clean up temporary files
- **No telemetry** - local-only operation
- **Clear permissions** - document OS permission requirements
- **User control** - explicit invocation only

### Cross-Platform Considerations

- Use `mss` library for screen capture (cross-platform)
- Handle OS-specific permissions gracefully
- Test on macOS primarily, then Windows/Linux
- Document platform-specific requirements

## Common Tasks

### Running Tests

```bash
# All tests
pytest

# Specific test
pytest tests/test_capture.py::test_capture_full_screen -v

# With coverage
pytest --cov=screen_agent --cov-report=html
```

### Code Quality

```bash
# Format
ruff format .

# Lint
ruff check . --fix

# Type check
pyright

# All checks (like make check)
ruff format . && ruff check . --fix && pyright
```

### Manual Testing

```bash
# Test CLI
screen-agent capture --output test.png
open test.png  # macOS

# Test MCP server (requires Claude Code)
# Add to Claude Code settings, then use capture_screen tool
```

### Building Distribution

```bash
# Build package
uv build

# Install locally
uv pip install -e .

# Install with dev dependencies
uv pip install -e ".[dev]"
```

## Decision Log

### Why FastMCP over raw MCP SDK?
- FastMCP eliminates boilerplate
- Decorator-based API is cleaner
- Automatic tool registration
- Better error handling out-of-box

### Why Click over argparse?
- Decorator-based API matches FastMCP pattern
- Built-in testing support (CliRunner)
- Better help text generation
- Subcommand support for future expansion

### Why mss over PyAutoGUI?
- More reliable cross-platform support
- Faster capture (native API wrappers)
- Active maintenance
- Smaller dependency footprint

### Why defer window-specific capture?
- OS-specific complexity (pyobjc, pywin32, wmctrl)
- Desktop + crop achieves 80% of use cases
- Can add later without breaking existing API

### Why no video recording in v1?
- Screen recording tools already exist (OBS, Quicktime)
- Significantly increases complexity
- Screenshot on-demand covers primary use case
- Can add later as separate feature

## Remember

- **One core, multiple interfaces** - Don't duplicate logic
- **Test the core thoroughly** - Interfaces are thin wrappers
- **Keep it simple** - Resist feature creep
- **Document decisions** - Update this file when making architectural changes
- **Privacy first** - No telemetry, local-only operation

---

**Goal**: Make Claude Code visually aware while respecting the amplifier philosophy of simplicity and modularity.
