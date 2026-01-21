#!/usr/bin/env python3
"""Fetch URL, extract structured note, index.

Usage:
    python -m research.distill <url> [--title=TITLE]
"""

from dotenv import load_dotenv
load_dotenv()

import argparse
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse, parse_qs

import anthropic
from youtube_transcript_api import YouTubeTranscriptApi
import requests
from bs4 import BeautifulSoup

from .utils import (
    NOTES_DIR,
    load_index,
    sanitize_filename,
    validate_indexes,
)


# Domains that require JavaScript rendering
JS_REQUIRED_DOMAINS = {
    "x.com",
    "twitter.com",
    "linkedin.com",
    "facebook.com",
}

# YouTube domains
YOUTUBE_DOMAINS = {
    "youtube.com",
    "youtu.be",
    "m.youtube.com",
}


def needs_js_rendering(url: str) -> bool:
    """Check if URL requires JavaScript rendering."""
    domain = urlparse(url).netloc.lower()
    # Strip www. prefix
    if domain.startswith("www."):
        domain = domain[4:]
    return domain in JS_REQUIRED_DOMAINS


def is_youtube_url(url: str) -> bool:
    """Check if URL is a YouTube video."""
    domain = urlparse(url).netloc.lower()
    if domain.startswith("www."):
        domain = domain[4:]
    return domain in YOUTUBE_DOMAINS


def extract_youtube_video_id(url: str) -> str | None:
    """Extract video ID from various YouTube URL formats."""
    parsed = urlparse(url)
    domain = parsed.netloc.lower()
    if domain.startswith("www."):
        domain = domain[4:]

    if domain == "youtu.be":
        # https://youtu.be/VIDEO_ID
        return parsed.path.lstrip("/").split("?")[0]
    elif domain in ("youtube.com", "m.youtube.com"):
        if parsed.path == "/watch":
            # https://youtube.com/watch?v=VIDEO_ID
            query = parse_qs(parsed.query)
            return query.get("v", [None])[0]
        elif parsed.path.startswith("/embed/"):
            # https://youtube.com/embed/VIDEO_ID
            return parsed.path.split("/")[2]
        elif parsed.path.startswith("/v/"):
            # https://youtube.com/v/VIDEO_ID
            return parsed.path.split("/")[2]
        elif parsed.path.startswith("/shorts/"):
            # https://youtube.com/shorts/VIDEO_ID
            return parsed.path.split("/")[2]
    return None


def fetch_youtube_transcript(url: str) -> tuple[str, str]:
    """Fetch YouTube video transcript.

    Returns (content, title) tuple.
    """
    video_id = extract_youtube_video_id(url)
    if not video_id:
        raise ValueError(f"Could not extract video ID from URL: {url}")

    # Fetch video title from YouTube page
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
    }
    response = requests.get(url, headers=headers, timeout=30)
    soup = BeautifulSoup(response.text, "html.parser")
    title = ""
    if soup.title:
        title = soup.title.string.strip()
        # Clean up YouTube title suffix
        if " - YouTube" in title:
            title = title.replace(" - YouTube", "")

    # Fetch transcript
    ytt_api = YouTubeTranscriptApi()
    transcript_list = ytt_api.fetch(video_id)

    # Combine transcript segments into readable text
    transcript_text = "\n".join(
        segment.text for segment in transcript_list
    )

    # Clean up auto-generated artifacts
    transcript_text = re.sub(r"\[.*?\]", "", transcript_text)  # Remove [Music], [Applause], etc.
    transcript_text = re.sub(r"\n{3,}", "\n\n", transcript_text)

    return transcript_text, title


def fetch_with_jina(url: str) -> tuple[str, str]:
    """Fetch page content using Jina Reader API for JS-rendered sites.

    Returns (content, title) tuple.
    """
    jina_url = f"https://r.jina.ai/{url}"
    headers = {
        "Accept": "text/plain",
    }
    response = requests.get(jina_url, headers=headers, timeout=60)
    response.raise_for_status()

    text = response.text

    # Jina returns markdown with title as first H1
    title = ""
    for line in text.split("\n"):
        if line.startswith("# "):
            title = line[2:].strip()
            break

    return text, title


