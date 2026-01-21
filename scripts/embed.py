#!/usr/bin/env python3
"""Generate semantic fingerprints via Claude API.

Usage:
    python scripts/embed.py --all          # All notes
    python scripts/embed.py --changed      # Only changed notes
    python scripts/embed.py note.md        # Single note
"""

import argparse
import json
import sys
from pathlib import Path

import anthropic

from utils import (
    SRC_DIR,
    get_note_files,
    load_index,
    save_index,
    get_changed_files,
)


def generate_fingerprint(content: str, title: str) -> dict:
    """Call Claude to extract semantic fingerprint."""
    client = anthropic.Anthropic()

    prompt = f"""Extract a semantic fingerprint from this research note. Return ONLY valid JSON with no other text.

The JSON should have these fields:
- key_concepts: list of 5-10 core concepts or terms central to this note
- main_claims: list of 3-5 central arguments or assertions made
- themes: list of 3-5 high-level themes (abstract categories)
- related_to: list of concepts/topics this might connect to in other notes

Note title: {title}

Note content:
{content}

Return ONLY the JSON object, no markdown formatting or other text."""

    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}],
    )

    response_text = response.content[0].text.strip()

    # Handle potential markdown code blocks
    if response_text.startswith("```"):
        lines = response_text.split("\n")
        # Remove first and last lines (```json and ```)
        response_text = "\n".join(lines[1:-1])

    return json.loads(response_text)


def embed_file(path: Path, embeddings: dict) -> dict:
    """Generate embedding for a single file."""
    content = path.read_text(encoding="utf-8")

    # Extract title from content
    title = path.stem
    for line in content.split("\n"):
        if line.startswith("# "):
            title = line[2:].strip()
            break

    print(f"  Generating fingerprint for: {path.name}")
    fingerprint = generate_fingerprint(content, title)
    embeddings[path.name] = fingerprint

    return fingerprint


def main():
    parser = argparse.ArgumentParser(description="Generate semantic fingerprints")
    parser.add_argument("file", nargs="?", help="Single file to process")
    parser.add_argument("--all", action="store_true", help="Process all notes")
    parser.add_argument("--changed", action="store_true", help="Process only changed notes")
    args = parser.parse_args()

    embeddings = load_index("embeddings")

    if args.file:
        # Single file mode
        if args.file.endswith(".md"):
            path = SRC_DIR / args.file
        else:
            path = SRC_DIR / f"{args.file}.md"

        if not path.exists():
            print(f"Error: File not found: {path}")
            return 1

        embed_file(path, embeddings)
        save_index("embeddings", embeddings)
        print(f"Fingerprint generated for {path.name}")

    elif args.all:
        # All files mode
        note_files = get_note_files()
        print(f"Generating fingerprints for {len(note_files)} notes...")

        for path in note_files:
            embed_file(path, embeddings)

        save_index("embeddings", embeddings)
        print(f"Generated {len(note_files)} fingerprints")

    elif args.changed:
        # Changed files mode
        manifest = load_index("manifest")
        new_files, modified_files, deleted_files = get_changed_files(manifest)

        files_to_process = new_files + modified_files

        if not files_to_process:
            print("No changed files to process")
            return 0

        print(f"Generating fingerprints for {len(files_to_process)} changed notes...")

        for path in files_to_process:
            embed_file(path, embeddings)

        # Remove deleted files from embeddings
        for filename in deleted_files:
            embeddings.pop(filename, None)

        save_index("embeddings", embeddings)
        print(f"Generated {len(files_to_process)} fingerprints, removed {len(deleted_files)}")

    else:
        parser.print_help()
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
