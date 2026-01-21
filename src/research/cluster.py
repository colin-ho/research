#!/usr/bin/env python3
"""Assign notes to thematic clusters.

Usage:
    python -m research.cluster [--k=5]

Options:
    --k    Number of clusters (default: 5)
"""

import argparse
import sys
from collections import Counter

from research.utils import (
    load_index,
    save_index,
    sanitize_filename,
)


def extract_all_themes(fingerprints: dict) -> Counter:
    """Extract all themes across all notes with frequency counts."""
    theme_counts = Counter()
    for filename, fp in fingerprints.items():
        for theme in fp.get("themes", []):
            theme_counts[theme.lower()] += 1
    return theme_counts


def compute_theme_signature(embed: dict) -> set:
    """Get normalized theme signature for a note."""
    themes = set(t.lower() for t in embed.get("themes", []))
    concepts = set(c.lower() for c in embed.get("key_concepts", [])[:5])  # Top 5 concepts
    return themes | concepts


def extract_words(phrase: str) -> set:
    """Extract significant words from a phrase."""
    stopwords = {'a', 'an', 'the', 'in', 'on', 'at', 'to', 'for', 'of', 'and', 'or', 'is', 'are', 'with'}
    words = set()
    for word in phrase.lower().split():
        word = word.strip('(),-')
        if len(word) > 2 and word not in stopwords:
            words.add(word)
    return words


def cluster_notes(fingerprints: dict, manifest: dict, k: int = 5) -> list[dict]:
    """Cluster notes by theme using word-level matching.

    Algorithm:
    1. Extract distinct seed themes (diverse, not overlapping)
    2. Assign notes based on word overlap with seeds (not accumulated)
    3. Balance cluster sizes
    """
    if len(fingerprints) < k:
        k = len(fingerprints)

    # Get theme frequency
    theme_counts = extract_all_themes(fingerprints)

    # Select diverse seed themes (avoid word overlap between seeds)
    clusters = []
    used_words = set()

    for theme, _ in theme_counts.most_common(k * 3):
        theme_words = extract_words(theme)
        # Skip if too much overlap with existing seeds
        if len(theme_words & used_words) > len(theme_words) * 0.5:
            continue

        used_words.update(theme_words)
        clusters.append({
            "id": sanitize_filename(theme),
            "seed_theme": theme,
            "seed_words": theme_words,
            "notes": [],
            "all_themes": [],
        })

        if len(clusters) >= k:
            break

    # First pass: assign notes based on seed word overlap
    unassigned = []
    for filename, fp in fingerprints.items():
        signature = compute_theme_signature(fp)
        signature_words = set()
        for phrase in signature:
            signature_words.update(extract_words(phrase))

        best_cluster = None
        best_score = 0

        for cluster in clusters:
            # Word overlap with seed
            overlap = len(signature_words & cluster["seed_words"])
            if overlap > best_score:
                best_score = overlap
                best_cluster = cluster

        if best_cluster and best_score > 0:
            best_cluster["notes"].append(filename)
            best_cluster["all_themes"].extend(list(signature))
        else:
            unassigned.append((filename, signature))

    # Second pass: assign unassigned to smallest cluster
    for filename, signature in unassigned:
        smallest = min(clusters, key=lambda c: len(c["notes"]))
        smallest["notes"].append(filename)
        smallest["all_themes"].extend(list(signature))

    # Finalize cluster metadata
    result = []
    for cluster in clusters:
        if not cluster["notes"]:
            continue

        # Get dominant themes
        theme_freq = Counter(cluster["all_themes"])
        dominant = [t for t, _ in theme_freq.most_common(5)]

        # Generate descriptive name
        name = " & ".join(t.title() for t in dominant[:2]) if dominant else cluster["seed_theme"].title()

        result.append({
            "id": cluster["id"],
            "name": name,
            "notes": sorted(cluster["notes"]),
            "dominant_themes": dominant,
        })

    return result


def main():
    parser = argparse.ArgumentParser(description="Cluster notes by theme")
    parser.add_argument("--k", type=int, default=5, help="Number of clusters")
    args = parser.parse_args()

    fingerprints = load_index("fingerprints")
    manifest = load_index("manifest")

    if not fingerprints:
        print("Error: No fingerprints found. Run fingerprint.py first.")
        return 1

    print(f"Clustering {len(fingerprints)} notes into {args.k} clusters...")

    clusters = cluster_notes(fingerprints, manifest, k=args.k)

    save_index("clusters", {"clusters": clusters})

    print(f"\nGenerated {len(clusters)} clusters:")
    for c in clusters:
        print(f"  {c['id']}: {c['name']} ({len(c['notes'])} notes)")
        print(f"    Themes: {', '.join(c['dominant_themes'][:3])}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
