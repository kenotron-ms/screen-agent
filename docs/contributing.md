# Contributing

Thank you for your interest in contributing to screen-agent!

---

## Overview

screen-agent welcomes contributions from the community. Whether you're fixing bugs, adding features, improving documentation, or reporting issues, your help is appreciated.

---

## Getting Started

### 1. Fork and Clone

```bash
# Fork on GitHub, then clone your fork
git clone https://github.com/yourusername/screen-agent.git
cd screen-agent
```

### 2. Install Development Dependencies

```bash
uv pip install -e ".[dev]"
```

### 3. Create a Branch

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

---

## Development Workflow

### Run Tests

```bash
pytest
```

### Format Code

```bash
ruff format .
```

### Lint Code

```bash
ruff check . --fix
```

### Type Check

```bash
pyright
```

### Run All Checks

```bash
# Format, lint, and type check
ruff format .
ruff check . --fix
pyright
```

---

## Code Guidelines

### Follow Existing Style

- Use Ruff for formatting and linting
- Follow type hints consistently
- Match the existing code patterns

### Keep It Simple

screen-agent follows the [amplifier philosophy](https://github.com/microsoft/amplifier):

- **Ruthless Simplicity** - Keep code as simple as possible
- **YAGNI** - Don't build for hypothetical futures
- **Modular Design** - Clear contracts between components

### Document Your Code

- Add docstrings to public functions
- Update documentation if behavior changes
- Include examples where helpful

---

## Testing

### Write Tests

All new features should include tests:

```python
# tests/test_capture.py
def test_new_feature():
    capture = ScreenCapture()
    result = capture.new_feature()
    assert result is not None
```

### Test Coverage

Aim for high test coverage, especially for:

- Core functionality
- Error handling
- Edge cases

---

## Documentation

### Update Documentation

If you change behavior, update:

- README.md
- Relevant docs/ files
- Code examples
- Docstrings

### Test Documentation

Build and preview documentation:

```bash
# Install MkDocs
pip install mkdocs mkdocs-material

# Serve locally
mkdocs serve

# Visit http://localhost:8000
```

---

## Pull Request Process

### 1. Ensure Quality

Before submitting:

- [ ] All tests pass
- [ ] Code is formatted (ruff format)
- [ ] Code is linted (ruff check)
- [ ] Types are correct (pyright)
- [ ] Documentation is updated

### 2. Write Clear Commit Messages

```bash
# Good commit messages
git commit -m "Add window-specific capture support"
git commit -m "Fix region bounds validation on macOS"
git commit -m "Update CLI documentation for new flags"

# Not so good
git commit -m "fixes"
git commit -m "wip"
```

### 3. Submit Pull Request

- Write clear title and description
- Reference related issues
- Explain what changed and why
- Include testing notes

**Example PR description:**

```markdown
## Summary
Add support for window-specific capture on macOS.

## Changes
- Add `capture_window()` method to ScreenCapture
- Update CLI with `--window` flag
- Add tests for window capture
- Update documentation

## Testing
- Tested on macOS 13.x
- All existing tests pass
- New tests added for window capture

Fixes #123
```

### 4. Respond to Review

- Address reviewer feedback
- Update code as requested
- Ask questions if unclear

---

## What to Contribute

### Good First Issues

Look for issues labeled `good-first-issue`:

- Documentation improvements
- Small bug fixes
- Test coverage improvements
- Example scripts

### Bug Fixes

Found a bug? Please:

1. Check if issue already exists
2. Create issue with reproduction steps
3. Submit fix with tests

### Features

For new features:

1. Open issue first to discuss
2. Get feedback on approach
3. Implement with tests
4. Update documentation

### Documentation

Documentation improvements are always welcome:

- Fix typos or errors
- Clarify confusing sections
- Add examples
- Improve structure

---

## Code Review

All contributions go through code review. Expect:

- Feedback on code quality
- Suggestions for improvement
- Questions about design choices
- Requests for tests or documentation

This is normal and helps maintain quality!

---

## Community Guidelines

### Be Respectful

- Be kind and professional
- Welcome newcomers
- Assume good intentions
- Give constructive feedback

### Be Patient

- Maintainers are volunteers
- Reviews take time
- Not all PRs will be accepted

### Ask Questions

- Don't know how to do something? Ask!
- Unclear about guidelines? Ask!
- Need help with tests? Ask!

---

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

## Questions?

- Open an issue for questions
- Tag maintainers for urgent matters
- Join discussions in pull requests

---

**Thank you for contributing to screen-agent!**
