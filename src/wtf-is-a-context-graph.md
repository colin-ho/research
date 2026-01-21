# WTF is a Context Graph? A Guide to the Trillion-Dollar Problem

**Created:** 2026-01-20
**Author:** @parcadei
**Publication Date:** 2026-01-20
**URL:** https://x.com/parcadei/article/2013713799719559480
**Reading Time:** 15-20 minutes
**Difficulty Level:** intermediate
**Tags:** context graphs, AI agents, systems of record, knowledge graphs, decision traces, world models, enterprise AI, data infrastructure

---

## Core Takeaway

There is no single agreed-upon definition of "context graph"—different experts describe different layers of the same system, like blind men touching different parts of an elephant. The real insight is that a context graph isn't a static data structure but a compounding flywheel: Ingest → Store → Resolve → Retrieve → Serve → Agent acts → Capture → Ingest. The trillion-dollar opportunity lies in capturing decision traces (the reasoning that connects data to action), which current systems of record were never designed to track. Rather than debating prescribed vs. learned ontologies, the pragmatic path is to [adopt existing ontologies as foundations](https://schema.org/) and let learning refine what's genuinely novel.

---

## Summary

As AI agents move into enterprise workflows, they need more than access to data—they need the context that currently lives in human minds. Systems of record (CRMs, ERPs, HRIS) were designed for humans and store current state, but agents need decision traces: what happened, in what order, and why. This "event clock" barely exists in current infrastructure, creating a massive gap.

