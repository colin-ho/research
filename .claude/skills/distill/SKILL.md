---
name: distill
description: Extract structured information from articles, papers, blogs, and research materials into organized markdown notes following a standardized template.
---

# Distill Skill

This skill enables you to take articles, papers, blogs, or any research material and distill them into structured markdown notes with comprehensive information extraction.

## When to Use

- Use this skill when the user wants to create notes from an article, paper, blog post, or research material
- Use when the user provides a URL, file, or text content that needs to be analyzed and documented
- Use when organizing research materials into structured notes
- This skill is helpful for maintaining a research knowledge base with consistent formatting

## Instructions

When distilling an article, follow these steps:

1. **Gather Basic Information**
   - Extract or identify the article title
   - Identify the author(s)
   - Capture the URL or source link
   - Note the publication date if available
   - Estimate reading time if possible
   - Determine difficulty level (beginner, intermediate, advanced)
   - Add relevant tags for categorization

2. **Create the Distilled Note**
   - Use the markdown template structure provided below
   - Create the file in the appropriate topic subdirectory (e.g., `coding_agents/`)
   - Use a sanitized filename based on the article title (remove special characters, use hyphens for spaces)
   - If a file with the same name exists, append a timestamp

3. **Extract and Structure Information**

   - **Core Takeaway**: A short paragraph (2-4 sentences) that implicitly answers three questions:
     - *What are they saying?* — The main claim or insight
     - *Why are they saying it?* — The context, evidence, or problem that motivates it
     - *So what / why does it matter?* — The implications or actionable takeaway
     - Include future directions or open bets if the article discusses them

   - **Summary**: A longer overview (1-2 paragraphs) expanding on the core takeaway with more detail and context

   - **Key Points**: The most important points, findings, or arguments. Use subsections with prose paragraphs rather than simple bullet lists. Integrate citations as inline links throughout.

   - **Future Directions**: If the article discusses what's next, open problems, or speculative directions, capture them here

   - **Open Questions**: Questions that arise from reading or areas needing further investigation

4. **Handling Links and Citations**

   **Do NOT dump links in a separate "Related Links" section.** Instead:

   - Integrate links as inline markdown links throughout the content where they support specific points
   - Use descriptive anchor text that explains what the link is about
   - Do NOT use footnote-style references — use inline links directly in the prose

   Example:
   ```markdown
   Context is a finite resource with diminishing returns ([context rot research](https://research.trychroma.com/context-rot)).
   Production agents like Claude Code have converged on the same solution ([Anthropic context engineering guide](https://www.anthropic.com/engineering/...)).

   Karpathy observes that [Claude Code "lives on your computer"](https://x.com/karpathy/status/123) with full filesystem access.
   The [CodeAct paper](https://arxiv.org/abs/2402.01030) shows agents can chain actions through code execution.
   ```

5. **Template Structure**

Use the following markdown template:

```markdown
# [Article Title]

**Created:** [YYYY-MM-DD]
**Author:** [Author Name]
**Publication Date:** [Publication Date]
**URL:** [Article URL]
**Reading Time:** [Estimated time]
**Difficulty Level:** [beginner/intermediate/advanced]
**Tags:** [comma-separated tags]

---

## Core Takeaway

[2-4 sentences that implicitly answer: What are they saying? Why are they saying it? So what / why does it matter? Include future directions if relevant. Integrate inline links for key citations.]

---

## Summary

[2-3 paragraph overview expanding on the core takeaway with more detail and context. Integrate inline links for key citations.]

---

## Key Points

### [Point 1 Title]

[Prose paragraph explaining this point. Integrate citations as inline links where they support specific claims, like [this source](https://example.com). Include concrete examples, data, or quotes from the article.]

### [Point 2 Title]

[Continue with additional key points as subsections...]

---

## Future Directions

[What's next? Open problems? Speculative directions the author discusses?]

---

## Open Questions

- [Question 1]
- [Question 2]
- [Any areas needing further investigation]

```

6. **Writing Style**
   - Write for busy software engineers—concise, direct, scannable
   - Preserve technical terms where appropriate (e.g., "retrieval accuracy", "attention patterns", "RAG")
   - Avoid academic verbosity and unnecessary qualifiers
   - Avoid overly simplified "plain English"—maintain professional tone
   - Cut filler words and fluff; get to the point fast
   - Use short paragraphs and bullet points for scannability
   - Prefer active voice and direct statements

7. **Best Practices**
   - Core Takeaway should be scannable in 10 seconds and convey the essential insight
   - Integrate citations as inline links where they support points, not as a separate link dump or footnotes
   - Use descriptive anchor text that tells the reader what they'll find at the link
   - Key Points should use prose paragraphs with subsection headers, not just bullet lists
   - Include quantitative data points when the article provides them
   - Note future directions and open bets—these often contain the most interesting insights

8. **File Naming**
   - Convert article title to a valid filename
   - Remove special characters
   - Replace spaces with hyphens
   - Limit to reasonable length (around 100 characters)
   - Use lowercase for consistency

## Example

If the user asks you to distill an article about "Agent Design Patterns", you would:
1. Read/analyze the article content
2. Extract all relevant information including all hyperlinks
3. Create a file like `coding_agents/agent-design-patterns.md`
4. Write a Core Takeaway that answers what/why/so-what in 2-4 sentences
5. Expand into a fuller Summary
6. Structure Key Points as subsections with prose and integrated inline links
7. Capture Future Directions separately
8. No separate References section needed—all links are inline
