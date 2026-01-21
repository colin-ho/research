#!/usr/bin/env python3
"""Generate cluster and meta synthesis via Claude API.

Usage:
    python -m research.synthesize --all           # All clusters + meta
    python -m research.synthesize --cluster=NAME  # Single cluster
    python -m research.synthesize --meta          # Meta only
"""

import argparse
import asyncio
import sys
from datetime import datetime

from anthropic import AsyncAnthropic

from research.utils import (
    NOTES_DIR,
    SYNTHESIS_DIR,
    CLUSTERS_DIR,
    load_index,
    parse_note,
)


def get_note_content(filename: str) -> dict:
    """Get parsed note content."""
    path = NOTES_DIR / filename
    if path.exists():
        return parse_note(path)
    return {}


async def synthesize_cluster(client: AsyncAnthropic, cluster: dict, manifest: dict) -> str:
    """Generate synthesis for a single cluster."""
    # Gather note summaries
    note_summaries = []
    for filename in cluster["notes"]:
        note = get_note_content(filename)
        if note:
            summary = f"**{note.get('title', filename)}**\n"
            if note.get("core_takeaway"):
                summary += f"Core takeaway: {note['core_takeaway']}\n"
            if note.get("tags"):
                summary += f"Tags: {', '.join(note['tags'])}\n"
            note_summaries.append(summary)

    notes_text = "\n---\n".join(note_summaries)

    # Build note links info for inlining
    note_links = []
    for filename in cluster["notes"]:
        file_meta = manifest.get("files", {}).get(filename, {})
        title = file_meta.get("title", filename.replace(".md", "").replace("-", " ").title())
        note_links.append(f"- {title}: `[{title}](../../notes/{filename})`")
    note_links_text = "\n".join(note_links)

    prompt = f"""Generate a synthesis document for this cluster of related research notes.

Cluster: {cluster['name']}
Dominant themes: {', '.join(cluster['dominant_themes'])}

Notes in this cluster:
{notes_text}

Write a markdown synthesis that:
1. Identifies the core themes connecting these notes
2. Summarizes key insights and arguments
3. Notes tensions or debates between different perspectives
4. Highlights open questions and research gaps

When referencing specific papers or research, use inline markdown links. Available sources and their link formats:
{note_links_text}

Format as markdown with clear sections. Be concise but thorough."""

    response = await client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=2048,
        messages=[{"role": "user", "content": prompt}],
    )

    return response.content[0].text


async def synthesize_meta(client: AsyncAnthropic, cluster_syntheses: list[tuple[str, str]], clusters: list) -> str:
    """Generate meta-synthesis from cluster summaries."""
    clusters_text = ""
    for cluster_name, synthesis in cluster_syntheses:
        clusters_text += f"\n## Cluster: {cluster_name}\n{synthesis}\n\n---\n"

    # Build cluster links info for inlining
    cluster_links_info = []
    for cluster in clusters:
        cluster_links_info.append(f"- {cluster['name']}: `[{cluster['name']}](clusters/{cluster['id']}.md)`")
    cluster_links_text = "\n".join(cluster_links_info)

    prompt = f"""Generate a meta-synthesis document that integrates insights across these thematic clusters.

{clusters_text}

Write a markdown meta-synthesis that:
1. Identifies overarching themes that span multiple clusters
2. Maps key concepts and how they connect across clusters
3. Synthesizes the major arguments and insights
4. Identifies cross-cutting tensions and debates
5. Highlights the most important open questions

This should serve as an executive summary and navigation guide for the entire research corpus.

When referencing specific clusters, use inline markdown links. Available clusters and their link formats:
{cluster_links_text}

Format as markdown with clear sections. Be comprehensive but focused on the most important insights."""

    response = await client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=4096,
        messages=[{"role": "user", "content": prompt}],
    )

    return response.content[0].text


def write_cluster_synthesis(cluster_id: str, content: str):
    """Write cluster synthesis to file."""
    CLUSTERS_DIR.mkdir(parents=True, exist_ok=True)
    path = CLUSTERS_DIR / f"{cluster_id}.md"

    header = f"""# {cluster_id.replace('-', ' ').title()} Synthesis

**Generated:** {datetime.now().strftime('%Y-%m-%d')}
**Type:** Cluster Synthesis

---

"""
    path.write_text(header + content, encoding="utf-8")
    return path


def write_meta_synthesis(content: str):
    """Write meta-synthesis to file."""
    path = SYNTHESIS_DIR / "synthesis.md"

    header = f"""# Research Synthesis

**Generated:** {datetime.now().strftime('%Y-%m-%d')}
**Type:** Meta-Synthesis

---

"""
    path.write_text(header + content, encoding="utf-8")
    return path


async def main():
    parser = argparse.ArgumentParser(description="Generate synthesis documents")
    parser.add_argument("--all", action="store_true", help="Generate all clusters + meta")
    parser.add_argument("--cluster", type=str, help="Generate single cluster synthesis")
    parser.add_argument("--meta", action="store_true", help="Generate meta-synthesis only")
    args = parser.parse_args()

    clusters_data = load_index("clusters")
    manifest = load_index("manifest")

    if not clusters_data.get("clusters"):
        print("Error: No clusters found. Run cluster.py first.")
        return 1

    clusters = clusters_data["clusters"]

    async with AsyncAnthropic() as client:
        if args.cluster:
            # Single cluster mode
            cluster = next((c for c in clusters if c["id"] == args.cluster), None)
            if not cluster:
                print(f"Error: Cluster '{args.cluster}' not found")
                print(f"Available clusters: {', '.join(c['id'] for c in clusters)}")
                return 1

            print(f"Generating synthesis for cluster: {cluster['name']}...")
            synthesis = await synthesize_cluster(client, cluster, manifest)
            path = write_cluster_synthesis(cluster["id"], synthesis)
            print(f"Written to: {path}")

        elif args.meta:
            # Meta-synthesis only (requires existing cluster syntheses)
            cluster_syntheses = []
            for cluster in clusters:
                synth_path = CLUSTERS_DIR / f"{cluster['id']}.md"
                if synth_path.exists():
                    content = synth_path.read_text(encoding="utf-8")
                    # Strip header
                    if "---" in content:
                        content = content.split("---", 2)[-1].strip()
                    cluster_syntheses.append((cluster["name"], content))
                else:
                    print(f"Warning: No synthesis found for cluster {cluster['id']}")

            if not cluster_syntheses:
                print("Error: No cluster syntheses found. Run with --all first.")
                return 1

            print(f"Generating meta-synthesis from {len(cluster_syntheses)} clusters...")
            meta = await synthesize_meta(client, cluster_syntheses, clusters)
            path = write_meta_synthesis(meta)
            print(f"Written to: {path}")

        elif args.all:
            # Full synthesis pipeline - parallel cluster synthesis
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

        else:
            parser.print_help()
            return 1

    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
