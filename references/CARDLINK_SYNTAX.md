# Auto Card Link Syntax & Attribute Reference

This reference outlines the exact schema, formatting requirements, and edge cases for the `cardlink` code block provided by the [Auto Card Link Obsidian Plugin](https://github.com/nekoshita/obsidian-auto-card-link).

---

## Code Block Format

A card link is defined using a `cardlink` fenced code block containing YAML-formatted key-value pairs:

```cardlink
url: https://example.com/article
title: "Article Title Here"
description: "Brief summary of the article."
host: example.com
favicon: https://example.com/favicon.ico
image: https://example.com/og-image.jpg
```

---

## Attribute Schema

| Attribute | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `url` | String | **Yes** | Destination web URL opened upon clicking the card card. |
| `title` | String | **Yes** | The primary title displayed on the link card. |
| `description` | String | No | Secondary summary text displayed under the title. |
| `host` | String | No | Hostname/domain name shown at the bottom of the card (e.g. `github.com`). |
| `favicon` | String | No | URL to website favicon displayed next to host. |
| `image` | String | No | Cover/thumbnail image URL or internal vault wikilink (e.g. `"[[thumb.png]]"`). |

---

## Formatting & Quoting Rules

### 1. Mandatory Quoting for Special Characters
YAML requires strings with special characters (`:`, `#`, `[`, `]`, `{`, `}`, `"`, `'`, `?`, `-`) to be enclosed in quotes.
- **Titles & Descriptions**: Always wrap titles and descriptions in double quotes:
  ```yaml
  title: "Obsidian: A Knowledge Base That Works on Local Markdown Files"
  ```
- **Internal Wikilinks**: If referencing a local image in your vault, double quotes are **strictly required**:
  ```yaml
  image: "[[assets/cover.jpg]]"
  ```
  *(Omitting quotes like `image: [[assets/cover.jpg]]` causes a YAML parser error).*

### 2. Escaping Double Quotes Inside Strings
If a title or description contains double quotes, escape them with a backslash `\"` or wrap the string in single quotes:
```yaml
title: "Introducing \"Auto Card Link\" for Obsidian"
description: 'A plugin for creating "card-styled" links.'
```

### 3. Indentation & Spacing
- Keep key-value pairs at root level inside the code block without leading indentation unless indented inside lists/callouts.
- The plugin automatically handles converting tabs to spaces, but standard YAML 2-space formatting is best practice.

---

## Examples

### 1. Standard Web Article Card
```cardlink
url: https://github.com/nekoshita/obsidian-auto-card-link
title: "GitHub - nekoshita/obsidian-auto-card-link"
description: "Automatically fetches metadata from a url and makes it as a card-styled link."
host: github.com
favicon: https://github.githubassets.com/favicons/favicon.png
image: https://opengraph.githubassets.com/1/nekoshita/obsidian-auto-card-link
```

### 2. Minimal Card (Required fields only)
```cardlink
url: https://community.obsidian.md
title: "Obsidian Community Forum"
```

### 3. Card with Local Vault Image Thumbnail
```cardlink
url: https://obsidian.md/help
title: "Obsidian Help & Documentation"
description: "Official guides and reference materials."
host: obsidian.md
image: "[[attachments/obsidian-help-banner.png]]"
```
