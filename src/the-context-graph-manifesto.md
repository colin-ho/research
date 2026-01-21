# The Context Graph Manifesto

**Created:** 2026-01-20
**Author:** Mark Sherwood (@TrustSpooky)
**Publication Date:** January 2025
**URL:** https://x.com/trustspooky/article/2006481858289361339
**Reading Time:** 20 minutes
**Difficulty Level:** intermediate
**Tags:** context-graphs, knowledge-graphs, RAG, LLMs, ontologies, RDF, triplestores, AI-infrastructure

---

## Core Takeaway

Context graphs represent a triples-based data model optimized for AI that goes beyond traditional RAG by leveraging decades of knowledge graph research. The author argues that LLMs' ability to dynamically understand both human-readable and machine-readable data—including RDF, ontologies, and Cypher—opens new possibilities for information retrieval that the semantic web community envisioned in the 1990s. Rather than discarding existing graph algorithms and ontology frameworks, AI systems should build on them, progressing toward self-describing information stores and autonomous learning systems that can adapt retrieval strategies to data they've never encountered before.

---

## Summary

After over two years building [TrustGraph](https://github.com/trustgraph-ai/trustgraph), the author offers a practitioner's definition of context graphs and traces their intellectual lineage through knowledge graphs, RDF, property graphs, and the semantic web. The core insight is that LLMs can read and understand structured formats like RDF and Cypher fluently—and that the structure itself encodes meaning, improving LLM outputs despite token overhead. This challenges the assumption that simpler context representations (CSVs, bullet points) would perform better.

The piece maps an eight-step progression from basic RAG through GraphRAG, ontology-driven retrieval, and ultimately toward autonomous systems that can derive information retrieval strategies for data types they've never seen. Context graphs, the author argues, may be a critical enabler for the next major AI breakthrough—though that timeline likely depends on quantum computing reaching scale.

---

## Key Points

### Defining Context Graphs

A context graph is "a triples-representation of data that is optimized for usage with AI." This simple definition belies significant complexity. The knowledge graph community notoriously argues about the "right way" to model data, with evangelical debates about terminology and approaches. The author worked extensively with [Neo4j](https://neo4j.com/) and notes that even foundational terms like "knowledge graph" remain ambiguous—is it something you store, or how you store something?

Ultimately, knowledge graphs are data models built from triples: subject-predicate-object relationships. The term "predicates" has roots in 19th-century predicate logic, appeared in 1960s semantic networks, and reached broader adoption through the semantic web movement. Interestingly, modern interoperability challenges like MCP and A2A treat this as new territory, when the semantic web community was thinking about it in the 1990s.

### RDF vs Property Graphs

[RDF (Resource Description Framework)](https://www.w3.org/TR/rdf-schema/) adds structure to triples through classes, types, ranges, and strict syntax rules. It uses URIs as identifiers—originally envisioned for global interoperability where two systems using the same URI would reference the same entity. RDF supports multiple serialization formats: RDF/XML (eye-sore), N-Triples (simpler but painful), JSON-LD (for JSON fans), and Turtle (most human-readable but syntactically sensitive).

Property graphs differ fundamentally: they strictly differentiate between properties (literal values) and relationships (links to nodes), making them easier to understand. They also allow properties on edges—something complex to model in RDF. [OpenCypher](https://opencypher.org/) became a de facto standard, eventually influencing the [GQL ISO standard](https://www.iso.org/standard/76120.html).

The author's key point: "There's no 'right way' to do any of this. You can use RDF or property graphs to store the same information." TrustGraph's default store is Apache Cassandra—storing over a billion nodes for one user—and can translate to Neo4j. The agents built on it don't seem to care which backend they use.

### Why Structured Context Improves LLM Performance

Experimental testing revealed a counterintuitive finding: providing context in structured formats like Cypher or RDF improved LLM responses despite the token overhead. The hypothesis: structure carries information. When an LLM encounters Cypher or RDF, the syntax itself encodes what is a node, property, or relationship. Tests with simpler formats (CSVs, symbol-based representations, bulleted lists) performed worse than these more verbose structured formats.

This suggests we shouldn't discard decades of graph algorithms—traversal optimization, clustering, density calculations, outlier detection—waiting to be leveraged. LLMs already seem to intuitively perform similar operations when given properly structured context.

### Ontologies and Taxonomies

The piece differentiates four related concepts that often cause confusion:
- **Taxonomies**: Human-readable hierarchies and definitions
- **Schemas**: Machine-readable representations for storage/retrieval
- **Ontologies**: Machine-readable definitions of terms, hierarchies, and relationships
- **Knowledge Graphs**: Collections of triples representing entities and relationships

[OWL (Web Ontology Language)](https://www.w3.org/TR/owl-ref/) is a common ontology extending RDF. [SKOS](https://www.w3.org/TR/skos-reference/) focuses on concepts but never achieved widespread adoption. [Schema.org](http://schema.org/) is perhaps the best-known ontology—a semantic web extension creating granular taxonomies for website information.

Previously, ontologies needed to be static for retrieval algorithms. LLMs can read and understand ontologies dynamically, potentially enabling the semantic web's original vision with more flexible implementation patterns.

### Temporal RAG and Truth

Temporal relationships are "the next frontier for understanding data." The concept of truth is murky—freshness and recency are not the same as accuracy and precision. The author uses UFO/UAP research as an example: observations documented decades ago are largely the same being discussed today. Should an LLM prioritize 50-year-old data that's been corroborated over time, or newer data lacking observational confirmation?

This raises fundamental questions about how retrieval systems should weight information based on temporal metadata.

### The Eight-Step AI Progression

The author maps a clear evolution:

1. **LLMs answer from training data** - the baseline
2. **RAG appears** - stuffing prompts with text chunks using vector similarity search
3. **GraphRAG emerges** - flexible knowledge representations capturing relationships
4. **Ontology RAG** - structured ontologies for precision and improved recall
5. **Type-specific retrieval analytics** - specialized strategies for temporal, anomalous, or clustered data
6. **Self-describing information stores** - metadata about structure enabling adaptive retrieval
7. **Dynamic retrieval strategies** - LLMs deriving strategies for novel information types
8. **Autonomous learning** - systems that reingest outputs, annotate generative data, and adjust retrieval—the "holy grail"

Steps 3 and 4 barely scratch the surface of existing graph tooling. The opportunity lies in the later stages.

---

## Future Directions

The author and collaborators on the [How AI Is Built podcast](https://www.youtube.com/@howaiisbuilt) believe promised innovations will come—just not as quickly as hype predicts. LLMs achieved maturity incredibly quickly, leaving a void in realizing their potential. Context graphs may fill that void.

Both major AI research figures mentioned have moved from LLMs to "next big thing" ventures designed as long-term research organizations. That next breakthrough likely requires quantum computing at scale—still heavily blended with classical computing. Context graphs may be a critical enabler, but the timeline remains uncertain.

---

## Related Notes

- [Context Graphs: AI's Trillion-Dollar Opportunity](./context-graphs-ais-trillion-dollar-opportunity.md) — Business framing; this post provides technical foundations
- [WTF is a Context Graph?](./wtf-is-a-context-graph.md) — Synthesizes this manifesto with other perspectives; format flexibility is one of several principles
- [How to Build a Context Graph](./how-to-build-a-context-graph.md) — Implementation view; both agree structure emerges from use
- [What the Ontology Debate Gets Wrong](./what-the-ontology-debate-gets-wrong.md) — Kirk Marple on adopting existing ontologies; both agree LLMs change the syntax barrier
- [What Everyone Is Getting Wrong About Context](./what-everyone-is-getting-wrong-about-context.md) — Gil Feig on selection; complements this view that format matters less than retrieval optimization
- [Long Live Systems of Record](./long-live-systems-of-record.md) — The enterprise data architecture that context graphs build on top of
- [Context Rot](./context-rot-how-increasing-input-tokens-impacts-llm-performance.md) — Why structured context may help: shuffled text outperformed coherent text
- [Agent Design Patterns](./agent-design-patterns.md) — Production patterns that would benefit from this manifesto's approach to context retrieval

---

## Open Questions

- How should retrieval systems weight temporal metadata when freshness doesn't equal accuracy?
- Can MCP and A2A avoid the complexity bloat that plagued semantic web interoperability standards?
- What specific graph algorithms (beyond basic traversal) provide the most value when integrated with LLM-based retrieval?
- How do you build systems that can adjust "old" knowledge structures based on newly ingested information without catastrophic forgetting?
- Will quantum computing actually be the limiting factor for the next AI breakthrough, or will architectural innovations on classical hardware suffice?
