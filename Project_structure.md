## 📁 Static Site Generator – Project Structure

```
static-site-generator/
│
├── bin/                              # CLI entry points
│   └── ssg.py                        # Command-line interface (build, clean, serve)
│
├── config/                           # Configuration handling
│   └── config.py                    # Paths, site settings, defaults
│
├── content/                          # Source Markdown content
│   ├── index.md
│   ├── about.md
│   └── blog/
│       └── first-post.md
│
├── templates/                        # HTML templates
│   ├── base.html                    # Base layout
│   ├── page.html                    # Page template
│   ├── post.html                    # Blog post template
│   └── partials/
│       ├── header.html
│       └── footer.html
│
├── assets/                           # Static assets (copied as-is)
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── main.js
│   └── images/
│       └── logo.png
│
├── output/                           # Generated static site (build output)
│   ├── index.html
│   ├── about.html
│   └── blog/
│       └── first-post.html
│
├── src/                              # Core application logic
│   ├── __init__.py
│   ├── file_scanner.py              # Traverse content directory
│   ├── markdown_parser.py           # Markdown + front matter parsing
│   ├── template_renderer.py         # Jinja2 rendering
│   ├── site_builder.py              # Orchestrates full build process
│   ├── asset_manager.py             # Copies static assets
│   └── utils.py                     # Shared helper utilities
│
├── tests/                            # Unit and integration tests
│   ├── __init__.py
│   ├── test_file_scanner.py
│   ├── test_markdown_parser.py
│   ├── test_template_renderer.py
│   ├── test_site_builder.py
│   └── test_asset_manager.py
│
├── requirements.txt                  # Python dependencies
├── setup.py                          # Packaging / installation
├── README.md                         # Project documentation
└── LICENSE                           # GPL-3.0 license
```

---

## 🧠 Design Rationale (Why This Structure Works)

### 🔹 `bin/`

- Contains **entry points only**
- Keeps CLI logic separate from core implementation

### 🔹 `src/`

- Pure business logic
- Easy to test, reuse, and refactor
- No CLI or filesystem assumptions

### 🔹 `content/`

- Author-friendly Markdown source
- Mirrors final site URL structure

### 🔹 `templates/`

- Separates presentation from content
- Supports layouts, partials, and themes

### 🔹 `assets/`

- Copied directly to output
- No processing unless extended later

### 🔹 `output/`

- Disposable build directory
- Safe to delete and regenerate

### 🔹 `tests/`

- Mirrors `src/`
- Enables:

  - Markdown parsing tests
  - Template rendering tests
  - Full site build tests

---

## 🎯 Interview-Ready Talking Points

If asked _“Why this structure?”_, you can say:

> “The structure enforces separation of concerns: content, templates, assets, and logic are isolated. It mirrors how production static site generators like Jekyll or Pelican organize builds while remaining fully testable.”

That answer scores **very high**.

---

## 🚀 Optional Enhancements (Future-Proofing)

- `themes/` directory for multiple layouts
- `plugins/` for extensibility
- `serve.py` for local dev server
- Incremental builds (hash-based)
- Sitemap + RSS generation
