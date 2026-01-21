# How to Build a Context Graph

**Created:** 2026-01-20
**Author:** Animesh Koratana
**Publication Date:** December 28, 2025
**URL:** https://x.com/akoratana/article/2005303231660867619
**Reading Time:** 15 min
**Difficulty Level:** advanced
**Tags:** context graphs, agents, world models, organizational knowledge, graph embeddings, systems design, decision traces

---

## Core Takeaway

Context graphs capture the *reasoning* that connects data to action—the "why" behind decisions that traditional systems of record discard. Building one requires solving three interconnected problems: reconstructing the "event clock" (decision history) that current infrastructure ignores, using agent trajectories to discover organizational structure rather than pre-defining it, and accumulating enough structure that the graph becomes a simulatable world model. The payoff is organizational intelligence that compounds—agents that can reason counterfactually ("what if?") rather than just retrieve past states.

---

## Summary

Organizations pay a hidden "fragmentation tax"—the cost of manually reconstructing context that was never captured in the first place. Current systems store *what's true now* (the "state clock") but not *why it became true* (the "event clock"). A CRM shows "closed lost" but not that you were the second choice. A config file shows `timeout=30s` but not why someone tripled it. This worked when humans were the reasoning layer, but AI systems need access to precedent to exercise judgment.

The path forward isn't pre-defining organizational ontology—every company is different. Instead, agents traversing real problems naturally discover structure through "informed walks" that reveal which entities matter and how they relate. These trajectories become training data for structural (not semantic) embeddings that encode decision patterns. Accumulated trajectories eventually form a *world model* that supports simulation: predicting what happens if you take a proposed action. This is the test of a real context graph—not retrieval, but counterfactual reasoning.

---

## Key Points

### The Two Clocks Problem

Every system operates on two temporal dimensions: a **state clock** (what's true right now) and an **event clock** (what happened, in what order, with what reasoning). We've built trillion-dollar infrastructure for the state clock—databases, CRMs, ticket systems. The event clock barely exists. State overwrites; events must append. The most important part—reasoning connecting observations to actions—lived in human heads, Slack threads, and unrecorded meetings.

This made sense when humans were the organizational reasoning layer, reconstructing context on demand through conversation. Now we want AI to make decisions but have given it nothing to reason from—"like training a lawyer on verdicts without case law."

Three factors compound the difficulty: most systems aren't fully observable (black boxes, legacy code, third-party services), there's no universal ontology ("customer" means different things at different companies), and everything is constantly changing. Knowledge management projects fail because they treat this as static—ingesting documents (frozen state) rather than capturing dynamic process.

### Agents as Informed Walkers

The ontology problem seems unsolvable until you realize that agents navigate arbitrary systems by definition. When an agent investigates an issue or completes a task, it figures out relevant structure on the fly—which entities matter, how they relate, what information is needed.

The key insight from [node2vec](https://arxiv.org/abs/1607.00653) and graph representation learning: you don't need to understand a system to represent it. Random walks through a graph—sequences of visited nodes—generate co-occurrence statistics that encode structure. **The schema isn't the starting point; it's the output.**

But the *way* you walk determines what you learn. Local walks (backtracking) learn **homophily**—nodes are similar because they're connected. Global walks (pushing outward) learn **structural equivalence**—nodes are similar because they play analogous roles even without direct connection. Two senior engineers in different domains (payments vs. notifications) might share no tickets or code, but structurally they're equivalent—same role pattern, similar decision paths.

Unlike random walks, agent trajectories are **problem-directed**. Investigating a production incident, an agent might start broad (global exploration) then narrow to specific services as evidence accumulates (local exploration). Problems reveal what actually matters. The economic elegance: agents solve problems worth paying for; the context graph is the exhaust.

### Context Graphs as Organizational World Models

A world model is a learned, compressed representation of how an environment works—encoding dynamics (what happens when you act), structure (what exists and how it relates), and prediction (given state and action, what's next). World models let agents train in "dreams"—simulated trajectories through latent space—exploring scenarios without real execution.

The same logic applies to organizations, but the "physics" is decision dynamics: How do exceptions get approved? How do escalations propagate? What's the blast radius of deploying a change given current dependency state?

A context graph with enough accumulated structure becomes an organizational world model. It encodes how decisions unfold, how state changes propagate, how entities interact. **Simulation is the test of understanding**—if the graph can't answer "what if?" it's just a search index.

This reframes the continual learning debate. The standard framing asks how to update weights from ongoing experience (hard: catastrophic forgetting, distributional shift). World models suggest an alternative: keep the model fixed, expand the world model it reasons over. More trajectories mean better inference, not because the model updated but because evidence expanded.

---

## Future Directions

The author suggests the path to economically transformative AI may not require solving continual learning—it may require building world models that let static models *behave as if* they're learning through expanding evidence bases and inference-time compute. The model is the engine; the context graph is the world model that makes the engine useful.

Companies that build this will have "organizational intelligence that compounds"—agents that simulate futures rather than just retrieve pasts, that reason from learned world models rather than starting from scratch every time.

---

## Related Notes

- [Context Graphs: AI's Trillion-Dollar Opportunity](./context-graphs-ais-trillion-dollar-opportunity.md) — The investment thesis this post operationalizes; decision traces as trillion-dollar opportunity
- [WTF is a Context Graph?](./wtf-is-a-context-graph.md) — Synthesizes multiple definitions including this one; frames context graphs as flywheel
- [What the Ontology Debate Gets Wrong](./what-the-ontology-debate-gets-wrong.md) — Kirk Marple's pushback on learned ontologies; argues for adoption + extension
- [What Everyone Is Getting Wrong About Context](./what-everyone-is-getting-wrong-about-context.md) — Complements this view with focus on runtime selection and coordination
- [The Context Graph Manifesto](./the-context-graph-manifesto.md) — Triples-based view; format flexibility for LLM retrieval
- [Long Live Systems of Record](./long-live-systems-of-record.md) — The "state clock" this post says is insufficient; motivates the "event clock"
- [Agent Design Patterns](./agent-design-patterns.md) — Agents generating the trajectories that build world models
- [Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md) — Could contribute to world model construction through asynchronous preprocessing
- [Learning the Bitter Lesson](./learning-the-bitter-lesson.md) — World models emerging from agent walks rather than prescribed schemas

---

## Open Questions

- How do you bootstrap the event clock for organizations with no captured decision history?
- What's the minimum trajectory volume needed before the world model supports useful simulation?
- How do you handle conflicting or contradictory reasoning patterns in accumulated traces?
- What interfaces make world model simulation accessible to non-technical users?
- How do you prevent the context graph from encoding and propagating organizational dysfunction?
