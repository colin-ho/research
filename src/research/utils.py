"""Shared utilities for research note management."""

import hashlib
import json
import re
from pathlib import Path
from datetime import datetime
from typing import Optional

# Directory paths
PACKAGE_DIR = Path(__file__).parent
ROOT_DIR = PACKAGE_DIR.parent.parent  # src/research -> src -> root
DATA_DIR = ROOT_DIR / "data"
NOTES_DIR = DATA_DIR / "notes"
SYNTHESIS_DIR = DATA_DIR / "synthesis"
INDEX_DIR = ROOT_DIR / ".index"
CLUSTERS_DIR = SYNTHESIS_DIR / "clusters"



def parse_note(path: Path) -> dict:
    """Extract metadata and sections from a note.

    Returns dict with: title, author, date, tags, url, core_takeaway, summary, etc.
    """
    content = path.read_text(encoding="utf-8")
    lines = content.split("\n")

    result = {
        "filename": path.name,
        "title": None,
        "author": None,
        "date": None,
        "publication_date": None,
        "url": None,
        "tags": [],
        "core_takeaway": None,
        "summary": None,
        "key_points": [],
        "related_notes": [],
        "open_questions": [],
    }

    # Parse title (first H1)
    for line in lines:
        if line.startswith("# "):
            result["title"] = line[2:].strip()
            break

    # Parse metadata fields
    metadata_patterns = {
        "author": r"\*\*Author:\*\*\s*(.+)",
        "date": r"\*\*Created:\*\*\s*(.+)",
        "publication_date": r"\*\*Publication Date:\*\*\s*(.+)",
        "url": r"\*\*URL:\*\*\s*(.+)",
        "tags": r"\*\*Tags:\*\*\s*(.+)",
    }

    for key, pattern in metadata_patterns.items():
        match = re.search(pattern, content)
        if match:
            value = match.group(1).strip()
            if key == "tags":
                result["tags"] = [t.strip() for t in value.split(",")]
            else:
                result[key] = value

    # Parse sections
    current_section = None
    section_content = []

    for line in lines:
        if line.startswith("## "):
            if current_section and section_content:
                _store_section(result, current_section, section_content)
            current_section = line[3:].strip()
            section_content = []
        elif current_section:
            section_content.append(line)

    # Store last section
    if current_section and section_content:
        _store_section(result, current_section, section_content)

    return result


def _store_section(result: dict, section_name: str, content: list[str]):
    """Store parsed section content in result dict."""
    text = "\n".join(content).strip()

    section_lower = section_name.lower()
    if "core takeaway" in section_lower:
        result["core_takeaway"] = text
    elif section_lower == "summary":
        result["summary"] = text
    elif "key points" in section_lower:
        result["key_points"] = _parse_key_points(text)
    elif "related notes" in section_lower:
        result["related_notes"] = _parse_related_notes(text)
    elif "open questions" in section_lower:
        result["open_questions"] = _parse_list_items(text)


def _parse_key_points(text: str) -> list[dict]:
    """Parse key points section into structured data."""
    points = []
    current_point = None

    for line in text.split("\n"):
        if line.startswith("### "):
            if current_point:
                points.append(current_point)
            current_point = {"title": line[4:].strip(), "content": ""}
        elif current_point:
            current_point["content"] += line + "\n"

    if current_point:
        points.append(current_point)

    return points


def _parse_related_notes(text: str) -> list[dict]:
    """Parse related notes section into structured data."""
    notes = []
    pattern = r"-\s*\[([^\]]+)\]\(([^)]+)\)\s*[-—]?\s*(.*)"

    for line in text.split("\n"):
        match = re.match(pattern, line.strip())
        if match:
            notes.append({
                "title": match.group(1),
                "path": match.group(2),
                "reason": match.group(3).strip() if match.group(3) else ""
            })

    return notes


def _parse_list_items(text: str) -> list[str]:
    """Parse bullet list into list of strings."""
    items = []
    for line in text.split("\n"):
        line = line.strip()
        if line.startswith("- "):
            items.append(line[2:].strip())
    return items


def compute_hash(path: Path) -> str:
    """Compute SHA-256 hash of file content."""
    content = path.read_bytes()
    return f"sha256:{hashlib.sha256(content).hexdigest()}"


def load_index(name: str) -> dict:
    """Load .index/{name}.json, return {} if missing."""
    path = INDEX_DIR / f"{name}.json"
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {}


def save_index(name: str, data: dict):
    """Save to .index/{name}.json with pretty formatting."""
    INDEX_DIR.mkdir(parents=True, exist_ok=True)
    path = INDEX_DIR / f"{name}.json"
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def get_note_files() -> list[Path]:
    """Get all note files in data/notes/."""
    files = []
    for path in NOTES_DIR.glob("*.md"):
        files.append(path)
    return sorted(files)


