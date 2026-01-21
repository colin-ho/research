# What Everyone Is Getting Wrong About Context

**Created:** 2026-01-20
**Author:** Gil Feig
**Publication Date:** January 9, 2026
**URL:** https://x.com/GilFeig/article/2009683673558462584
**Reading Time:** 8 min
**Difficulty Level:** intermediate
**Tags:** context-graph, LLM, integrations, RAG, data-selection, provenance, caching, enterprise-AI

---

## Core Takeaway

Most "context graph" discussions focus on structure and features while missing the hard engineering problem: context lives in third-party systems with auth models, rate limits, and data quirks. A production context graph is not a static diagram but a runtime coordination layer that decides, request by request, which systems to consult, whether to use cached or live data, and how to assemble the right slice of reality for each user within strict budgets for latency, cost, and trust.

---

## Summary

Recent context graph articles have emphasized proper structure and required features, but they sidestep what makes context hard in production environments. Context doesn't live in a neat pile of documents—it lives in CRMs, ticketing tools, data warehouses, billing providers, calendars, and Slack workspaces, each with its own authentication model, rate limits, and data quirks.

The real value of a context graph lies not in the graph structure itself but in the selection and enforcement logic that determines what data to fetch, when to use cached versus live data, and how to maintain provenance throughout. A mature context graph treats different data tiers—live API calls, cached snapshots, and derived context like summaries—as a ladder, climbing to more expensive sources only when needed. Without disciplined selection policies, explicit freshness definitions, and traceable provenance, you end up with expensive, slow systems that make answers worse by stuffing in mediocre context.

---

## Key Points

### Context Graphs Differ from Knowledge Graphs

Classic enterprise knowledge graphs optimize for correctness and durability, modeling entities and relationships in a stable triplet-style representation (subject, predicate, object). Context graphs for LLM products optimize for usefulness under constraints:

- **Timeliness:** what is true this week, not in general
- **Audience:** what this user can see, not what exists
- **Cost:** what is worth fetching, not what is possible to fetch
- **Traceability:** what can be defended later, not what "sounds right"

Once you admit time, source, and permission are first-class concerns, you're no longer building a static graph—you're running a context assembly system. Integrations make this shift unavoidable because Salesforce APIs throttle you, OAuth tokens expire, and workspace admins revoke scopes.

### Smart Data Selection Is the Core Problem

The most important job of a context graph is choosing what *not* to pull. Every user request comes with implicit budgets: latency (300ms or 3 seconds), cost (API calls and token usage), rate limits (100 calls per minute shared across users), trust (noisy vs authoritative sources), and attention (the model can only "hold" so much before it blurs).

A context graph that always fetches "everything relevant" is expensive, slow, and usually makes answers worse by stuffing in mediocre context. A serious system asks: Should I hit the CRM or answer from the last known snapshot? Is this question asking for point-in-time state (needs live) or policy (cache is fine)? Do I fetch the top source first, then decide if I need more? If an integration is down, what's the graceful fallback?

The graph represents what you *could* know; the selection engine determines what you *choose* to know right now. A concrete mental model: treat context like a shopping cart with a strict spend limit where every item has a price in milliseconds, tokens, quota, and risk.

### Three Tiers of Context: Live, Cached, Derived

**Live API calls** are best for current state, rapidly changing data, and high-stakes questions like "What is the status of the Acme renewal?" They're the freshest and most defensible but slow, expensive, auth-heavy, and fragile. Permission checks bite hardest here because access often depends on the user's token, not your app's service account.

**Cached snapshots** work for data that changes but not minute-to-minute—account summaries, open opportunities, recent tickets, org charts. They're fast, cheap, and predictable but can be stale and require invalidation strategy. Caching forces you to define freshness explicitly, usually through time-based TTL plus event-based invalidation (webhooks, change streams).

**Derived context** (summaries, embeddings, prior conclusions) is best for condensation and retrieval over large bodies of text—ticket thread summaries, extracted entities, semantic indexes. It's cheap at query time and scales well but is lossy, ages poorly, and is easy to misapply. Teams get burned when they store a summary and treat it like truth, then the underlying object changes or permissions change.

A mature context graph treats these tiers like a ladder: start with cheap, permission-safe cached context; if confidence is low or freshness matters, do one live call to the highest-yield integration; stop early when you have enough; only pull heavier context (full threads, large docs) if the request demands it.

### Provenance and Traceability Are Non-Negotiable

Once third-party data is in the loop, provenance becomes the difference between a system you can run and one you'll be afraid to ship. Every context node passed to a model should answer: Where did this come from (system, object ID, endpoint)? When did we fetch it? Under what identity and scope (user token vs service token)? Was it transformed (summarized, extracted, merged)? What should invalidate it (TTL, webhook event, permission change)?

When a model gives a wrong answer, the first question isn't "why did the model do that?" but "what did we show it?" Without traceability, you cannot reproduce the run, fix the bug, or explain the behavior because you don't know which sources were used or which node was stale.

Permission drift creates additional risk: users can lose access to folders, leave Slack channels, have CRM roles changed, or revoke OAuth consent. If you don't attach permission context to stored or derived data, you can leak data through cached or summarized nodes. Provenance prevents "I used to be allowed to see this" from turning into "the assistant still remembers it."

---

## Future Directions

The article implies that the context graph space will evolve toward more sophisticated selection and orchestration engines that can make real-time decisions about data freshness, cost tradeoffs, and permission enforcement. As integrations multiply, the "control plane" aspect of context graphs—the selection engine rather than the graph structure itself—will become the primary differentiator between demo systems and production systems you can operate at scale.

---

## Related Notes

- [Context Graphs: AI's Trillion-Dollar Opportunity](./context-graphs-ais-trillion-dollar-opportunity.md) — Decision trace capture complements this view; this post focuses on runtime selection
- [WTF is a Context Graph?](./wtf-is-a-context-graph.md) — Synthesizes this perspective with others; coordination is one layer of the flywheel
- [How to Build a Context Graph](./how-to-build-a-context-graph.md) — World model view; this post focuses on the runtime coordination layer that queries the world model
- [What the Ontology Debate Gets Wrong](./what-the-ontology-debate-gets-wrong.md) — Agrees that format matters less than most discussions assume
- [The Context Graph Manifesto](./the-context-graph-manifesto.md) — Daniel's argument that format is a design choice; this post adds selection as the harder problem
- [Long Live Systems of Record](./long-live-systems-of-record.md) — When agents pull from systems of record, selection becomes the fragility point
- [Context Rot](./context-rot-how-increasing-input-tokens-impacts-llm-performance.md) — Why selection matters: stuffing in mediocre context makes answers worse
- [Agent Design Patterns](./agent-design-patterns.md) — Production patterns that this post's principles inform: caching, progressive disclosure, context offloading

---

## Open Questions

- How should context graphs handle conflicting information from multiple authoritative sources?
- What metrics best capture the quality of context selection decisions (beyond latency and cost)?
- How can teams balance the overhead of full provenance tracking against performance requirements?
- What patterns work best for handling permission drift in derived/summarized context?
