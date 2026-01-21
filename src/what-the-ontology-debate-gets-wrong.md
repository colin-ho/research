# What the Ontology Debate Gets Wrong

**Created:** 2026-01-20
**Author:** Kirk Marple
**Publication Date:** 2026-01-05
**URL:** https://x.com/KirkMarple/article/2008082060817342869
**Reading Time:** 15 minutes
**Difficulty Level:** intermediate
**Tags:** context-graphs, ontology, knowledge-graphs, enterprise-data, semantic-web, agent-infrastructure, temporal-data

---

## Core Takeaway

The current "prescribed vs. learned ontology" debate presents a false dichotomy. Entity ontologies are largely solved by existing standards like [Schema.org](https://schema.org/) and the [Microsoft Common Data Model](https://www.wandinc.com/), making the argument over how to define entities (Person, Organization, Account) beside the point. The genuinely unsolved problems lie in temporal validity, decision traces, and fact resolution—areas where learning can actually help. Builders should adopt existing foundations and focus innovation on what's genuinely novel: tracking how facts change over time, capturing the reasoning behind decisions, and maintaining coherent beliefs as evidence accumulates.

---

## Summary

Kirk Marple, who has been building context infrastructure at Graphlit for over three years, pushes back on the emerging framing of "Palantir's expensive prescribed ontologies" vs. "the future of learned ontologies that emerge from agent trajectories." He argues this debate ignores twenty years of ontology work that already exists in production—Schema.org powers Google's knowledge graph, WAND's taxonomies underpin Microsoft's Common Data Model, and industry-specific standards like FHIR define healthcare entities across thousands of implementations.

Palantir's expense isn't because prescribed ontologies are inherently hard; it's because they build bespoke models for every customer rather than leveraging existing standards. The "learned ontology" vision has a bootstrap problem: you can't learn from agent trajectories until agents run effectively, but agents can't run effectively without foundational context. The real opportunity lies in building infrastructure for temporal validity (what was true when?), decision traces (why was this exception approved?), and fact resolution (which contradictory assertions are currently true?)—problems that existing ontologies don't address.

---

## Key Points

### The False Dichotomy

The current debate frames two options: Palantir's expensive bespoke approach or learned ontologies that emerge from agent runs. Missing from this framing is a third option—adopt what exists, extend where needed, focus learning on what's genuinely novel. Twenty years of ontology work has produced production-ready standards that neither camp acknowledges. [Schema.org](https://schema.org/) already defines Person, Organization, Event, and dozens of other entity types used by millions of websites. The [Microsoft Common Data Model](https://www.wandinc.com/)—licensed from WAND—defines enterprise entities like Account, Contact, Lead, and Opportunity across thousands of organizations running Dynamics 365.

### What Palantir Actually Does (and Why It's Expensive)

Palantir's expense isn't because "prescribed ontologies are hard." It's because they build custom schemas for every deployment rather than leveraging existing standards. That's a business model choice, not an inherent property of prescribed ontologies. You could adopt Schema.org, extend it for your domain, and skip months of modeling work. Palantir's approach is "bespoke consulting dressed up as platform"—the prescribed ontology itself isn't the bottleneck.

### The CRM Parallel

CRM customization is essentially ontology modeling in practical form. When companies set up modern CRMs like Attio, HubSpot, or Salesforce, much of the work is defining custom objects and relationships—Funds, Investments, Portfolio Companies for VCs; Candidates, Positions, Placements for recruiters. The core objects (accounts, contacts, deals, activities) are stable across businesses; that's why Salesforce's standard objects look roughly the same as HubSpot's. Even aggressive "AI-native CRM" startups like [Clarify](https://www.clarify.ai/), [Forge AI](https://www.getforge.ai/), and [Day.ai](https://day.ai/) still assume you need to know that deals have stages and contacts belong to accounts. The learning happens at the organizational layer—which fields matter, which relationships get used—not at the entity-type layer.

### Where Learned Ontologies Actually Help

The entities themselves don't need to be learned. We know what Person, Organization, Account, and Contact are. Waiting for agent trajectories to "discover" that Account and Contact are important is like waiting for a search engine to discover that nouns exist. Where inference genuinely helps is organizational intelligence: which contacts at an account actually matter for this deal, what's the real decision-making process vs. the org chart, which exceptions get approved and which don't, what precedents govern how decisions are made. This tacit knowledge is specific to how *this* organization operates—it's not in any ontology because it can't be.

### The Bootstrap Problem

You can't learn from agent trajectories until agents are running effectively, but agents can't run effectively without foundational context. The node2vec analogy that proponents use actually illustrates this: node2vec learns embeddings from walk patterns over *a graph that already exists*. Agentic workflows operate the same way—the agent harness orchestrates tool calls over a pre-built map of resolved entities, established relationships, and temporal state. The practical answer: start with adopted standards as the substrate, *then* learn the organizational layer through use.

### What's Actually Unsolved

The genuinely novel problems are in the temporal and decision layer:

**Temporal Validity:** Most systems can tell you what's true now. Almost none can tell you what was true at a specific point in the past, or how truth evolved over time. "Paula works at Microsoft" is incomplete without knowing when she started and whether she still works there. Facts need validAt and invalidAt timestamps, with the ability to query "what did we believe when we made that decision?"

**Decision Traces:** When a renewal agent proposes a 20% discount despite a 10% policy cap and finance approves, the CRM records "20% discount." Everything that made that decision legible—the inputs, policy evaluation, exception route, approval chain—disappears. Capturing decision traces is an instrumentation problem: you need primitives for "this decision was made under policy v3.2 with an exception approved by VP Sarah Chen based on precedent from the Acme deal in Q2."

**Fact Resolution:** When you extract facts from content, you get assertions—not necessarily truth. "The customer is renewing" in a March email and "the customer churned" in a September Slack thread can't both be currently true. Fact resolution requires judgment about temporal validity, source authority, and how later information updates earlier assertions.

### The Semantic Web Finally Won

The semantic web community has worked on these problems for decades. The term "context graph" itself has [academic lineage predating the current conversation](https://arxiv.org/abs/2406.11160). What killed adoption wasn't the ideas—it was the syntax. RDF, SPARQL, OWL had a brutal learning curve. LLMs changed that: they can read JSON-LD natively and understand Schema.org without explicit prompting. The semantic web's concepts won; the syntax lost. The context graph conversation is the semantic web conversation resurfacing, with LLMs as the reasoning layer that finally makes it accessible.

---

## Future Directions

The companies that win in context infrastructure won't be those who figure out how to learn ontology from scratch. They'll adopt what exists and focus innovation on what's genuinely new. Three principles emerge:

1. **Adopt foundations, don't reinvent them.** Schema.org, Common Data Model, and industry standards provide the entity layer.
2. **Build the temporal layer.** Facts that change over time, with validity windows and point-in-time queries.
3. **Focus learning on what's genuinely novel.** Organizational intelligence, decision patterns, tacit knowledge that can't be prescribed.

---

## Related Notes

- [Context Graphs: AI's Trillion-Dollar Opportunity](./context-graphs-ais-trillion-dollar-opportunity.md) — The "learned ontology" view this post pushes back against; agrees on decision traces, disagrees on approach
- [WTF is a Context Graph?](./wtf-is-a-context-graph.md) — Synthesizes this perspective with others; frames the debate as different parts of the same elephant
- [How to Build a Context Graph](./how-to-build-a-context-graph.md) — Animesh Koratana's learned-ontology view that this post critiques
- [What Everyone Is Getting Wrong About Context](./what-everyone-is-getting-wrong-about-context.md) — Gil Feig's complementary argument that format matters less than selection and coordination
- [The Context Graph Manifesto](./the-context-graph-manifesto.md) — Agrees that LLMs can read structured formats; format flexibility
- [Long Live Systems of Record](./long-live-systems-of-record.md) — The baseline view on enterprise data architecture that both sides build on
- [Learning the Bitter Lesson](./learning-the-bitter-lesson.md) — The bitter lesson argument that this post partially resists: some structure (adopted ontologies) is genuinely useful

---

## Open Questions

- How do you instrument decision capture without creating excessive overhead in agent execution paths?
- What's the right interface for querying temporal state? ("What did we believe about this account when we made that decision?")
- How do you handle fact resolution when sources have different authority levels and update frequencies?
- Can learned organizational patterns be transferred across companies in the same industry, or are they too specific to individual cultures and processes?
- What's the minimal viable substrate of adopted ontology before agents can start learning effectively?
