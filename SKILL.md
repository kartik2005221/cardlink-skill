---
name: obsidian-auto-card-link
description: Generate, synthesize, and format rich URL card links in Obsidian using the Auto Card Link plugin (```cardlink code blocks). Use when creating link cards, web bookmark cards, multi-URL batch link grids, contextually synthesized URL cards with internal wikilinks, or troubleshooting cardlink YAML formatting.
---

# Obsidian Auto Card Link Skill

Transform raw external web URLs and dense link collections into contextually synthesized, visual card-styled links in Obsidian using the **Auto Card Link** plugin (`cardlink` code block syntax).

Rather than just raw-copying generic SEO meta descriptions, this skill empowers the agent to **scrape content, synthesize contextual summaries, auto-inject vault bi-directional links (`[[Wikilinks]]`), sanitize YAML strings, and batch-process multiple links safely.**

---

## Quick Reference & Fenced Syntax

Every card link MUST be enclosed inside a ` ```cardlink ` code block fence:

````cardlink
url: https://obsidian.md/
title: "Obsidian - Sharpen your thinking"
description: "Private and flexible writing app for local Markdown files, ideal for building your [[Personal Knowledge Management]] network."
host: obsidian.md
favicon: https://obsidian.md/favicon.ico
image: https://obsidian.md/images/banner.png
````

---

## Agent Execution Architecture

```
[Target URL(s) or Text Wall]
            │
            ▼
┌────────────────────────────────────────────────────────┐
│ 1. Deterministic Retrieval & Fallback                  │
│    - Fetch page metadata & text (read_url_content/defuddle)│
│    - If blocked (403/405/Cloudflare), fallback gracefully  │
└───────────────────────────┬────────────────────────────┘
                            │
                            ▼
┌────────────────────────────────────────────────────────┐
│ 2. Contextual Synthesis & Graph Mapping                │
│    - Summarize target content tailored to note context │
│    - Auto-inject internal vault links ([[Concepts]])   │
└───────────────────────────┬────────────────────────────┘
                            │
                            ▼
┌────────────────────────────────────────────────────────┐
│ 3. Strict YAML Auto-Sanitization                       │
│    - Strip HTML tags, control chars, multiline breaks  │
│    - Escape quotes (\") and wrap all strings in ""     │
└───────────────────────────┬────────────────────────────┘
                            │
                            ▼
┌────────────────────────────────────────────────────────┐
│ 4. Output Generation                                   │
│    - Format ```cardlink block(s) or batch grids         │
└────────────────────────────────────────────────────────┘
```

---

## Key Capabilities & Workflow

### 1. Contextual AI Synthesis vs. Generic SEO Metadata
Do not blindly copy SEO descriptions full of clickbait or fluff. Instead:
- Scrape the destination page content.
- Synthesize a concise 1-2 sentence summary explaining **why this link matters to the user's active note or project**.

### 2. Vault Graph Integration & Auto-Wikilinking
Enhance link cards by connecting external knowledge to the user's local vault:
- Identify key topics or concepts on the target web page.
- Embed bi-directional Obsidian links inside the `description` string (e.g. `description: "Overview of [[Rust]] memory safety models and [[Borrow Checker]] semantics."`).

### 3. Multi-URL Batch Extraction
When given a dense wall of text, notes, or list of links:
- Extract all valid HTTP/HTTPS URLs.
- Fetch and process each URL (concurrently where supported).
- Generate structured cardlink blocks arranged cleanly in sequence or in note sections.

### 4. Strict Auto-Sanitization & Guardrails
YAML parser errors crash Obsidian cardlink rendering. Apply these strict rules before outputting:
- **Mandatory Quotes**: Enclose all `title`, `description`, and `image` values in double quotes (`""`).
- **Internal Wikilink Images**: Local vault image paths MUST be quoted: `image: "[[assets/banner.png]]"`.
- **String Escaping**: Replace internal double quotes `"` with `\"`. Collapse line breaks `\n` and tabs `\t` into single spaces. Strip raw HTML tags (`<p>`, `<span>`, `<div>`).
- **Sanitization Helper**: Use `python3 scripts/sanitize_cardlink.py` when programmatic generation is required.

### 5. Fallback for Blocked Scrapes
If a web page blocks scraping (403, 405, Cloudflare) or fails to load:
- Fall back to a minimal card using the clean URL host and sanitized URL path title:
  ````cardlink
  url: https://protected-site.com/docs/api
  title: "API Documentation - Protected Site"
  host: protected-site.com
  ````

---

## Detailed References

- **YAML Schema & Edge Case Rules**: [references/CARDLINK_SYNTAX.md](references/CARDLINK_SYNTAX.md)
- **CSS Customization & Layouts**: [references/CSS_CUSTOMIZATION.md](references/CSS_CUSTOMIZATION.md)
- **Sanitization Helper**: [scripts/sanitize_cardlink.py](scripts/sanitize_cardlink.py)
