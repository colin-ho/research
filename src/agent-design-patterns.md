# Agent Design Patterns

**Created:** 2026-01-20
**Author:** Lance Martin
**Publication Date:** 2026-01-09
**URL:** https://rlancemartin.github.io/2026/01/09/agent_design/
**Reading Time:** ~10 minutes
**Difficulty Level:** intermediate
**Tags:** ai-agents, design-patterns, context-management, claude-code, mcp, multi-agent-systems

---

## Core Takeaway

Context is finite with diminishing returns—task complexity doubles every 7 months while context windows don't ([METR](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/)). Production agents (Claude Code, Manus) converged on the same solution: treat context like memory, not disk. Fewer tools, offload to files, isolate via sub-agents, cache aggressively. These are hand-crafted patterns for now; the bet is models will eventually learn to manage their own context ([bitter lesson](https://rlancemartin.github.io/2025/07/30/bitter_lesson/)).

---

## Summary

Written after [Meta acquired Manus](https://manus.im/blog/manus-joins-meta-for-next-era-of-innovation) and [Claude Code hit $1B run rate](https://www.anthropic.com/news/anthropic-acquires-bun-as-claude-code-reaches-usd1b-milestone). Seven patterns distinguish successful agents from naive implementations.

Central thesis: context is "a finite resource with diminishing marginal returns." Karpathy frames it as ["the art and science of filling the context window"](https://x.com/karpathy/status/1937902205765607626). [Context rot](https://research.trychroma.com/context-rot) research shows performance degrades as windows fill. Successful agents use hierarchical action spaces, progressive disclosure, and context offloading rather than cramming everything upfront.

---

## Key Points

### 1. Give Agents a Computer

Filesystem + shell access is fundamental. Agents need persistent storage and utility execution. [Anthropic's guide](https://www.anthropic.com/engineering/building-effective-agents) establishes that agents direct actions through tools.

Karpathy: [Claude Code "lives on your computer"](https://x.com/karpathy/status/2002118205729562949). Rauchg: ["the fundamental coding agent abstraction is the CLI"](https://x.com/rauchg/status/2006860649067065565). [Manus](https://rlancemartin.github.io/2025/10/15/manus/) implements a virtual computer with [specific utilities](https://drive.google.com/file/d/1QGJ-BrdiTGslS71sYH4OJoidsry3Ps9g/view).

### 2. Multi-Layer Action Space

Few tools, delegate complexity to code. Claude Code ~12 tools, Manus <20. Problem: [MCP](https://modelcontextprotocol.io/docs/getting-started/intro) enables many tools, but definitions consume tokens and [confuse models](https://www.anthropic.com/engineering/code-execution-with-mcp). GitHub MCP alone = ~26k tokens.

[CodeAct](https://arxiv.org/abs/2402.01030) shows agents chain actions through code without processing intermediate results. [Claude Code podcast](https://every.to/podcast/how-to-use-claude-code-like-the-people-who-built-it): only ~12 tools. [Amp Code](https://www.youtube.com/watch?v=gvIAkmZUEZY) curates action space rather than exposing everything.

### 3. Progressive Disclosure

Tool descriptions indexed and retrieved on demand, not loaded upfront. [LangGraph BigTool](https://github.com/langchain-ai/langgraph-bigtool) implements tool indexing. [Anthropic's Advanced Tool Use](https://www.anthropic.com/engineering/advanced-tool-use) covers contextual tool revelation.

[Cursor Agent](https://cursor.com/blog/dynamic-context-discovery) syncs MCP configs to folders. [Agent Skills standard](https://agentskills.io/home) with SKILL.md files—explained in [Anthropic's post](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills).

### 4. Context Offloading

Write intermediate results to files instead of keeping in context. [Manus](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus): move old context to filesystem, only summarize when diminishing returns occur.

Why offload vs summarize? [Cognition AI](https://cognition.ai/blog/dont-build-multi-agents) warns summarization loses useful info. [Anthropic's Multi-Agent Research System](https://www.anthropic.com/engineering/multi-agent-research-system) uses offloaded plan files to verify agents stay on track.

### 5. Prompt Caching

Cache hit rate is the critical metric for production viability. Key insight from [cost analysis](https://x.com/trq212/status/2004026126889320668): "a higher capacity model with caching can actually be cheaper." [Effective Harnesses guide](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) shows how to structure sessions for max cache hits.

### 6. Context Isolation via Sub-Agents

Specialized agents handle isolated tasks with dedicated context windows, enabling parallel execution. [Anthropic's Multi-Agent System](https://www.anthropic.com/engineering/multi-agent-research-system) demonstrates parallelizable task delegation.

["Ralph Wiggum" pattern](https://www.humanlayer.dev/blog/brief-history-of-ralph): long-running tasks where "context lives in files." [Claude Code hooks](https://docs.claude.com/en/docs/claude-code/hooks) coordinate sub-agent handoffs via stop hooks.

### 7. Evolving Context Through Learning

Agents improve by reflecting on trajectories, distilling into memories/skills stored in filesystem. [Letta's continual learning](https://www.letta.com/blog/continual-learning) updates context rather than model weights.

[GEPA paper](https://arxiv.org/pdf/2507.19457): collect and score trajectories to refine prompts. Author's [Claude Code diary experiment](https://rlancemartin.github.io/2025/12/01/claude_diary/): distill sessions → reflect → update persistent memory. [DeepAgents](https://github.com/langchain-ai/deepagents) extracts reusable skills from trajectories.

---

## Future Directions

**Learned Context Management**: Will models self-manage context? [Bitter Lesson analysis](https://rlancemartin.github.io/2025/07/30/bitter_lesson/) suggests scaling beats hand-crafted patterns. [RLM paper](https://arxiv.org/html/2512.24601v1/) shows LLMs can learn their own context management.

**Multi-Agent Coordination**: Parallel agents need conflict resolution. [Cognition AI](https://cognition.ai/blog/dont-build-multi-agents): parallel agents lack visibility into each other's work. [Gas Town](https://github.com/steveyegge/gastown): "Mayor" agent coordinates concurrent instances via git merge queue.

**Long-Running Agent Infrastructure**: Need standardized observability and human-in-the-loop monitoring. [Claude Code hooks](https://docs.claude.com/en/docs/claude-code/hooks) provide current patterns but standards still needed.

---

## Related Notes

- [Learning the Bitter Lesson](./learning-the-bitter-lesson.md) — The framing that these patterns are temporary scaffolding; same author exploring the tension between shipping now and scaling later
- [The Bitter Lesson](./the-bitter-lesson.md) — The foundational argument this post positions itself against: current hand-crafted patterns vs future learned context management
- [Context Rot](./context-rot-how-increasing-input-tokens-impacts-llm-performance.md) — Cited directly as empirical motivation for context offloading and isolation patterns
- [Don't Build Multi-Agents](./dont-build-multi-agents.md) — Cited directly; informs the sub-agent isolation pattern and its limitations
- [Recursive Language Models](./recursive-language-models.md) — Cited as evidence that models can learn their own context management, supporting the bitter lesson trajectory
- [CodeAct](./executable-code-actions-elicit-better-llm-agents.md) — Cited directly for multi-layer action space pattern; shows why code-based actions reduce tool count
- [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md) — Implements learned context offloading through multi-scale folding operations
- [Agentic Context Engineering](./agentic-context-engineering.md) — Delta-based context evolution as alternative to the static patterns described here
- [Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md) — Asynchronous context preprocessing as complement to runtime context management patterns
- [Context Graphs: AI's Trillion-Dollar Opportunity](./context-graphs-ais-trillion-dollar-opportunity.md) — Decision trace capture as the durable infrastructure that persists regardless of which patterns evolve

---

## Open Questions

- How will models learn to self-manage context?
- What mechanisms resolve conflicts when parallel agents modify shared resources?
- What standards will emerge for agent observability?
- How to balance context richness vs context rot?
- Optimal tool count for different use cases?
