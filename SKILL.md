---
name: obsidian-auto-card-link
description: Create, format, and edit visual URL card links in Obsidian using the Auto Card Link plugin syntax (```cardlink). Use when creating link cards, web bookmark cards, cardlink code blocks, or styling card links in Obsidian notes.
---

# Obsidian Auto Card Link Skill

Format external web URLs and local images into visual, card-styled links in Obsidian using the **Auto Card Link** plugin (`cardlink` code block syntax).

Auto Card Link extracts webpage metadata (`og:title`, `<title>`, `og:description`, `favicon`, `og:image`) and renders link cards via standard YAML code blocks (` ```cardlink `). This keeps Markdown files clean, readable, and HTML-free while displaying rich previews in Obsidian's Live Preview and Reading views.

---

## Quick Reference / Syntax

Every card link is defined inside a ` ```cardlink ` code block:

````cardlink
url: https://obsidian.md/
title: "Obsidian - Sharpen your thinking"
description: "Obsidian is the private and flexible writing app that adapts to the way you think."
host: obsidian.md
favicon: https://obsidian.md/favicon.ico
image: https://obsidian.md/images/banner.png
````

---

## Metadata Extraction & String Rules

When creating `cardlink` code blocks, follow the extraction and string cleaning logic used by the plugin's `LinkMetadataParser`:

### 1. Attribute Extraction Priority
- **Title** (Required): `og:title` meta tag content $\rightarrow$ fallback to `<title>` text content.
- **Description** (Optional): `og:description` meta tag content $\rightarrow$ fallback to `meta[name='description']` content.
- **Host** (Optional): Domain hostname derived from the URL (e.g. `github.com`).
- **Favicon** (Optional): `link[rel='icon']` href attribute (relative paths resolved to absolute URLs).
- **Image** (Optional): `og:image` meta tag content (relative paths resolved) OR local vault wikilink `"[[image.png]]"`.

### 2. Mandatory String Escaping & Quoting
To prevent YAML parsing errors in Obsidian:
- **Newlines**: Remove all line breaks (`\r\n`, `\n`, `\r`) from `title` and `description`.
- **Escaping**: Escape backslashes (`\`) as `\\` and double quotes (`"`) as `\"`.
- **Double Quotes**: Enclose `title`, `description`, and internal wikilinks in double quotes `""`.

Example of sanitized YAML attributes:
```yaml
title: "Obsidian: A Knowledge Base That Works on \"Local Markdown\" Files"
description: "Private and flexible writing app."
image: "[[attachments/cover.png]]"
```

---

## Attribute Schema

| Attribute | Required | Format / Type | Description |
| :--- | :--- | :--- | :--- |
| `url` | **Yes** | String (Unquoted) | Destination URL opened on click. |
| `title` | **Yes** | String (Double-Quoted) | Title of the link card. |
| `description` | No | String (Double-Quoted) | Brief summary text. |
| `host` | No | String (Unquoted) | Host domain name (e.g., `obsidian.md`). |
| `favicon` | No | String (Unquoted URL) | Favicon icon URL. |
| `image` | No | String (URL / Quoted Wikilink) | Thumbnail image URL or `"[[local-image.png]]"`. |

---

## Plugin Commands & Settings

- **Editor Commands**:
  - `Paste URL and enhance to card link`: Pastes a URL from clipboard and converts it to a `cardlink` block.
  - `Enhance selected URL to card link` (Hotkey: `Mod+Shift+E`): Converts selected URL text in the editor into a `cardlink` block.
- **Plugin Settings**:
  - `showInMenuItem` (boolean, default: `true`): Toggles context menu option for enhancing URLs.
  - `enhanceDefaultPaste` (boolean, default: `false`): Automatically converts pasted URLs into `cardlink` blocks by default.

---

## Detailed References

- **Full Syntax & Extraction Reference**: See [references/CARDLINK_SYNTAX.md](references/CARDLINK_SYNTAX.md)
- **Custom CSS Snippets**: See [references/CSS_CUSTOMIZATION.md](references/CSS_CUSTOMIZATION.md)
