# Synthesis

**Last Updated:** 2026-01-20
**Notes Analyzed:** 11

---

## Recent Changes

*Changes since 2026-01-20:*

- **Added:** [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md), [Agentic Context Engineering](./agentic-context-engineering.md), [Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md)
- **Themes strengthened:** Context management is now the dominant research agenda with four distinct approaches documented; inference-time scaling has expanded from a theoretical axis to multiple concrete implementations
- **Questions addressed:** "How will models learn to self-manage context?" now has partial answers from AgentFold (learned folding policies) and ACE (delta-based context evolution)
- **New tensions:** Synchronous vs. asynchronous compute allocation; compression vs. decomposition vs. preprocessing as alternative strategies
- **Idea evolution:** The collection now traces context management from problem identification (Context Rot, 2025-07) through multiple solution approaches to production patterns (2026-01)

---

## Dominant Themes

This collection asks a single question: **what structure do AI systems actually need?** The answer emerging across these notes is counterintuitive—most architectural complexity we build today compensates for temporary model limitations and will become liability as capabilities improve. The research agenda implicit here is identifying which scaffolding is genuinely necessary versus which is workaround destined for obsolescence.

The bitter lesson casts a long shadow. Sutton's 2019 observation—that general methods leveraging computation beat hand-crafted domain knowledge—reappears in every subsequent note. LLM application architecture, multi-agent systems, context management, even enterprise software are all analyzed through this lens. The collection treats the bitter lesson not as historical curiosity but as active prediction about where AI engineering is heading.

The second dominant theme is **context as the fundamental bottleneck—and the emerging solution landscape**. Multiple notes converge on the finding that context windows, despite growing larger, create diminishing returns. [Context Rot](./context-rot-how-increasing-input-tokens-impacts-llm-performance.md) provides empirical foundation; [Agent Design Patterns](./agent-design-patterns.md), [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md), [Recursive Language Models](./recursive-language-models.md), [Agentic Context Engineering](./agentic-context-engineering.md), and [Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md) each propose distinct solutions. The field is converging on complementary strategies that could combine—context isn't just limited but actively degrades model performance when mismanaged.

The third theme is **inference-time scaling as a multi-dimensional space**. Beyond training-time compute and test-time sampling (best-of-n, CoT), this collection documents multiple ways to improve performance through how models interact with context at inference: recursive decomposition ([RLMs](./recursive-language-models.md)), asynchronous preprocessing ([Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md)), learned compression ([AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md)), and delta-based evolution ([ACE](./agentic-context-engineering.md)). These aren't competing approaches but complementary axes.

---

## Key Insights

### Scaffolding as Temporary Necessity `[foundational]` `(4+ sources)`

The most consistent insight across this collection: current architectural complexity is scaffolding that compensates for model limitations, and will simplify as models improve. [Learning the Bitter Lesson](./learning-the-bitter-lesson.md) makes this explicit—"Add structures needed for the given level of compute and data available. Remove them later, because these shortcuts will bottleneck further improvement." [Agent Design Patterns](./agent-design-patterns.md) frames its seven production patterns as "hand-crafted patterns for now; the bet is models will eventually learn to manage their own context."

The evidence for this trajectory is accumulating. [Recursive Language Models](./recursive-language-models.md) demonstrates models learning their own context decomposition strategies without explicit training—GPT-5-mini with RLM outperformed GPT-5 by 34 points. [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md) shows a 30B model learning folding policies that match proprietary agents through supervised fine-tuning, not hand-coded rules. [Agentic Context Engineering](./agentic-context-engineering.md) demonstrates models improving their own prompts through delta updates. The practical implication: design structure as explicitly removable.

**Evolution:** The Bitter Lesson (2019) → Applied to AI engineering (Learning the Bitter Lesson, 2025-07) → Production patterns acknowledged as temporary (Agent Design Patterns, 2026-01) → Models learning their own policies (AgentFold, RLM, ACE, 2025)

### The Context Management Landscape `[current]` `(5 sources)`

Four distinct approaches to context management emerge across the collection, each addressing different aspects of the problem:

**Learned compression** ([AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md)): Models learn when and how to fold context through multi-scale operations—granular condensation for recent interactions, deep consolidation for completed subtasks. Achieves 92% context reduction versus ReAct at 100 turns while maintaining or improving performance. The key innovation: treating context as "active cognitive workspace" rather than passive log.

**Recursive decomposition** ([Recursive Language Models](./recursive-language-models.md)): No single call sees full context. The root model receives only the query and interacts with context through programmatic operations—peek, grep, partition, recursive sub-queries. Sidesteps context rot rather than solving it architecturally. GPT-5-mini + RLM outperformed GPT-5 by 34 points on long-context benchmarks.

