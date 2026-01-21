---
name: synthesize
description: Creates or updates a markdown file called synthesis that captures key information, themes, and points across all notes in /src.
user_invocable: true
---

# Synthesize Skill

This skill analyzes all distilled markdown files in `/src` and creates or updates a `synthesis.md` file that captures the overarching themes, key insights, and emergent patterns across your entire research collection.

The synthesis treats the collection as a **living corpus**—documents arrive over time, some information becomes outdated, and ideas evolve. The output should reflect this temporal dimension rather than treating all notes as equally current.

## When to Use

- When the user explicitly invokes `/synthesize`

## Instructions

When the user runs `/synthesize`, process all markdown files in `/Users/colinho/Desktop/research/src`:

1. **Scan All Files**
   - Read all markdown files in `/Users/colinho/Desktop/research/src` (excluding `synthesis.md` itself)
   - Parse the frontmatter metadata (tags, title, author, publication date)
   - Extract core takeaways, key points, and open questions from each note

2. **Identify Overarching Themes**

   Look for patterns that emerge across multiple notes:

   - **Recurring Concepts**: Ideas that appear in 2+ notes (e.g., "bitter lesson", "context management", "scaling")
   - **Shared Tags**: Group notes by their most common tags
   - **Complementary/Contrasting Views**: Notes that agree, disagree, or build on each other
   - **Temporal Patterns**: How ideas evolved over time based on publication dates
   - **Author Clusters**: Multiple notes from the same author or school of thought
   - **Idea Lineages**: Causal chains where later work builds on, validates, or supersedes earlier work

