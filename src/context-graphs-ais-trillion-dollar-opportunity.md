# Context Graphs: AI's Trillion-Dollar Opportunity

**Created:** 2026-01-20
**Author:** Jaya Gupta, Ashu Garg
**Publication Date:** 2025-12-22
**URL:** https://foundationcapital.com/context-graphs-ais-trillion-dollar-opportunity/
**Reading Time:** 15 min
**Difficulty Level:** intermediate
**Tags:** ai-agents, enterprise-software, systems-of-record, decision-traces, context-graphs, venture-capital

---

## Core Takeaway

The next trillion-dollar enterprise platforms won't be built by adding AI to existing systems of record (Salesforce, Workday, SAP)—they'll be built by capturing **decision traces**: the exceptions, overrides, precedents, and cross-system context that currently live in Slack threads and people's heads. Startups building "systems of agents" have a structural advantage because they sit in the orchestration path where decisions actually happen, allowing them to persist what enterprises never systematically stored. The accumulated structure of these traces forms a **context graph**—a living record of not just *what* happened, but *why it was allowed to happen*—which becomes the real source of truth for autonomous agents.

---

## Summary

Foundation Capital argues that while existing systems of record will survive the shift to AI agents, the bigger opportunity lies in building entirely new systems of record for *decisions*, not just objects. The authors respond to [Jamin Ball's "Long Live Systems of Record"](https://cloudedjudgement.substack.com/p/clouded-judgement-121225-long-live) thesis, agreeing that agents need canonical data underneath but pushing further: agents don't just need rules about what *should* happen—they need access to decision traces showing how rules were actually applied, where exceptions were granted, and which precedents govern reality.

The structural problem is that operational incumbents (Salesforce, ServiceNow, Workday) are siloed and only store current state, while data warehouse players (Snowflake, Databricks) sit in the read path after decisions are made via ETL. Neither can capture decision context at commit time. Systems of agents startups have an advantage because they're in the execution path: when an agent triages an escalation or approves a discount, it pulls context from multiple systems, evaluates rules, resolves conflicts, and can persist that full picture as a first-class record. Over time, these traces compound into a queryable graph that makes autonomy auditable and turns exceptions into searchable precedent.

---

## Key Points

### Rules vs. Decision Traces

The distinction that matters most is between *rules* and *decision traces*. Rules tell an agent what should happen in general ("use official ARR for reporting"). Decision traces capture what happened in a specific case: "we used X definition, under policy v3.2, with a VP exception, based on precedent Z, and here's what we changed." Agents need both, but decision traces are what enterprises almost never systematically store.

The reasoning that connects data to action—exception logic in people's heads, precedent from past deals, cross-system synthesis, approval chains that happen in Slack DMs—was never treated as data. A support lead checks ARR in Salesforce, sees escalations in Zendesk, reads a Slack thread flagging churn risk, and decides to escalate. The ticket just says "escalated to Tier 3." The synthesis happened in their head and disappeared.

### The Context Graph as Durable Infrastructure

A context graph is "a living record of decision traces stitched across entities and time so precedent becomes searchable." It connects the entities businesses already care about (accounts, renewals, tickets, incidents, policies, approvers, agent runs) with decision events and "why" links.

The feedback loop is what makes this compound: captured decision traces become searchable precedent, and every automated decision adds another trace to the graph. This doesn't require full autonomy on day one. Even with human-in-the-loop (agent proposes, human approves), the workflow layer captures inputs, approval, and rationale as durable precedent instead of letting it die in Slack.

### Why Incumbents Can't Build This

**Operational incumbents are siloed and prioritize current state.** Salesforce knows what an opportunity looks like now, not what it looked like when the decision was made. When a discount gets approved, the context that justified it isn't preserved. You can't replay the state of the world at decision time, which means you can't audit, learn from, or use it as precedent. Support escalations depend on customer tier from CRM, SLA terms from billing, outages from PagerDuty, and Slack threads—no incumbent sees this because no incumbent sits in the cross-system path.

**Warehouse players are in the read path, not the write path.** Snowflake and Databricks receive data via ETL after decisions are made. By the time data lands, decision context is gone. They can tell you what happened but not why. Being close to where agents get built isn't the same as being in the execution path where decisions happen.

**Systems of agents startups have structural advantage.** They're in the orchestration path. When an agent triages, responds, or decides, it pulls context from multiple systems, evaluates rules, resolves conflicts, and acts. The orchestration layer can capture that context at decision time—not after the fact via ETL, but in the moment, as a first-class record.

### Three Startup Paths

**Replace existing systems of record from day one.** Build a CRM or ERP around agentic execution with event-sourced state and policy capture native to the architecture. [Regie](https://www.regie.ai/) is doing this in sales engagement, building an AI-native platform where the agent is a first-class actor that can prospect, generate outreach, and escalate to humans.

**Replace modules rather than entire systems.** Target specific sub-workflows where exceptions and approvals concentrate, become the system of record for those decisions while syncing final state back to the incumbent. [Maximor](https://www.maximor.ai/) automates cash, close management, and core accounting workflows without ripping out the GL—the ERP remains the ledger, but Maximor becomes the source of truth for reconciliation logic.

**Create entirely new systems of record.** Start as orchestration layers but persist the decision-making trace. Over time, that replayable lineage becomes the authoritative artifact. [PlayerZero](https://playerzero.ai/) automates L2/L3 support, but the real asset is the context graph it builds: a living model of how code, config, infrastructure, and customer behavior interact. That graph becomes the source of truth for "why did this break?" and "will this change break production?"

### Key Signals for Where to Build

**High headcount.** If a company has 50 people doing a workflow manually (routing tickets, triaging requests, reconciling data), that's a signal—the labor exists because decision logic is too complex for traditional tooling.

**Exception-heavy decisions.** Routine deterministic workflows don't need decision lineage. The interesting surfaces are where logic is complex, precedent matters, and "it depends" is the honest answer: deal desks, underwriting, compliance reviews, escalation management.

**Organizations at the intersection of systems.** RevOps exists because someone has to reconcile sales, finance, marketing, and customer success. DevOps bridges development, IT, and support. These "glue" functions emerge precisely because no single system of record owns the cross-functional workflow. An agent automating that role can persist the decisions and precedents the role was created to produce—the path to a new system of record.

---

## Future Directions

- **Observability for agents becomes critical infrastructure.** As decision traces accumulate and context graphs grow, enterprises will need to monitor, debug, and evaluate agent behavior at scale. [Arize](https://arize.com/) is positioned as the observability layer for this new stack, similar to how Datadog became essential for monitoring applications.

- **Incumbent counterattacks.** Incumbents will attempt acquisitions, lock down APIs, adopt egress fees, build agent frameworks, and push "keep everything in our ecosystem" narratives. But capturing decision traces requires being in the execution path at commit time—incumbents can make extraction harder but can't insert themselves into an orchestration layer they were never part of.

- **Transition moments create openings.** Full system-of-record replacement is hard because incumbents are entrenched, but becomes viable at transition moments when organizations are already reconsidering their stack.

---

## Related Notes

- [Long Live Systems of Record](./long-live-systems-of-record.md) — The thesis this post responds to and extends; agrees agents need canonical data but argues decision traces are the bigger opportunity
- [WTF is a Context Graph?](./wtf-is-a-context-graph.md) — Synthesizes multiple definitions including this one; frames context graphs as a flywheel rather than static structure
- [How to Build a Context Graph](./how-to-build-a-context-graph.md) — Implementation perspective on capturing decision traces through agent trajectories and world models
- [What the Ontology Debate Gets Wrong](./what-the-ontology-debate-gets-wrong.md) — Pushes back on learned ontologies; argues adoption plus decision trace focus is the real path
- [What Everyone Is Getting Wrong About Context](./what-everyone-is-getting-wrong-about-context.md) — Focuses on selection and coordination rather than structure; complementary hard problem to trace capture
- [Agent Design Patterns](./agent-design-patterns.md) — The production patterns agents use today; context graphs would capture the decision traces these patterns generate
- [Don't Build Multi-Agents](./dont-build-multi-agents.md) — Decision trace capture becomes harder with distributed agents; supports single-threaded designs where decisions are centralized
- [Context Rot](./context-rot-how-increasing-input-tokens-impacts-llm-performance.md) — Motivates why decision traces should be stored externally rather than kept in agent context

---

## Open Questions

- How will context graphs handle the tension between decision auditability and privacy/compliance requirements (GDPR, data retention)?
- What's the right granularity for decision traces—too fine-grained creates noise, too coarse loses the reasoning?
- Will enterprises trust agent-generated decision traces as authoritative, or will human-in-the-loop remain required for high-stakes decisions indefinitely?
- How do context graphs work across organizational boundaries (vendor/customer, partner ecosystems)?
- What happens when decision traces reveal inconsistencies or biases in how exceptions were historically granted?
