# AgentFold: Long-Horizon Web Agents with Proactive Context Management

**Created:** 2026-01-20
**Authors:** Rui Ye, Zhongwang Zhang, Kuan Li, et al. (Tongyi Lab, Alibaba Group)
**Publication Date:** 2025
**URL:** https://arxiv.org/html/2510.24699v1
**Reading Time:** 25 minutes
**Difficulty Level:** advanced
**Tags:** agents, context management, web agents, long-horizon tasks, LLM, memory, summarization, context window

---

## Core Takeaway

LLM-based web agents face a fundamental trade-off: append-only history (ReAct) leads to context saturation, while fixed summarization causes irreversible information loss. AgentFold resolves this by treating context as an *active cognitive workspace* rather than a passive log—the model learns to execute "folding" operations at multiple scales, preserving fine-grained details when needed while abstracting away noise from completed subtasks. The result: a 30B parameter model that matches proprietary agents like OpenAI's o4-mini on browsing benchmarks while using 92% less context than ReAct at 100 turns.

---

## Summary

AgentFold introduces proactive context management for long-horizon web agents. Rather than accumulating full interaction histories (which explode in token count) or uniformly summarizing at each step (which compounds information loss exponentially—only ~37% detail survival probability over 100 steps), the agent dynamically decides when and how to compress its context. It operates at two scales: *granular condensation* converts recent interactions into fine-grained summaries, while *deep consolidation* fuses older summaries into coarser abstractions when subtasks complete.

The architecture maintains four context components: the invariant user question, available tools, multi-scale state summaries (long-term memory at varying granularity), and the latest complete interaction (high-fidelity working memory). Each step, the model outputs thinking, a folding directive (JSON specifying what to consolidate), an explanation, and an action. Trained via supervised fine-tuning on a specialized "Fold-Generator" pipeline using Qwen3-30B-A3B, AgentFold achieves 36.2% on BrowseComp and 62.1% on WideSearch—outperforming 355B and 671B open-source models while keeping context below 20k tokens even at 500 turns.

---

## Key Points

### The Context Saturation Problem

Prevailing ReAct-based agents suffer from deterministic context saturation—every observation appends to history with no pruning mechanism. This creates linear token growth that eventually hits context limits or degrades attention quality. Fixed summarization methods like [MemAgent](https://arxiv.org/html/2510.24699v1) attempt to solve this by compressing at each step, but they risk compounding information loss. The paper calculates that with even 99% detail preservation per step, survival probability drops to ~36.6% by step 100 (0.99^100). Critical details from early exploration can vanish before they become relevant.

### Multi-Scale Folding Operations

AgentFold's key innovation is learning *when* and *how* to fold context through two operations:

**Granular condensation** (k = t-1) converts the latest interaction into a distinct summary block, preserving maximum resolution while creating a discrete memory unit. This is used when details may still be needed.

**Deep consolidation** (k < t-1) fuses recent interactions with prior summaries into coarser abstractions. This is triggered strategically—typically when a subtask completes or an investigation path fails—allowing surgical pruning of intermediate noise while retaining conclusions.

The model learns these policies through training rather than hard-coded rules, enabling adaptive behavior based on task context.

### The Four-Component Context Architecture

Each timestep, the context comprises: (1) the user question as an invariant anchor, (2) available tools defining action capacity, (3) multi-scale state summaries representing curated long-term memory at varying granularity levels, and (4) the latest interaction as complete, high-fidelity working memory. This separation allows the model to reason about what belongs in long-term storage versus what needs immediate access, similar to human working memory versus episodic memory distinctions.

### Training with Fold-Generator

A critical practical finding: "even the most advanced LLMs cannot reliably produce AgentFold's accurate, structured, multi-part responses through prompt engineering alone." The authors developed Fold-Generator, a specialized data collection pipeline using rejection sampling to discard malformed outputs. This produces high-quality (context, response) pairs for supervised fine-tuning on Qwen3-30B-A3B-Instruct. The approach distills complex reasoning into model weights rather than requiring expensive generate-and-filter at inference time.

### Benchmark Performance

AgentFold-30B-A3B achieves strong results across multiple benchmarks:

| Benchmark | AgentFold | Best Open-Source Comparison |
|-----------|-----------|----------------------------|
| BrowseComp | 36.2% | DeepSeek-V3.1-671B: 30.0% |
| BrowseComp-ZH | 47.3% | — |
| WideSearch | 62.1% | OpenAI-o3: 60.0% |
| GAIA | 67.0% | — |

The model matches or exceeds proprietary agents like OpenAI's o4-mini while being substantially smaller than open-source competitors (30B vs 355B-671B parameters).

### Context Efficiency at Scale

Token growth remains sub-linear: context grows from ~3.5k to ~7k tokens over 100 turns, versus ReAct's linear explosion. By turn 100, AgentFold's context is 84k tokens (92%) smaller than ReAct's—roughly 7GB memory savings per inference instance. Extended testing to 500 turns shows context remaining below 20k tokens while performance continues improving. In contrast, the GLM-4.5-355B baseline saturates beyond 64 turns, unable to leverage additional interaction steps effectively.

### Self-Correcting Context Management

Case studies reveal AgentFold's capacity to recognize failed investigation paths, perform strategic consolidation (e.g., collapsing 11 failed steps into a single summary), then pivot to new directions. This demonstrates genuine "self-correcting context management"—the model doesn't just compress blindly but makes semantic judgments about what information to preserve versus discard based on task progress.

---

## Future Directions

The authors identify reinforcement learning as the clear next step: the current implementation uses straightforward supervised fine-tuning, but RL could enable the agent to "autonomously discover optimal folding policies" rather than learning from human-generated demonstrations. This could potentially yield even more aggressive context efficiency or better preservation of critical details based on downstream task reward signals.

---

## Related Notes

- [Context Rot](./context-rot-how-increasing-input-tokens-impacts-llm-performance.md) — Empirical evidence for the performance degradation AgentFold addresses; context saturation is the core problem
- [Recursive Language Models](./recursive-language-models.md) — Alternative inference-time approach to context management; RLMs decompose, AgentFold compresses
- [Agent Design Patterns](./agent-design-patterns.md) — Production patterns for context offloading; AgentFold learns these policies rather than hand-coding them
- [Don't Build Multi-Agents](./dont-build-multi-agents.md) — Both favor single-threaded designs with context compression over distributing work across agents
- [The Bitter Lesson](./the-bitter-lesson.md) — AgentFold exemplifies learning folding policies rather than hard-coding summarization rules
- [Learning the Bitter Lesson](./learning-the-bitter-lesson.md) — Trained context management as evolution toward models handling their own scaffolding
- [Agentic Context Engineering](./agentic-context-engineering.md) — Both evolve context; AgentFold compresses history within runs, ACE accumulates insights across runs
- [Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md) — Complementary timing: sleep-time preprocesses, AgentFold manages runtime context
- [CodeAct](./executable-code-actions-elicit-better-llm-agents.md) — Both address long-horizon execution; CodeAct through self-debugging, AgentFold through compression

---

## Open Questions

- How does folding policy quality degrade on tasks with very different structure than training data?
- Can the folding mechanism be applied to multi-agent systems where context must be shared/coordinated?
- What's the optimal balance between granular condensation and deep consolidation for different task types?
- How does this approach interact with retrieval-augmented generation—could external memory complement folded context?
- Can folding decisions be made interpretable enough for users to audit what information was discarded?
