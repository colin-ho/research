# Sleep-time Compute: Beyond Inference Scaling at Test-time

**Created:** 2026-01-20
**Author:** Kevin Lin, Charlie Snell, Yu Wang, Charles Packer, Sarah Wooders, Ion Stoica, Joseph E. Gonzalez (Letta, UC Berkeley)
**Publication Date:** April 2025
**URL:** https://arxiv.org/html/2504.13171v1
**Reading Time:** 25 minutes
**Difficulty Level:** advanced
**Tags:** inference-scaling, test-time-compute, context-processing, LLM-optimization, reasoning, amortization

---

## Core Takeaway

LLMs can preprocess available context *before* user queries arrive—during "sleep-time"—to dramatically reduce the compute needed at inference. This approach shifts work from expensive synchronous test-time to cheaper asynchronous preprocessing, achieving ~5× reduction in test-time compute for equivalent accuracy on math reasoning tasks. When multiple queries share context, amortization compounds savings to 2.5× per query. The key insight: effectiveness correlates with query predictability—the more anticipatable the questions, the more sleep-time preprocessing helps.

---

## Summary

The paper introduces a two-phase decomposition of LLM interactions. In the sleep-time phase, models process available context (documents, codebases, conversation history) before any query arrives, generating enriched context representations that draw inferences and anticipate likely questions. In the test-time phase, models answer actual user queries using this preprocessed context rather than raw input.

On mathematical reasoning benchmarks (GSM-Symbolic and AIME), sleep-time compute shifts the Pareto frontier, enabling equivalent accuracy with ~5× less test-time compute. Scaling sleep-time compute increases accuracy by up to 13-18% on these tasks. The approach also enables amortization: when 10 queries share the same preprocessed context, average cost per query drops by 2.5×. The authors validate on software engineering tasks as well, showing sleep-time compute helps agents explore related PRs and repository structure before tackling feature implementation.

---

## Key Points

### Two-Phase Compute Decomposition

The core architectural insight is separating *when* compute happens. Traditional LLM inference processes context and query together synchronously. Sleep-time compute recognizes that context often arrives before queries—documents uploaded to a chatbot, codebases indexed by an agent, or conversation history that accumulates. By processing this context asynchronously during "sleep," models can front-load reasoning work. The implementation uses function-calling (`rethink_memory`, `finish_rethinking`) to let models generate enriched context representations with pre-drawn inferences.

### Pareto Frontier Improvements

Sleep-time compute doesn't just save compute—it achieves accuracy levels unreachable by test-time scaling alone within practical budgets. On [Stateful GSM-Symbolic](https://arxiv.org/html/2504.13171v1), the approach reduces test-time compute needed for equivalent accuracy by approximately 5×. On [Stateful AIME](https://arxiv.org/html/2504.13171v1), similar improvements hold. Scaling sleep-time compute (through parallel generations or increased reasoning effort) yields up to 13% accuracy gains on GSM-Symbolic and 18% on AIME. Importantly, sleep-time compute consistently outperforms pass@k parallel scaling at equivalent test-time budgets.

### Query Predictability as Key Determinant

The effectiveness of sleep-time compute correlates strongly with how predictable queries are from context. When evaluating contexts where questions are easily anticipated from the setup, sleep-time compute shows large gains. When queries are unpredictable or require information not inferable from context, the approach offers less benefit. This suggests sleep-time compute is most valuable for structured domains (math problems, code repositories with clear tasks) rather than open-ended conversations.

### Multi-Query Amortization

When multiple queries share preprocessed context, the sleep-time investment amortizes across all queries. With 10 queries per context on Multi-Query GSM-Symbolic, average compute per query drops by 2.5×. This maps naturally to real-world patterns: documents analyzed by many users, codebases queried repeatedly, or knowledge bases supporting diverse questions. The amortization compounds with the base efficiency gains.

### Software Engineering Validation

The [SWE-Features benchmark](https://github.com/letta-ai/sleep-time-compute) tests sleep-time compute on multi-file repository edits. Agents use sleep-time to explore related pull requests and repository structure before tackling feature implementation. At low compute budgets, sleep-time compute improves performance by ~1.5×. However, at high budgets, standard test-time scaling catches up—suggesting sleep-time compute's advantage is most pronounced under resource constraints.

---

## Future Directions

The authors note several open directions: optimal allocation of compute between sleep-time and test-time for mixed predictability scenarios remains unsolved. The current two-phase model may be too simple for real workflows with multi-turn interactions and evolving context. The approach currently operates in natural language token space rather than updating model parameters—connecting to representation learning or synthetic data generation for pretraining could unlock further gains. Code and datasets are available at [letta-ai/sleep-time-compute](https://github.com/letta-ai/sleep-time-compute).

---

## Related Notes

- [Context Rot](./context-rot-how-increasing-input-tokens-impacts-llm-performance.md) — Sleep-time preprocessing may reduce effective context length at test time, mitigating rot
- [Recursive Language Models](./recursive-language-models.md) — Both are inference-time scaling axes; RLMs decompose context at query time, sleep-time preprocesses beforehand
- [Agent Design Patterns](./agent-design-patterns.md) — Sleep-time compute complements production patterns; agents could preprocess before user sessions
- [The Bitter Lesson](./the-bitter-lesson.md) — Another instance of computation beating hand-crafted solutions: let models preprocess rather than engineer retrieval
- [Learning the Bitter Lesson](./learning-the-bitter-lesson.md) — Sleep-time preprocessing may reduce need for hand-crafted retrieval pipelines
- [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md) — Complementary timing: sleep-time preprocesses before queries, AgentFold manages runtime context
- [Agentic Context Engineering](./agentic-context-engineering.md) — Both amortize work across queries; sleep-time preprocesses, ACE accumulates insights
- [How to Build a Context Graph](./how-to-build-a-context-graph.md) — Sleep-time could contribute to world models through preprocessing inference

---

## Open Questions

- How should compute be allocated between sleep and test phases when query predictability is uncertain or mixed?
- Can sleep-time preprocessing extend beyond context-query decomposition to multi-turn dialogue or streaming interactions?
- What's the relationship between sleep-time compute and techniques like retrieval augmentation or learned context compression?
- Could sleep-time insights be distilled back into model parameters rather than kept as token-space context?
