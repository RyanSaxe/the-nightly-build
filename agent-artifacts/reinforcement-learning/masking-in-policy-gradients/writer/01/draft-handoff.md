# Draft handoff: reinforcement-learning/masking-in-policy-gradients (writer 01)

## Main idea (30 words)

A masked softmax is a policy over the same logits, so differentiating its log-probability is
REINFORCE on that policy: unbiased for its return, with exactly zero gradient on illegal logits.

## Original work

The lesson writes out the masked score e_a − π′ and derives, as its own work, what the naive
estimator (sample from π′, score the unmasked π) averages to, ∂J′/∂l(s) + d(s) v(s)(π′ − π)(·|s).
It checks both against an exact Hanoi gradient. In training it shows that the term's sign, set
by v(s), predicts where naive REINFORCE fails: the legal mass goes to 0 exactly in the states with
v(s) < 0. An exact-v(s) baseline removes the term, and that removal test is on the page.

## Proof

`nb stamp`, then the brief's exact command with link checking on:
`BLOCK: 0`, `WARN: 2`, `verdict: PUBLISHABLE`. Both warnings were left on purpose:

- W-SENTENCE-DENSITY (41 words, punctuation score 42) fires on the TeX source of the masked-score
  equation (`\begin{aligned} \frac{\partial \ln \pi'...`), not on a prose sentence. The equation is
  already split in two lines so it fits a phone.
- W-CITE-DENSITY on `exact-check`: the section is a run printed on the page. The series prompt
  says W-CITE-DENSITY needs no action there.

Prose length: about 2,220 words by my count with the equation legends, about 2,125 without
(cards, captions, problems included; code, output, equations, bands and sources excluded). That
is at the 2,200 line. I cut whole passages to get there and no further cut removes a step the main
idea needs. If the editor counts higher, the paper paragraph in the last section is where to
compress, not what to remove (it settles a material contradiction).

Visuals were checked in `nb preview` with Playwright at 1280 px and 390 px, in light and dark.
Fig. 1 is a drawing of the two computation graphs. Fig. 2 draws seed 0's trained policies on
the Hanoi state graph. Wide equations were broken into lines after the phone capture.

## Code and how to rerun

The lesson's files are in `writer/01/code/`: `hanoi.py` (copied unchanged from
action-masking-in-q-learning), `one_decision.py`, `masked_pg.py`, `check.py` and `train.py`. I
extracted every listing back out of the HTML into a clean folder with `hanoi.py`, ran it, and
diffed its output against the printed block. All three outputs match byte for byte.
`one_decision.py` pins torch 2.14.1 from the PyTorch CPU index plus sb3-contrib 2.9.2, the same
dependency block as the MaskablePPO lesson. The others need only numpy 2.5.5 and gymnasium 1.4.0.
Run times: `check.py` ~30 s, `train.py` ~50 s on 4 cores.

## Seed, cell and removal checks (all in `writer/01/checks/`, run with `uv run <file>` from that folder)

1. **Other sampling seeds for the gradient check.** `cd code; uv run check.py 2` and `uv run check.py 3`
   (outputs `check_seed_2.out`, `check_seed_3.out`). The masked rms gap was 0.9 and 1.0 s.e. and every
   illegal estimate was exactly 0. The naive gap from the exact gradient was 68 s.e., and its gap from
   exact + term was 0.9. Same conclusion as seed 1.
2. **Other θ for the gradient check.** `other_theta.py`: θ = 0 (where train.py starts) and a second
   random θ (generator seed 7). Masked gap 0.9 and 1.0 rms, illegal estimates all 0. Naive gap
   from exact 65 and 66 rms. Naive gap from exact + term 0.9 and 0.9. Holds.
3. **New training seeds.** `cd code; uv run train.py 5` (`train_seeds_5_9.out`). Masked, no baseline:
   J −1.74 to −1.56, 15–16 moves. Naive, no baseline: −4.32 to −4.06, 68–88 moves. Both scores with
   the v(s) baseline: −1.52, 15 moves. Z(s) at most 7.9e-221 where v < 0 and at least 0.983 where
   v > 0. The page says only "Seeds 5 to 9 agree".
4. **Step size and batch size.** `step_sizes.py`. At step 5 and batch 256, and at step 1 with 8,000
   updates, naive ends at J −4.0 to −4.3 and masked at −1.5 to −1.6. At step 5 and batch 64,
   no-baseline masked REINFORCE locks one seed into a looping policy (J −2.88, astronomically many
   expected moves). That is raw-return REINFORCE variance, not masking. Naive still ends −4.1 to
   −5.0. This is why the page uses step 2.
5. **Sampling noise as an alternative cause.** `expected_flow.py` replaces every sampled update with
   its exact average and climbs from θ = 0. Masked reaches the best policy (J −1.510, 15 moves).
   Naive settles at J −4.212 and 79.1 moves, inside the sampled runs' range. So the stall is the
   term's mean, not noise. The same run confirms Problem 1's answer: in every state with v < 0,
   naive's π′ equals the 1/|q| policy to 4 decimals. The page states the conclusion without numbers.
6. **The sign rule in every state and seed, and the worst-fit case.** `by_distance.py`, seeds 0–9,
   no baseline. In all ten naive runs, Z < 0.5 holds exactly in the states with v < 0, in 100% of
   the 80 states. Those are always the 54 states 8 or more moves from the goal, where even the best
   policy's value −10 + 20·0.9^(d−1) is negative. The worst-fit case is states with v > 0, where the
   term sharpens whatever move leads before Z reaches 1. Naive locked a wrong move in 1 such state in
   1 of 10 seeds (seed 4) and masked in none. The page notes the sharpening in half a sentence.
   Shortest-path probability averaged 1.000 (0.964 in seed 4) within 7 moves of the goal and 0.38–0.43
   farther out. Masked averaged 0.998 near the goal and 0.72–0.92 far out (a few far states take a
   longer route; Fig. 2's caption says so).
7. **Removal test on the page.** `train.py`'s baseline rows. Subtracting the current policy's exact
   v(s) zeroes E[G_t − b | S_t]. Naive and masked then end identically (J −1.52, 15 moves), seeds 0–4
   and 5–9.
8. **Figure provenance.** Fig. 2 comes from `fig_data.py` (seed 0 masked and naive runs, no baseline)
   and `figures.py 2`. Fig. 1 comes from `figures.py 1`. The figure only shows per-state probabilities
   and rings; the ring rule (Z < 0.001 exactly where v < 0) is the printed last line of `train.py`.

## Open items for the orchestrator

- **Decision applied, nothing more:** the page states the sb3-contrib residual from its own listing
  (−1.49e-08 on the paper's example, float32) and says whether it matters was not measured. The
  published action-masking-in-maskable-ppo lesson's unqualified "no gradient reaches the logit"
  sentence is left for the owner, per the commission.
- **Inference marked untested:** the page reads the paper's naive PPO result (Table 2: 59.61 vs 40.00
  on 4×4) through the derivation: rewards are never negative, and advantage estimates average near
  zero when the critic is accurate. It says no run here tests that. No PPO was run.
- **Mask-not-stored case:** used only as Problem 2 (ratio = Z(s) at the first step, from the
  derivation; it agrees with the researcher's buffer_check). It is not a third result.
- No evidence or voice questions are outstanding.
