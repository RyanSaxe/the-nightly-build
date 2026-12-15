# Draft handoff: reinforcement-learning/gaussian-policies (writer 01)

## Main idea (27 words)

A Gaussian policy's score is (a − μ)/σ² for its mean and (a − μ)²/σ² − 1 for log σ.
Scored at the drawn action, the gradient stays unbiased when the environment clips.

## Original work

The lesson places Pendulum-v1's clip inside the REINFORCE lesson's factorization of
an episode's probability. That turns the dispute between Chou et al. and Fujita & Maeda
into a question of which objective is differentiated. The lesson then checks both scores
against a finite difference over a million pendulum episodes, and predicts σ's decay as
(1 + 4cαk)^−1/2 from the return's measured curvature.

## Proof

`nb check … --series reinforcement-learning --repo …` with links: BLOCK: 0, WARN: 4,
verdict PUBLISHABLE. These warnings are left on purpose:

- 3 × W-SENTENCE-DENSITY. The proof counts the TeX source of three display equations as
  sentences: the Gaussian density, the score, and Chou's bias integral. It flags no prose
  sentence.
- W-CITE-DENSITY on `finite-difference`. The section is the lesson's own run with its
  printed output, and the series prompt says that needs no action.

## Decisions made without the orchestrator

- **Starting policy:** w = (−12, −4), σ = 1, for the orientation case, the check and the
  training start.
  - From w = 0 the rod falls, and REINFORCE climbs toward spinning the rod.
  - With weak gains, most σ = 1 episodes drop the rod. The per-episode estimates are then
    heavy-tailed and the finite difference is unreliable.
  - (−12, −4) holds every one of ceiling.py's starts (−9.7, against 65 levels' −9.6).
- **No 1-D warm-up:** the exact check is done on the pendulum itself, using a
  shared-noise finite difference.
- **Baseline in learn.py:** the per-step leave-one-out average over the batch. The
  baselines lesson's second problem taught it.
- **Cut for length:** Contradiction 3 (μ beyond the bound) as a paragraph, Williams's
  Appendix A Fact 1, and the passive env checker. The page never implies that
  unbiasedness keeps μ inside [−2, 2]. Its tilted start has μ = −2.97.
- **S&B source link:** the source href is the MIT Press page because the proof requires
  https. The cited passages open the authors' http PDF, as earlier lessons do.

## Seed, cell and removal checks

All checks run from `code/checks/` with `uv run <file>.py`. That folder holds copies of
gaussian.py and pendulum.py.

1. **Seeds for the check:** `check_other_seeds.py` (chunks 50–99, finite-difference
   seeds 2000–2004).
   - Drawn-torque rows are within 1.8 s.e. of the finite difference.
   - The clipped λ estimate is −8,798 (b = 0) and −15,365 (b = J), against −322.1.
   - The smallest miss factor here is 27, so the page says "more than 25".
2. **Tail at the lesson's policy:** `tail.py` (10⁶ episodes, seeds 100–109, b = 0).
   - The drawn-torque estimate is within 1 s.e. of the finite difference in every
     component.
   - 0.075% of episodes drop the rod, all from the corner starts. Their share of the
     estimate is small.
3. **Other policies (the "cells"):** `scan.py`, five other (w, λ).
   - At 100k episodes the drawn-torque estimate is within 2.5 s.e. of the finite
     difference.
   - Its w2 component reads about 2.4 s.e. low at every policy. Rare falls make the
     per-episode estimate heavy-tailed, so 100k episodes are marginal. Check 2, at 10⁶
     episodes, closes the gap.
   - The clipped-torque estimate misses the λ component by at least 19× at every policy,
     and misses w1 by far more.
4. **Seeds for training:** `learn_other_seeds.py` and `learn_other_seeds.py --cost 0.001`
   (seeds 5–9).
   - From 200 updates on, the largest gap from the prediction is 0.028, so the page
     says 0.03.
   - Under cost 0.001, σ stays between 0.92 and 1.04.
5. **Step size:** `learn_alpha_1e-5.py`. These runs lag the prediction more (0.385–0.395
   against 0.366 at 500 updates). They spend longer near σ = 1, where J is flatter.
6. **Shape of J(σ):** `curvature_vs_sigma.py`.
   - With the clip, c is 323.5 for σ ≤ 0.5, 299.5 at σ = 0.75 and 255.3 at σ = 1.
   - Without the clip, c is 326.5 at every σ.
   - This supports the page's "a little flatter near σ = 1". The page makes no causal
     claim about it.
7. **Worst case for the curvature explanation:** `learn_worst_case.py`, starting from
   (−6, −1), where most σ = 1 episodes drop the rod (c = 430.4).
   - σ falls faster than predicted for about 100 updates.
   - From 200 updates on, it stays within 0.04 of the prediction.
8. **Removal tests on the page:**
   - The b = J rows of check.py: the clipped estimate moves by thousands, and the
     drawn-torque estimate stays on the finite difference.
   - `learn.py --cost 0.001`: c = 1.0, and σ stays between 0.93 and 1.03.
9. **Not on the page:** `explore.py --clipped --alpha 1e-5 --n 64 --updates 100`.
   Training on the clipped score diverges (σ goes to 0 or ∞, then NaN) within 50
   updates.

Every listing was run exactly as printed. The printed outputs are in `code/out_*.txt`,
and Figs. 1–3 use numbers from them; `code/figures/make_figures.py` draws the figures.

## Open questions

- **Length:** prose is about 2,400 words by my count of the rendered page, against the
  identity's 2,200. Headings, legends and `details` summaries are excluded. Everything
  left is commissioned: the derivation, the clip argument with Chou in their own terms,
  the check, and σ's effect on exploration with its removal test. If the editor wants
  cuts, these are the cheapest, and none carries the main idea:
  - the squashing pointer
  - the Gymnasium documentation sentence
  - the sentence on Stable-Baselines3's σ = 1 default
  - problem 2
- **Williams §8.2:** his account is for a nonassociative task (Limits). The page cites
  only his per-sample rule, and checks the pendulum with its own run.
