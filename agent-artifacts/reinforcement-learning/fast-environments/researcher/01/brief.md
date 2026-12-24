# researcher brief: reinforcement-learning/fast-environments (01)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/editorial-direction.md — the layered direction for this lesson
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/commission.md — topic, idea, boundaries
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/researcher/01/evidence.md

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

This lesson cites little; ask for only what the page will use. Needed:
1. Gymnasium 1.x vector API as of today: SyncVectorEnv and AsyncVectorEnv step implementation (what loops in Python, what crosses process boundaries, shared memory option), autoreset modes (NEXT_STEP, SAME_STEP, DISABLED) and the default. Cite the source file / doc section at the current release version, with the version number.
2. Gymnasium's guidance on writing a natively vectorized environment (VectorEnv subclass) — the doc page and what it requires (batched spaces, autoreset handling, metadata).
3. One citable source for the per-call overhead argument, if one exists (e.g. PufferLib docs/blog on environment speed, or the Gymnasium/EnvPool/Sample Factory papers reporting steps per second for Python vs. vectorized envs). EnvPool's paper reports throughput numbers; record the passage, hardware, and what was compared. Note which claims were GPU/many-core measurements (mention-only per commission).
4. Pointers for the Go deeper band: one or two papers or docs worth reading, with which section and why.
5. Anything that breaks the commission's angle (e.g. evidence that for small envs SyncVectorEnv overhead is dominated by something other than Python call cost, or that AsyncVectorEnv is faster than batched NumPy at some size).

Use nb history only to check what earlier lessons (vector-environments-and-autoreset in particular) already established. Load .agents/skills/nb-researcher/SKILL.md and follow it.
