# researcher brief: reinforcement-learning/reinforce-and-the-policy-gradient (01)

Inputs:
- `editorial-direction.md`: the governing layers, including the series prompt
- `commission.md`: topic, idea, case

Output: `researcher/01/evidence.md`

All paths are under `/home/user/the-nightly-build/.nb-work/reinforcement-learning/reinforce-and-the-policy-gradient/agent-artifacts/reinforcement-learning/reinforce-and-the-policy-gradient/`. Run `nb` as `/home/user/the-nightly-build/nb`.

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

A lesson on a classic method cites little. Gather only what the page will use:
- Sutton & Barto, Reinforcement Learning: An Introduction, 2nd ed. (the authors' free PDF at incompleteideas.net): Example 13.1 (exact dynamics, features, the optimal probability and its value), §13.1 (softmax in action preferences and why a stochastic policy can be optimal), §13.2 (the policy gradient theorem, episodic case, the proportionality constant and on-policy distribution), §13.3 (REINFORCE, including where γ^t enters the update). Give page numbers of that PDF.
- Williams (1992), "Simple statistical gradient-following algorithms for connectionist reinforcement learning", Machine Learning 8: what the paper introduced and its name for the algorithm; a stable URL.
- Sutton, McAllester, Singh & Mansour (2000), "Policy gradient methods for reinforcement learning with function approximation" (NeurIPS 1999): what it proved; a stable URL.
- Anything that contradicts the commission's framing of the short corridor (for instance, the exact optimal probability or value).
- Current versions (as of December 2026) of gymnasium, numpy and torch on PyPI, and whether torch is needed at all for a softmax-linear policy (the writer may prefer numpy).
