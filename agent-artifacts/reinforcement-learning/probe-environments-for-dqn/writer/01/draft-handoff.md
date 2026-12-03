# Draft handoff: reinforcement-learning/probe-environments-for-dqn (writer 01)

## Main idea (29 words)

Known action values turn a failing DQN into pass/fail checks: probes that each
add one part of the update locate a bug, and value iteration's q* checks their
combination.

## Original work

The lesson takes Jones's actor-critic probe ladder, adapts it to DQN with
re-derived meanings for each rung, and runs it against six one-line bugs planted
in a copy of the course's `dqn.py`, so the page shows which four bugs the ladder
localizes, which two it cannot see and why, and the time-limited value-iteration
cross-check that catches one of those two.

## Proof

`nb check ... --series reinforcement-learning --repo /home/user/the-nightly-build`
(links checked): BLOCK 0, WARN 1, PUBLISHABLE, after `nb stamp`.

- W-CITE-DENSITY on `orientation`, left on purpose. That section is the rung-1
  derivation and the lesson's own run, which the series prompt says need no
  citation.

Prose is about 2,150 words by my count (cards, captions, figure text outside
the SVGs, problems; no code, equations, outputs, reading bands or sources).

## Runs

Every listing was extracted from the built page into a fresh folder with the
earlier lessons' `dqn.py` and `chains.py` and run exactly as printed.
`probes.py`, `ladder.py` (about 3 min on 4 cores) and `cartpole.py` (about
4 min) printed what the page shows. torch 2.15.0 CPU, gymnasium 1.4.0.

Two reported results: CartPole late returns (`cartpole.py`) and the ladder with
its corridor cross-check (`ladder.py`, Fig. 2 and Fig. 3). The 200-move corridor
column is the removal test for "the corridor catches `done` because the 5-move
limit cuts often".

## Checks kept off the page

Throwaway code; each is a few lines over `agent.py`, `probes.py` and
`ladder.py`.

1. Unseen seeds 5-9 on the full ladder: the same pass/fail pattern for none,
   mask, squeeze, state, max and done. `theta` failed the 5-move corridor on 3
   of 5 seeds (0.053, 0.290, 0.052) and the 200-move corridor on 1 of 5
   (0.126). The page says only that its corridor errors vary by seed.
2. Calibration: with `--probe-steps 1250` the correct learner fails rung 3 on
   every seed tried (0.72-1.08 on seeds 0-4, 0.88-0.96 on seeds 5-9). It passes
   every rung at 1,500 and 2,000 steps (seeds 0-4) and at 2,000 (seeds 5-9).
3. The mask recurrence, checked at other step counts on rung 1: 1,500 / 2,000 /
   2,500 / 3,000 steps gave errors 0.74-1.02 / 2.31-2.54 / 3.58-3.76 /
   4.61-4.76 against the predicted 0.90 / 2.44 / 3.69 / 4.70.
4. CartPole on unseen seeds 3-5 (`SEEDS = range(3, 6)`): none 131/179/145,
   lr/100 25/23/26, mask 9/10/9, squeeze 9/9/9, state 12/61/21, max 326/10/9,
   done 131/179/221, theta 279/232/286, random pushes 22. Same picture. state
   reached 61 on one unseen seed, so the page's "between 9 and 17" describes
   the printed seeds only.
5. `theta` trained longer: corridor with 20,000 steps, seeds 0-9, both limits,
   every seed passes (largest errors 0.017 and 0.020). This backs "with longer
   training every seed passed".
6. Problem 1's seventh bug (target reads Q(o', a_j; θ⁻)): passes rungs 1-4 on
   seeds 0-4, fails both corridors (0.76-0.84), and mean Q(x, left) is 0.00 in
   every cell.
7. On CartPole seeds 0-2 the `done` row matches the none row exactly (no
   training episode reached 500 steps); on unseen seed 5 it differs (221 vs
   145). The page claims only that `done` lands among the correct learner's.

## Choices the editor may question

- The probes and the cross-check use γ = 0.9, not dqn.py's 0.99, so rung 3's
  answer γ is more than the tolerance away from a dropped or doubled γ. The page
  gives this reason in one sentence.
- Tolerance 0.05 is mine. Correct-learner errors round to 0.00, and the smallest
  error at the first rung a bug fails is 0.80.
- The cross-check is Corridor-v0 started in a random cell (`Anywhere` in
  probes.py), with value iteration that uses `Corridor.step` as the model. A
  start at cell 0 with a 5-move limit could never reach the goal.
- The pass/fail grid is an inline SVG (Fig. 2), not an nb-table. A seven-column
  table needed sideways scrolling on a phone and hid the corridor columns.
- What can see `theta`: the page points to the target-network lesson's result
  (start-state estimates past 1,600 on every seed with C = 1, against a bound of
  100) and gives a unit test as problem 2. It says plainly that a known-answer
  check reads the resting point, which the bug does not change.
- Dropped for length: Jones's 1-22 January 2021 discounting-probe correction
  (the commit source) and Pardo et al.'s "relatively well" remark. Pardo stays in
  Go deeper.

## Open questions

None for the researcher. AgileRL is cited as secondary for its "even
hyperparameters" line only.
