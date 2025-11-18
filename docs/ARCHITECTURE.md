# Architecture

## Design Philosophy

screen-agent embodies the amplifier project philosophy:

- **Ruthless Simplicity**: One core implementation, multiple interfaces
- **Modular Design**: Clear contracts, regeneratable components
- **Progressive Enhancement**: Start minimal (screenshots), grow as needed
- **Privacy First**: Local-only, no telemetry, explicit user control

## System Architecture

```
┌─────────────────────────────────────────────────┐
│           User / Claude Code                     │
└──────────┬──────────────┬──────────────┬────────┘
           │              │              │
      ┌────▼─────┐  ┌────▼─────┐  ┌────▼─────┐
      │   MCP    │  │   CLI    │  │  Python  │
      │  Server  │  │   Tool   │  │  Import  │
      └────┬─────┘  └────┬─────┘  └────┬─────┘
           │              │              │
           └──────────────┴──────────────┘
                         │
                  ┌──────▼──────┐
                  │ Core Library │ ← The "brick"
                  │  (capture.py)│
                  └──────┬───────┘
                         │
           ┌─────────────┴─────────────┐
           │                           │
      ┌────▼────┐              ┌──────▼──────┐
      │   mss   │              │   Pillow    │
      │ (screen │              │   (image    │
      │ capture)│              │ processing) │
      └─────────┘              └─────────────┘
```

## Module Contracts

### Core Library: `capture.py`

**Purpose**: Screen capture and image processing

**Contract**:
```python
class ScreenCapture:
    def capture_full_screen(self, monitor: int = 0) -> bytes:
        """Capture entire screen. Returns PNG bytes."""

    def capture_region(self, x: int, y: int, width: int, height: int) -> bytes:
        """Capture specific region. Returns PNG bytes."""

    def save_image(self, image_bytes: bytes, path: str, format: str = "png"):
        """Save image to file. Supports png/jpg."""

    def resize_image(self, image_bytes: bytes, max_width: int = 1920) -> bytes:
        """Resize image if width exceeds max_width. Maintains aspect ratio."""

    def list_displays(self) -> list[dict]:
        """List available displays with resolution info."""
```

**Dependencies**:
- `mss`: Cross-platform screen capture
- `Pillow`: Image format conversion and resizing

**Side Effects**:
- May create temporary files (cleaned up automatically)
- Requires Screen Recording permission on macOS

### MCP Server: `server.py`

**Purpose**: Expose core library as MCP tools

**Contract**:
```python
@mcp.tool()
def capture_screen(
    region: str | None = None,      # "x,y,width,height"
    format: Literal["png", "jpg"] = "png",
    max_width: int = 1920
) -> str:
    """Returns base64-encoded image"""

@mcp.tool()
def list_displays() -> list[dict]:
    """Returns display information"""
```

**Protocol**: Model Context Protocol (MCP)
**Transport**: FastMCP handles JSON-RPC over stdio
**Dependencies**: FastMCP, core library

### CLI Tool: `cli.py`

**Purpose**: Command-line access to core library

**Contract**:
```bash
screen-agent capture [OPTIONS]
  --output, -o PATH           Output file path [default: screenshot.png]
  --format, -f [png|jpg]      Image format [default: png]
  --region, -r TEXT           Region as "x,y,width,height"
  --max-width INT             Max width for resizing [default: 1920]

screen-agent list-displays
```

**Framework**: Click
**Dependencies**: Click, core library

## Data Flow

### Screenshot Capture Flow

```
1. User Request
   ├─→ MCP: capture_screen(region="0,0,1920,1080")
   ├─→ CLI: screen-agent capture --region "0,0,1920,1080"
   └─→ Python: capture.capture_region(0, 0, 1920, 1080)
        │
2. Core Library
   ├─→ Parse parameters
   ├─→ Validate region
   ├─→ Call mss.grab(monitor)
   ├─→ Convert to PIL Image
   ├─→ Resize if needed
   └─→ Convert to PNG/JPEG bytes
        │
3. Return Path
   ├─→ MCP: Base64 encode → JSON response
   ├─→ CLI: Save to file → Print path
   └─→ Python: Return bytes
```

### Image Processing Pipeline

```
mss capture → PIL Image → Resize (optional) → Format conversion → Output
                ↓                                      ↓
           (sct object)                         (PNG/JPEG bytes)
```

## Design Decisions

### Why One Core + Multiple Interfaces?

**Problem**: Duplicate logic across MCP, CLI, and library would cause:
- Code drift and inconsistency
- Maintenance burden
- Testing complexity

**Solution**: Single core implementation with thin interface wrappers

**Benefits**:
- Change core → all interfaces benefit
- Test core thoroughly → interfaces are simple
- Add interface → no logic duplication

