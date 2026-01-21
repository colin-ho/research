# Synthesis

**Last Updated:** 2026-01-20
**Notes Analyzed:** 17

---

## Recent Changes

*Changes since 2026-01-20:*

- **Added:** 6 new notes forming a complete "context graphs" thread: [Long Live Systems of Record](./long-live-systems-of-record.md), [WTF is a Context Graph?](./wtf-is-a-context-graph.md), [How to Build a Context Graph](./how-to-build-a-context-graph.md), [What the Ontology Debate Gets Wrong](./what-the-ontology-debate-gets-wrong.md), [What Everyone Is Getting Wrong About Context](./what-everyone-is-getting-wrong-about-context.md), [The Context Graph Manifesto](./the-context-graph-manifesto.md)
- **Themes strengthened:** Enterprise infrastructure emerges as a third major pillar alongside inference-time scaling and the bitter lesson; the "decision traces" opportunity from [Context Graphs: AI's Trillion-Dollar Opportunity](./context-graphs-ais-trillion-dollar-opportunity.md) is now elaborated through multiple perspectives
- **New debates:** The ontology question crystallizes—prescribed vs. learned vs. adopt-and-extend; format debates (RDF vs. property graphs vs. whatever works) reach resolution (format doesn't matter, selection does)
- **Questions answered:** "What is a context graph?" now has a synthesized answer: not a static data structure but a flywheel (Ingest → Store → Resolve → Retrieve → Serve → Agent acts → Capture → Ingest); the "two clocks problem" (state vs. event) explains why current systems of record are insufficient
- **Idea evolution:** Context graphs now traceable from enterprise problem (systems of record evolution) through multiple solution perspectives to implementation patterns

---

## Dominant Themes

This collection asks a single question: **what structure do AI systems actually need?** The answer emerging across these notes is counterintuitive—most architectural complexity we build today compensates for temporary model limitations and will become liability as capabilities improve. The research agenda implicit here is identifying which scaffolding is genuinely necessary versus which is workaround destined for obsolescence.

The bitter lesson casts a long shadow. Sutton's 2019 observation—that general methods leveraging computation beat hand-crafted domain knowledge—reappears in every subsequent note. LLM application architecture, multi-agent systems, context management, even enterprise software are all analyzed through this lens. The collection treats the bitter lesson not as historical curiosity but as active prediction about where AI engineering is heading.

The second dominant theme is **context as the fundamental bottleneck—with a solution landscape now spanning both inference-time and infrastructure dimensions**. Multiple notes converge on the finding that context windows, despite growing larger, create diminishing returns. [Context Rot](./context-rot-how-increasing-input-tokens-impacts-llm-performance.md) provides empirical foundation; inference-time solutions ([Agent Design Patterns](./agent-design-patterns.md), [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md), [Recursive Language Models](./recursive-language-models.md), [Agentic Context Engineering](./agentic-context-engineering.md), [Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md)) each address how to manage context during execution; while infrastructure solutions (the context graphs thread) address how to persist, select, and serve context from external systems.

The third theme, now fully developed, is **context graphs as enterprise infrastructure**. Six new notes elaborate what was previously a single investment thesis into a multi-perspective examination: [Long Live Systems of Record](./long-live-systems-of-record.md) establishes that agents raise the bar for data quality; [WTF is a Context Graph?](./wtf-is-a-context-graph.md) synthesizes the elephant being touched by blind men; [How to Build a Context Graph](./how-to-build-a-context-graph.md) proposes agent trajectories as world model construction; [What the Ontology Debate Gets Wrong](./what-the-ontology-debate-gets-wrong.md) argues for adoption over invention; [What Everyone Is Getting Wrong About Context](./what-everyone-is-getting-wrong-about-context.md) identifies selection as the actual hard problem; [The Context Graph Manifesto](./the-context-graph-manifesto.md) traces intellectual lineage through the semantic web. The collective insight: context graphs aren't a data structure but a flywheel where agents both consume and produce decision traces.

---

## Key Insights

### Scaffolding as Temporary Necessity `[foundational]` `(4+ sources)`

The most consistent insight across this collection: current architectural complexity is scaffolding that compensates for model limitations, and will simplify as models improve. [Learning the Bitter Lesson](./learning-the-bitter-lesson.md) makes this explicit—"Add structures needed for the given level of compute and data available. Remove them later, because these shortcuts will bottleneck further improvement." [Agent Design Patterns](./agent-design-patterns.md) frames its seven production patterns as "hand-crafted patterns for now; the bet is models will eventually learn to manage their own context."

The evidence for this trajectory is accumulating. [Recursive Language Models](./recursive-language-models.md) demonstrates models learning their own context decomposition strategies without explicit training—GPT-5-mini with RLM outperformed GPT-5 by 34 points. [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md) shows a 30B model learning folding policies that match proprietary agents through supervised fine-tuning, not hand-coded rules. [Agentic Context Engineering](./agentic-context-engineering.md) demonstrates models improving their own prompts through delta updates. The practical implication: design structure as explicitly removable.

**Evolution:** The Bitter Lesson (2019) → Applied to AI engineering (Learning the Bitter Lesson, 2025-07) → Production patterns acknowledged as temporary (Agent Design Patterns, 2026-01) → Models learning their own policies (AgentFold, RLM, ACE, 2025)

### The Context Management Landscape `[current]` `(5 sources)`

Four distinct inference-time approaches to context management emerge across the collection, each addressing different aspects of the problem:

**Learned compression** ([AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md)): Models learn when and how to fold context through multi-scale operations—granular condensation for recent interactions, deep consolidation for completed subtasks. Achieves 92% context reduction versus ReAct at 100 turns while maintaining or improving performance. The key innovation: treating context as "active cognitive workspace" rather than passive log.

**Recursive decomposition** ([Recursive Language Models](./recursive-language-models.md)): No single call sees full context. The root model receives only the query and interacts with context through programmatic operations—peek, grep, partition, recursive sub-queries. Sidesteps context rot rather than solving it architecturally. GPT-5-mini + RLM outperformed GPT-5 by 34 points on long-context benchmarks.

**Asynchronous preprocessing** ([Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md)): Process available context before queries arrive, generating enriched representations that anticipate likely questions. Shifts work from expensive synchronous test-time to cheaper asynchronous "sleep-time." Achieves ~5× reduction in test-time compute. Effectiveness correlates with query predictability.

**Delta-based evolution** ([Agentic Context Engineering](./agentic-context-engineering.md)): Instead of full prompt rewrites (which suffer from "brevity bias" and "context collapse"), accumulate itemized bullet updates that merge deterministically into existing context. Preserves domain-specific knowledge while enabling self-improvement. +10.6% on agent benchmarks with 87% latency reduction.

These approaches aren't mutually exclusive. Sleep-time preprocessing could feed into RLM decomposition. AgentFold's folded summaries could become inputs to ACE's delta updates. The collection suggests context management is becoming a multi-technique discipline.

### Context Rot as Empirical Foundation `[foundational]` `(convergent)`

[Context Rot](./context-rot-how-increasing-input-tokens-impacts-llm-performance.md) provides the empirical foundation that multiple other notes cite. The finding that performance degrades with context length—even for simple retrieval tasks—motivates patterns across the collection. The most surprising finding: shuffled text outperforms logically organized text for retrieval accuracy. This challenges assumptions about how to structure information for LLMs.

[AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md) calculates the compounding loss from fixed summarization: even with 99% detail preservation per step, survival probability drops to ~36.6% by step 100. [Agentic Context Engineering](./agentic-context-engineering.md) identifies "context collapse" as a related failure mode when LLMs rewrite their own prompts. Both quantify why naive approaches fail and motivate adaptive solutions.

### Context Graphs as Enterprise Infrastructure `[emerging]` `(7 sources)`

The most significant expansion in this synthesis: context graphs are now elaborated through seven notes representing distinct perspectives on the same problem space. The convergent insight is that context graphs aren't a static data structure but a **flywheel**: Ingest → Store → Resolve → Retrieve → Serve → Agent acts → Capture → Ingest. Each rotation increases "context clarity," but errors compound across the loop.

**The systems of record evolution** ([Long Live Systems of Record](./long-live-systems-of-record.md)): Agents amplify data problems rather than solving them—operating on incorrect upstream data confidently automates the wrong thing. The emerging architecture: data warehouses become truth registries, operational systems become state machines with APIs, and a "control plane" category emerges to define metric semantics.

**The decision trace gap** ([Context Graphs: AI's Trillion-Dollar Opportunity](./context-graphs-ais-trillion-dollar-opportunity.md), [How to Build a Context Graph](./how-to-build-a-context-graph.md)): Every system has a state clock (what's true now) and an event clock (what happened, why). We've built trillion-dollar infrastructure for the state clock. The event clock barely exists. Decision traces—the reasoning connecting data to action—were never treated as data. Capturing them creates organizational intelligence that compounds.

**The ontology resolution** ([What the Ontology Debate Gets Wrong](./what-the-ontology-debate-gets-wrong.md)): The "prescribed vs. learned ontology" debate is a false dichotomy. Entity ontologies are largely solved by existing standards (Schema.org, Common Data Model). The genuinely unsolved problems lie in temporal validity, decision traces, and fact resolution. Adopt foundations, then learn what's genuinely novel.

**The selection problem** ([What Everyone Is Getting Wrong About Context](./what-everyone-is-getting-wrong-about-context.md)): The most important job of a context graph is choosing what *not* to pull. Every request has implicit budgets (latency, cost, rate limits, trust, attention). A context graph that always fetches "everything relevant" is expensive, slow, and usually makes answers worse. Selection and coordination are the actual hard problems.

**Format flexibility** ([The Context Graph Manifesto](./the-context-graph-manifesto.md)): LLMs can read RDF, Cypher, JSON-LD—the format is a design choice. Structure carries information, but the knowledge graph community's debates about "the right way" miss that agents don't care which backend they use. The semantic web's concepts won; the syntax lost.

### Single-Threaded Decision-Making `[current]` `(3 sources)`

[Don't Build Multi-Agents](./dont-build-multi-agents.md) makes a sharp argument that parallel agents fail not from coordination overhead but from distributed decision-making without shared context. When parallel agents make independent interpretive decisions, their outputs conflict in ways orchestrators can't resolve. The solution: default to single-threaded agents with continuous context, using subagents only for read-only tasks.

This insight is reflected in production systems. Claude Code uses subagents only for answering questions, never for parallel code generation. [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md) implicitly validates this—it's a single-agent architecture with context compression, not multi-agent with coordination. [Agentic Context Engineering](./agentic-context-engineering.md) likewise operates on a single agent's context.

### Code as Action Medium `[current]` `(2 sources)`

[CodeAct](./executable-code-actions-elicit-better-llm-agents.md) makes a compelling empirical case that executable Python code is superior to JSON or structured text for agent actions. The advantages are structural: code provides control flow, intermediate variable storage, native composition, and access to the entire Python ecosystem. Integrating with a live interpreter creates a self-debugging loop where agents observe execution results and revise their approach.

This paradigm extends beyond tool use. [Recursive Language Models](./recursive-language-models.md) uses the same Python REPL interface for context manipulation—peek, grep, partition are all Python operations. The code-as-interface pattern appears to be converging across different agent architectures.

### The Two Clocks Problem `[emerging]` `(3 sources)`

A crystallizing insight from the context graphs thread: every system operates on two temporal dimensions—a **state clock** (what's true right now) and an **event clock** (what happened, in what order, with what reasoning). We've built elaborate infrastructure for the state clock. The event clock barely exists.

[How to Build a Context Graph](./how-to-build-a-context-graph.md) frames this as the "fragmentation tax"—the cost of manually reconstructing context that was never captured. [What the Ontology Debate Gets Wrong](./what-the-ontology-debate-gets-wrong.md) identifies temporal validity as one of three genuinely unsolved problems. [WTF is a Context Graph?](./wtf-is-a-context-graph.md) traces this through multiple perspectives: decision traces, event clocks, and world models all refer to the same gap.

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

- **Prescribed vs. learned vs. adopted ontologies**: [How to Build a Context Graph](./how-to-build-a-context-graph.md) argues for ontologies emerging from agent walks. [What the Ontology Debate Gets Wrong](./what-the-ontology-debate-gets-wrong.md) pushes back: entity ontologies are largely solved, adopt existing standards, focus learning on organizational intelligence. [WTF is a Context Graph?](./wtf-is-a-context-graph.md) synthesizes: adopt foundations, extend where needed.
  - *Status:* partially resolved—adopt + extend + learn organizational layer

- **Storage vs. selection**: [The Context Graph Manifesto](./the-context-graph-manifesto.md) emphasizes format flexibility and structured storage. [What Everyone Is Getting Wrong About Context](./what-everyone-is-getting-wrong-about-context.md) argues selection and coordination are the actual hard problems. Both are necessary, but the bottleneck is runtime selection, not storage schema.
  - *Status:* resolved—selection > storage as the hard problem

- **Multi-agent vs. single-threaded**: [Agent Design Patterns](./agent-design-patterns.md) includes sub-agent isolation as a production pattern; [Don't Build Multi-Agents](./dont-build-multi-agents.md) argues against parallel decision-making. Both agree subagents work for read-only tasks but diverge on when parallel writes make sense.
  - *Status:* partially resolved—single-threaded is better default; parallel only for read-only

- **Hand-crafted vs. learned context management**: Current production relies on engineered patterns (offloading, caching, isolation). [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md) and [Agentic Context Engineering](./agentic-context-engineering.md) show models can learn these policies. The open question is timeline: when does learned context management become reliable enough to replace hand-crafted approaches?
  - *Status:* in transition—learned approaches now competitive with hand-crafted on benchmarks

- **Tool schemas vs. code execution**: [CodeAct](./executable-code-actions-elicit-better-llm-agents.md) argues for code as action medium. But code execution carries security implications—agents "may potentially break free of sandbox restrictions." The tension between expressiveness and containment isn't resolved.
  - *Status:* unresolved

---

## Idea Evolution

### Context Management: From Problem to Multi-Dimensional Solutions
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

### Context Graphs: From Enterprise Problem to Solution Landscape
```
[Long Live Systems of Record](./long-live-systems-of-record.md) (2025-12-12) — Agents raise the data quality bar
    ↓
[Context Graphs: AI's Trillion-Dollar Opportunity](./context-graphs-ais-trillion-dollar-opportunity.md) (2025-12-22) — Decision traces as new system of record
    ↓
[The Context Graph Manifesto](./the-context-graph-manifesto.md) (2025-01) — Triples-based foundation, format flexibility
[How to Build a Context Graph](./how-to-build-a-context-graph.md) (2025-12-28) — Agent trajectories as world model construction
    ↓
[What the Ontology Debate Gets Wrong](./what-the-ontology-debate-gets-wrong.md) (2026-01-05) — Adopt + extend, focus on temporal/decision layers
[What Everyone Is Getting Wrong About Context](./what-everyone-is-getting-wrong-about-context.md) (2026-01-09) — Selection as the actual hard problem
    ↓
[WTF is a Context Graph?](./wtf-is-a-context-graph.md) (2026-01-20) — Synthesis: flywheel model, different parts of the same elephant
```

---

## Emergent Patterns

Viewing the collection as a whole reveals patterns not visible in individual notes:

**Multiple inference-time scaling axes are being discovered simultaneously.** [Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md) (preprocessing), [Recursive Language Models](./recursive-language-models.md) (decomposition), [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md) (compression), and [Agentic Context Engineering](./agentic-context-engineering.md) (evolution) each represent distinct ways to improve performance at inference time. The field is exploring a multi-dimensional space, not a single scaling curve. These axes could potentially combine.

**The collection now spans two complementary layers.** The original 11 notes focused on inference-time context management—how agents handle context during execution. The 6 new notes address infrastructure-time context management—how context is stored, selected, and served from external systems. These layers are complementary: context graphs provide the external storage that inference-time techniques draw from.

**The context graphs thread shows a discourse community forming in real-time.** [Long Live Systems of Record](./long-live-systems-of-record.md) proposes a thesis; [Context Graphs: AI's Trillion-Dollar Opportunity](./context-graphs-ais-trillion-dollar-opportunity.md) responds and extends it; [WTF is a Context Graph?](./wtf-is-a-context-graph.md) synthesizes multiple voices (Jaya Gupta, Animesh Koratana, Kirk Marple, Daniel/TrustGraph, Gil Feig) into a coherent model. This is intellectual discourse captured as it happens.

**The same authors appear across multiple notes.** Lance Martin wrote both [Learning the Bitter Lesson](./learning-the-bitter-lesson.md) and [Agent Design Patterns](./agent-design-patterns.md), creating a coherent argument arc from theoretical framing to production implementation. The Letta team appears in [Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md). @parcadei synthesizes multiple voices in [WTF is a Context Graph?](./wtf-is-a-context-graph.md). Author continuity creates coherent intellectual threads through the collection.

**Production systems are converging.** Multiple notes observe that Claude Code, Manus, Devin, and other production agents independently arrived at similar patterns: few tools, context offloading, single-threaded decision-making, subagents for read-only tasks. This convergence suggests the patterns are discovering something real about how agents should work given current constraints.

**The semantic web is getting a second act.** [The Context Graph Manifesto](./the-context-graph-manifesto.md) and [What the Ontology Debate Gets Wrong](./what-the-ontology-debate-gets-wrong.md) both note that LLMs changed the semantic web's adoption dynamics. The concepts (ontologies, triples, semantic relationships) won; the syntax (RDF/XML, SPARQL complexity) lost. LLMs can read structured formats natively, bypassing the learning curve that killed adoption. Agent-to-agent communication may revive standards like RDF.

**Research and practice are tightly coupled.** The Chroma context rot paper directly informs production patterns documented months later. The RLM paper is immediately cited as evidence for bitter lesson predictions. Academic research is being absorbed into engineering practice faster than typical cycles. The context graphs thread shows venture capital, practitioner blogs, and research papers all informing each other within weeks.

---

## Tag Landscape

| Tag | Count | Notes |
|-----|-------|-------|
| context-management / context-engineering | 6 | [Agent Design Patterns](./agent-design-patterns.md), [Recursive Language Models](./recursive-language-models.md), [Context Rot](./context-rot-how-increasing-input-tokens-impacts-llm-performance.md), [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md), [Agentic Context Engineering](./agentic-context-engineering.md), [Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md) |
| context-graphs | 6 | [Context Graphs](./context-graphs-ais-trillion-dollar-opportunity.md), [WTF is a Context Graph?](./wtf-is-a-context-graph.md), [How to Build a Context Graph](./how-to-build-a-context-graph.md), [What the Ontology Debate Gets Wrong](./what-the-ontology-debate-gets-wrong.md), [What Everyone Is Getting Wrong About Context](./what-everyone-is-getting-wrong-about-context.md), [The Context Graph Manifesto](./the-context-graph-manifesto.md) |
| agents | 8 | [Agent Design Patterns](./agent-design-patterns.md), [Context Graphs](./context-graphs-ais-trillion-dollar-opportunity.md), [CodeAct](./executable-code-actions-elicit-better-llm-agents.md), [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md), [Agentic Context Engineering](./agentic-context-engineering.md), [Long Live Systems of Record](./long-live-systems-of-record.md), [WTF is a Context Graph?](./wtf-is-a-context-graph.md), [How to Build a Context Graph](./how-to-build-a-context-graph.md) |
| enterprise-software / systems-of-record | 4 | [Long Live Systems of Record](./long-live-systems-of-record.md), [Context Graphs](./context-graphs-ais-trillion-dollar-opportunity.md), [WTF is a Context Graph?](./wtf-is-a-context-graph.md), [What the Ontology Debate Gets Wrong](./what-the-ontology-debate-gets-wrong.md) |
| inference-scaling | 4 | [Recursive Language Models](./recursive-language-models.md), [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md), [Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md), [Agentic Context Engineering](./agentic-context-engineering.md) |
| bitter-lesson | 2 | [The Bitter Lesson](./the-bitter-lesson.md), [Learning the Bitter Lesson](./learning-the-bitter-lesson.md) |
| multi-agent-systems | 2 | [Agent Design Patterns](./agent-design-patterns.md), [Don't Build Multi-Agents](./dont-build-multi-agents.md) |
| ontology / knowledge-graphs | 3 | [What the Ontology Debate Gets Wrong](./what-the-ontology-debate-gets-wrong.md), [The Context Graph Manifesto](./the-context-graph-manifesto.md), [How to Build a Context Graph](./how-to-build-a-context-graph.md) |
| decision-traces / world-models | 3 | [Context Graphs](./context-graphs-ais-trillion-dollar-opportunity.md), [How to Build a Context Graph](./how-to-build-a-context-graph.md), [WTF is a Context Graph?](./wtf-is-a-context-graph.md) |
| long-horizon tasks | 2 | [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md), [Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md) |
| self-improvement | 2 | [Agentic Context Engineering](./agentic-context-engineering.md), [Learning the Bitter Lesson](./learning-the-bitter-lesson.md) |
| code-generation / tool-use | 1 | [CodeAct](./executable-code-actions-elicit-better-llm-agents.md) |
| llm-evaluation | 1 | [Context Rot](./context-rot-how-increasing-input-tokens-impacts-llm-performance.md) |

---

## Timeline

| Date | Note | Key Contribution |
|------|------|------------------|
| 2019-03-13 | [The Bitter Lesson](./the-bitter-lesson.md) | Foundational thesis: general methods that scale with computation beat hand-crafted knowledge |
| 2024-02 | [CodeAct](./executable-code-actions-elicit-better-llm-agents.md) | Agents perform better with executable code actions; up to 20% improvement on multi-tool tasks |
| 2025-01 | [The Context Graph Manifesto](./the-context-graph-manifesto.md) | Triples-based context graphs optimized for AI; LLMs make semantic web concepts accessible |
| 2025-04 | [Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md) | Asynchronous context preprocessing enables ~5× reduction in test-time compute |
| 2025-06-12 | [Don't Build Multi-Agents](./dont-build-multi-agents.md) | Parallel agents fail from distributed decision-making; single-threaded is better default |
| 2025-07-14 | [Context Rot](./context-rot-how-increasing-input-tokens-impacts-llm-performance.md) | Empirical evidence that LLM performance degrades with context length |
| 2025-07-30 | [Learning the Bitter Lesson](./learning-the-bitter-lesson.md) | Applies bitter lesson to AI engineering; scaffolding as temporary necessity |
| 2025-10 | [Agentic Context Engineering](./agentic-context-engineering.md) | Delta-based prompt evolution solves brevity bias and context collapse |
| 2025-10-15 | [Recursive Language Models](./recursive-language-models.md) | Models can learn their own context decomposition, sidestepping context rot |
| 2025 | [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md) | Learned multi-scale folding achieves 92% context reduction while matching proprietary agents |
| 2025-12-12 | [Long Live Systems of Record](./long-live-systems-of-record.md) | Agents amplify data problems; systems of record evolve, not die |
| 2025-12-22 | [Context Graphs: AI's Trillion-Dollar Opportunity](./context-graphs-ais-trillion-dollar-opportunity.md) | Enterprise opportunity in capturing decision traces as new systems of record |
| 2025-12-28 | [How to Build a Context Graph](./how-to-build-a-context-graph.md) | Agent trajectories as world model construction; the two clocks problem |
| 2026-01-05 | [What the Ontology Debate Gets Wrong](./what-the-ontology-debate-gets-wrong.md) | Adopt existing ontologies; focus learning on temporal validity and decision traces |
| 2026-01-09 | [Agent Design Patterns](./agent-design-patterns.md) | Seven production patterns for context management in deployed agents |
| 2026-01-09 | [What Everyone Is Getting Wrong About Context](./what-everyone-is-getting-wrong-about-context.md) | Selection and coordination are the hard problems, not storage |
| 2026-01-20 | [WTF is a Context Graph?](./wtf-is-a-context-graph.md) | Synthesis: context graphs as flywheel, not data structure; different perspectives on same elephant |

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

### On Context Graphs and Enterprise Infrastructure
- How do you bootstrap the flywheel when you have no decision traces to start with? ([WTF is a Context Graph?](./wtf-is-a-context-graph.md))
- What's the minimum viable temporal layer for a production agent system? ([WTF is a Context Graph?](./wtf-is-a-context-graph.md))
- How do you handle the "walker who infers" problem—agent misinterpretations corrupting accumulated schema? ([WTF is a Context Graph?](./wtf-is-a-context-graph.md))
- How do organizations migrate from fragmented definitions to explicit semantic contracts? ([Long Live Systems of Record](./long-live-systems-of-record.md))
- What happens when agents from different vendors disagree on which system of record to trust? ([Long Live Systems of Record](./long-live-systems-of-record.md))
- How should context graphs handle conflicting information from multiple authoritative sources? ([What Everyone Is Getting Wrong About Context](./what-everyone-is-getting-wrong-about-context.md))
- What's the right granularity for decision trace capture without creating noise? ([Context Graphs](./context-graphs-ais-trillion-dollar-opportunity.md))
- Will enterprises trust agent-generated decision traces as authoritative? ([Context Graphs](./context-graphs-ais-trillion-dollar-opportunity.md))
- How will context graphs handle tension between decision auditability and privacy/compliance? ([Context Graphs](./context-graphs-ais-trillion-dollar-opportunity.md))

### On Ontologies and Temporal Data
- How do you instrument decision capture without creating excessive overhead? ([What the Ontology Debate Gets Wrong](./what-the-ontology-debate-gets-wrong.md))
- What's the right interface for querying temporal state? ([What the Ontology Debate Gets Wrong](./what-the-ontology-debate-gets-wrong.md))
- How do you handle fact resolution when sources have different authority levels? ([What the Ontology Debate Gets Wrong](./what-the-ontology-debate-gets-wrong.md))
- How should retrieval systems weight temporal metadata when freshness doesn't equal accuracy? ([The Context Graph Manifesto](./the-context-graph-manifesto.md))

### On Production Infrastructure
- What standards will emerge for agent observability? ([Agent Design Patterns](./agent-design-patterns.md))
- What sandboxing strategies effectively contain code-executing agents while preserving utility? ([CodeAct](./executable-code-actions-elicit-better-llm-agents.md))
- Can folding decisions be made interpretable enough for users to audit what information was discarded? ([AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md))
- Could sleep-time insights be distilled back into model parameters rather than kept as token-space context? ([Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md))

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
- [ ] **Context graph implementation case studies**: Production deployments of the flywheel model, not just theoretical architecture
- [ ] **Cross-organizational context sharing**: How do context graphs work across vendor/customer and partner ecosystem boundaries?

---

## Staleness Review

Notes in fast-moving areas (agents, production patterns, benchmarks) that are >12 months old and may benefit from re-evaluation.

| Note | Age | Area | Review Needed |
|------|-----|------|---------------|
| [CodeAct](./executable-code-actions-elicit-better-llm-agents.md) | ~24 months | agent actions | Has code-as-action become standard practice? Are newer approaches superseding? |

*Notes on foundational concepts (e.g., The Bitter Lesson) are excluded from staleness review.*

---

## Collection Stats

- **Total Notes:** 17
- **Date Range:** March 2019 to January 2026
- **Top Authors:** Lance Martin (2 notes), @parcadei (1 synthesizing multiple voices), Kirk Marple (1), Gil Feig (1), Jamin Ball (1), Animesh Koratana (1), Jaya Gupta/Ashu Garg (1), Mark Sherwood (1), Letta/UC Berkeley team (1), Tongji/Alibaba team (1), Stanford/SambaNova team (1), MIT CSAIL team (1), Xingyao Wang et al. (1), Rich Sutton (1), Walden Yan (1), Chroma team (1)
- **Most Common Tags:** agents (8), context-management/context-engineering (6), context-graphs (6), enterprise-software/systems-of-record (4), inference-scaling (4)
- **Note clusters:** Inference-time context management (6 notes), Context graphs/enterprise infrastructure (7 notes), Bitter lesson trajectory (4 notes)