def fetch_content(url: str) -> tuple[str, str]:
    """Fetch and clean article content.

    Returns (content, title) tuple.
    Uses YouTube transcript API for YouTube videos,
    Jina Reader API for JS-heavy sites, requests for others.
    Falls back to Jina on SSL/connection errors.
    """
    if is_youtube_url(url):
        print("  Fetching YouTube transcript...")
        return fetch_youtube_transcript(url)

    if needs_js_rendering(url):
        print("  Using Jina Reader API for JS-rendered site...")
        return fetch_with_jina(url)

    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
    }
    try:
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()
    except (requests.exceptions.SSLError, requests.exceptions.ConnectionError) as e:
        print(f"  Direct fetch failed ({type(e).__name__}), falling back to Jina...")
        return fetch_with_jina(url)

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


def find_existing_url(url: str) -> str | None:
    """Check if URL already exists in manifest. Returns filename if found."""
    manifest = load_index("manifest")
    for filename, meta in manifest.get("files", {}).items():
        if meta.get("url") == url:
            return filename
    return None


def distill_url(url: str, title: str | None = None, force: bool = False) -> tuple[Path, str]:
    """Distill a URL into a structured note.
    
    Args:
        url: URL to fetch and distill
        title: Optional title override for filename
        force: If True, re-distill even if URL already exists
        
    Returns:
        Tuple of (note_path, filename) where filename is without .md extension
        
    Raises:
        ValueError: If URL already exists and force is False
        Exception: If fetching or extraction fails
    """
    # Check for duplicate URL
    existing_file = find_existing_url(url)
    if existing_file and not force:
        raise ValueError(f"URL already distilled: {existing_file}. Use force=True to re-distill.")

    print(f"Fetching: {url}")
    content, page_title = fetch_content(url)

    print(f"Extracted {len(content)} characters")
    print("Generating structured note...")

    note = extract_note(content, url, page_title)

    # Determine filename
    if existing_file and force:
        # Overwrite existing file
        filename = existing_file.removesuffix(".md")
        print(f"Overwriting existing note: {existing_file}")
    elif title:
        filename = sanitize_filename(title)
    else:
        note_title = extract_title_from_note(note)
        filename = sanitize_filename(note_title)

    # Write note
    path = NOTES_DIR / f"{filename}.md"

    # Check for existing file (only when not forcing overwrite of known duplicate)
    if path.exists() and not (existing_file and force):
        print(f"Warning: {path.name} already exists")
        base = filename
        counter = 1
        while path.exists():
            filename = f"{base}-{counter}"
            path = NOTES_DIR / f"{filename}.md"
            counter += 1

    # Save raw content to raw/ directory
    raw_dir = NOTES_DIR / "raw"
    raw_dir.mkdir(exist_ok=True)
    raw_filename = f"{filename}.txt"
    raw_path = raw_dir / raw_filename
    raw_path.write_text(f"URL: {url}\nTitle: {page_title}\n\n{content}", encoding="utf-8")
    print(f"Raw content saved to: {raw_path}")

    # Add raw content pointer to note after URL line
    note_lines = note.split("\n")
    updated_lines = []
    for line in note_lines:
        updated_lines.append(line)
        if line.startswith("**URL:**"):
            updated_lines.append(f"**Raw Content:** [raw/{raw_filename}](raw/{raw_filename})")
    note = "\n".join(updated_lines)

    path.write_text(note, encoding="utf-8")
    print(f"Written to: {path}")

    return path, filename


def main():
    """CLI entry point for distillation (without orchestration)."""
    parser = argparse.ArgumentParser(description="Distill URL into structured note")
    parser.add_argument("url", help="URL to fetch and distill")
    parser.add_argument("--title", type=str, help="Override title for filename")
    parser.add_argument("--force", action="store_true", help="Re-distill even if URL already exists")
    args = parser.parse_args()

    try:
        path, filename = distill_url(args.url, title=args.title, force=args.force)
        print(f"\nDone! New note: {path.name}")
        return 0
    except ValueError as e:
        print(str(e))
        return 1
    except Exception as e:
        print(f"Error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
