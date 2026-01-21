# Don't Build Multi-Agents

**Created:** 2025-01-20
**Author:** Walden Yan
**Publication Date:** June 12, 2025
**URL:** https://cognition.ai/blog/dont-build-multi-agents
**Raw Content:** [raw/dont-build-multi-agents.txt](raw/dont-build-multi-agents.txt)
**Reading Time:** ~8 minutes
**Difficulty Level:** intermediate
**Tags:** multi-agent systems, agent architecture, context engineering, Devin, single-agent design

---

## Core Takeaway

Multi-agent architectures fail because parallel agents make independent decisions that create irreconcilable conflicts—the problem isn't coordination overhead but *distributed decision-making without shared context*. Solution: default to single-threaded agents with continuous context; use subagents only for read-only tasks. The industry is rushing toward multi-agent frameworks ([Swarm](https://github.com/openai/swarm), [AutoGen](https://github.com/microsoft/autogen), [MetaGPT](https://github.com/FoundationAgents/MetaGPT)) while the fundamental context-sharing problem remains unsolved.

---

## Summary

From the team behind [Devin](https://devin.ai). The failure mode isn't coordination complexity—it's that every action carries implicit interpretive decisions. When parallel agents operate independently, their assumptions conflict.

Example: agents building Flappy Bird—one interprets "background" as Super Mario-style, another designs an incompatible bird. The orchestrator can't merge outputs. The fix isn't better coordination; it's recognizing certain tasks require sequential decision-making with full context. For long tasks that overflow context, use context compression rather than fragmenting across agents. This departs from [Anthropic's agent guide](https://www.anthropic.com/engineering/building-effective-agents) and [OpenAI's practical guide](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf), which discuss multi-agent patterns more favorably.

---

## Key Points

### Two Principles That Break Multi-Agent Systems

1. **Subagents need full context**—not just task descriptions but entire conversation trace and decision history. Summaries strip away interpretive context.
2. **Actions carry implicit decisions that compound**—Agent A chooses visual style X, Agent B independently chooses Y, orchestrator inherits unsolvable merge conflict.

These aren't edge cases; they're structural properties of distributed decision-making.

### The Flappy Bird Failure Mode

Divide implementation across subagents: bird sprite, pipes, background, game logic. Without full context, each makes reasonable but incompatible choices—realistic vs cartoon bird, parallax vs static background. Outputs can't be reconciled without redoing work. Not a coordination failure fixable with better prompts; it's architectural mismatch.

### Production Systems Already Converged on Single-Threading

Claude Code uses subagents only for answering questions (read-only), never for parallel code generation. Preserves main agent's context while avoiding conflicting decisions.

The "edit apply" pattern—large model generates diffs, small model applies them—frequently failed because the small model misinterpreted intent. Modern approaches consolidate decision-making into single-model actions.

### Context Compression as Alternative to Parallelism

For tasks exceeding context limits, introduce a compression layer—LLM trained to distill conversation history into key decisions and events. Maintains decision continuity while managing length. Preserves single-threaded property that prevents conflicts.

---

## Future Directions

Multi-agent collaboration will emerge naturally as single-threaded agents improve at communication and context-passing. Current tooling lacks infrastructure for agents to negotiate and resolve differences proactively. Better models and frameworks will change these recommendations—not permanent truths, just current best practices.

---

## Related Notes

- [AgentFold: Long-Horizon Web Agents with Proactive Context Management](./agentfold-long-horizon-web-agents-proactive-context-management.md) — words:0.21, related:0.18 (score: 0.14)
- [Context Rot: How Increasing Input Tokens Impacts LLM Performance](./context-rot-how-increasing-input-tokens-impacts-llm-performance.md) — words:0.21, related:0.18 (score: 0.14)
- [Learning the Bitter Lesson](./learning-the-bitter-lesson.md) — words:0.21, concept:0.06 (score: 0.14)
- [Agent Design Patterns](./agent-design-patterns.md) — words:0.22, related:0.05 (score: 0.13)
- [What Everyone Is Getting Wrong About Context](./what-everyone-is-getting-wrong-about-context.md) — words:0.19 (score: 0.11)
- [Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models](./agentic-context-engineering.md) — words:0.16, tag:0.11, related:0.11 (score: 0.11)
- [Sleep-time Compute: Beyond Inference Scaling at Test-time](./sleep-time-compute-beyond-inference-scaling-at-test-time.md) — words:0.17, related:0.11 (score: 0.11)
- [Long Live Systems of Record](./long-live-systems-of-record.md) — words:0.16, related:0.11 (score: 0.10)
- [Executable Code Actions Elicit Better LLM Agents](./executable-code-actions-elicit-better-llm-agents.md) — words:0.16, related:0.11 (score: 0.10)
- [How to Build a Context Graph](./how-to-build-a-context-graph.md) — words:0.17 (score: 0.10)
---

## Open Questions

- How should context compression models be trained?
- At what task complexity does compression overhead become worthwhile vs longer single-agent runs?
- Could agents develop protocols for proactive conflict detection before committing to incompatible decisions?
- What would reliable cross-agent context-passing look like architecturally?
- Are there task categories where multi-agent genuinely outperforms single-threaded today?
