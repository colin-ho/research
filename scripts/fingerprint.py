#!/usr/bin/env python3
"""Generate semantic fingerprints via Claude API.

Usage:
    python scripts/fingerprint.py --all          # All notes
    python scripts/fingerprint.py --changed      # Only changed notes
    python scripts/fingerprint.py --dry-run      # Preview what would be processed
    python scripts/fingerprint.py note.md        # Single note
"""

import argparse
import sys
import time
from pathlib import Path

import anthropic
from pydantic import BaseModel

from utils import (
    SRC_DIR,
    get_note_files,
    load_index,
    save_index,
    get_changed_files,
)

MAX_RETRIES = 3
RETRY_DELAY = 2  # seconds


class Fingerprint(BaseModel):
    """Semantic fingerprint extracted from a research note."""

    key_concepts: list[str]
    """5-10 core concepts or terms central to this note"""

    main_claims: list[str]
    """3-5 central arguments or assertions made"""

    themes: list[str]
    """3-5 high-level themes (abstract categories)"""

    related_to: list[str]
    """Concepts/topics this might connect to in other notes"""


def generate_fingerprint(content: str, title: str) -> dict:
    """Call Claude to extract semantic fingerprint using structured outputs."""
    client = anthropic.Anthropic()

    prompt = f"""Extract a semantic fingerprint from this research note.

Note title: {title}

Note content:
{content}"""

    last_error = None

    for attempt in range(MAX_RETRIES):
        try:
            response = client.beta.messages.parse(
                model="claude-sonnet-4-20250514",
                max_tokens=1024,
                betas=["structured-outputs-2025-11-13"],
                messages=[{"role": "user", "content": prompt}],
                output_format=Fingerprint,
            )

            # Check for refusal
            if response.stop_reason == "refusal":
                raise ValueError("Model refused to process this content")

            # Check for truncation
            if response.stop_reason == "max_tokens":
                raise ValueError("Response truncated due to token limit")

            return response.parsed_output.model_dump()

        except anthropic.APIError as e:
            last_error = f"API error: {e}"
        except ValueError as e:
            last_error = str(e)

        if attempt < MAX_RETRIES - 1:
            print(f"    Retry {attempt + 1}/{MAX_RETRIES - 1} after error: {last_error}")
            time.sleep(RETRY_DELAY * (attempt + 1))  # Exponential backoff

    raise RuntimeError(f"Failed after {MAX_RETRIES} attempts. Last error: {last_error}")


def process_file(path: Path, fingerprints: dict, dry_run: bool = False) -> bool:
    """Generate fingerprint for a single file. Returns True on success."""
    if dry_run:
        print(f"  [dry-run] Would process: {path.name}")
        return True

    content = path.read_text(encoding="utf-8")

    # Extract title from content
    title = path.stem
    for line in content.split("\n"):
        if line.startswith("# "):
            title = line[2:].strip()
            break

    print(f"  Processing: {path.name}")
    try:
        fingerprint = generate_fingerprint(content, title)
        fingerprints[path.name] = fingerprint
        return True
    except RuntimeError as e:
        print(f"    ERROR: {e}")
        return False


def main():
    parser = argparse.ArgumentParser(description="Generate semantic fingerprints")
    parser.add_argument("file", nargs="?", help="Single file to process")
    parser.add_argument("--all", action="store_true", help="Process all notes")
    parser.add_argument("--changed", action="store_true", help="Process only changed notes")
    parser.add_argument("--dry-run", action="store_true", help="Preview what would be processed")
    args = parser.parse_args()

    fingerprints = load_index("fingerprints")

    if args.file:
        # Single file mode
        if args.file.endswith(".md"):
            path = SRC_DIR / args.file
        else:
            path = SRC_DIR / f"{args.file}.md"

        if not path.exists():
            print(f"Error: File not found: {path}")
            return 1

        if process_file(path, fingerprints, args.dry_run):
            if not args.dry_run:
                save_index("fingerprints", fingerprints)
                print(f"Fingerprint generated for {path.name}")
        else:
            return 1

    elif args.all:
        # All files mode
        note_files = get_note_files()
        print(f"{'[dry-run] Would process' if args.dry_run else 'Processing'} {len(note_files)} notes...")

        success_count = 0
        for path in note_files:
            if process_file(path, fingerprints, args.dry_run):
                success_count += 1
                # Save incrementally after each successful file
                if not args.dry_run:
                    save_index("fingerprints", fingerprints)

        print(f"{'Would generate' if args.dry_run else 'Generated'} {success_count}/{len(note_files)} fingerprints")

    elif args.changed:
        # Changed files mode
        manifest = load_index("manifest")
        new_files, modified_files, deleted_files = get_changed_files(manifest)

        files_to_process = new_files + modified_files

        if not files_to_process and not deleted_files:
            print("No changed files to process")
            return 0

        if files_to_process:
            print(f"{'[dry-run] Would process' if args.dry_run else 'Processing'} {len(files_to_process)} changed notes...")

            success_count = 0
            for path in files_to_process:
                if process_file(path, fingerprints, args.dry_run):
                    success_count += 1
                    # Save incrementally after each successful file
                    if not args.dry_run:
                        save_index("fingerprints", fingerprints)

        # Remove deleted files from fingerprints
        if deleted_files:
            if args.dry_run:
                print(f"[dry-run] Would remove {len(deleted_files)} deleted entries")
            else:
                for filename in deleted_files:
                    fingerprints.pop(filename, None)
                save_index("fingerprints", fingerprints)

        action = "Would process" if args.dry_run else "Processed"
        print(f"{action} {len(files_to_process)} files, {len(deleted_files)} deletions")

    else:
        parser.print_help()
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
