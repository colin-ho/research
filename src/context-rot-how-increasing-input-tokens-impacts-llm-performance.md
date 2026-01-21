# Context Rot: How Increasing Input Tokens Impacts LLM Performance

**Created:** 2025-01-20
**Author:** Kelly Hong, Anton Troynikov, Jeff Huber (Chroma)
**Publication Date:** July 14, 2025
**URL:** https://research.trychroma.com/context-rot
**Raw Content:** [raw/context-rot-how-increasing-input-tokens-impacts-llm-performance.txt](raw/context-rot-how-increasing-input-tokens-impacts-llm-performance.txt)
**Reading Time:** ~15 minutes
**Difficulty Level:** intermediate
**Tags:** context-windows, llm-evaluation, benchmarks, retrieval, attention-mechanisms, context-engineering

---

## Core Takeaway

LLM retrieval accuracy degrades as context length increases—even for simple tasks. Counterintuitively, shuffled text outperforms logically organized text. Bigger context windows don't guarantee better results; context curation matters more than capacity.

---

## Summary

[Chroma](https://research.trychroma.com/context-rot) tested 18 models (GPT-4.1, Claude 4, Gemini 2.5, Qwen3) across ~200k runs. Performance drops with longer inputs. Lower semantic similarity between query and target accelerates the decline. Different model families fail differently under pressure. The surprising finding: scrambling sentence order improves retrieval accuracy over coherent text.

---

## Key Points

### Length Degrades Performance

Retrieval accuracy drops as input grows, even for basic "find this fact" tasks. When query and answer don't share keywords, degradation accelerates.

### Model-Specific Failure Modes

- **Claude**: Conservative—abstains rather than hallucinating
- **GPT**: Confident hallucinations, often incorporating distractors
- **Gemini**: Random word generation at 500-750 word thresholds
- **Qwen**: Non-attempts (~4% rate), random output around 5k words

### Shuffled Text Beats Coherent Text

Randomly shuffling sentences (same content, broken flow) improved retrieval accuracy. Coherent text appears to disrupt attention patterns. Implications for RAG: naive document concatenation may not be optimal.

### Focused Context Wins

Models with only relevant context outperformed those with complete history. Gap widened for newer Claude models. Less is more.

### Basic Copy Tasks Fail

Models couldn't reliably copy repeated text at length. Failure modes: early stopping, position errors, hallucinated content, task refusal.

---

## Future Directions

1. **Mechanistic interpretability**: Why does structure hurt retrieval?
2. **Systematic context engineering**: Move beyond ad-hoc prompt tuning
3. **Real-world validation**: These were simple tasks; production is harder

[Code and data available](https://github.com/chroma-core/context-rot).

---

## Related Notes

- [AgentFold: Long-Horizon Web Agents with Proactive Context Management](./agentfold-long-horizon-web-agents-proactive-context-management.md) — words:0.29, related:0.25 (score: 0.19)
- [Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models](./agentic-context-engineering.md) — words:0.29, related:0.24 (score: 0.19)
- [Sleep-time Compute: Beyond Inference Scaling at Test-time](./sleep-time-compute-beyond-inference-scaling-at-test-time.md) — words:0.26, related:0.11 (score: 0.16)
- [Don't Build Multi-Agents](./dont-build-multi-agents.md) — words:0.21, related:0.18 (score: 0.14)
- [Recursive Language Models](./recursive-language-models.md) — words:0.20, concept:0.06, related:0.11 (score: 0.14)
- [The Context Graph Manifesto](./the-context-graph-manifesto.md) — words:0.20 (score: 0.12)
- [Executable Code Actions Elicit Better LLM Agents](./executable-code-actions-elicit-better-llm-agents.md) — words:0.17, related:0.18 (score: 0.12)
- [Agent Design Patterns](./agent-design-patterns.md) — words:0.15, concept:0.06, related:0.05 (score: 0.10)
- [Long Live Systems of Record](./long-live-systems-of-record.md) — related:0.18 (score: 0.09)
---

## Open Questions

- What attention patterns explain the shuffled-text advantage?
- Can context organization be systematically optimized?
- How does this affect multi-hop reasoning where structure matters?
