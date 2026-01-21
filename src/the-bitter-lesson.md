# The Bitter Lesson

**Created:** 2026-01-20
**Author:** Rich Sutton
**Publication Date:** March 13, 2019
**URL:** http://www.incompleteideas.net/IncIdeas/BitterLesson.html
**Reading Time:** 5 minutes
**Difficulty Level:** intermediate
**Tags:** AI research, scaling, search, learning, computation, Moore's law, meta-methods

---

## Core Takeaway

70 years of AI research: general methods that scale with computation (search and learning) beat hand-crafted domain knowledge. Moore's law makes compute exponentially cheaper; hand-crafted knowledge creates complexity that inhibits scaling. Build meta-methods that *discover* solutions rather than encoding human discoveries directly.

---

## Summary

AI's biggest lesson is psychologically difficult: methods leveraging raw computation beat methods encoding human expertise. Chess, Go, speech, vision—same pattern. Researchers invest years building systems capturing human understanding, then simpler approaches leveraging computation surpass them.

The lesson is "bitter" because it invalidates intellectually satisfying work. Building human knowledge into systems produces short-term gains but creates complexity preventing scaling. When compute becomes cheap enough (it always does), general methods dominate. Stop encoding what we've discovered; build systems that can discover like we can.

---

## Key Points

### General Methods That Scale With Computation Win

Most AI research assumes fixed computational budgets, making human knowledge the only lever. But Moore's law guarantees exponentially cheaper compute over slightly longer timescales than typical research projects. Search and learning have asymptotic advantage knowledge-based approaches can't match.

### The Pattern Repeats Across Domains

- **Chess (1997):** Deep Blue won through massive search, not chess knowledge. Knowledge-based researchers dismissed it as "brute force"—but it won.
- **Go (2016):** Initial efforts encoded human Go intuition. AlphaGo's success came from search + self-play, rendering that work "irrelevant, or worse."
- **Speech (1970s+):** DARPA pitted knowledge-based systems against statistical HMMs. Statistics won. Deep learning extended the trend.
- **Vision:** Edge detection, SIFT features—all discarded for CNNs encoding minimal priors, letting learning do the rest.

### Why Knowledge-Based Approaches Are Seductive But Counterproductive

Building in human knowledge helps short-term and feels satisfying. Researchers want systems working "the way they think their own minds work." But knowledge-based methods complicate architectures, making them less suited for computation leverage. Time encoding knowledge = time not spent on scalable methods.

### The Two Scalable Meta-Methods

Search and learning scale arbitrarily with compute. They're general-purpose methods for *finding* solutions rather than *containing* solutions. Self-play learning exemplifies how compute improves performance without requiring human domain insight.

### Build Discovery Processes, Not Discoveries

Stop trying to find "simple ways to think about" complex domains. World's complexity is endless; can't capture in hand-engineered representations. Build meta-methods that find and capture arbitrary complexity through search and learning. "We want AI agents that can discover like we can, not which contain what we have discovered."

---

## Future Directions

The field hasn't fully internalized this lesson—"we are continuing to make the same kind of mistakes." Natural extension: skepticism toward domain-specific engineering, confidence that scaling general methods will yield breakthroughs. Resisting the temptation to encode knowledge requires understanding why that temptation is so appealing.

---

## Related Notes

- [Learning the Bitter Lesson](./learning-the-bitter-lesson.md) — Applies this essay's thesis to AI engineering practices, showing how LLM scaffolding follows the same pattern
- [Agent Design Patterns](./agent-design-patterns.md) — Explicitly references the bitter lesson as context for why current hand-crafted patterns may become obsolete
- [Recursive Language Models](./recursive-language-models.md) — Exemplifies the bitter lesson: letting models discover context strategies vs hand-crafting retrieval
- [AgentFold](./agentfold-long-horizon-web-agents-proactive-context-management.md) — Models learn folding policies rather than following hand-coded summarization rules
- [Sleep-time Compute](./sleep-time-compute-beyond-inference-scaling-at-test-time.md) — Another inference-time scaling axis complementing search and learning

---

## Open Questions

- Are there domains where the bitter lesson doesn't apply?
- What's the right amount of inductive bias—is some structure always necessary?
- How does this apply to sample efficiency when data is limited?
- Does it extend to reasoning and planning, or do these require more structure?
- What happens when computational scaling hits physical limits?
