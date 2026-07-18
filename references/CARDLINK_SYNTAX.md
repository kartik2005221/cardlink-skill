# Auto Card Link Syntax & Structural Guardrails

This reference specifies the exact schema, auto-sanitization rules, fallback handling, and multi-URL batching patterns for the `cardlink` code block.

---

## Fenced Code Block Format

Every card link MUST be rendered inside a ` ```cardlink ` code block fence:

````cardlink
url: https://example.com/article
title: "Article Title Here"
description: "Contextual summary connecting to [[Project Alpha]]."
host: example.com
favicon: https://example.com/favicon.ico
image: https://example.com/og-image.jpg
````

---

## Attribute Schema & Types

| Attribute | Type | Required | Description & Rules |
| :--- | :--- | :--- | :--- |
| `url` | String | **Yes** | Destination web URL opened when clicking the card. |
| `title` | String | **Yes** | Primary headline. Must be double-quoted. |
| `description` | String | No | AI-synthesized contextual summary. Supports `[[Wikilinks]]`. Must be double-quoted. |
| `host` | String | No | Clean hostname domain (e.g. `github.com`). |
| `favicon` | String | No | URL to favicon icon. |
| `image` | String | No | Cover image URL or local vault wikilink `"[[banner.png]]"`. Must be double-quoted. |

---

## Strict Auto-Sanitization Engine

Unescaped strings inside YAML code blocks break Obsidian's parser. Apply the following sanitization pipeline to every string before emitting YAML:

### 1. HTML Tag Removal
Strip all HTML markup (`<p>`, `<div>`, `<span>`, `<a>`, `<b>`, `<i>`, etc.):
```python
# Strip raw HTML
clean_text = re.sub(r'<[^>]+>', '', raw_text)
```

### 2. Whitespace & Linebreak Normalization
Collapse multiline text, tabs, and carriage returns into single space strings:
```python
clean_text = re.sub(r'[\r\n\t]+', ' ', clean_text)
clean_text = re.sub(r'\s+', ' ', clean_text).strip()
```

### 3. Quote Escaping & Double-Quoting
- Replace internal backslashes `\` with `\\`.
- Replace internal double quotes `"` with `\"`.
- Enclose the entire string in double quotes `""`.

**Correct**:
````cardlink
url: https://example.com
title: "Guide to \"Advanced Cardlinks\" in Obsidian"
description: "Learn how to use \"cardlink\" blocks safely."
````

**Incorrect (Causes Parsing Crash)**:
```cardlink
url: https://example.com
title: "Guide to "Advanced Cardlinks" in Obsidian"
description: "Line 1
Line 2 with <b>HTML</b>"
```

### 4. Wikilink Image Quoting
When using a local vault image as a thumbnail, double quotes are **mandatory**:
````cardlink
image: "[[assets/thumbnails/guide-cover.png]]"
````

---

## Fallback Engine for Scraping Failures

When HTTP fetching fails due to Cloudflare protection, 403 Forbidden, 405 Method Not Allowed, or network timeouts:

1. Extract the clean domain host from the target URL.
2. Generate a human-readable title from the URL slug.
3. Emit a resilient minimal cardlink block without description or image:

````cardlink
url: https://protected-domain.com/research/paper-2026
title: "Research Paper 2026 - Protected Domain"
host: protected-domain.com
````

---

## Multi-URL Batching Patterns

When provided with a text wall or a list of multiple URLs, parse and output them sequentially as structured cards:

````cardlink
url: https://github.com/nekoshita/obsidian-auto-card-link
title: "nekoshita/obsidian-auto-card-link"
description: "Obsidian plugin for auto card links."
host: github.com
````

````cardlink
url: https://obsidian.md/
title: "Obsidian Knowledge Base"
description: "Local Markdown note-taking platform."
host: obsidian.md
````
