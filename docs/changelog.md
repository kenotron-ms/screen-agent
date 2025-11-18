# Changelog

All notable changes to screen-agent will be documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Added
- Initial documentation site using MkDocs
- Comprehensive usage guides for CLI, MCP, and Python API
- API reference documentation
- Troubleshooting guide

---

## [0.1.0] - 2025-01-18

Initial release of screen-agent.

### Added
- Core screen capture functionality
- Full screen capture support
- Region-based capture
- Multi-monitor support via display listing
- Automatic image resizing (< 2MB)
- PNG and JPEG format support
- Cross-platform support (macOS, Windows, Linux)
- MCP server for Claude Code integration
- CLI tool with `capture` and `list-displays` commands
- Python library with `ScreenCapture` class
- Comprehensive test suite
- Documentation and examples

### Features
- Screen recording permission handling (macOS)
- Configurable image quality and size
- Command-line interface with Click
- FastMCP-based server implementation
- Modular architecture following amplifier philosophy

---

## Future Releases

### [0.2.0] - Planned

**Planned Features:**
- Window-specific capture
- Enhanced multi-monitor support
- Periodic capture mode
- Improved error messages
- Performance optimizations

### [0.3.0] - Planned

**Planned Features:**
- Video recording support
- Image annotation
- Screenshot comparison tools
- Batch processing utilities

---

## Version History

| Version | Release Date | Status |
|---------|--------------|--------|
| 0.1.0 | 2025-01-18 | Released |
| 0.2.0 | TBD | Planned |
| 0.3.0 | TBD | Planned |

---

## Upgrade Guide

### From 0.1.0 to Future Versions

Upgrade instructions will be provided here when new versions are released.

For now, screen-agent is at version 0.1.0 - the initial release.

---

## Contributing

See [Contributing Guide](contributing.md) for information on how to contribute to screen-agent.

---

**Note:** This changelog follows [Keep a Changelog](https://keepachangelog.com/) format:

- **Added** - New features
- **Changed** - Changes to existing functionality
- **Deprecated** - Features that will be removed
- **Removed** - Removed features
- **Fixed** - Bug fixes
- **Security** - Security fixes
