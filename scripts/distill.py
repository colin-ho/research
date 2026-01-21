#!/usr/bin/env python3
"""Fetch URL, extract structured note, index.

Usage:
    python scripts/distill.py <url> [--title=TITLE]
"""

import argparse
import re
import subprocess
import sys
from datetime import datetime

import anthropic
import requests
from bs4 import BeautifulSoup

from utils import (
    SRC_DIR,
    sanitize_filename,
)


def fetch_content(url: str) -> tuple[str, str]:
    """Fetch and clean article content.

    Returns (content, title) tuple.
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
    }

    response = requests.get(url, headers=headers, timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Extract title
    title = ""
    if soup.title:
        title = soup.title.string.strip()
    elif soup.find("h1"):
        title = soup.find("h1").get_text().strip()

    # Remove script, style, nav, footer elements
    for element in soup(["script", "style", "nav", "footer", "header", "aside"]):
        element.decompose()

    # Try to find main content
    main_content = soup.find("main") or soup.find("article") or soup.find("body")

    if main_content:
        text = main_content.get_text(separator="\n", strip=True)
    else:
        text = soup.get_text(separator="\n", strip=True)

    # Clean up whitespace
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text, title


def extract_note(content: str, url: str, title: str) -> str:
    """Call Claude to extract structured note."""
    client = anthropic.Anthropic()

    today = datetime.now().strftime("%Y-%m-%d")

    prompt = f"""Extract a structured research note from this article content.

URL: {url}
Title: {title}

Content:
{content[:50000]}  # Truncate if too long

Generate a markdown note following this exact template:

# [Title]

**Created:** {today}
**Author:** [Author name if found, otherwise null]
**Publication Date:** [Date if found]
**URL:** {url}
**Reading Time:** [Estimate]
**Difficulty Level:** [beginner/intermediate/advanced]
**Tags:** [3-6 relevant tags, comma-separated]

---

## Core Takeaway

[2-3 sentences capturing the essential insight]

---

## Summary

[1-2 paragraphs summarizing the main argument and context]

---

## Key Points

### 1. [First Key Point Title]

[Explanation with relevant details]

### 2. [Second Key Point Title]

[Explanation with relevant details]

[Continue for 3-7 key points]

---

## Future Directions

[What questions does this raise? What might come next?]

---

## Related Notes

[Leave empty - will be populated by connect.py]

---

## Open Questions

- [Question 1]
- [Question 2]
- [Question 3]

Return ONLY the markdown note, no additional commentary."""

    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=4096,
        messages=[{"role": "user", "content": prompt}],
    )

    return response.content[0].text


def extract_title_from_note(note_content: str) -> str:
    """Extract title from generated note content."""
    for line in note_content.split("\n"):
        if line.startswith("# "):
            return line[2:].strip()
    return "untitled"


def main():
    parser = argparse.ArgumentParser(description="Distill URL into structured note")
    parser.add_argument("url", help="URL to fetch and distill")
    parser.add_argument("--title", type=str, help="Override title for filename")
    args = parser.parse_args()

    print(f"Fetching: {args.url}")
    try:
        content, page_title = fetch_content(args.url)
    except Exception as e:
        print(f"Error fetching URL: {e}")
        return 1

    print(f"Extracted {len(content)} characters")
    print("Generating structured note...")

    note = extract_note(content, args.url, page_title)

    # Determine filename
    if args.title:
        filename = sanitize_filename(args.title)
    else:
        note_title = extract_title_from_note(note)
        filename = sanitize_filename(note_title)

    # Write note
    path = SRC_DIR / f"{filename}.md"

    # Check for existing file
    if path.exists():
        print(f"Warning: {path.name} already exists")
        base = filename
        counter = 1
        while path.exists():
            filename = f"{base}-{counter}"
            path = SRC_DIR / f"{filename}.md"
            counter += 1

    path.write_text(note, encoding="utf-8")
    print(f"Written to: {path}")

    # Auto-index and connect
    print("\nUpdating index...")
    subprocess.run([sys.executable, "scripts/index.py"], check=True)

    print("Generating fingerprint...")
    subprocess.run([sys.executable, "scripts/embed.py", path.name], check=True)

    print("Updating connections...")
    subprocess.run([sys.executable, "scripts/connect.py", "--incremental"], check=True)

    print(f"\nDone! New note: {path.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
