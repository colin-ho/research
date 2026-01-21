---
name: connect
description: Analyze distilled markdown files and populate each with links to related notes based on shared tags, explicit references, and thematic overlap.
user_invocable: true
---

# Connect Skill

This skill analyzes all distilled markdown files in `/src` and adds a "Related Notes" section to each file, linking to other relevant notes in the collection.

## When to Use

- When the user explicitly invokes `/connect`
- After distilling multiple articles to create a connected knowledge base
- When adding new notes to update relationships across all files

## Instructions

When the user runs `/connect`, process all markdown files in `/Users/colinho/Desktop/research/src`:

1. **Scan All Files**
   - Read all markdown files in `/Users/colinho/Desktop/research/src`
   - Parse the frontmatter metadata (tags, title, URL, author)
   - Extract the core content and key themes

2. **Identify Relationships**

   Relationships between notes can be detected through:

   - **Shared Tags**: Notes with overlapping tags are likely related (e.g., both tagged "context-management" or "ai-agents")
   - **Explicit References**: Notes that link to or mention each other by title or URL
   - **Thematic Clusters**: Notes discussing the same concepts (e.g., "bitter lesson", "context rot", "multi-agent")
   - **Author/Source Overlap**: Notes from the same author or publication
   - **Cited Sources**: Notes that reference the same external papers or articles

3. **Determine Relevance Strength**

   Prioritize connections by relevance:
   - **Strong**: Explicit citation between notes, or 3+ shared tags
   - **Medium**: 2 shared tags, or discusses same core concept
   - **Weak**: 1 shared tag, or tangentially related themes

   Only include Strong and Medium connections in the Related Notes section.

4. **Update Each File**

   For each markdown file:
   - Check if a "Related Notes" section already exists
   - If it exists, update it with current connections
   - If it doesn't exist, add it before the "Open Questions" section (or at the end if no Open Questions)
   - Use the following format:

   ```markdown
   ---

   ## Related Notes

   - [Note Title](./filename.md) — Brief explanation of the connection (1 sentence)
   - [Another Note](./another-note.md) — Why these notes relate
   ```

5. **Connection Descriptions**

   Each link should include a brief explanation of why the notes are related:
   - What concept or theme connects them
   - How they complement or contrast each other
   - What the reader gains by reading both

   Examples:
   ```markdown
   - [Context Rot](./context-rot.md) — Provides empirical evidence for the performance degradation this paper addresses
   - [The Bitter Lesson](./the-bitter-lesson.md) — The foundational argument this paper applies to AI engineering
   - [Don't Build Multi-Agents](./dont-build-multi-agents.md) — Alternative perspective on multi-agent architectures
   ```

6. **Handling Existing Links**

   - Preserve any manually added connections that still make sense
   - Remove connections to files that no longer exist
   - Update connection descriptions if the related note's content has changed significantly

7. **Bidirectional Connections**

   - If Note A links to Note B, ensure Note B also links back to Note A
   - Connection descriptions can differ based on perspective (what A learns from B vs what B learns from A)

## Example Workflow

Given three notes:
- `the-bitter-lesson.md` (tags: AI research, scaling, meta-methods)
- `learning-the-bitter-lesson.md` (tags: ai-engineering, bitter-lesson, agent-architecture)
- `agent-design-patterns.md` (tags: ai-agents, context-management, multi-agent-systems)

The skill would:

1. Detect that `learning-the-bitter-lesson.md` explicitly references `the-bitter-lesson.md` (Strong)
2. Note that `learning-the-bitter-lesson.md` and `agent-design-patterns.md` share agent-related tags (Medium)
3. Observe that `agent-design-patterns.md` discusses the bitter lesson in its Future Directions (Medium)

Result in `learning-the-bitter-lesson.md`:
```markdown
## Related Notes

- [The Bitter Lesson](./the-bitter-lesson.md) — The foundational 2019 essay by Rich Sutton that this post applies to AI engineering practices
- [Agent Design Patterns](./agent-design-patterns.md) — Discusses similar architectural decisions and references the bitter lesson as a future direction
```

## Best Practices

- Keep connection descriptions concise (under 20 words)
- Limit to 3-5 most relevant connections per note to avoid overwhelming the reader
- Order connections by relevance strength (strongest first)
- Use relative paths (`./filename.md`) for portability
