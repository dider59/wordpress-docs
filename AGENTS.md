# Using this documentation

Local Markdown mirror of developer.wordpress.org handbooks.

- `block-editor/` - Block Editor Handbook (`block-editor/CONTENTS.md`)
- `themes/` - Theme Handbook (`themes/CONTENTS.md`)
- `plugins/` - Plugin Handbook (`plugins/CONTENTS.md`)
- `apis/` - Common APIs Handbook (`apis/CONTENTS.md`)
- `advanced-administration/` - Advanced Administration Handbook (`advanced-administration/CONTENTS.md`)

Rules for agents:
- Read `llms.txt` first, then the relevant `CONTENTS.md`.
- Search before loading: `rg -i "term" .` inside this folder.
- Load the smallest relevant page or chapter, never a whole handbook.
- Cite the `url` from the page frontmatter as the source.
- `manifest.json` has page order, token estimates, and last-modified dates.
