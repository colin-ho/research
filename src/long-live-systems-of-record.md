# Long Live Systems of Record

**Created:** 2026-01-20
**Author:** Jamin Ball
**Publication Date:** 2025-12-12
**URL:** https://cloudedjudgement.substack.com/p/clouded-judgement-121225-long-live
**Raw Content:** [raw/long-live-systems-of-record.txt](raw/long-live-systems-of-record.txt)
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

- [Context Graphs: AI's Trillion-Dollar Opportunity](./context-graphs-ais-trillion-dollar-opportunity.md) — words:0.25, concept:0.11, tag:0.30, related:0.05 (score: 0.20)
- [WTF is a Context Graph? A Guide to the Trillion-Dollar Problem](./wtf-is-a-context-graph.md) — words:0.26, concept:0.11 (score: 0.17)
- [What the Ontology Debate Gets Wrong](./what-the-ontology-debate-gets-wrong.md) — words:0.19 (score: 0.12)
- [Don't Build Multi-Agents](./dont-build-multi-agents.md) — words:0.16, related:0.11 (score: 0.10)
- [Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models](./agentic-context-engineering.md) — related:0.11 (score: 0.09)
- [Context Rot: How Increasing Input Tokens Impacts LLM Performance](./context-rot-how-increasing-input-tokens-impacts-llm-performance.md) — related:0.18 (score: 0.09)
- [Executable Code Actions Elicit Better LLM Agents](./executable-code-actions-elicit-better-llm-agents.md) — related:0.11 (score: 0.08)
- [Agent Design Patterns](./agent-design-patterns.md) — related:0.05 (score: 0.07)
- [AgentFold: Long-Horizon Web Agents with Proactive Context Management](./agentfold-long-horizon-web-agents-proactive-context-management.md) — related:0.11 (score: 0.07)
- [Sleep-time Compute: Beyond Inference Scaling at Test-time](./sleep-time-compute-beyond-inference-scaling-at-test-time.md) — related:0.05 (score: 0.06)
---

## Open Questions

- How do organizations migrate from fragmented definitions to explicit semantic contracts without massive coordination costs?
- What happens when agents from different vendors disagree on which system of record to trust?
- Will existing data platform vendors (Snowflake, Databricks) capture the control plane layer, or will new entrants emerge?
- How do you handle semantic conflicts that are genuinely context-dependent rather than resolvable through fixed rules?
