# Learning the Bitter Lesson

**Created:** 2026-01-20
**Author:** Lance Martin
**Publication Date:** July 30, 2025
**URL:** https://rlancemartin.github.io/2025/07/30/bitter_lesson/
**Reading Time:** ~10 minutes
**Difficulty Level:** intermediate
**Tags:** ai-engineering, bitter-lesson, agent-architecture, llm-applications, langgraph

---

## Core Takeaway

[Sutton's Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)—general methods leveraging computation beat hand-crafted domain knowledge—applies to AI engineering. As LLM capabilities improve, the scaffolding we build (rigid workflows, predefined schemas, orchestrator patterns) becomes the bottleneck. Design systems where structure is explicitly removable so you can strip scaffolding as models improve.

---

## Summary

The pattern from 70 years of AI research applies to LLM applications. Hand-crafted features in CV (SIFT, HOG) gave way to deep networks; the workflows and guardrails we build around LLMs will likely become obsolete as models improve.

Case study: [open-deep-research](https://github.com/langchain-ai/open_deep_research). Started in 2024 as rigid orchestrator-worker avoiding unreliable tool-calling. By 2025, shifted to multi-agent system achieving 43.5 on [Deep Research Bench](https://huggingface.co/spaces/Ayanami0730/DeepResearch-Leaderboard). Key insight from [Hyung Won Chung](https://youtu.be/orDKvo8h71o) (OpenAI): "Add structures needed for the given level of compute and data available. Remove them later, because these shortcuts will bottleneck further improvement."

---

## Key Points

### Structure as Inductive Bias

Every architectural decision embeds assumptions about model limitations. Predefined report sections, strict output schemas, elaborate orchestration—all compensate for perceived weaknesses. But these become ceilings as models improve. CV's evolution from SIFT/HOG to end-to-end learning illustrates how domain knowledge becomes liability at scale.

### The Open-Deep-Research Evolution

**Phase 1 (2024):** Orchestrator-worker with predefined sections. Tool-calling avoided—unreliable at the time. Structure compensated for limitations.

**Phase 2 (Late 2024):** Tool-calling improved, [MCP](https://modelcontextprotocol.io/introduction) gained momentum. Rigid structure now prevented adopting new capabilities—became bottleneck.

**Phase 3 (2025):** Multi-agent with centralized writing. Achieved 43.5 on Deep Research Bench (top 10).

### Three Lessons for AI Engineers

1. **Understand your structure**—identify which assumptions shaped design decisions. What limitations were you working around?
2. **Re-evaluate as models improve**—don't assume yesterday's constraints remain valid. Is this scaffolding still necessary?
3. **Make structure explicitly removable**—avoid abstractions that lock you into rigid patterns. Prefer low-level building blocks over opinionated abstractions.

### The Framework Risk

Frameworks can lock in architectural assumptions. Choose ones exposing low-level primitives rather than hiding them behind opinionated abstractions.

---

## Worked Example: AI Code Review Tool

**1. Understand structure:** Separate prompts for security/style/performance, multi-step pipeline, strict schemas—all compensating for assumed limitations.

**2. Re-evaluate:** Test if single "review this code" prompt now matches elaborate pipeline. If yes, structure became bottleneck.

**3. Make removable:** Design strategy as parameter, not architecture:

```python
async def review(code: str, strategy: str = "multi-category"):
    if strategy == "multi-category":
        return await multi_category_review(code)  # current
    elif strategy == "single-pass":
        return await single_pass_review(code)     # simpler
    elif strategy == "minimal":
        return await llm.complete(f"Review:\n{code}")  # future
```

Switching = one parameter change, not system rewrite.

---

## Future Directions

Trajectory suggests progressively simpler architectures. Today's multi-agent systems with careful orchestration may collapse into single-agent designs with minimal scaffolding—just as feature engineering in CV collapsed into end-to-end networks. Open question: how fast, and what minimal structure remains necessary?

---

## Related Notes

- [The Bitter Lesson](./the-bitter-lesson.md) — The foundational 2019 essay by Rich Sutton that this post applies to AI engineering practices
- [Agent Design Patterns](./agent-design-patterns.md) — The production patterns discussed here, explicitly framed as temporary scaffolding per the bitter lesson
- [Don't Build Multi-Agents](./dont-build-multi-agents.md) — Both predict multi-agent architectures will simplify as models improve; current complexity is scaffolding
- [Recursive Language Models](./recursive-language-models.md) — Example of models learning their own context management, validating the bitter lesson trajectory
- [CodeAct](./executable-code-actions-elicit-better-llm-agents.md) — Exemplifies the bitter lesson: leveraging models' code knowledge rather than hand-crafting action schemas
- [Context Graphs: AI's Trillion-Dollar Opportunity](./context-graphs-ais-trillion-dollar-opportunity.md) — Both discuss temporary scaffolding; context graphs persist decision traces regardless of how agent architectures evolve
- [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md) — Models learn folding policies rather than following hand-coded rules, supporting the bitter lesson thesis
- [Agentic Context Engineering](./agentic-context-engineering.md) — Delta-based context evolution shows models improving their own prompts, another bitter lesson instantiation
- [Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md) — Another inference-time scaling axis that may reduce need for hand-crafted retrieval pipelines

---

## Open Questions

- How to balance immediate need for structure (to ship) against accrued architectural debt?
- What signals indicate scaffolding became bottleneck rather than support?
- Are there structure categories that remain valuable regardless of model improvements (safety guardrails, human oversight)?
- How should teams organize to make regular architectural re-evaluation practical?