**Asynchronous preprocessing** ([Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md)): Process available context before queries arrive, generating enriched representations that anticipate likely questions. Shifts work from expensive synchronous test-time to cheaper asynchronous "sleep-time." Achieves ~5× reduction in test-time compute. Effectiveness correlates with query predictability.

**Delta-based evolution** ([Agentic Context Engineering](./agentic-context-engineering.md)): Instead of full prompt rewrites (which suffer from "brevity bias" and "context collapse"), accumulate itemized bullet updates that merge deterministically into existing context. Preserves domain-specific knowledge while enabling self-improvement. +10.6% on agent benchmarks with 87% latency reduction.

These approaches aren't mutually exclusive. Sleep-time preprocessing could feed into RLM decomposition. AgentFold's folded summaries could become inputs to ACE's delta updates. The collection suggests context management is becoming a multi-technique discipline.

### Context Rot as Empirical Foundation `[foundational]` `(convergent)`

[Context Rot](./context-rot-how-increasing-input-tokens-impacts-llm-performance.md) provides the empirical foundation that multiple other notes cite. The finding that performance degrades with context length—even for simple retrieval tasks—motivates patterns across the collection. The most surprising finding: shuffled text outperforms logically organized text for retrieval accuracy. This challenges assumptions about how to structure information for LLMs.

[AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md) calculates the compounding loss from fixed summarization: even with 99% detail preservation per step, survival probability drops to ~36.6% by step 100. [Agentic Context Engineering](./agentic-context-engineering.md) identifies "context collapse" as a related failure mode when LLMs rewrite their own prompts. Both quantify why naive approaches fail and motivate adaptive solutions.

### Single-Threaded Decision-Making `[current]` `(3 sources)`

