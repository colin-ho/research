---
name: synthesize
description: Creates or updates a markdown file called synthesis that captures key information, themes, and points across all notes in /src.
user_invocable: true
---

# Synthesize Skill

This skill analyzes all distilled markdown files in `/src` and creates or updates a `synthesis.md` file that captures the overarching themes, key insights, and emergent patterns across your entire research collection.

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

3. **Extract Cross-Cutting Insights**

   Synthesize insights that only become visible when viewing the collection as a whole:

   - What's the dominant thesis across your notes?
   - What debates or tensions exist?
   - What predictions or bets appear repeatedly?
   - What assumptions are shared vs. contested?

4. **Create or Update synthesis.md**

   Write to `/Users/colinho/Desktop/research/src/synthesis.md` using the template below.

   If the file already exists:
   - Preserve any manually added sections marked with `<!-- manual -->`
   - Update all auto-generated sections with current analysis
   - Add a "Last Updated" timestamp

5. **Template Structure**

Use the following markdown template:

```markdown
# Synthesis

**Last Updated:** [YYYY-MM-DD]
**Notes Analyzed:** [count]

---

## Dominant Themes

[2-3 paragraphs identifying the major themes that emerge across your research. What topics keep appearing? What's the implicit research agenda?]

---

## Key Insights

### [Theme 1]

[Prose paragraph synthesizing what multiple notes say about this theme. Reference specific notes with inline links like [The Bitter Lesson](./the-bitter-lesson.md). What's the consensus? What's contested?]

### [Theme 2]

[Continue with additional themes...]

---

## Tensions and Debates

[Identify areas where notes disagree or present alternative viewpoints. This section highlights productive tensions in your research.]

- **[Tension 1]**: [Brief description of the debate, referencing relevant notes]
- **[Tension 2]**: [Continue...]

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

## Collection Stats

- **Total Notes:** [n]
- **Date Range:** [earliest] to [latest]
- **Top Authors:** [author 1] ([n] notes), [author 2] ([n] notes)
- **Most Common Tags:** [tag1], [tag2], [tag3]
```

6. **Writing Style**
   - Write for synthesis, not summary—add value beyond what individual notes contain
   - Be opinionated about patterns you observe
   - Use concrete references to specific notes
   - Keep insights actionable and forward-looking
   - Avoid restating what's already in individual notes—synthesize across them

7. **Best Practices**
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

- **First run**: Creates `synthesis.md` from scratch
- **Subsequent runs**: Updates all sections with fresh analysis while preserving any `<!-- manual -->` marked content
- Always show what changed in a brief summary to the user