def get_changed_files(manifest: dict) -> tuple[list[Path], list[Path], list[str]]:
    """Return (new, modified, deleted) files vs manifest.

    Returns:
        new: List of Paths for new files
        modified: List of Paths for modified files
        deleted: List of filenames that were deleted
    """
    current_files = {p.name: p for p in get_note_files()}
    manifest_files = manifest.get("files", {})

    new = []
    modified = []
    deleted = []

    # Check for new and modified files
    for filename, path in current_files.items():
        if filename not in manifest_files:
            new.append(path)
        else:
            current_hash = compute_hash(path)
            if current_hash != manifest_files[filename].get("hash"):
                modified.append(path)

    # Check for deleted files
    for filename in manifest_files:
        if filename not in current_files:
            deleted.append(filename)

    return new, modified, deleted


def sanitize_filename(title: str) -> str:
    """Convert title to safe filename."""
    # Convert to lowercase and replace spaces with hyphens
    filename = title.lower().strip()
    filename = re.sub(r"[^\w\s-]", "", filename)
    filename = re.sub(r"[\s_]+", "-", filename)
    filename = re.sub(r"-+", "-", filename)
    return filename.strip("-")


def timestamp() -> str:
    """Return ISO timestamp for current time."""
    return datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")


def jaccard(set_a: list, set_b: list) -> float:
    """Compute Jaccard similarity between two lists."""
    a = set(s.lower() if isinstance(s, str) else s for s in set_a)
    b = set(s.lower() if isinstance(s, str) else s for s in set_b)

    if not a and not b:
        return 0.0

    intersection = len(a & b)
    union = len(a | b)

    return intersection / union if union > 0 else 0.0


def validate_indexes() -> dict:
    """Validate all index files and markdown links.

    Removes stale entries from fingerprints, graph, and clusters.
    Returns dict with counts of cleaned/broken entries:
        - fingerprints: stale fingerprint entries removed
        - graph: stale graph edges removed
        - clusters: stale cluster note references removed
        - links: broken internal links found (list of tuples)
    """
    existing_files = {p.name for p in get_note_files()}
    cleaned = {"fingerprints": 0, "graph": 0, "clusters": 0, "links": []}

    # Clean fingerprints.json
    fingerprints = load_index("fingerprints")
    stale = [k for k in fingerprints if k not in existing_files]
    for k in stale:
        fingerprints.pop(k)
        cleaned["fingerprints"] += 1
    if stale:
        save_index("fingerprints", fingerprints)

    # Clean graph.json - remove edges with stale files
    graph = load_index("graph")
    if "edges" in graph:
        original_count = len(graph["edges"])
        graph["edges"] = [
            e for e in graph["edges"]
            if e.get("source") in existing_files
            and e.get("target") in existing_files
        ]
        cleaned["graph"] = original_count - len(graph["edges"])
        if cleaned["graph"]:
            save_index("graph", graph)

    # Clean clusters.json - remove stale files from clusters
    clusters = load_index("clusters")
    if "clusters" in clusters:
        for cluster in clusters["clusters"]:
            original = set(cluster.get("notes", []))
            cluster["notes"] = [n for n in cluster["notes"] if n in existing_files]
            cleaned["clusters"] += len(original) - len(cluster["notes"])
        if cleaned["clusters"]:
            save_index("clusters", clusters)

    # Validate internal markdown links
    broken_links = _validate_markdown_links()
    cleaned["links"] = broken_links

    return cleaned


def _validate_markdown_links() -> list[tuple[str, str, str]]:
    """Check all markdown files in synthesis/ for broken links.

    Returns list of (source_file, link_text, broken_target) tuples.
    """
    broken = []

    # Check synthesis.md
    synthesis_path = SYNTHESIS_DIR / "synthesis.md"
    if synthesis_path.exists():
        broken.extend(_check_file_links(synthesis_path))

    # Check all cluster files
    for cluster_file in CLUSTERS_DIR.glob("*.md"):
        broken.extend(_check_file_links(cluster_file))

    return broken


def _check_file_links(path: Path) -> list[tuple[str, str, str]]:
    """Check links in a single file."""
    broken = []
    content = path.read_text(encoding="utf-8")
    link_pattern = r'\[([^\]]+)\]\(([^)]+)\)'

    for match in re.finditer(link_pattern, content):
        link_text, target = match.groups()
        # Skip external URLs
        if target.startswith(("http://", "https://", "#")):
            continue
        # Resolve relative path
        resolved = (path.parent / target).resolve()
        if not resolved.exists():
            broken.append((path.name, link_text, target))

    return broken