[Don't Build Multi-Agents](./dont-build-multi-agents.md) makes a sharp argument that parallel agents fail not from coordination overhead but from distributed decision-making without shared context. When parallel agents make independent interpretive decisions, their outputs conflict in ways orchestrators can't resolve. The solution: default to single-threaded agents with continuous context, using subagents only for read-only tasks.

This insight is reflected in production systems. Claude Code uses subagents only for answering questions, never for parallel code generation. [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md) implicitly validates this—it's a single-agent architecture with context compression, not multi-agent with coordination. [Agentic Context Engineering](./agentic-context-engineering.md) likewise operates on a single agent's context.

### Code as Action Medium `[current]` `(2 sources)`

[CodeAct](./executable-code-actions-elicit-better-llm-agents.md) makes a compelling empirical case that executable Python code is superior to JSON or structured text for agent actions. The advantages are structural: code provides control flow, intermediate variable storage, native composition, and access to the entire Python ecosystem. Integrating with a live interpreter creates a self-debugging loop where agents observe execution results and revise their approach.

This paradigm extends beyond tool use. [Recursive Language Models](./recursive-language-models.md) uses the same Python REPL interface for context manipulation—peek, grep, partition are all Python operations. The code-as-interface pattern appears to be converging across different agent architectures.

### Decision Traces as New Infrastructure `[emerging]` `(2 sources)`

[Context Graphs](./context-graphs-ais-trillion-dollar-opportunity.md) introduces a complementary angle: the enterprise opportunity in capturing what current systems don't—decision traces. The reasoning that connects data to action (exception logic, precedent, cross-system synthesis) was never treated as data. As agents automate decisions, there's structural opportunity to persist that reasoning as queryable precedent.

[Agentic Context Engineering](./agentic-context-engineering.md) operates at a different level but captures a similar idea: its itemized bullet updates are decision traces at the prompt level, recording what worked and what failed across agent runs. The convergence suggests decision lineage may become a first-class concern across multiple system layers.

---

## Tensions and Debates

- **Structure vs. simplicity**: How much architectural complexity is inherently necessary vs. compensating for current limitations? [Agent Design Patterns](./agent-design-patterns.md) documents seven production patterns; [Learning the Bitter Lesson](./learning-the-bitter-lesson.md) predicts they'll simplify. The tension is practical: you need to ship with current models while designing for future simplification.
  - *Status:* unresolved; trajectory suggests simplification but timeline unclear

- **Context capacity vs. context curation**: [Context Rot](./context-rot-how-increasing-input-tokens-impacts-llm-performance.md) shows bigger windows don't guarantee better results. But [Recursive Language Models](./recursive-language-models.md) achieves strong results by giving models programmatic access to large contexts. The resolution may be that *how* you interact with context matters more than *how much* fits.
  - *Status:* partially resolved—curation demonstrably matters more than capacity

- **Compression vs. decomposition vs. preprocessing**: [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md) compresses context through learned folding; [Recursive Language Models](./recursive-language-models.md) decomposes it through recursive queries; [Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md) preprocesses before queries arrive. All work, all sidestep rather than solve context rot. When each approach is preferable remains unclear.
  - *Status:* unresolved; likely complementary rather than competing

- **Synchronous vs. asynchronous compute**: [Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md) shows preprocessing context before queries improves efficiency 5×. But effectiveness correlates with query predictability—open-ended conversations may not benefit. The allocation between sleep-time and test-time remains unsolved.
  - *Status:* unresolved

- **Multi-agent vs. single-threaded**: [Agent Design Patterns](./agent-design-patterns.md) includes sub-agent isolation as a production pattern; [Don't Build Multi-Agents](./dont-build-multi-agents.md) argues against parallel decision-making. Both agree subagents work for read-only tasks but diverge on when parallel writes make sense.
  - *Status:* partially resolved—single-threaded is better default; parallel only for read-only

- **Hand-crafted vs. learned context management**: Current production relies on engineered patterns (offloading, caching, isolation). [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md) and [Agentic Context Engineering](./agentic-context-engineering.md) show models can learn these policies. The open question is timeline: when does learned context management become reliable enough to replace hand-crafted approaches?
  - *Status:* in transition—learned approaches now competitive with hand-crafted on benchmarks

- **Tool schemas vs. code execution**: [CodeAct](./executable-code-actions-elicit-better-llm-agents.md) argues for code as action medium. But code execution carries security implications—agents "may potentially break free of sandbox restrictions." The tension between expressiveness and containment isn't resolved.
  - *Status:* unresolved

---

## Idea Evolution

### Context Management: From Problem to Solutions
```
[Context Rot](./context-rot-how-increasing-input-tokens-impacts-llm-performance.md) (2025-07) — Problem established empirically
    ↓
[Recursive Language Models](./recursive-language-models.md) (2025-10) — Decomposition approach
[AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md) (2025) — Compression approach
[Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md) (2025-04) — Preprocessing approach
[Agentic Context Engineering](./agentic-context-engineering.md) (2025-10) — Evolution approach
    ↓
[Agent Design Patterns](./agent-design-patterns.md) (2026-01) — Production implementation
```

### The Bitter Lesson Applied
```
[The Bitter Lesson](./the-bitter-lesson.md) (2019-03) — Foundational thesis
    ↓
[CodeAct](./executable-code-actions-elicit-better-llm-agents.md) (2024-02) — Code over schemas
    ↓
[Learning the Bitter Lesson](./learning-the-bitter-lesson.md) (2025-07) — Applied to AI engineering
    ↓
[AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md), [ACE](./agentic-context-engineering.md) (2025) — Models learning their own policies
```

### Multi-Agent Skepticism
```
[Don't Build Multi-Agents](./dont-build-multi-agents.md) (2025-06) — Distributed decisions fail
    ↓
[Agent Design Patterns](./agent-design-patterns.md) (2026-01) — Single-threaded default, subagents for read-only
```

---

## Emergent Patterns

Viewing the collection as a whole reveals patterns not visible in individual notes:

**Multiple inference-time scaling axes are being discovered simultaneously.** [Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md) (preprocessing), [Recursive Language Models](./recursive-language-models.md) (decomposition), [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md) (compression), and [Agentic Context Engineering](./agentic-context-engineering.md) (evolution) each represent distinct ways to improve performance at inference time. The field is exploring a multi-dimensional space, not a single scaling curve. These axes could potentially combine.

**The same authors appear across multiple notes.** Lance Martin wrote both [Learning the Bitter Lesson](./learning-the-bitter-lesson.md) and [Agent Design Patterns](./agent-design-patterns.md), creating a coherent argument arc from theoretical framing to production implementation. The Letta team appears in [Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md). Author continuity creates coherent intellectual threads through the collection.

**Production systems are converging.** Multiple notes observe that Claude Code, Manus, Devin, and other production agents independently arrived at similar patterns: few tools, context offloading, single-threaded decision-making, subagents for read-only tasks. This convergence suggests the patterns are discovering something real about how agents should work given current constraints.

**The collection has a temporal structure.** Starting with Sutton's 2019 essay, through 2024 CodeAct research, 2025 empirical work on context rot and multi-agent failures, to 2025 solutions (AgentFold, ACE, Sleep-time, RLMs) and 2026 production patterns. The notes document a field learning in real time, with each publication responding to what came before.

**Research and practice are tightly coupled.** The Chroma context rot paper directly informs production patterns documented months later. The RLM paper is immediately cited as evidence for bitter lesson predictions. Academic research is being absorbed into engineering practice faster than typical cycles.

**Context management is fragmenting into complementary specializations.** Rather than converging on a single solution, the field is developing multiple approaches that address different aspects: AgentFold for compression during long-horizon execution, RLMs for query-time decomposition, Sleep-time for preprocessing, ACE for cross-run evolution. This suggests context management will become a multi-technique discipline rather than a solved problem.

---

## Tag Landscape

| Tag | Count | Notes |
|-----|-------|-------|
| context-management / context-engineering | 6 | [Agent Design Patterns](./agent-design-patterns.md), [Recursive Language Models](./recursive-language-models.md), [Context Rot](./context-rot-how-increasing-input-tokens-impacts-llm-performance.md), [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md), [Agentic Context Engineering](./agentic-context-engineering.md), [Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md) |
| agents | 5 | [Agent Design Patterns](./agent-design-patterns.md), [Context Graphs](./context-graphs-ais-trillion-dollar-opportunity.md), [CodeAct](./executable-code-actions-elicit-better-llm-agents.md), [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md), [Agentic Context Engineering](./agentic-context-engineering.md) |
| inference-scaling | 4 | [Recursive Language Models](./recursive-language-models.md), [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md), [Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md), [Agentic Context Engineering](./agentic-context-engineering.md) |
| bitter-lesson | 2 | [The Bitter Lesson](./the-bitter-lesson.md), [Learning the Bitter Lesson](./learning-the-bitter-lesson.md) |
| multi-agent-systems | 2 | [Agent Design Patterns](./agent-design-patterns.md), [Don't Build Multi-Agents](./dont-build-multi-agents.md) |
| long-horizon tasks | 2 | [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md), [Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md) |
| self-improvement | 2 | [Agentic Context Engineering](./agentic-context-engineering.md), [Learning the Bitter Lesson](./learning-the-bitter-lesson.md) |
| code-generation / tool-use | 1 | [CodeAct](./executable-code-actions-elicit-better-llm-agents.md) |
| enterprise-software | 1 | [Context Graphs](./context-graphs-ais-trillion-dollar-opportunity.md) |
| llm-evaluation | 1 | [Context Rot](./context-rot-how-increasing-input-tokens-impacts-llm-performance.md) |

---

## Timeline

| Date | Note | Key Contribution |
|------|------|------------------|
| 2019-03-13 | [The Bitter Lesson](./the-bitter-lesson.md) | Foundational thesis: general methods that scale with computation beat hand-crafted knowledge |
| 2024-02 | [CodeAct](./executable-code-actions-elicit-better-llm-agents.md) | Agents perform better with executable code actions; up to 20% improvement on multi-tool tasks |
| 2025-04 | [Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md) | Asynchronous context preprocessing enables ~5× reduction in test-time compute |
| 2025-06-12 | [Don't Build Multi-Agents](./dont-build-multi-agents.md) | Parallel agents fail from distributed decision-making; single-threaded is better default |
| 2025-07-14 | [Context Rot](./context-rot-how-increasing-input-tokens-impacts-llm-performance.md) | Empirical evidence that LLM performance degrades with context length |
| 2025-07-30 | [Learning the Bitter Lesson](./learning-the-bitter-lesson.md) | Applies bitter lesson to AI engineering; scaffolding as temporary necessity |
| 2025-10 | [Agentic Context Engineering](./agentic-context-engineering.md) | Delta-based prompt evolution solves brevity bias and context collapse |
| 2025-10-15 | [Recursive Language Models](./recursive-language-models.md) | Models can learn their own context decomposition, sidestepping context rot |
| 2025 | [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md) | Learned multi-scale folding achieves 92% context reduction while matching proprietary agents |
| 2025-12-22 | [Context Graphs](./context-graphs-ais-trillion-dollar-opportunity.md) | Enterprise opportunity in capturing decision traces as new systems of record |
| 2026-01-09 | [Agent Design Patterns](./agent-design-patterns.md) | Seven production patterns for context management in deployed agents |

---

## Open Questions Across Notes

### On the Bitter Lesson's Limits
- Are there domains where the bitter lesson doesn't apply? ([The Bitter Lesson](./the-bitter-lesson.md))
- What's the right amount of inductive bias—is some structure always necessary? ([The Bitter Lesson](./the-bitter-lesson.md), [Learning the Bitter Lesson](./learning-the-bitter-lesson.md))
- Are there structure categories that remain valuable regardless of model improvements (safety guardrails, human oversight)? ([Learning the Bitter Lesson](./learning-the-bitter-lesson.md))

### On Context Management Strategies
- How should compute be allocated between sleep and test phases when query predictability is uncertain? ([Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md))
- What's the optimal balance between granular condensation and deep consolidation for different task types? ([AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md))
- How does folding policy quality degrade on tasks with very different structure than training data? ([AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md))
- Optimal recursive depth for different task types? ([Recursive Language Models](./recursive-language-models.md))
- Can the delta-update approach be combined with retrieval-augmented generation for unbounded context evolution? ([Agentic Context Engineering](./agentic-context-engineering.md))
- What attention patterns explain the shuffled-text advantage? ([Context Rot](./context-rot-how-increasing-input-tokens-impacts-llm-performance.md))
- How do the four context management approaches (compression, decomposition, preprocessing, evolution) combine? Is there synergy or interference?

### On Multi-Agent Systems
- What mechanisms resolve conflicts when parallel agents modify shared resources? ([Agent Design Patterns](./agent-design-patterns.md))
- Could agents develop protocols for proactive conflict detection before committing to incompatible decisions? ([Don't Build Multi-Agents](./dont-build-multi-agents.md))
- Can the folding mechanism be applied to multi-agent systems where context must be shared? ([AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md))

### On Production Infrastructure
- What standards will emerge for agent observability? ([Agent Design Patterns](./agent-design-patterns.md))
- What sandboxing strategies effectively contain code-executing agents while preserving utility? ([CodeAct](./executable-code-actions-elicit-better-llm-agents.md))
- Can folding decisions be made interpretable enough for users to audit what information was discarded? ([AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md))
- Could sleep-time insights be distilled back into model parameters rather than kept as token-space context? ([Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md))

### On Enterprise Applications
- How will context graphs handle tension between decision auditability and privacy/compliance? ([Context Graphs](./context-graphs-ais-trillion-dollar-opportunity.md))
- What's the right granularity for decision traces? ([Context Graphs](./context-graphs-ais-trillion-dollar-opportunity.md))
- Will enterprises trust agent-generated decision traces as authoritative? ([Context Graphs](./context-graphs-ais-trillion-dollar-opportunity.md))

---

## Gaps and Future Reading

Based on current notes, the collection would benefit from:

- [ ] **When the bitter lesson fails**: Domains where hand-crafted knowledge persistently outperforms scaling (sample-limited settings, safety-critical systems, interpretability requirements)
- [ ] **Architectural solutions to context**: Ring attention, hierarchical transformers, state-space models—alternatives to inference-time strategies
- [ ] **Combining context strategies**: How do sleep-time preprocessing, recursive decomposition, learned compression, and delta evolution interact? Are they complementary or competing?
- [ ] **Training dynamics for context management**: [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md) uses SFT, [ACE](./agentic-context-engineering.md) uses rejection sampling—what about RL for context policies?
- [ ] **Safety and alignment implications**: How do these patterns interact with alignment, guardrails, and human oversight requirements?
- [ ] **Multi-hop reasoning under context pressure**: How does context rot affect reasoning chains, not just retrieval?
- [ ] **Production failure modes**: Post-mortems from deployed agent systems, not just architectural recommendations
- [ ] **Sandbox containment strategies**: How to balance CodeAct's expressiveness benefits against security risks of code execution
- [ ] **Multi-turn dialogue and streaming**: [Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md) notes the two-phase model may be too simple for evolving conversations

---

## Staleness Review

Notes in fast-moving areas (agents, production patterns, benchmarks) that are >12 months old and may benefit from re-evaluation.

| Note | Age | Area | Review Needed |
|------|-----|------|---------------|
| [CodeAct](./executable-code-actions-elicit-better-llm-agents.md) | ~24 months | agent actions | Has code-as-action become standard practice? Are newer approaches superseding? |

*Notes on foundational concepts (e.g., The Bitter Lesson) are excluded from staleness review.*

---

## Collection Stats

- **Total Notes:** 11
- **Date Range:** March 2019 to January 2026
- **Top Authors:** Lance Martin (2 notes), Letta/UC Berkeley team (1), Tongji/Alibaba team (1), Stanford/SambaNova team (1), MIT CSAIL team (1), Xingyao Wang et al. (1), Rich Sutton (1), Walden Yan (1), Chroma team (1), Foundation Capital (1)
- **Most Common Tags:** context-management/context-engineering (6), agents (5), inference-scaling (4), bitter-lesson (2), multi-agent-systems (2)
