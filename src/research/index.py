#!/usr/bin/env python3
"""Build/update manifest.json with file metadata.

Usage:
    python -m research.index [--full]

Options:
    --full    Force full rebuild, ignoring existing manifest
"""

import argparse
import sys
from .utils import (
    get_note_files,
    parse_note,
    compute_hash,
    load_index,
    save_index,
    get_changed_files,
    timestamp,
)


def build_manifest(full: bool = False) -> dict:
    """Build or update the manifest with file metadata."""
    if full:
        manifest = {"version": 1, "updated": None, "files": {}}
    else:
        manifest = load_index("manifest")
        if not manifest:
            manifest = {"version": 1, "updated": None, "files": {}}

    note_files = get_note_files()

    if full:
        new_files = note_files
        modified_files = []
        deleted_files = []
    else:
        new_files, modified_files, deleted_files = get_changed_files(manifest)

    # Process new and modified files
    for path in new_files + modified_files:
        meta = parse_note(path)
        manifest["files"][path.name] = {
            "hash": compute_hash(path),
            "title": meta["title"],
            "tags": meta["tags"],
            "author": meta["author"],
            "date": meta["date"],
            "publication_date": meta["publication_date"],
            "url": meta["url"],
        }

    # Remove deleted files
    for filename in deleted_files:
        manifest["files"].pop(filename, None)

    manifest["updated"] = timestamp()

    return manifest, len(new_files), len(modified_files), len(deleted_files)


def main():
    parser = argparse.ArgumentParser(description="Build/update manifest.json")
    parser.add_argument("--full", action="store_true", help="Force full rebuild")
    args = parser.parse_args()

    print(f"Building manifest{'(full)' if args.full else ''}...")

    manifest, new_count, modified_count, deleted_count = build_manifest(full=args.full)

    save_index("manifest", manifest)

    total_files = len(manifest["files"])
    print(f"Manifest updated: {total_files} notes indexed")
    print(f"  New: {new_count}, Modified: {modified_count}, Deleted: {deleted_count}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
