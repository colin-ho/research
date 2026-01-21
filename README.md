# Research Knowledge Curator

A research tool that converts internet articles / blogs / youtube videos into structured notes and automatically organizes them into thematic clusters with AI-powered synthesis.

## Data Folder Navigation

```
data/
├── notes/                          # All research notes (markdown files)
│   └── [article-title].md         # Individual notes with metadata
└── synthesis/                      # Generated AI syntheses
    ├── synthesis.md               # Meta-synthesis across all clusters
    └── clusters/                  # Individual cluster syntheses
        ├── cluster-0.md
        ├── cluster-1.md
        └── ...
```

**notes/** contains your curated research base—each `.md` file is a structured note extracted from a URL. **synthesis/** contains the AI-generated summaries that organize and connect your notes thematically.

## Adding a New Link

Run:
```bash
python main.py <url> [--title=TITLE]
```

**Examples:**
```bash
python main.py https://example.com/article
python main.py https://youtube.com/watch?v=ABC123 --title="AI Agents Talk"
python main.py https://x.com/user/status/123 --force  # Re-process if already exists
```

The pipeline will:
1. Fetch and extract content from the URL
2. Generate a structured markdown note via Claude
3. Analyze the note semantically
4. Update connections to related notes
5. Recalculate clusters and regenerate syntheses

## How It Works

### Data Pipeline

```
URL → Extract → Index → Fingerprint → Connect → Cluster → Synthesize
```

**Extract (distill.py):** Fetches content from various sources (HTTP, JavaScript-rendered pages, YouTube transcripts) and generates a structured markdown note with Claude.

**Index (index.py):** Builds a manifest with file metadata (title, URL, publication date, tags) and detects changes via content hashing.

**Fingerprint (fingerprint.py):** Generates semantic fingerprints for each note—extracting key concepts, claims, and themes using Claude's structured outputs.

**Connect (connect.py):** Computes semantic similarity between notes using Jaccard distance and updates the "Related Notes" section in each note.

**Cluster (cluster.py):** Groups notes into thematic clusters based on fingerprint similarity, identifying dominant themes for each cluster.

**Synthesize (synthesize.py):** Generates AI-powered synthesis documents—one for each thematic cluster and a meta-synthesis across all clusters, integrating insights and connections.

### Note Structure

Each note contains:
- **Title, date, author, URL, tags** — metadata
- **Core Takeaway** — 2-3 sentence summary
- **Summary** — comprehensive overview
- **Key Points** — main concepts and insights
- **Future Directions** — research gaps
- **Related Notes** — auto-linked similar notes
- **Open Questions** — questions raised

### Key Design Patterns

- **Index-based architecture:** JSON files track manifest, fingerprints, graph connections, and clusters for incremental updates
- **Content hashing:** SHA-256 detection of new/modified/deleted files
- **Semantic similarity:** Flexible relationship discovery via Jaccard distance
- **Parallel processing:** Async operations for scalable handling
- **Validation pipeline:** Automatic cleanup of stale entries in graphs and clusters
