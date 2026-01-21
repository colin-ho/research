# Recursive Language Models

**Created:** 2026-01-20
**Authors:** [Alex L. Zhang](https://twitter.com/a1zhang), [Omar Khattab](https://arxiv.org/abs/2004.12832) (MIT CSAIL)
**Publication Date:** October 15, 2025
**URL:** https://alexzhang13.github.io/blog/2025/rlm/
**Raw Content:** [raw/recursive-language-models.txt](raw/recursive-language-models.txt)
**Paper:** https://arxiv.org/abs/2512.24601v1
**Code:** https://github.com/alexzhang13/rlm | [minimal implementation](https://github.com/alexzhang13/rlm-minimal)
**Reading Time:** ~15 minutes
**Difficulty Level:** intermediate
**Tags:** long-context, inference-scaling, recursive-reasoning, context-management, LLM-architecture

---

## Core Takeaway

RLMs sidestep context rot by never exposing full context to any single call. The root LM receives only the query and interacts with context through a Python REPL—peek, grep, partition, recursive sub-queries. GPT-5-mini + RLM outperformed GPT-5 by 34 points on long-context benchmarks at similar cost. Intelligent context decomposition at inference time may be more tractable than architectural changes for handling massive contexts.

---

## Summary

Core insight: treat context as manipulable object, not fixed input. Context is pre-loaded as a REPL variable; the model decides how to decompose and interact—peeking, grepping, partitioning for parallel processing, launching recursive sub-queries. Unlike ReAct (task decomposition), RLMs allow autonomous *context* decomposition.

Results: On [OOLONG](https://arxiv.org/abs/2512.24601v1) (132k tokens), RLM(GPT-5-mini) achieved 114% improvement over GPT-5. On [BrowseComp-Plus](https://arxiv.org/abs/2508.06600), RLM(GPT-5) maintained perfect performance at 1,000 documents (10M+ tokens) without degradation—outperforming ReAct + retrieval on multi-hop queries.

---

## Worked Example: Large Codebase Search

Query: "What authentication methods does this codebase support?" across 500 files (~2M tokens).

**Traditional:** Concatenate all + query → context rot degrades performance.

**RLM:** Model receives only query + REPL access to files as `context`.

**Step 1:** Root LM gets query (no full context)
```
You have access to `context` containing 500 source files.
Query: "What authentication methods does this codebase support?"
```

**Step 2:** Model greps for relevant files
```python
results = context.grep(r"auth|login|oauth|jwt|session")
print(results[:5000])  # peek at matches
```
Hits in `auth/`, `middleware/`, `config/`.

**Step 3:** Model partitions and launches recursive sub-queries
```python
auth_files = context.filter(path_contains="auth/")
middleware_files = context.filter(path_contains="middleware/")

answer1 = rlm_query(auth_files, "List all authentication methods implemented here")
answer2 = rlm_query(middleware_files, "What auth checks happen in middleware?")
```

**Step 4:** Root LM synthesizes: "JWT tokens, OAuth2 (Google, GitHub), session-based auth. Middleware validates JWT on API routes, checks session cookies on web routes."

No single call saw 2M tokens. Root: ~1k tokens. Sub-calls: ~50k each. Model autonomously decided decomposition strategy.

---

## Key Points

### Context as Programmable Object

Traditional: entire context concatenated with query, processed in one forward pass. RLM: context stored as REPL variable, model writes code to interact—sampling, regex search, spawning recursive calls. Model has agency over how it consumes information.

### Emergent Decomposition Strategies

Without explicit training, RLMs develop sophisticated strategies:
- **Peeking**: sample initial sections to understand structure
- **Grepping**: regex to narrow search space
- **Partition + Map**: chunk context, run recursive calls in parallel (MapReduce-style)
- **Summarization**: extract key info for outer-level decisions
- **Programmatic processing**: direct code execution for counting/filtering

### Sidestepping Context Rot

[Context rot](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents): performance degrades with length even within stated windows. RLMs sidestep rather than solve—no single call sees full context. Inference-time solution, works with existing models unmodified.

### Benchmark Performance

RLMs as legitimate inference-time scaling axis:
- [OOLONG](https://arxiv.org/abs/2512.24601v1) (132k tokens): RLM(GPT-5-mini) beat GPT-5 by 34+ points (114% improvement), similar cost
- [BrowseComp-Plus](https://arxiv.org/abs/2508.06600) (10M+ tokens): perfect performance at 1,000 docs, baselines degraded
- Also evaluated on [RULER](https://arxiv.org/abs/2404.06654) (needle-in-haystack) and [LoCoDiff](https://abanteai.github.io/LoCoDiff-bench/) (git diff tracking)

How you process context may matter as much as how much fits.

### Distinction from Related Work

RLMs: autonomous *context* decomposition (how to consume information)

Related approaches:
- [MemGPT](https://memgpt.ai/): LM manages context within single window
- MemWalker: tree-structured context summarization
- [ROMA](https://github.com/sentient-agi/ROMA): problem-decomposing multi-agent
- [RSA](https://rsa-llm.github.io/): output aggregation, not context decomposition

---

## Future Directions

1. **Explicit training for recursive reasoning**—current results use off-the-shelf models
2. **Inference-time scaling**—new axis complementary to CoT, best-of-n, [DeepResearch](https://openai.com/index/introducing-deep-research/)
3. **Systems optimization**—current implementation lacks speed/async optimization, no strong cost/runtime guarantees
4. **Deeper recursion**—experiments use depth 1, could go deeper for larger contexts
5. **Standardization**—similar to CoT/ReAct becoming fixed formats

---

## Related Notes

- [AgentFold: Long-Horizon Web Agents with Proactive Context Management](./agentfold-long-horizon-web-agents-proactive-context-management.md) — words:0.27, related:0.18 (score: 0.17)
- [Context Rot: How Increasing Input Tokens Impacts LLM Performance](./context-rot-how-increasing-input-tokens-impacts-llm-performance.md) — words:0.20, concept:0.06, related:0.11 (score: 0.14)
- [Sleep-time Compute: Beyond Inference Scaling at Test-time](./sleep-time-compute-beyond-inference-scaling-at-test-time.md) — words:0.21 (score: 0.14)
- [Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models](./agentic-context-engineering.md) — words:0.21, related:0.11 (score: 0.13)
- [Don't Build Multi-Agents](./dont-build-multi-agents.md) — words:0.15, related:0.05 (score: 0.10)
- [Agent Design Patterns](./agent-design-patterns.md) — concept:0.06, related:0.11 (score: 0.09)
- [Executable Code Actions Elicit Better LLM Agents](./executable-code-actions-elicit-better-llm-agents.md) — related:0.05 (score: 0.08)
- [Context Graphs: AI's Trillion-Dollar Opportunity](./context-graphs-ais-trillion-dollar-opportunity.md) — related:0.05 (score: 0.07)
---

## Open Questions

- How much improvement from models trained specifically for recursive decomposition?
- Optimal recursive depth for different task types?
- RLMs vs architectural solutions (ring attention, hierarchical transformers) as windows grow?
- Efficiency gains from systems optimization (async, caching, parallelization)?
- Can RLM strategies be distilled back into base model?
- Generalization to multimodal contexts?
