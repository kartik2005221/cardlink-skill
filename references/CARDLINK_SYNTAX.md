# Auto Card Link Syntax & Metadata Extraction Reference

This document provides a detailed specification for the `cardlink` code block format, metadata extraction priorities, string escaping rules, and internal vault image linking based on the official [obsidian-auto-card-link](https://github.com/nekoshita/obsidian-auto-card-link) plugin.

---

## Code Block Format

Card links use a standard YAML code block with the `cardlink` language identifier:

````cardlink
url: https://obsidian.md/
title: "Obsidian - Sharpen your thinking"
description: "Obsidian is the private and flexible writing app that adapts to the way you think."
host: obsidian.md
favicon: https://obsidian.md/favicon.ico
image: https://obsidian.md/images/banner.png
````

---

## Attribute Details & Types

| Attribute | Required | Quoting Rule | Description |
| :--- | :--- | :--- | :--- |
| `url` | **Yes** | Unquoted | Target web page URL. |
| `title` | **Yes** | Double Quotes `""` | Headline title of the card link. |
| `description` | No | Double Quotes `""` | Excerpt or summary paragraph. |
| `host` | No | Unquoted | Host domain name (e.g. `github.com`). |
| `favicon` | No | Unquoted | Favicon image URL. |
| `image` | No | Quoted if Wikilink | External image URL or local vault wikilink `"[[image.png]]"`. |

---

## Metadata Extraction Logic (`LinkMetadataParser`)

When parsing HTML to generate card link metadata, the plugin uses the following priority rules:

### 1. Title Extraction
```typescript
// 1. Check OpenGraph title
const ogTitle = doc.querySelector("meta[property='og:title']")?.getAttribute("content");
// 2. Fall back to page <title>
const title = ogTitle || doc.querySelector("title")?.textContent;
```

### 2. Description Extraction
```typescript
// 1. Check OpenGraph description
const ogDesc = doc.querySelector("meta[property='og:description']")?.getAttribute("content");
// 2. Fall back to standard meta description
const desc = ogDesc || doc.querySelector("meta[name='description']")?.getAttribute("content");
```

### 3. Favicon & Image Resolution
- **Favicon**: Extracted from `link[rel='icon']` `href`.
- **Image**: Extracted from `meta[property='og:image']` `content`.
- **Relative Path Resolution**: If the image or favicon URL starts with `//` or `/`, it is resolved against the target hostname (`https://<hostname><path>`).

---

## String Escaping & Formatting Rules

To ensure generated YAML blocks parse cleanly in Obsidian without syntax errors:

1. **Newline Stripping**: Remove all line breaks (`\r\n`, `\n`, `\r`) from `title` and `description`.
2. **Backslash Escaping**: Replace `\` with `\\`.
3. **Quote Escaping**: Replace `"` with `\"`.
4. **Internal Wikilinks**: Local images in Obsidian vault MUST be enclosed in double quotes:
   ```yaml
   image: "[[attachments/banner.png]]"
   ```

---

## Examples

### 1. Standard Web Page Card
````cardlink
url: https://github.com/nekoshita/obsidian-auto-card-link
title: "GitHub - nekoshita/obsidian-auto-card-link"
description: "Automatically fetches metadata from a url and makes it as a card-styled link."
host: github.com
favicon: https://github.githubassets.com/favicons/favicon.png
image: https://opengraph.githubassets.com/1/nekoshita/obsidian-auto-card-link
````

### 2. Minimal Card
````cardlink
url: https://obsidian.md
title: "Obsidian"
host: obsidian.md
````

### 3. Card with Local Vault Image Thumbnail
````cardlink
url: https://community.obsidian.md/plugins/auto-card-link
title: "Auto Card Link - Obsidian Plugin"
description: "Automatically fetches metadata from a URL and makes it as a card-styled link."
host: community.obsidian.md
image: "[[images/auto-card-link-demo.gif]]"
````
