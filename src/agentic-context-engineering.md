# Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models

**Created:** 2026-01-20
**Authors:** Qizheng Zhang, Changran Hu, Shubhangi Upasani, Boyuan Ma, Fenglu Hong, Vamsidhar Kamanuru, Jay Rainton, Chen Wu, Mengmeng Ji, Hanchen Li, Urmish Thakker, James Zou, Kunle Olukotun (Stanford, SambaNova, UC Berkeley)
**Publication Date:** October 2025
**URL:** https://arxiv.org/html/2510.04618v1
**Reading Time:** 25 minutes
**Difficulty Level:** advanced
**Tags:** context engineering, LLM agents, prompt optimization, self-improvement, meta-learning

---

## Core Takeaway

Existing methods for automatically optimizing LLM prompts suffer from "brevity bias" (collapsing to generic short instructions) and "context collapse" (degradation when LLMs rewrite their own contexts). ACE (Agentic Context Engineering) solves this by treating contexts as evolving playbooks: instead of full rewrites, a three-component system (Generator, Reflector, Curator) produces incremental delta updates that merge deterministically into existing context. This achieves +10.6% on agent benchmarks and +8.6% on financial reasoning while cutting adaptation latency by 87%—showing that structured context evolution beats monolithic prompt rewriting for building self-improving agents.

---

## Summary

The paper identifies a fundamental tension in automated prompt optimization: LLMs asked to rewrite their own prompts tend to compress them, losing domain-specific knowledge and degrading performance over iterations. This "context collapse" problem has plagued approaches like [Reflexion](https://arxiv.org/abs/2303.11366) and genetic prompt evolution methods.

ACE introduces a modular architecture that separates concerns: a Generator produces reasoning traces revealing what works and what fails, a Reflector extracts concrete insights through iterative critique and refinement, and a Curator synthesizes these into itemized delta entries that get merged deterministically—not rewritten—into the existing context. The bullet-point structure enables fine-grained retrieval and semantic deduplication ("grow-and-refine"), preventing both bloat and loss of critical details. On AppWorld (a complex agent benchmark), ACE matches GPT-4.1-based systems while using smaller models like DeepSeek-V3.1, and achieves 14.8% improvement even without ground-truth labels in self-supervised settings.

---

## Key Points

### Brevity Bias and Context Collapse Are Real Failure Modes

When LLMs optimize their own prompts, two pathologies emerge. Brevity bias causes optimization to converge on generic instructions that omit domain-specific knowledge—the model prefers short, "clean" prompts over detailed ones. Context collapse occurs during iterative rewriting: each pass compresses the context further, losing information until performance degrades below baseline. The paper provides empirical evidence that monolithic LLM rewrites are fundamentally unsuited for context evolution, motivating the delta-update approach.

### Three-Component Architecture Separates Concerns

The Generator produces reasoning trajectories (both successes and failures) that reveal effective strategies and failure modes. The Reflector performs iterative critique-and-refine on these trajectories, extracting concrete, actionable insights rather than vague summaries. The Curator then converts insights into itemized bullet entries and merges them deterministically into the existing context using semantic similarity—adding new entries, strengthening existing ones, or deduplicating redundant content. This separation prevents any single component from collapsing the full context.

### Delta Updates Beat Full Rewrites

Rather than asking an LLM to rewrite the entire prompt, ACE appends structured deltas. The itemized bullet format enables efficient retrieval (relevant bullets can be surfaced per-task), deterministic merging (avoiding the stochastic degradation of LLM rewrites), and fine-grained control over context growth. A "grow-and-refine" mechanism balances expansion against redundancy through semantic deduplication—similar entries get consolidated rather than duplicated.

### Strong Results Across Agent and Domain-Specific Tasks

On AppWorld (an agent benchmark requiring multi-step API interactions), ACE achieves 76.2% task-goal completion in offline adaptation (+12.5 vs baseline) and matches the GPT-4.1-based IBM-CUGA system despite using DeepSeek-V3.1. On financial reasoning (FiNER entity recognition, formula application), it achieves +7.6% and +18.0% improvements respectively. The self-supervised setting (no ground-truth labels, just execution feedback) still yields 14.8% gains, demonstrating the approach works without expensive annotation.

### Efficiency Gains Are Substantial

ACE reduces adaptation latency by 82.3% versus [GEPA](https://arxiv.org/abs/2410.10001) in offline settings and 91.5% versus Dynamic Cheatsheet in online settings. It requires 75.1% fewer rollouts and 83.6% fewer tokens. The paper notes that longer contexts don't proportionally increase inference costs due to KV cache reuse and modern serving optimizations—making context-based adaptation cheaper than it appears.

### Reflector Quality Is the Key Dependency

The framework's effectiveness depends on the model's ability to extract meaningful insights from trajectories. If tasks have no extractable patterns or the model can't identify them, ACE provides limited benefit. The paper also notes ACE is less beneficial for tasks requiring concise instructions (like HotPotQA) versus domain-intensive applications requiring accumulated knowledge.

---

## Future Directions

The paper identifies several open problems: online and continuous learning for handling distribution shifts over time, selective unlearning mechanisms that respect privacy constraints (citing GDPR Article 17 and CCPA §1798.105), and integration with emerging long-context model capabilities. The continuous learning angle is particularly interesting—ACE provides a cheaper alternative to weight updates for adapting to new data, potentially enabling privacy-compliant "forgetting" by editing context rather than retraining.

---

## Related Notes

- [Context Rot](./context-rot-how-increasing-input-tokens-impacts-llm-performance.md) — ACE's "context collapse" is related; both show LLM performance degrades with poorly managed context
- [Learning the Bitter Lesson](./learning-the-bitter-lesson.md) — ACE enables models to improve their own prompts, another step toward self-improving systems
- [The Bitter Lesson](./the-bitter-lesson.md) — ACE shows models can learn context management rather than requiring hand-crafted prompts
- [Agent Design Patterns](./agent-design-patterns.md) — ACE offers dynamic alternative to static patterns; contexts evolve rather than being hand-crafted
- [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md) — Both address context evolution; AgentFold compresses interaction history, ACE accumulates insights
- [Context Graphs: AI's Trillion-Dollar Opportunity](./context-graphs-ais-trillion-dollar-opportunity.md) — ACE's itemized deltas are a form of structured decision capture at the prompt level
- [Recursive Language Models](./recursive-language-models.md) — Both are inference-time context strategies; RLMs decompose, ACE evolves across runs
- [Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md) — Both improve efficiency; sleep-time preprocesses, ACE accumulates reusable insights
- [Don't Build Multi-Agents](./dont-build-multi-agents.md) — ACE operates on single-agent context; multi-agent would need coordinated evolution

---

## Open Questions

- How does ACE perform when the Reflector model differs from the Generator model (e.g., smaller reflection model)?
- What's the ceiling on context length before retrieval/deduplication becomes the bottleneck?
- Can the delta-update approach be combined with retrieval-augmented generation for truly unbounded context evolution?
- How do the accumulated contexts transfer across related but distinct tasks?
