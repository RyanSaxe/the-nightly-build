# researcher brief: reinforcement-learning/ppo-clipped-objective (01)

Inputs:
- agent-artifacts/reinforcement-learning/ppo-clipped-objective/editorial-direction.md
- agent-artifacts/reinforcement-learning/ppo-clipped-objective/commission.md
Output: agent-artifacts/reinforcement-learning/ppo-clipped-objective/researcher/01/evidence.md

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me.

The lesson is mostly derivation and its own runs, so gather only what the page
will cite or depend on:

1. Schulman et al. 2017, "Proximal Policy Optimization Algorithms" (arXiv
   1707.06347): the clipped objective (eq. 7), the text on it being a lower
   (pessimistic) bound on the unclipped objective, Figure 1 and 2, the full
   algorithm (Algorithm 1), Table 1's comparison of clipping, KL penalty and no
   limit, and the Atari/MuJoCo hyperparameter tables. Exact section and page
   locators.
2. Evidence that the clip does not bound the ratio or the KL in practice:
   Engstrom et al. 2020 "Implementation Matters in Deep Policy Gradients" and
   Ilyas et al. 2020 "A Closer Look at Deep Policy Gradients", or Wang et al.
   2019 "Truly PPO", with the passages and figures that show ratios leaving the
   clip range. Record what each actually measured.
3. The reference implementation: Stable-Baselines3's PPO in its current
   release (confirm 2.9.2 is current or record the newer one), its default
   hyperparameters for PPO, the exact loss it computes (ratio, clip_range,
   advantage normalization, value loss, entropy coefficient, max_grad_norm,
   n_epochs, batch_size, n_steps), and its logged diagnostics (approx_kl,
   clip_fraction). Locate in the docs and the source file at a pinned tag.
   Also the rl-baselines3-zoo CartPole-v1 PPO hyperparameters, if they exist.
4. Huang et al., "The 37 Implementation Details of Proximal Policy
   Optimization" (ICLR blog track 2022) and CleanRL's ppo.py: which details are
   in the core loop, with locators, so the writer can say which ones a matched
   run needs.
5. Confirm the package pins install today: gymnasium 1.4.0, numpy 2.5.5, torch
   2.15.0, stable-baselines3 2.9.2 (PyPI pages). CartPole-v1's reward, episode
   cap and solved threshold from the Gymnasium docs.

Record contradictions in full, especially any claim that the clipped objective
is a strict lower bound on J (it is a bound on the surrogate L, which is not the
same) and any source that says clipping alone keeps the KL small.
