#!/usr/bin/env python3
"""Generate semantic fingerprints via Claude API.

Usage:
    python -m research.fingerprint --all          # All notes
    python -m research.fingerprint --changed      # Only changed notes
    python -m research.fingerprint --dry-run      # Preview what would be processed
    python -m research.fingerprint note.md        # Single note
"""

import argparse
import asyncio
import sys
from pathlib import Path

from anthropic import AsyncAnthropic
from pydantic import BaseModel

from .utils import (
    NOTES_DIR,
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


async def generate_fingerprint(client: AsyncAnthropic, content: str, title: str) -> dict:
    """Call Claude to extract semantic fingerprint using structured outputs."""
    prompt = f"""Extract a semantic fingerprint from this research note.

Note title: {title}

Note content:
{content}"""

    last_error = None

    for attempt in range(MAX_RETRIES):
        try:
            response = await client.beta.messages.parse(
                model="claude-sonnet-4-5",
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

        except Exception as e:
            last_error = str(e)

        if attempt < MAX_RETRIES - 1:
            print(f"    Retry {attempt + 1}/{MAX_RETRIES - 1} after error: {last_error}")
            await asyncio.sleep(RETRY_DELAY * (attempt + 1))  # Exponential backoff

    raise RuntimeError(f"Failed after {MAX_RETRIES} attempts. Last error: {last_error}")


async def process_file(client: AsyncAnthropic, path: Path) -> tuple[str, dict | None]:
    """Generate fingerprint for a single file. Returns (filename, fingerprint) or (filename, None) on error."""
    content = path.read_text(encoding="utf-8")

    # Extract title from content
    title = path.stem
    for line in content.split("\n"):
        if line.startswith("# "):
            title = line[2:].strip()
            break

    try:
        fingerprint = await generate_fingerprint(client, content, title)
        print(f"  Completed: {path.name}")
        return (path.name, fingerprint)
    except RuntimeError as e:
        print(f"  ERROR {path.name}: {e}")
        return (path.name, None)


async def main():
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
            path = NOTES_DIR / args.file
        else:
            path = NOTES_DIR / f"{args.file}.md"

        if not path.exists():
            print(f"Error: File not found: {path}")
            return 1

        if args.dry_run:
            print(f"[dry-run] Would process: {path.name}")
        else:
            async with AsyncAnthropic() as client:
                filename, fingerprint = await process_file(client, path)
                if fingerprint:
                    fingerprints[filename] = fingerprint
                    save_index("fingerprints", fingerprints)
                    print(f"Fingerprint generated for {filename}")
                else:
                    return 1

    elif args.all:
        # All files mode
        note_files = get_note_files()
        print(f"{'[dry-run] Would process' if args.dry_run else 'Processing'} {len(note_files)} notes in parallel...")

        if args.dry_run:
            for path in note_files:
                print(f"  [dry-run] Would process: {path.name}")
        else:
            async with AsyncAnthropic() as client:
                results = await asyncio.gather(
                    *[process_file(client, path) for path in note_files]
                )

                success_count = 0
                for filename, fingerprint in results:
                    if fingerprint:
                        fingerprints[filename] = fingerprint
                        success_count += 1

                save_index("fingerprints", fingerprints)
                print(f"Generated {success_count}/{len(note_files)} fingerprints")

    elif args.changed:
        # Changed files mode
        manifest = load_index("manifest")
        new_files, modified_files, deleted_files = get_changed_files(manifest)

        files_to_process = new_files + modified_files

        if not files_to_process and not deleted_files:
            print("No changed files to process")
            return 0

        if args.dry_run:
            if files_to_process:
                print(f"[dry-run] Would process {len(files_to_process)} changed notes...")
                for path in files_to_process:
                    print(f"  [dry-run] Would process: {path.name}")
            if deleted_files:
                print(f"[dry-run] Would remove {len(deleted_files)} deleted entries")
        else:
            if files_to_process:
                print(f"Processing {len(files_to_process)} changed notes in parallel...")

                async with AsyncAnthropic() as client:
                    results = await asyncio.gather(
                        *[process_file(client, path) for path in files_to_process]
                    )

                    for filename, fingerprint in results:
                        if fingerprint:
                            fingerprints[filename] = fingerprint

            # Remove deleted files from fingerprints
            if deleted_files:
                for filename in deleted_files:
                    fingerprints.pop(filename, None)

            save_index("fingerprints", fingerprints)
            print(f"Processed {len(files_to_process)} files, {len(deleted_files)} deletions")

    else:
        parser.print_help()
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
