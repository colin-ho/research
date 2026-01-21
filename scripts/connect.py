#!/usr/bin/env python3
"""Compute connections and update Related Notes sections.

Usage:
    python scripts/connect.py --full            # Recompute all connections
    python scripts/connect.py --incremental     # Only changed notes
    python scripts/connect.py --update-files    # Also update Related Notes sections
"""

import argparse
import re
import sys
from pathlib import Path

from utils import (
    SRC_DIR,
    get_note_files,
    load_index,
    save_index,
    jaccard,
)


def extract_words(phrases: list) -> set:
    """Extract significant words from list of phrases."""
    stopwords = {'a', 'an', 'the', 'in', 'on', 'at', 'to', 'for', 'of', 'and', 'or', 'is', 'are', 'with'}
    words = set()
    for phrase in phrases:
        for word in phrase.lower().split():
            word = word.strip('(),-')
            if len(word) > 2 and word not in stopwords:
                words.add(word)
    return words


def compute_similarity(a: dict, b: dict, a_tags: list, b_tags: list) -> tuple[float, list[str]]:
    """Compute similarity between two fingerprints + tag overlap.

    Uses both exact phrase matching and word-level overlap.
    Returns (score, reasons) tuple.
    """
    # Exact phrase matching
    concept_sim = jaccard(a.get("key_concepts", []), b.get("key_concepts", []))
    theme_sim = jaccard(a.get("themes", []), b.get("themes", []))
    tag_sim = jaccard(a_tags, b_tags)
    related_sim = jaccard(a.get("related_to", []), b.get("related_to", []))

    # Word-level matching (more forgiving)
    a_words = extract_words(a.get("key_concepts", []) + a.get("themes", []) + a.get("related_to", []))
    b_words = extract_words(b.get("key_concepts", []) + b.get("themes", []) + b.get("related_to", []))
    word_sim = jaccard(list(a_words), list(b_words))

    # Combined score: blend exact and word-level
    exact_score = 0.35 * concept_sim + 0.25 * theme_sim + 0.25 * tag_sim + 0.15 * related_sim
    score = 0.4 * exact_score + 0.6 * word_sim  # Weight word-level higher

    reasons = []
    if word_sim > 0.15:
        reasons.append(f"words:{word_sim:.2f}")
    if concept_sim > 0.05:
        reasons.append(f"concept:{concept_sim:.2f}")
    if theme_sim > 0.05:
        reasons.append(f"theme:{theme_sim:.2f}")
    if tag_sim > 0.1:
        reasons.append(f"tag:{tag_sim:.2f}")
    if related_sim > 0.05:
        reasons.append(f"related:{related_sim:.2f}")

    return score, reasons


def build_graph(fingerprints: dict, manifest: dict) -> dict:
    """Build connection graph from fingerprints and manifest."""
    edges = []
    files = list(fingerprints.keys())

    for i, source in enumerate(files):
        for target in files[i + 1:]:
            source_fp = fingerprints[source]
            target_fp = fingerprints[target]

            source_tags = manifest.get("files", {}).get(source, {}).get("tags", [])
            target_tags = manifest.get("files", {}).get(target, {}).get("tags", [])

            score, reasons = compute_similarity(
                source_fp, target_fp, source_tags, target_tags
            )

            if score > 0.05 and reasons:  # Threshold for inclusion
                edges.append({
                    "source": source,
                    "target": target,
                    "score": round(score, 3),
                    "reasons": reasons,
                })

    # Sort by score descending
    edges.sort(key=lambda e: e["score"], reverse=True)

    return {"edges": edges}


def get_connections_for_file(filename: str, graph: dict, manifest: dict, top_n: int = 10) -> list[dict]:
    """Get top N connections for a specific file."""
    connections = []

    for edge in graph.get("edges", []):
        if edge["source"] == filename:
            other = edge["target"]
        elif edge["target"] == filename:
            other = edge["source"]
        else:
            continue

        title = manifest.get("files", {}).get(other, {}).get("title", other.replace(".md", ""))
        connections.append({
            "filename": other,
            "title": title,
            "score": edge["score"],
            "reasons": edge["reasons"],
        })

    # Sort by score and take top N
    connections.sort(key=lambda c: c["score"], reverse=True)
    return connections[:top_n]


def update_related_notes(path: Path, connections: list[dict]):
    """Update the Related Notes section in a note file."""
    content = path.read_text(encoding="utf-8")

    # Build new Related Notes section
    related_lines = ["## Related Notes", ""]
    for conn in connections:
        link = f"./{conn['filename']}"
        reason_str = ", ".join(conn["reasons"])
        related_lines.append(f"- [{conn['title']}]({link}) — {reason_str} (score: {conn['score']:.2f})")

    related_section = "\n".join(related_lines)

    # Find and replace existing Related Notes section
    pattern = r"## Related Notes\n.*?(?=\n## |\n---\n|\Z)"
    if re.search(pattern, content, re.DOTALL):
        new_content = re.sub(pattern, related_section, content, flags=re.DOTALL)
    else:
        # Add before Open Questions or at end
        if "## Open Questions" in content:
            new_content = content.replace("## Open Questions", f"{related_section}\n\n---\n\n## Open Questions")
        else:
            new_content = content.rstrip() + f"\n\n---\n\n{related_section}\n"

    path.write_text(new_content, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Compute connections between notes")
    parser.add_argument("--full", action="store_true", help="Recompute all connections")
    parser.add_argument("--incremental", action="store_true", help="Only process changed notes")
    parser.add_argument("--update-files", action="store_true", help="Update Related Notes sections in files")
    args = parser.parse_args()

    fingerprints = load_index("fingerprints")
    manifest = load_index("manifest")

    if not fingerprints:
        print("Error: No fingerprints found. Run fingerprint.py first.")
        return 1

    if not manifest.get("files"):
        print("Error: No manifest found. Run index.py first.")
        return 1

    # For now, always do full rebuild (incremental would need tracking what changed)
    print(f"Computing connections for {len(fingerprints)} notes...")
    graph = build_graph(fingerprints, manifest)

    save_index("graph", graph)
    print(f"Generated {len(graph['edges'])} connection edges")

    if args.update_files:
        print("Updating Related Notes sections...")
        note_files = get_note_files()
        updated = 0

        for path in note_files:
            connections = get_connections_for_file(path.name, graph, manifest)
            if connections:
                update_related_notes(path, connections)
                updated += 1

        print(f"Updated {updated} files")

    return 0


if __name__ == "__main__":
    sys.exit(main())