3. **Assess Temporal Dynamics**

   For each insight, determine its temporal status:

   - **Foundational**: Core concepts unlikely to change regardless of age (e.g., The Bitter Lesson's thesis)
   - **Current**: Best present understanding, actively informing practice
   - **Emerging**: Single-source findings not yet validated by other work
   - **Superseded**: Older findings that newer work has updated or contradicted

   Also identify:
   - **Evolution chains**: How did thinking on a topic develop? (problem identified → solutions proposed → production patterns emerged)
   - **Convergence**: Which insights come from multiple independent sources vs. single papers?
   - **Staleness candidates**: Notes >12 months old in fast-moving areas that may need re-evaluation

4. **Extract Cross-Cutting Insights**

   Synthesize insights that only become visible when viewing the collection as a whole:

   - What's the dominant thesis across your notes?
   - What debates or tensions exist?
   - What predictions or bets appear repeatedly?
   - What assumptions are shared vs. contested?

5. **Create or Update synthesis.md**

   Write to `/Users/colinho/Desktop/research/src/synthesis.md` using the template below.

   If the file already exists:
   - Preserve any manually added sections marked with `<!-- manual -->`
   - Update all auto-generated sections with current analysis
   - Add a "Last Updated" timestamp

6. **Template Structure**

Use the following markdown template:

```markdown
# Synthesis

**Last Updated:** [YYYY-MM-DD]
**Notes Analyzed:** [count]

---

## Recent Changes

<!-- Only include this section when updating an existing synthesis -->

*Changes since [previous date]:*

- **Added:** [New notes incorporated]
- **Themes strengthened:** [Themes with new supporting evidence]
- **Questions answered:** [Open questions now addressed by new notes]
- **New tensions:** [Debates introduced by new material]
- **Superseded:** [Older findings updated by newer work]

---

## Dominant Themes

[2-3 paragraphs identifying the major themes that emerge across your research. What topics keep appearing? What's the implicit research agenda?]

---

## Key Insights

<!-- Mark each insight with a stability indicator and convergence signal -->

### [Theme 1] `[foundational]` `(3 sources)`

[Prose paragraph synthesizing what multiple notes say about this theme. Reference specific notes with inline links like [The Bitter Lesson](./the-bitter-lesson.md). What's the consensus? What's contested?]

**Evolution:** [If applicable, show how this idea developed: Problem identified (Note A) → Solutions proposed (Notes B, C) → Production patterns (Note D)]

### [Theme 2] `[current]` `(2 sources)`

[Continue with additional themes...]

### [Theme 3] `[emerging]` `(1 source)`

[Single-source findings should be clearly marked as emerging, not yet validated]

---

## Tensions and Debates

[Identify areas where notes disagree or present alternative viewpoints. This section highlights productive tensions in your research.]

- **[Tension 1]**: [Brief description of the debate, referencing relevant notes]
  - *Status:* [unresolved | partially resolved by X | superseded]
- **[Tension 2]**: [Continue...]

---

## Idea Evolution

[Show how key ideas developed over time. Each lineage traces a concept from problem identification through solutions to current practice.]

### [Concept 1]: Context Management
```
[Context Rot](./context-rot.md) (2025-07) — Problem established
    ↓
[RLMs](./recursive-language-models.md) (2025-10) — Decomposition approach
[AgentFold](./agentfold.md) (2025) — Compression approach
[Sleep-time](./sleep-time-compute.md) (2025-04) — Preprocessing approach
    ↓
[Agent Design Patterns](./agent-design-patterns.md) (2026-01) — Production implementation
```

### [Concept 2]: [Another lineage...]

---

## Emergent Patterns

[Observations that only become visible when viewing the collection as a whole. Meta-patterns about how ideas relate.]

---

## Tag Landscape

| Tag | Count | Notes |
|-----|-------|-------|
| [tag] | [n] | [Note 1](./note-1.md), [Note 2](./note-2.md) |

---

## Timeline

[Chronological view of your notes by publication date, showing how ideas evolved]

| Date | Note | Key Contribution |
|------|------|------------------|
| [YYYY-MM-DD] | [Note Title](./note.md) | [One sentence on what it adds] |

---

## Open Questions Across Notes

[Aggregate and deduplicate open questions from all notes. Group related questions together.]

### [Question Cluster 1]
- [Question from Note A]
- [Related question from Note B]

### [Question Cluster 2]
- [Questions...]

---

## Gaps and Future Reading

[Based on your current notes, what's missing? What topics are referenced but not covered? What would strengthen the collection?]

- [ ] [Topic or paper to explore]
- [ ] [Gap to fill]

---

## Staleness Review

[Notes in fast-moving areas (agents, production patterns, benchmarks) that are >12 months old and may benefit from re-evaluation or updated sources.]

| Note | Age | Area | Review Needed |
|------|-----|------|---------------|
| [Note](./note.md) | [N months] | [area] | [What might have changed?] |

*Notes on foundational concepts (e.g., theoretical frameworks) are excluded from staleness review.*

---

## Collection Stats

- **Total Notes:** [n]
- **Date Range:** [earliest] to [latest]
- **Top Authors:** [author 1] ([n] notes), [author 2] ([n] notes)
- **Most Common Tags:** [tag1], [tag2], [tag3]
```

7. **Writing Style**
   - Write for synthesis, not summary—add value beyond what individual notes contain
   - Be opinionated about patterns you observe
   - Use concrete references to specific notes
   - Keep insights actionable and forward-looking
   - Avoid restating what's already in individual notes—synthesize across them
   - **Use temporal markers consistently**: `[foundational]`, `[current]`, `[emerging]`, `[superseded]`
   - **Show convergence**: Indicate how many sources support each insight
   - **Distinguish age from relevance**: A 2019 foundational paper may be more relevant than a 2025 benchmark

8. **Temporal Best Practices**
   - **Foundational vs. ephemeral**: Mark theoretical frameworks as foundational; mark production patterns and benchmarks as current (subject to change)
   - **Evolution over lists**: When multiple notes address the same topic over time, show the lineage, not just a list
   - **Supersession is signal**: When newer work updates older findings, say so explicitly—this is valuable information
   - **Staleness ≠ irrelevance**: Old notes in stable areas (theory, fundamentals) don't need review; old notes in fast-moving areas (agents, tooling) do

9. **General Best Practices**
   - Dominant Themes should capture the implicit research agenda
   - Key Insights should reference multiple notes, showing how they connect
   - Tensions section is valuable—productive disagreement is a feature, not a bug
   - Gaps section should be actionable—what would you read next?
   - Update regularly as your collection grows

## Example Workflow

Given notes on:
- `the-bitter-lesson.md` (scaling beats hand-crafted knowledge)
- `learning-the-bitter-lesson.md` (applying bitter lesson to AI engineering)
- `agent-design-patterns.md` (current production patterns for agents)
- `dont-build-multi-agents.md` (simplicity over multi-agent complexity)

The synthesis might identify:

**Dominant Theme**: "Scaffolding as temporary necessity"—multiple notes argue that current architectural complexity (multi-agent, orchestration, retrieval) is scaffolding that will simplify as models improve.

**Tension**: How much structure is inherently necessary vs. a workaround for current limitations?

**Gap**: No notes yet on when the bitter lesson fails or what minimal structure remains necessary.

## Updating vs. Creating

- **First run**: Creates `synthesis.md` from scratch (omit "Recent Changes" section)
- **Subsequent runs**:
  - Read existing synthesis to understand previous state
  - Populate "Recent Changes" section with what shifted:
    - New notes added since last update
    - Themes that gained supporting evidence
    - Open questions now answered by new material
    - New tensions or debates introduced
    - Older findings superseded by newer work
  - Update all other sections with fresh analysis
  - Preserve any `<!-- manual -->` marked content
- Always show what changed in a brief summary to the user

## Temporal Classification Guide

Use these markers to classify insights:

| Marker | When to Use | Examples |
|--------|-------------|----------|
| `[foundational]` | Core concepts that define the field; unlikely to be overturned | The Bitter Lesson's scaling thesis; information theory fundamentals |
| `[current]` | Best present understanding; actively used in practice | Production agent patterns; current benchmark results |
| `[emerging]` | Single-source or very recent; not yet validated | New techniques from papers <6 months old with no replication |
| `[superseded]` | Explicitly updated or contradicted by newer work | Earlier approaches replaced by better methods |

Convergence signals:
- `(1 source)` — Emerging, treat with appropriate uncertainty
- `(2-3 sources)` — Gaining support
- `(4+ sources)` or `(convergent)` — Well-established across multiple independent works
