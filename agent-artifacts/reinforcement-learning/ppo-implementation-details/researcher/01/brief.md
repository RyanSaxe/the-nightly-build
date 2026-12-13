# researcher brief: reinforcement-learning/ppo-implementation-details (01)

Inputs:
- ../../editorial-direction.md — standing directions including the series prompt
- ../../commission.md — topic, idea, case and boundaries

Output: researcher/01/evidence.md (beside this brief)

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

The page cites little; gather only what it will use:
1. Huang, Dossa, Raffin, Kanervisto and Wang, "The 37 Implementation Details of Proximal Policy Optimization" (ICLR Blog Track 2022): the exact entries for advantage normalization, orthogonal initialization, global gradient clipping and Adam epsilon, with each one's stated rationale and any measured effect; locators by detail number.
2. Engstrom et al., "Implementation Matters in Deep Policy Gradients" (2020): what they report about code-level optimizations, with section/table locators.
3. Andrychowicz et al., "What Matters in On-Policy Reinforcement Learning? A Large-Scale Empirical Study" (2020): their findings on advantage normalization, initialization, gradient clipping and Adam ε, with locators.
4. Stable-Baselines3 current release source (prior lesson used v2.9.2; confirm it is still current and whether defaults changed): where normalize_advantage, ortho_init and its gains, max_grad_norm, and the Adam eps default are set; file and line.
5. Confirm gymnasium 1.4.0, numpy 2.5.5 and torch 2.15.0 still resolve from PyPI / the PyTorch CPU index (e.g. `uv pip install --dry-run` or index queries).
6. The prior lesson's text is available via `cd /home/user/the-nightly-build && UV_SYSTEM_CERTS=1 ./nb history --show reinforcement-learning/ppo-clipped-objective`; use it only to record exactly what `ppo.py` contains (settings, the four details as implemented) so the writer and editor can rely on it.

Record contradictions between sources about whether each detail matters.
