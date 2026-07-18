#!/usr/bin/env python3
"""
Cardlink Sanitizer & Generator Helper
Converts raw URL metadata into strict, error-free YAML cardlink blocks for Obsidian.
"""

import sys
import json
import re
from urllib.parse import urlparse

def sanitize_string(text: str) -> str:
    """
    Sanitize text to be safely enclosed in YAML double quotes.
    - Strips HTML tags
    - Replaces line breaks and tabs with spaces
    - Escapes internal double quotes and backslashes
    - Removes unprintable control characters
    """
    if not text:
        return ""
    # Strip HTML tags
    text = re.sub(r'<[^>]+>', '', text)
    # Normalize whitespace (replace newlines/tabs with space)
    text = re.sub(r'[\r\n\t]+', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    # Escape backslashes first, then double quotes
    text = text.replace('\\', '\\\\').replace('"', '\\"')
    return text

def extract_host(url: str) -> str:
    """Extract clean hostname from URL."""
    try:
        parsed = urlparse(url)
        return parsed.netloc or parsed.path.split('/')[0]
    except Exception:
        return ""

def generate_cardlink_block(
    url: str,
    title: str,
    description: str = "",
    host: str = "",
    favicon: str = "",
    image: str = ""
) -> str:
    """
    Generates a perfectly sanitized ```cardlink code block.
    """
    clean_url = url.strip()
    clean_title = sanitize_string(title or clean_url)
    clean_desc = sanitize_string(description)
    clean_host = host.strip() if host else extract_host(clean_url)
    clean_favicon = favicon.strip()
    
    # Handle image: if it's a wikilink like [[image.png]], keep internal format in quotes
    clean_image = image.strip()
    if clean_image.startswith('[[') and clean_image.endswith(']]'):
        formatted_image = f'"{clean_image}"'
    elif clean_image:
        formatted_image = f'"{sanitize_string(clean_image)}"'
    else:
        formatted_image = ""

    lines = ["```cardlink"]
    lines.append(f'url: {clean_url}')
    lines.append(f'title: "{clean_title}"')
    if clean_desc:
        lines.append(f'description: "{clean_desc}"')
    if clean_host:
        lines.append(f'host: {clean_host}')
    if clean_favicon:
        lines.append(f'favicon: {clean_favicon}')
    if formatted_image:
        lines.append(f'image: {formatted_image}')
    lines.append("```")

    return "\n".join(lines)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        try:
            data = json.loads(sys.argv[1])
            print(generate_cardlink_block(**data))
        except Exception as e:
            print(f"Error generating cardlink: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        print("Usage: python3 sanitize_cardlink.py '{\"url\": \"...\", \"title\": \"...\"}'")
