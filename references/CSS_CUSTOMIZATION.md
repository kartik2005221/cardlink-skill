# Auto Card Link CSS Customization Guide

The Auto Card Link plugin formats card links into HTML elements with dedicated CSS classes. You can customize the visual design of link cards in Obsidian using **CSS Snippets**.

---

## How to Apply CSS Snippets in Obsidian

1. Open your Obsidian Vault directory.
2. Navigate to `.obsidian/snippets/`.
3. Create a CSS file (e.g. `cardlink-custom.css`).
4. Paste your custom CSS rules into the file.
5. In Obsidian, go to **Settings > Appearance > CSS Snippets** and toggle on `cardlink-custom`.

---

## HTML Structure & Class Selectors

When rendered in Obsidian, a `cardlink` code block generates the following HTML structure:

```html
<div class="block-language-cardlink">
  <div class="auto-card-link-container" data-auto-card-link-depth="0">
    <a class="auto-card-link-card" href="https://example.com" target="_blank" rel="noopener">
      <div class="auto-card-link-main">
        <div class="auto-card-link-title">Title Text</div>
        <div class="auto-card-link-description">Description Text</div>
        <div class="auto-card-link-host">
          <img class="auto-card-link-favicon" src="..." />
          <span>example.com</span>
        </div>
      </div>
      <div class="auto-card-link-thumbnail">
        <img src="..." />
      </div>
    </a>
  </div>
</div>
```

### Class Reference

| Class Name | Element Description |
| :--- | :--- |
| `.block-language-cardlink` | Outer code block wrapper. |
| `.auto-card-link-container` | Main container wrapper (supports container queries and depth indentation). |
| `.auto-card-link-card` | The main clickable anchor (`<a>`) card element. |
| `.auto-card-link-main` | Text content section (contains title, description, host/favicon). |
| `.auto-card-link-title` | Card headline text. |
| `.auto-card-link-description` | Summary / excerpt paragraph text. |
| `.auto-card-link-host` | Footer section containing favicon and domain name. |
| `.auto-card-link-favicon` | Small website icon next to host text. |
| `.auto-card-link-thumbnail` | Right-side cover image wrapper. |

---

## Custom CSS Snippet Examples

### 1. Modern Glassmorphism & Hover Accent
Enhance card background with a subtle border glow and smooth hover transform:

```css
/* Custom Cardlink Styling */
.auto-card-link-card {
  border-radius: 8px !important;
  border: 1px solid var(--background-modifier-border) !important;
  background-color: var(--background-secondary) !important;
  transition: all 0.2s ease-in-out !important;
}

.auto-card-link-card:hover {
  transform: translateY(-2px);
  border-color: var(--interactive-accent) !important;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.auto-card-link-title {
  color: var(--text-normal) !important;
  font-weight: 600 !important;
}

.auto-card-link-description {
  color: var(--text-muted) !important;
}
```

### 2. Compact Links (Smaller Padding & Image)
Make cards more compact for high-density note layouts:

```css
.auto-card-link-card {
  max-height: 90px !important;
  padding: 8px 12px !important;
}

.auto-card-link-title {
  font-size: 0.9em !important;
  line-height: 1.2 !important;
}

.auto-card-link-description {
  font-size: 0.8em !important;
  -webkit-line-clamp: 2 !important;
}

.auto-card-link-thumbnail {
  width: 90px !important;
  min-width: 90px !important;
}
```

### 3. Hide Thumbnails / Pure Text Card
Hide the thumbnail image and show text only:

```css
.auto-card-link-thumbnail {
  display: none !important;
}
```