Multiple thought leaders have weighed in with different framings: [Jaya Gupta](https://x.com/JayaGup10/status/2003525933534179480) calls it a trillion-dollar opportunity in decision trace capture; [Animesh Koratana](https://x.com/akoratana/status/2005303231660867619) frames context graphs as world models built by agent walks; [Kirk Marple](https://x.com/KirkMarple/status/2008082060817342869) argues for adopting existing ontologies rather than learning from scratch; [Daniel (TrustGraph)](https://x.com/trustspooky/status/2006481858289361339) emphasizes that the format doesn't matter—use whatever works for LLM retrieval; and [Gil Feig](https://x.com/GilFeig/status/2009683673558462584) points out that the actual hard problem is coordination and selection, not storage. They're all describing different parts of the same elephant. The real question isn't "what is a context graph?" but "how do you design the flywheel to make it compound?"

---

## Key Points

### Systems of Record Are Transforming, Not Dying

[Jamin Ball's analysis](https://cloudedjudgement.substack.com/p/clouded-judgement-121225-long-live) points out that the source of truth isn't a product category—it's the backstop for agent quality. If the agent pulls wrong data, everything downstream fails. Current systems (CRMs, ERPs) were designed for humans, not agents. The evolution is clear: data warehouses and lakehouses become the read layer, systems of record become the write layer, and they transform into "state machines with APIs" where agents live instead of humans. CRMs don't disappear; they just stop being places humans spend time in.

### The Decision Trace Gap is the Real Problem

For agents to live in the execution path, they need decision traces—the reasoning that connects data to action. This was never treated as data. Current systems are siloed and built on current state; you can't replay the state of the world at decision time. The clearest signal this gap exists: roles like DevOps, RevOps, and SecOps are "human glue" carrying context that isn't tracked natively. To capture this, every trace becomes a searchable path, every automated decision adds another trace, and the graph compounds over time.

### The Two Clocks Problem

Every system has a state clock (what's true right now) and an event clock (what happened, in what order, with what reasoning). We've built elaborate infrastructure for the state clock. The event clock barely exists. Example: a config shows `timeout=30s`, previously it was 5 seconds, but nothing states why it was changed. Three factors make building the event clock hard: you can't fully see the system, you can't fully schema it, and you can't hold it still. The solution is letting agents create trails as they operate—the ontology emerges from their walk, built on real work.

### The Ontology Debate: Prescribed vs. Learned vs. Adopt-and-Extend

The debate is often framed as "prescribed ontologies" (mapped upfront, expensive, slow) versus "learned ontologies" (emerges from work, discovered). [Kirk Marple argues](https://x.com/KirkMarple/status/2008082060817342869) for a third option: adopt what exists, extend where needed, focus learning on what's genuinely novel. [Microsoft's Common Data Model](https://schema.org/) was licensed to WAND, who have been building enterprise taxonomies for decades. The wheel doesn't need reinventing. Palantir is expensive because they build bespoke for every deployment—that's a business model choice, not a technical necessity.

The learned ontology vision conflates two different problems: entity modeling (what types exist, how they relate—largely solved with existing standards) and organizational intelligence (how this specific organization works, what patterns govern decisions—genuinely requires learning). The practical answer: adopt existing ontologies as foundation, then let learning refine and extend.

### Format Doesn't Matter—Coordination Does

Daniel from TrustGraph defines a context graph simply as "a triples-representation of data optimised for usage with AI." But the knowledge graph community is evangelical about the "right way"—sit around a table of experts and ask "what is a knowledge graph?" and watch arguments begin. TrustGraph's default store is Apache Cassandra with over a billion nodes for some users. Does it matter it's not a "proper" graph store? The agents don't care.

The semantic web's vision (RDF, SPARQL, OWL) failed because the learning curve was brutal. But LLMs bypass this—they can read JSON, RDF, Cypher, whatever. The format is a design choice. The "context" part means it's optimised for LLM retrieval. You can't just show someone a "context graph" because it's not the serialisation format—it's one part of a whole system. Like showing an HTML file when asked to see "a website."

### The Real Hard Problem: What NOT to Show the Agent

[Gil Feig's insight](https://x.com/GilFeig/status/2009683673558462584): the context graph isn't just a data structure. It's a system that decides what should be seen because not everything is relevant all of the time. You have to figure out how to stitch results together into something the model can use within its limited context window. This is done by deciding what NOT to pull. If you fetch "everything relevant," output is always worse because the agent drowns in noise. When something goes wrong, the first question isn't "why did the model do that?" but "what did it see and what did we show it?"

### The Flywheel Model: Not a Graph, a Loop

The different definitions are distinct steps within a flywheel:

**Ingest → Store → Resolve → Retrieve → Serve → Agent acts → Capture → Ingest**

Mapping the perspectives:
- Jaya's decision traces → Capture Layer
- Kirk's Temporal Validity → Temporal Layer
- Daniel's Manifesto → Any storage format works
- Gil's Coordination → Serve + Coordinate
- Animesh's world model & event clock → Temporal Layer & Compounding over spins

Every layer depends on the others. You can't serve what you haven't retrieved, retrieve what you haven't stored, store what you haven't ingested, resolve identities without entities, capture traces without agents making decisions. Agents can't make good decisions without context. Context comes from what you've served—and breaks when you serve incorrectly. Each rotation increases "context clarity," but screw up one part and you compound garbage.

---

## Future Directions

The flywheel doesn't need to be one product from one company—layers just need to exist and connect:

- **Foundation + Storage + Temporal**: Companies like Graphlit are betting here
- **Decision Trace Capture**: The opportunity Jaya identified
- **Coordination + Selection**: The problem Gil articulated
- **Compounding Layer**: Animesh's idea of world models

For private utility (your own agents, organisation), use whatever works—creating a universal system that works everywhere is harder and more error-prone than customising for your case. Over time, your context flywheel becomes competitive advantage, not commodity.

The meta-level: each department gets its own agent + flywheel, the data warehouse gets its own agent as orchestration layer between everything else—a flywheel of flywheels.

For agent-to-agent communication across the public web, something like RDF and shared ontologies may get a second act in the agent economy.

---

## Open Questions

- How do you bootstrap the flywheel when you have no decision traces to start with?
- What's the minimum viable temporal layer for a production agent system?
- How do you handle the "walker who infers" problem—agent misinterpretations corrupting accumulated schema?
- When does standardisation become valuable (private utility vs. public interoperability)?
- How do you debug and audit agent decisions when the coordination layer determines what context was served?
- What's the right granularity for decision trace capture without creating noise?

---

## Related Notes

- [Long Live Systems of Record](./long-live-systems-of-record.md) — Jamin Ball's thesis that this synthesis responds to; agents raise the bar for what a good system of record looks like
- [Context Graphs: AI's Trillion-Dollar Opportunity](./context-graphs-ais-trillion-dollar-opportunity.md) — One of the key perspectives synthesized here; focuses on decision trace capture as the durable opportunity
- [How to Build a Context Graph](./how-to-build-a-context-graph.md) — Animesh Koratana's implementation perspective; agent trajectories as world model construction
- [What the Ontology Debate Gets Wrong](./what-the-ontology-debate-gets-wrong.md) — Kirk Marple's argument against learned-from-scratch ontologies; adopt existing foundations
- [What Everyone Is Getting Wrong About Context](./what-everyone-is-getting-wrong-about-context.md) — Gil Feig's focus on selection and coordination as the real hard problem
- [The Context Graph Manifesto](./the-context-graph-manifesto.md) — Daniel's argument that format doesn't matter; optimise for LLM retrieval
- [Agent Design Patterns](./agent-design-patterns.md) — Production patterns that generate the decision traces context graphs would capture
- [Context Rot](./context-rot-how-increasing-input-tokens-impacts-llm-performance.md) — Why context curation matters; motivates external storage over in-context accumulation
