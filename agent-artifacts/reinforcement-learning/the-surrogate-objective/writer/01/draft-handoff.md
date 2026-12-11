# Draft handoff: reinforcement-learning/the-surrogate-objective (writer 01)

## Main idea (29 words)

Steps on one batch climb a surrogate that ratio-weights actions but keeps the old policy's state
visits, so it matches the policy gradient there and drifts as KL grows.

## Original work

The lesson splits the surrogate's error on the switched corridor into exact per-cell visit changes
(+2.4 predicted against −3.0 true at p′ = 0.8). It then measures against the exact return the KLs at
which one batch's prediction doubles the true gain (0.013) and promises gains for a policy that has
become worse (0.062). No source gives these figures.

## Proof

`nb check … --series reinforcement-learning --repo …` with links: **BLOCK: 0, WARN: 1**.

- W-CITE-DENSITY on `orientation`, left on purpose. The section is the small case, and every number
  in it comes from `one_batch.py`'s printed output or the closed form in the linked policy-gradient
  lesson. The series direction says a run or derivation is its own evidence there. The evidence
  record has no source for the corridor itself (Sutton and Barto is not in it), so I didn't add one.
- The proof's sentence-density check reads `nb-math-eq` TeX as prose. I split the identity into
  two equations, which cleared the false positive and also fits the page at phone width.

Prose is about 2,240 words by my count of rendered sentences (cards, captions and problems
included, headings and equations excluded). That is above the 2,000 aim and near the 2,200 cut
line. To get there I cut whole ideas: a third problem (the surrogate from p = 0.05), the SB3
`target_kl` paragraph and its source, and the natural-gradient/Fisher pointer and its source. If
the editor needs more room, the next candidate is the cross-start sentence at the end of `climb`.

## Choices the editor should know

- **Environment.** I reused the switched corridor (linked to the policy-gradient lesson) at
  p = 0.5. It is not the hallway. Its J(p) has a closed form, and its single shared p makes the
  surrogate a straight line in p, tangent to J. That single p is also what lets the true return
  fall. With a per-cell policy and exact advantages, the surrogate's maximizer is a policy
  improvement step and cannot lower the return. Problem 1 works through this, with the
  policy-improvement link.
- **Batch.** I used 100,000 episodes on purpose, to keep sampling noise small. The Ilyas et al.
  noise cause is addressed in one sentence. The advantage estimate is G_t − b, with b the mean of
  G_t over the batch's steps. That puts the surrogate at exactly 0 at θ_old, so its value is the
  predicted gain. b depends on the batch, which the page states.
- **Discounting.** γ = 1 throughout. The commission's single sentence on TRPO's γ < 1 bound and the
  γ^t weight is in `kl-limit`, linked to the policy-gradient lesson. No bound is reproduced
  numerically.
- **Mention-only items.** TRPO appears as the paper that introduced the surrogate (equations 1–4
  and 14, with arXiv v5 linked throughout). TRPO as an algorithm gets one sentence (line search,
  δ = 0.01 given as a tuned value). Its theory gets one sentence plus one on why it uses a
  constraint. Natural gradient and Fisher are not mentioned. The clip is one clause pointing to the
  next topic. PPO's d_targ values are not quoted. Its adaptive-β rule and "worse than clipping" are
  given.
- **Evidence contradictions.** The arXiv-v5 and PMLR versions are resolved by linking and numbering
  v5 only. State weighting is settled by γ = 1. The max-vs-average KL difference gets one clause
  (TRPO's theory penalizes the largest per-state KL). KL direction is stated once, π_old first. The
  identity is credited to Kakade and Langford, the ratio form to TRPO eq. 14 and PPO's L^CPI. I
  don't repeat PPO's claim that CPI "proposed" the ratio objective. Penalty versus constraint is
  covered. Noise is handled by the batch size and Ilyas.

## Checks (rerun from writer/01 with `uv run`)

- **Seeds** (`uv run one_batch.py 1` … `4`). The conclusions held across seeds 0–4. The batch
  gradient at p = 0.5 fell within 5% of 2.00. δ = 0.01 stopped after 7 or 8 steps. The largest true
  gain was 0.34 at a KL of 0.013–0.016, where the prediction was 0.64–0.72. The first loss came at
  a KL of 0.060–0.064, with a prediction of 1.28–1.41. Past p = 0.8 the prediction was 2.30–2.50
  against a true change of −3.0 to −3.2. `offpage_seeds.py` gives the batch-gradient s.d.: 0.17 at
  10k episodes and 0.05 at 100k.
- **Other starts** (`offpage_checks.py`, exact surrogate, no sampling). At a KL of 0.01, the ratio
  of true to predicted gain was 0.57 (p = 0.05), 0.67 (0.1), 0.76 (0.2), 0.79 (0.3), 0.77 (0.4),
  0.59 (0.5), 0.65 (0.7), 0.72 (0.8) and 0.67 (0.9). At a KL of 0.001 it was 0.83–0.93. The worst
  case is p = 0.6, next to the optimum 0.586: almost any step overshoots there because the
  available gain is about 0.004. That is why the page says "away from the best p".
- **Removal test for the cause** (on the page). The same gains per visit weighted by p′ = 0.8's own
  visits give −3.00, equal to J(0.8) − J(0.5). The printed small-case line shows it.
- **Problem 2 numbers** (`offpage_checks.py`). With β = 100, the climb stops at p′ = 0.520 (KL 0.0008,
  gain 0.14) from p = 0.5, and at 0.9407 (KL 2.49, J = −38.00, gain 44.10, predicted 1,423) from
  p = 0.05. Its script labels still say P1/P3 from an earlier numbering. "Problem 2" there is the
  penalty problem.
- **Figures.** `figures.py` replays the seed-0 batch. Its markers print the same rows as
  `one_batch.out`. I checked both figures and all equations in light and dark themes at 390 px and
  1200 px. Nothing overflows at phone width, and the console shows no errors.

## Open questions

None blocking. The corridor, `corridor.py`, `reinforce.py` and `check_gradient.py` are imported
from the policy-gradient lesson, which is linked as the place they are printed.
