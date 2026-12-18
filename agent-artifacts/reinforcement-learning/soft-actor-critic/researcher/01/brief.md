# researcher brief: reinforcement-learning/soft-actor-critic (01)

Inputs:
- agent-artifacts/reinforcement-learning/soft-actor-critic/commission.md
- agent-artifacts/reinforcement-learning/soft-actor-critic/editorial-direction.md
Output: agent-artifacts/reinforcement-learning/soft-actor-critic/researcher/01/evidence.md

(All paths relative to /home/user/the-nightly-build/.nb-work/reinforcement-learning/soft-actor-critic/.)

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me.

A lesson on a classic method cites little. Bring only what the page will use,
with exact section, equation and page locators:
- Haarnoja, Zhou, Abbeel, Levine 2018, "Soft Actor-Critic: Off-Policy Maximum
  Entropy Deep RL with a Stochastic Actor" (arXiv 1801.01290): the policy
  objective as a KL to exp(Q)/Z and the statement that Z drops out; the policy
  improvement lemma; the reparameterized objective; the tanh squash and its
  log-likelihood correction (appendix); the critic objectives.
- Haarnoja et al. 2018, "Soft Actor-Critic Algorithms and Applications"
  (arXiv 1812.05905): automatic temperature adjustment (target entropy, the α
  loss), twin Q-functions.
- Fujimoto, van Hoof, Meger 2018 (TD3): only the clipped double-Q target, for a
  one-sentence credit.
- Current Gymnasium Pendulum-v1 documentation: action bounds, reward, episode
  length (confirm it is unchanged as of December 2026).
- Stable-Baselines3's current SAC defaults (ent_coef "auto", target_entropy,
  tau, learning starts) and current release number, only to support a
  reference run.
Record anything that contradicts the commission's framing, e.g. where the
papers phrase the KL step differently.
