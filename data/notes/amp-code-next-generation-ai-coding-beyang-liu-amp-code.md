# Amp Code: Next Generation AI Coding – Beyang Liu, Amp Code

**Created:** 2026-01-21
**Author:** Beyang Liu
**Publication Date:** null
**URL:** https://www.youtube.com/watch?v=gvIAkmZUEZY
**Raw Content:** [raw/amp-code-next-generation-ai-coding-beyang-liu-amp-code.txt](raw/amp-code-next-generation-ai-coding-beyang-liu-amp-code.txt)
**Reading Time:** 15 minutes
**Difficulty Level:** intermediate
**Tags:** AI coding agents, developer tools, software architecture, sub-agents, terminal UI, code review

---

## Core Takeaway

AMP is positioning itself as an "opinionated frontier agent" that takes a contrarian approach to AI coding assistants by focusing on custom-built sub-agents, rejecting generic model selection UIs, and building specialized terminal/editor interfaces optimized for agent-driven development workflows.

---

## Summary

Beyang Liu presents AMP as a research-focused coding agent that embraces the "weird and magical" nature of AI-assisted development. Rather than following conventional approaches like MCP integrations or model selection UIs, AMP builds custom tool sets and specialized sub-agents (finder, oracle, librarian, kraken) to handle different aspects of coding tasks. The company positions itself as an "agent research lab" living "one year in the future" and targets developers willing to adopt experimental workflows where agents handle most code writing while humans focus primarily on code review.

---

## Key Points

### 1. Opinionated Architecture Over Generic Flexibility

AMP deliberately avoids model selection UIs and generic MCP integrations, instead building custom tool sets optimized for their specific agent workflows. They argue this prevents "context confusion" and allows for better feedback loop optimization.

### 2. Sub-Agents as Core Innovation

AMP implements specialized sub-agents: finder (codebase search), oracle (deep reasoning), librarian (external context), and kraken (large-scale refactors). These function like subroutine calls, conserving main agent context while extending capabilities.

### 3. Two-Tier Agent System

Instead of model selection, AMP offers two agents: "smart" (complex tasks, has sub-agent access) and "rush" (quick in-loop edits). This targets different user workflows - asynchronous task completion versus interactive babysitting.

### 4. Editor-as-Reader Philosophy

AMP redesigns the development experience around the assumption that humans primarily read/review code rather than write it. Their editor focuses on diff review, code navigation, and guided tours of changes rather than traditional editing.

### 5. Custom Terminal UI Framework

Built a terminal UI framework from scratch to leverage modern terminal capabilities, including color mixing and graceful degradation across different terminal environments.

### 6. Economic Accessibility Through Ads

AMP experiments with a mini ad network in their terminal/editor to subsidize inference costs, particularly targeting students and side projects where cost is a barrier.

### 7. Community and Knowledge Sharing

Emphasizes thread sharing between teammates to help developers learn "the new craft" of agent-assisted coding, with built-in features for sharing prompting techniques and debugging approaches.

---

## Future Directions

This approach suggests a future where development tools become increasingly specialized for agent workflows rather than trying to accommodate both traditional and AI-assisted coding. The emphasis on sub-agents and custom tooling may influence how other coding assistants architect their systems. The economic model of ad-supported inference could become more common as AI coding tools seek broader adoption.

---

## Related Notes

- [Agent Design Patterns](./agent-design-patterns.md) — words:0.17 (score: 0.10)
- [What Everyone Is Getting Wrong About Context](./what-everyone-is-getting-wrong-about-context.md) — related:0.05 (score: 0.07)
---

## Open Questions

- How does the custom tool approach scale compared to standardized protocols like MCP?
- Will the editor-as-reader philosophy hold as agents become more capable?
- Can ad-supported inference models work sustainably for developer tools?
- How do sub-agents compare to other context management approaches in practice?
- What are the long-term implications of optimizing development workflows around agent assumptions?