### Why FastMCP over Raw MCP SDK?

**Evaluation**:
- Raw SDK: ~100 LOC boilerplate per tool
- FastMCP: ~10 LOC with decorators

**Decision**: FastMCP for productivity and maintainability

### Why mss over PyAutoGUI?

**Comparison**:
| Feature | mss | PyAutoGUI |
|---------|-----|-----------|
| Speed | Fast (native) | Slower (wrapper) |
| Cross-platform | ✅ | ✅ |
| Dependencies | Minimal | Many |
| Maintenance | Active | Active |

**Decision**: mss for speed and minimal dependencies

### Why Defer Window-Specific Capture?

**Analysis**:
- OS-specific: pyobjc (macOS), pywin32 (Windows), wmctrl (Linux)
- Complexity: 3× platform-specific code
- Use case: Desktop + crop handles 80% of needs

**Decision**: V1 ships without, add in V2 if demanded

### Why No Video Recording?

**Analysis**:
- Existing tools: OBS, Quicktime, etc.
- Complexity: Video encoding, streaming, file size
- Use case: Screenshot on-demand covers primary need

**Decision**: Out of scope, focus on screenshots

## Security Considerations

### Permissions

**macOS**:
- Requires: System Preferences → Security & Privacy → Screen Recording
- Check: Can detect permission denied and guide user

**Windows**:
- Generally no permission required
- UAC may prompt for elevated apps

**Linux**:
- X11: Generally allowed
- Wayland: May require explicit permission

### Privacy

**Design Principles**:
1. **Explicit invocation only** - No background capture
2. **Local-only operation** - No network transmission
3. **Temporary files** - Cleaned up immediately
4. **No telemetry** - Zero data collection
5. **User control** - User chooses output location

### Threat Model

**In Scope**:
- Accidental permission grants
- Temporary file leakage
- Sensitive data in screenshots

**Mitigations**:
- Clear permission documentation
- Automatic temp file cleanup
- User controls capture timing and region

**Out of Scope**:
- Screen recording malware (OS responsibility)
- Network interception (local-only operation)
- Memory dumps (Python runtime security)

## Performance

### Benchmarks (Target)

- **Full screen capture**: < 500ms (1080p)
- **Region capture**: < 200ms (typical region)
- **Image resize**: < 100ms (to 1920px width)
- **Total latency**: < 1s (capture + process + return)

### Optimization Strategies

1. **Lazy loading**: Import mss only when needed
2. **Smart resizing**: Skip if already under max width
3. **Format choice**: JPEG for photos (smaller), PNG for UI (lossless)
4. **Temp file cleanup**: Immediate deletion after use

## Testing Strategy

### Unit Tests (Core Library)

```python
# Mock mss to avoid actual screen capture
def test_capture_full_screen():
    with mock.patch('mss.mss') as mock_mss:
        capture = ScreenCapture()
        result = capture.capture_full_screen()
        assert isinstance(result, bytes)
        assert result.startswith(b'\x89PNG')  # PNG header
```

### Integration Tests (CLI)

```python
# Use Click's CliRunner for isolated testing
def test_cli_capture():
    runner = CliRunner()
    with runner.isolated_filesystem():
        result = runner.invoke(cli, ['capture', '-o', 'test.png'])
        assert result.exit_code == 0
        assert os.path.exists('test.png')
```

### MCP Tests

```python
# Use FastMCP test utilities
def test_mcp_capture():
    result = mcp.test_tool('capture_screen', {})
    assert 'data:image/png;base64,' in result
```

## Future Enhancements

### V0.2: Window-Specific Capture

- Add window enumeration per platform
- Update core library: `capture_window(window_id)`
- Update both interfaces

### V0.3: Multi-Monitor Support

- Expose all monitors via `list_displays()`
- Add monitor selection to capture methods
- Update documentation

### V0.4: Periodic Capture

- Add scheduling: `capture_periodic(interval, count)`
- Useful for monitoring workflows
- Save sequence to directory

## Maintenance

### Adding New Features

1. **Update core library** (`capture.py`)
2. **Add unit tests** for core
3. **Update MCP server** (`server.py`)
4. **Update CLI tool** (`cli.py`)
5. **Update documentation** (README, examples)
6. **Integration tests** for new features

### Versioning

- **Major** (1.0): Breaking API changes
- **Minor** (0.x): New features, backward compatible
- **Patch** (0.0.x): Bug fixes, no API changes

### Release Checklist

- [ ] All tests pass
- [ ] Documentation updated
- [ ] CHANGELOG updated
- [ ] Version bumped in pyproject.toml
- [ ] Git tag created
- [ ] Package built and tested

---

**Remember**: Keep it simple, keep it modular, keep it private.
