# Context Rot: How Increasing Input Tokens Impacts LLM Performance

**Created:** 2025-01-20
**Author:** Kelly Hong, Anton Troynikov, Jeff Huber (Chroma)
**Publication Date:** July 14, 2025
**URL:** https://research.trychroma.com/context-rot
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

- [Recursive Language Models](./recursive-language-models.md) — Proposes inference-time decomposition as a solution to the context rot problem documented here
- [Agent Design Patterns](./agent-design-patterns.md) — Cites this research directly; context rot motivates several production patterns like offloading and sub-agent isolation
- [Don't Build Multi-Agents](./dont-build-multi-agents.md) — Both papers inform why context curation matters more than context capacity
- [Context Graphs: AI's Trillion-Dollar Opportunity](./context-graphs-ais-trillion-dollar-opportunity.md) — Motivates storing decision traces externally rather than keeping in degrading agent context
- [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md) — Directly addresses context saturation through learned multi-scale folding operations
- [Agentic Context Engineering](./agentic-context-engineering.md) — Identifies "context collapse" as related failure mode when LLMs rewrite their own prompts
- [Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md) — Preprocessing context before queries may reduce effective context length at test time
- [Learning the Bitter Lesson](./learning-the-bitter-lesson.md) — Context rot provides empirical foundation for why current scaffolding patterns exist
- [CodeAct](./executable-code-actions-elicit-better-llm-agents.md) — Multi-turn self-debugging trades context growth for error recovery; shows the tradeoff

---

## Open Questions

- What attention patterns explain the shuffled-text advantage?
- Can context organization be systematically optimized?
- How does this affect multi-hop reasoning where structure matters?
