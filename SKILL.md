---
name: obsidian-auto-card-link
description: Insert, format, and customize URL card links in Obsidian using the Auto Card Link plugin syntax (```cardlink). Use when working with Obsidian notes and creating link cards, web bookmark cards, rich URL previews, cardlink code blocks, or customizing cardlink CSS styles.
---

# Obsidian Auto Card Link Skill

Format external web URLs and internal links into clean, visual card-styled links in Obsidian using the **Auto Card Link** plugin (`cardlink` code block syntax).

Auto Card Link renders web links as visual cards using standard YAML code blocks (` ```cardlink `). Unlike raw HTML tags, code blocks keep raw Markdown files readable and clean while displaying rich previews in Obsidian's Live Preview and Reading views.

---

## Quick Reference / Syntax

```cardlink
url: https://obsidian.md/
title: "Obsidian - Sharpen your thinking"
description: "Obsidian is the private and flexible writing app that adapts to the way you think."
host: obsidian.md
favicon: https://obsidian.md/favicon.ico
image: https://obsidian.md/images/banner.png
```

---

## Workflow: Creating a Card Link

1. **Gather Link Metadata**: Identify the target URL, page title, summary description, host domain, favicon URL, and cover image URL or local vault image path.
2. **Construct Code Block**: Create a `cardlink` code block using triple backticks.
3. **Format Attributes**:
   - `url` (**Required**): Direct link to open when clicking the card.
   - `title` (**Required**): Card title header.
   - `description` (*Optional*): Excerpt or summary text.
   - `host` (*Optional*): Host domain name (e.g., `github.com`).
   - `favicon` (*Optional*): Favicon URL or icon path.
   - `image` (*Optional*): Thumbnail image URL or internal wikilink `"[[local-image.png]]"`.
4. **Apply String Quoting Rules**:
   - **Crucial**: Always enclose titles, descriptions, and wikilinks in double quotes (`""`).
   - Internal links like `image: "[[banner.png]]"` **must** be quoted, otherwise Obsidian's YAML parser will throw a syntax error.
5. **Verify Rendering**: Ensure the card renders without YAML parse errors in Obsidian.

---

## Detailed References

- **Full Syntax & Rules**: See [references/CARDLINK_SYNTAX.md](references/CARDLINK_SYNTAX.md) for full attribute reference, quoting rules, and examples.
- **Custom CSS Styling**: See [references/CSS_CUSTOMIZATION.md](references/CSS_CUSTOMIZATION.md) for custom CSS snippets, class selectors, and theme tweaks.
