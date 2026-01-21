# Long Live Systems of Record

**Created:** 2026-01-20
**Author:** Jamin Ball
**Publication Date:** 2025-12-12
**URL:** https://cloudedjudgement.substack.com/p/clouded-judgement-121225-long-live
**Reading Time:** 10-12 minutes
**Difficulty Level:** intermediate
**Tags:** agents, enterprise-software, systems-of-record, data-architecture, AI, SaaS, venture-capital

---

## Core Takeaway

As workflows become agent-driven, the fragility point shifts from model capability to data accuracy—agents operating on incorrect upstream data will confidently automate the wrong thing. Systems of record aren't dying; they're evolving. Agents don't replace them—they raise the bar for what a good one looks like. The winning architecture combines rock-solid data contracts with agentic orchestration, and whoever controls metric definitions and entity schemas controls the durable value layer.

---

## Summary

The conventional wisdom that AI agents will render traditional systems of record obsolete misses a fundamental truth: agents amplify data problems rather than solving them. When a human encounters ambiguous data—like three different ARR figures from sales, finance, and legal—they apply judgment. An agent lacks that nuance and will confidently act on whichever version it encounters first.

This creates a bifurcated architecture: warehouses and lakehouses become "truth registries" encoding not just data but semantic definitions and conflict-resolution rules, while operational systems (CRM, ERP, billing) evolve into state machines optimized for programmatic access rather than human UI. A new "control plane" category emerges to define which metrics apply to which use cases. Companies that nail this combination—amazing agentic experiences with rock-solid sources of truth—will outperform those treating data architecture as an afterthought.

---

## Key Points

### The Data Multiplicity Problem

Enterprise truth is inherently fractured. Using ARR as his primary example, Ball shows how sales, finance, accounting, and legal all maintain different definitions and calculations of the same metric. Sales might count a signed contract immediately; finance waits for revenue recognition rules; legal might include contingent renewals. When a human analyst encounters these discrepancies, they know which version to use for which context. An agent doesn't have that tacit knowledge and needs explicit contracts specifying "official_arr" for external reporting, "sales_arr" for compensation, and "product_arr" for feature analysis.

### Agents Are Cross-System and Action-Oriented

Prior automation tools operated within single systems or merely reported on data without modifying it. Agents differ fundamentally on two dimensions: they orchestrate workflows spanning multiple platforms, and they modify state rather than just reading it. This combination—cross-system reach plus write access—means agents need explicit contracts about which system owns which truth. Without those contracts, an agent might update a billing system based on CRM data that contradicts the finance team's authoritative numbers.

### The Emerging Architecture

Ball envisions three distinct layers. The **data layer** (warehouses and lakehouses) serves as truth registries, encoding semantic definitions and conflict-resolution rules alongside raw data. The **operational layer** (CRM, ERP, billing systems) evolves from human-centric interfaces into "state machines with APIs" optimized for programmatic access—traditional UIs matter less over time. The **control plane** is a new product category sitting atop these systems, defining which metrics apply to which use cases and becoming the actual system of record regardless of where data physically lives.

### Valuation Implications

A platform controlling metric definitions and entity schemas functions as a true system of record, commanding durability premiums. Ball draws a historical parallel to the database longevity misconception during the web application transition—people predicted databases would become obsolete when client-server architectures gave way to web apps, but the need for persistent truth storage didn't disappear, only the form changed. Similarly, systems of record will persist even as their interfaces become primarily agent-facing rather than human-facing.

### AI-Native Application Patterns

Successful emerging tools don't build new UIs to replace existing systems. Instead, they orchestrate workflows across existing platforms while wrapping the "messy reality of enterprise data in a cleaner contract." The value accrues to whoever provides that clean contract layer, not necessarily whoever stores the underlying bits.

---

## Future Directions

- Traditional enterprise SaaS interfaces will matter less over time as agent and workflow UIs become the primary human-system interaction method
- The "control plane" category—products defining metric semantics and entity schemas—represents an emerging investment opportunity
- Companies combining agentic experiences with rock-solid data contracts will outperform those treating data architecture as secondary

---

## Related Notes

- [Context Graphs: AI's Trillion-Dollar Opportunity](./context-graphs-ais-trillion-dollar-opportunity.md) — Responds to and extends this thesis; agrees on canonical data need but argues decision traces are the bigger opportunity
- [WTF is a Context Graph?](./wtf-is-a-context-graph.md) — Cites this post as foundational; explores how systems of record evolve when agents live in the execution path
- [What the Ontology Debate Gets Wrong](./what-the-ontology-debate-gets-wrong.md) — Addresses the ontology question this post raises; argues adoption over learning
- [What Everyone Is Getting Wrong About Context](./what-everyone-is-getting-wrong-about-context.md) — Complements this view; when agents pull from systems of record, selection and coordination become the hard problem
- [Agent Design Patterns](./agent-design-patterns.md) — Production patterns for agents that interact with systems of record; context offloading and caching patterns
- [Don't Build Multi-Agents](./dont-build-multi-agents.md) — If agents access systems of record, single-threaded designs avoid write conflicts

---

## Open Questions

- How do organizations migrate from fragmented definitions to explicit semantic contracts without massive coordination costs?
- What happens when agents from different vendors disagree on which system of record to trust?
- Will existing data platform vendors (Snowflake, Databricks) capture the control plane layer, or will new entrants emerge?
- How do you handle semantic conflicts that are genuinely context-dependent rather than resolvable through fixed rules?
