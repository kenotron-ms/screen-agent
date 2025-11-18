# Documentation Site

This directory contains the source for the screen-agent documentation website, built with [MkDocs](https://www.mkdocs.org/) and the [Material theme](https://squidfunk.github.io/mkdocs-material/).

## Local Development

### Prerequisites

```bash
# Install MkDocs and Material theme
uv pip install mkdocs-material
```

### Preview Site Locally

```bash
# Start development server
cd /path/to/screen-agent
mkdocs serve

# Visit http://localhost:8000 in your browser
```

The site will auto-reload when you edit Markdown files.

### Build Static Site

```bash
# Build to site/ directory
mkdocs build

# Build with strict mode (fail on warnings)
mkdocs build --strict
```

## Deployment

### Automatic (GitHub Actions)

Documentation automatically deploys to GitHub Pages when you push changes to `main` that affect:
- `docs/**` files
- `mkdocs.yml` configuration
- `.github/workflows/docs.yml` workflow

The workflow:
1. Builds the documentation
2. Pushes to `gh-pages` branch
3. GitHub Pages serves from that branch

**Setup Required** (one-time):
1. Go to repository Settings → Pages
2. Set Source to "Deploy from a branch"
3. Select branch: `gh-pages`
4. Select folder: `/ (root)`
5. Save

Documentation will be live at: `https://username.github.io/screen-agent/`

### Manual Deployment

```bash
# Deploy to GitHub Pages manually
mkdocs gh-deploy

# Deploy with clean build
mkdocs gh-deploy --force
```

## Structure

```
docs/
├── index.md                    # Home page
├── getting-started.md          # Installation and first screenshot
├── guides/
│   ├── cli.md                  # CLI comprehensive guide
│   ├── mcp.md                  # MCP integration guide
│   └── python-api.md           # Python API guide
├── reference/
│   ├── cli-commands.md         # CLI command reference
│   └── api.md                  # Python API reference
├── troubleshooting.md          # Common issues and solutions
├── contributing.md             # How to contribute
└── changelog.md                # Release history
```

## Writing Documentation

### Markdown Features

MkDocs + Material supports:

**Admonitions** (callout boxes):
```markdown
!!! note "Optional Title"
    Content here

!!! warning
    Warning content

!!! tip
    Helpful tip
```

**Tabbed Content** (platform-specific):
```markdown
=== "macOS"
    macOS instructions

=== "Linux"
    Linux instructions

=== "Windows"
    Windows instructions
```

**Code Blocks**:
```markdown
    ```bash
    screen-agent capture -o screenshot.png
    ```

    ```python
    from screen_agent import ScreenCapture
    ```
```

**Internal Links**:
```markdown
[Getting Started](getting-started.md)
[CLI Guide](guides/cli.md)
[API Reference](reference/api.md)
```

### Style Guide

- Use clear, concise headings
- Keep paragraphs short (2-3 sentences)
- Include lots of code examples
- Add links to related pages
- Use admonitions for important notes
- Test all code examples

## Maintenance

### When to Update Docs

**CLI changes**:
- Update `guides/cli.md`
- Update `reference/cli-commands.md`

**MCP changes**:
- Update `guides/mcp.md`

**API changes**:
- Update `guides/python-api.md`
- Update `reference/api.md`

**New releases**:
- Update `changelog.md`

### Checklist for Documentation PRs

- [ ] Content is clear and accurate
- [ ] Code examples are tested and work
- [ ] Internal links are correct
- [ ] Added to appropriate navigation section
- [ ] Follows markdown style guide
- [ ] Builds without errors (`mkdocs build`)

## Resources

- [MkDocs Documentation](https://www.mkdocs.org/)
- [Material Theme Docs](https://squidfunk.github.io/mkdocs-material/)
- [Markdown Guide](https://www.markdownguide.org/)

## Questions?

If you have questions about the documentation:
- Check the [MkDocs documentation](https://www.mkdocs.org/)
- Review existing pages for examples
- Ask in GitHub Discussions
