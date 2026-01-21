#!/usr/bin/env python3
"""Main entry point for research pipeline orchestration.

Usage:
    python main.py <url> [--title=TITLE] [--force]
"""

import argparse
import asyncio
import sys

from research.distill import distill_url
from research.utils import validate_indexes, NOTES_DIR, save_index, load_index
from research.index import build_manifest
from research.fingerprint import process_file
from anthropic import AsyncAnthropic
from research.connect import main as connect_main
from research.cluster import cluster_notes
from research.synthesize import (
    synthesize_cluster,
    synthesize_meta,
    write_cluster_synthesis,
    write_meta_synthesis,
)


def _run_validation(label: str):
    """Run index validation and report any cleaned entries."""
    cleaned = validate_indexes()
    if any(cleaned.values()):
        print(f"  {label}: cleaned {cleaned}")


async def run_fingerprint(note_filename: str):
    """Generate fingerprint for a single note file.
    
    Args:
        note_filename: Name of the note file (with .md extension)
        
    Raises:
        RuntimeError: If fingerprint generation fails
    """
    if note_filename.endswith(".md"):
        path = NOTES_DIR / note_filename
    else:
        path = NOTES_DIR / f"{note_filename}.md"

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    fingerprints = load_index("fingerprints")
    
    async with AsyncAnthropic() as client:
        filename, fingerprint = await process_file(client, path)
        if fingerprint:
            fingerprints[filename] = fingerprint
            save_index("fingerprints", fingerprints)
            print(f"Fingerprint generated for {filename}")
        else:
            raise RuntimeError(f"Failed to generate fingerprint for {filename}")


async def run_synthesize_all():
    """Run full synthesis pipeline (all clusters + meta)."""
    clusters_data = load_index("clusters")
    manifest = load_index("manifest")

    if not clusters_data.get("clusters"):
        raise ValueError("No clusters found. Run cluster step first.")

    clusters = clusters_data["clusters"]

    async with AsyncAnthropic() as client:
        print(f"Generating synthesis for {len(clusters)} clusters in parallel...")

        async def process_cluster(cluster):
            synthesis = await synthesize_cluster(client, cluster, manifest)
            path = write_cluster_synthesis(cluster["id"], synthesis)
            print(f"  Completed: {cluster['name']} -> {path}")
            return (cluster["name"], synthesis)

        cluster_syntheses = await asyncio.gather(
            *[process_cluster(cluster) for cluster in clusters]
        )

        print("\nGenerating meta-synthesis...")
        meta = await synthesize_meta(client, list(cluster_syntheses), clusters)
        path = write_meta_synthesis(meta)
        print(f"Written to: {path}")

        print(f"\nComplete: {len(clusters)} cluster syntheses + 1 meta-synthesis")


def run_pipeline(note_filename: str):
    """Run the full research pipeline after distillation.
    
    Args:
        note_filename: Name of the note file (with .md extension)
        
    Raises:
        Exception: If any pipeline step fails
    """
    print("\nUpdating index...")
    manifest, new_count, modified_count, deleted_count = build_manifest(full=False)
    save_index("manifest", manifest)
    total_files = len(manifest["files"])
    print(f"Manifest updated: {total_files} notes indexed")
    print(f"  New: {new_count}, Modified: {modified_count}, Deleted: {deleted_count}")

    print("Generating fingerprint...")
    asyncio.run(run_fingerprint(note_filename))

    print("Updating connections...")
    result = connect_main()
    if result != 0:
        raise RuntimeError("Connection update failed")

    print("Updating clusters...")
    fingerprints = load_index("fingerprints")
    manifest = load_index("manifest")
    
    if not fingerprints:
        raise ValueError("No fingerprints found. Run fingerprint step first.")
    
    clusters = cluster_notes(fingerprints, manifest, k=5)
    save_index("clusters", {"clusters": clusters})
    
    print(f"\nGenerated {len(clusters)} clusters:")
    for c in clusters:
        print(f"  {c['id']}: {c['name']} ({len(c['notes'])} notes)")
        print(f"    Themes: {', '.join(c['dominant_themes'][:3])}")

    print("Generating synthesis...")
    asyncio.run(run_synthesize_all())


def main():
    parser = argparse.ArgumentParser(description="Distill URL and run research pipeline")
    parser.add_argument("url", help="URL to fetch and distill")
    parser.add_argument("--title", type=str, help="Override title for filename")
    parser.add_argument("--force", action="store_true", help="Re-distill even if URL already exists")
    args = parser.parse_args()

    # Validate indexes before starting
    print("Validating indexes...")
    _run_validation("pre-flight")

    # Distill the URL
    try:
        path, filename = distill_url(args.url, title=args.title, force=args.force)
    except ValueError as e:
        print(str(e))
        return 1
    except Exception as e:
        print(f"Error distilling URL: {e}")
        return 1

    # Run the pipeline
    try:
        run_pipeline(path.name)
    except Exception as e:
        print(f"\nPipeline failed: {e}")
        print("Cleaning up indexes...")
        _run_validation("post-failure")
        return 1

    # Final validation to ensure consistency
    _run_validation("post-pipeline")

    print(f"\nDistillation completed successfully for: {args.url}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
