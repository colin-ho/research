# Executable Code Actions Elicit Better LLM Agents

**Created:** 2026-01-20
**Author:** Xingyao Wang, Yangyi Chen, Lifan Yuan, Yizhe Zhang, Yunzhu Li, Hao Peng, Heng Ji
**Publication Date:** February 2024 (ICML 2024)
**URL:** https://arxiv.org/abs/2402.01030
**Reading Time:** 25 minutes
**Difficulty Level:** intermediate
**Tags:** agents, code-generation, tool-use, LLM, benchmarks, python, action-space

---

## Core Takeaway

LLM agents perform significantly better when they express actions as executable Python code rather than JSON or text formats. Code provides control flow (loops, conditionals), variable reuse, and access to the entire Python ecosystem—capabilities that structured formats lack. [CodeAct](https://github.com/xingyaoww/code-act) achieves up to 20% higher success rates on complex multi-tool tasks because agents can dynamically revise actions based on execution feedback, effectively self-debugging in ways that static action formats cannot support.

---

## Summary

The paper introduces CodeAct, a framework that unifies LLM agent actions into executable Python code integrated with a live interpreter. Instead of generating JSON blobs or formatted text that gets parsed into tool calls, agents write actual Python that runs immediately, observes results, and iterates. This approach leverages the extensive code knowledge LLMs already possess from pretraining while enabling dynamic adjustment based on execution feedback.

Testing 17 LLMs across API-Bank (atomic tasks) and a new M3ToolEval benchmark (82 complex multi-tool instances), CodeAct consistently outperformed alternatives—particularly on tasks requiring tool composition. The authors also released [CodeActInstruct](https://huggingface.co/datasets/xingyaoww/code-act), a 7k-example dataset of multi-turn interactions emphasizing self-correction trajectories, and fine-tuned [CodeActAgent](https://huggingface.co/xingyaoww/CodeActAgent-Mistral-7b-v0.1) models that generalize to out-of-domain agent tasks without sacrificing general capabilities.

---

## Key Points

### Code as a Superior Action Medium

The fundamental insight is that code offers structural advantages unavailable in JSON or text formats. Code supports control flow (if-statements, for-loops), intermediate variable storage for reuse, and native composition of multiple operations in a single action. When an agent needs to process a list of items, filter results, or chain tool outputs, these operations express naturally in code but require awkward workarounds in structured formats.

Beyond expressiveness, code integrates directly with the Python ecosystem. Rather than defining narrow tool schemas, agents can import pandas, scikit-learn, or any library to accomplish tasks. The paper demonstrates an agent autonomously training ML models by importing relevant packages—no explicit tool definitions required.

### Multi-Turn Self-Debugging

CodeAct's integration with a Python interpreter creates a feedback loop where agents observe execution results (including errors) and revise their approach. The [CodeActInstruct dataset](https://huggingface.co/datasets/xingyaoww/code-act) specifically emphasizes trajectories where models "initially encounter errors but rectify these inaccuracies in later interactions." This self-debugging capability distinguishes CodeAct from static action generation, where errors typically require human intervention or complete restarts.

The architecture runs containerized Jupyter servers per session, providing sandboxed execution while maintaining state across turns. Agents can reference previous results, build on partial solutions, and iteratively refine their approach based on concrete feedback rather than abstract reasoning.

### Benchmark Results

On [API-Bank](https://github.com/AlibabaResearch/DAMO-ConvAI/tree/main/api-bank) (atomic single-tool tasks), CodeAct achieved comparable or superior performance across most models tested. The advantages become pronounced on M3ToolEval, a new benchmark with 82 human-curated instances requiring multiple tool compositions:

- GPT-4-1106-preview achieved 74.4% success with CodeAct vs. 53.7% with text format
- CodeAct reduced required interaction turns by up to 30%
- Open-source models showed the most improvement over baseline formats

The evaluation covered 17 LLMs including GPT-4, Claude, and various open-source models, establishing CodeAct's benefits across model scales and families.

### Training Data and Model Release

CodeActInstruct contains 7,139 multi-turn interaction trajectories across diverse domains: information seeking (HotpotQA), software usage (MATH, APPS), external memory operations (SQL and Pandas on tables), and robot planning (ALFWorld). The dataset emphasizes error recovery, training models to handle and correct failures rather than only successful paths.

[CodeActAgent-Mistral-7b-v0.1](https://huggingface.co/xingyaoww/CodeActAgent-Mistral-7b-v0.1) (recommended, 32k context) and CodeActAgent-Llama-2-7b (4k context) demonstrate that small models can acquire strong agent capabilities through targeted fine-tuning. Notably, the models generalize to text-based action formats despite CodeAct-only training, and maintain or improve performance on standard benchmarks (MMLU, HumanEval, GSM8K).

---

## Future Directions

The authors suggest iterative bootstrapping where agents learn from extensive environmental interactions, potentially enabling applications in theorem proving and drug discovery. The core idea—code as action—has since influenced production agent systems and suggests a path toward more capable autonomous agents.

The safety implications of code-executing agents require attention. The paper acknowledges that "such an agent may potentially break free of the sandbox restriction and cause harm through cyber-attack," necessitating enhanced containment mechanisms as these systems become more autonomous.

---

## Related Notes

- [Agent Design Patterns](./agent-design-patterns.md) — Cites CodeAct directly for multi-layer action space pattern; code-based actions explain why production agents use few tools
- [Recursive Language Models](./recursive-language-models.md) — Both use code/REPL as the interface for agent actions; RLMs extend this to context decomposition
- [Learning the Bitter Lesson](./learning-the-bitter-lesson.md) — CodeAct exemplifies the bitter lesson: leveraging models' existing code knowledge rather than hand-crafting tool schemas
- [The Bitter Lesson](./the-bitter-lesson.md) — Foundational thesis that CodeAct instantiates: general methods (code) beat hand-crafted schemas
- [Don't Build Multi-Agents](./dont-build-multi-agents.md) — CodeAct's self-debugging loop maintains decision continuity, supporting single-threaded agent designs
- [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md) — Both address long-horizon agent execution; CodeAct through self-debugging, AgentFold through context management
- [Context Rot](./context-rot-how-increasing-input-tokens-impacts-llm-performance.md) — Multi-turn self-debugging adds context but enables recovery; shows tradeoff between context growth and error correction

---

## Open Questions

- How do CodeAct agents perform on tasks requiring interaction with external services that have rate limits or cost constraints?
- Can the self-debugging approach scale to longer-horizon tasks where error cascades become more complex?
- What sandboxing strategies effectively contain code-executing agents while preserving their utility?
- How does CodeAct performance change with models specifically trained for code (e.g., CodeLlama, DeepSeek-Coder)?
