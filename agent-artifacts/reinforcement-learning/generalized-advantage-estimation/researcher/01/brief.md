# researcher brief: reinforcement-learning/generalized-advantage-estimation (01)

Inputs:
- `editorial-direction.md`: standing directions for this lesson
- `commission.md`: the topic, the one idea, the case, and the boundaries
- `writing-coach/01/voice-guide.md`: the pinned series voice
Output: `researcher/01/evidence.md`

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

The lesson cites little; find only what the page will use, with section, equation or line anchors opened and read:
- Schulman, Moritz, Levine, Jordan, Abbeel, "High-Dimensional Continuous Control Using Generalized Advantage Estimation" (arXiv 1506.02438): the definition of GAE, the telescoping identity, the γ-just bias statement, and what the paper says λ trades.
- Sutton and Barto, 2nd ed., chapter 12: the λ-return's definition and the n-step weights; the section numbers and equation numbers.
- Current reference code that computes GAE backwards, at a pinned version: CleanRL `ppo.py` and Stable-Baselines3 `RolloutBuffer.compute_returns_and_advantage`, with how each treats termination and truncation (file, function, version or commit). Say plainly if either mishandles truncation, and how.
- One empirical source on what λ values practice uses, if a primary one exists (for example Andrychowicz et al. 2021, "What Matters in On-Policy Reinforcement Learning?"), with the exact finding and its location.
`nb history --show reinforcement-learning/<slug>` may be used for the six lessons named in the commission, only to record exact symbols and numbers this lesson should match (e.g. the hallway's values, the critic-off-by-50 result).
