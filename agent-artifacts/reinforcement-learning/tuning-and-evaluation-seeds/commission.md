# Commission: reinforcement-learning/tuning-and-evaluation-seeds

Run date: 2026-12-16. Series: Reinforcement Learning (lesson template, open
mode, pinned voice guide). Authorized by `nb duty` for 2026-12-16.

## Topic and place in the course

Stage 5 topic "Hyperparameter search with separate tuning and evaluation
seeds". The course has taught Q-learning and its maximization bias
(`double-q-learning`), seed-to-seed spread, bootstrap intervals and the rule
that a gap must span several standard errors (`reporting-results-across-seeds`),
and the PPO and Gaussian-policy lessons. It has not taught hyperparameter
search as a procedure.

## The one idea

Picking the configuration with the best mean score over a set of seeds, then
reporting that same mean, overstates how the configuration scores on seeds it
has not seen. Selection takes a maximum over noisy estimates, the same
mechanism that biases Q-learning upward in `double-q-learning`. Scoring the
chosen configuration on a separate set of evaluation seeds, untouched by the
search, gives an unbiased estimate of its score. Derive the size of the bias
for the simple case (several configurations whose true means are equal or
close, each estimated from n seeds with spread σ), and check it with a run.

## Case and environment

Key and Door with tabular Q-learning, the two-room grid from
`one-change-at-a-time` that `reporting-results-across-seeds` reused, with its
score (start cells of 22 from which the greedy route reaches the exit). It is
chosen because thousands of runs finish in minutes on a laptop CPU and its
seed-to-seed spread is already measured, so the selection bias is large and
visible. The searched settings are Q-learning's own (step size α, ε, and if
useful the episode budget); the writer chooses the grid. Reuse `keydoor.py`
and the runner by linking the lesson that printed them.

One or two sentences may say the same procedure governs tuning PPO's settings
from the stage 5 lessons. Do not run PPO.

## Boundaries

- At most two experimental results, per the series prompt. A natural pair:
  (1) the winner's tuning-seed score against its fresh-seed score, across
  repeated searches; (2) how the gap changes with the number of configurations
  or seeds per configuration, checked against the derivation. The writer may
  choose differently.
- Grid search versus random search (Bergstra and Bengio 2012) is a side point:
  a sentence and a Go-deeper pointer, not a section.
- Do not reteach bootstrap intervals, IQM or the 1/√n rule; link
  `reporting-results-across-seeds`.
- Do not repeat that lesson's finding (that small seed counts can reverse a
  ranking). This lesson's subject is the bias from choosing, not the noise of
  comparing two fixed designs.
- Name the leak in plain terms: reusing the tuning seeds for the report, and
  re-tuning after seeing evaluation results, both turn evaluation seeds into
  tuning seeds.

## Sources the researcher should verify

Only what the page will use: the expected maximum of k normal variables (a
standard order-statistics reference); Bergstra and Bengio 2012 for random
search; a source on the winner's curse or optimizer's curse in selection
(Smith and Winkler 2006 "The Optimizer's Curse" is a candidate); the practice
in RL of separate tuning and evaluation seeds (e.g., Henderson et al. 2018
"Deep RL that Matters", Agarwal et al. 2021, or Patterson et al. on empirical
practice in RL). Verify the passage and section for each.

## Recent-pattern notes (for writer and editor)

Recent lessons (gaussian-policies, policy-learning-diagnostics,
ppo-implementation-details, reporting-results-across-seeds) share these
optional habits, which this lesson should break:
- Headline packed with a precise number and a mechanism clause; deks built as
  "X, and Y" with a comma-and join or "while"/"but" contrast. Write a different
  dek shape.
- Section headings that are each a full numeric finding sentence. Vary them:
  some can be a step of the argument without a number.
- Opening the first body section with "We return to …" or a re-entry to a
  previous environment. Open differently.
- "Fig. 1 · ... From the output of X.py" captions are fine (furniture), but do
  not make every figure caption end with that tag phrase.
- Closing a section on a forward pointer to a later lesson ("Soft actor-critic,
  later in the course, …"). Use at most one in the lesson.

Template-required furniture (Why this matters, Background, The takeaway, Go
deeper, Problems note) is not a habit and stays.

## Neighbours in this edition

daily-brief/2026-12-16 (news), feature (topic pending, not RL). No overlap.

## Production record

Production policy: required. Researcher, writer, editor: model inherit
(orchestrator's model), effort xhigh. Writing coach not invoked (pinned voice
guide). Runtime: Claude Code subagents inherit the orchestrator's model; the
Agent tool does not take a per-call effort setting unless instructed, so
subagents run at the runtime's default effort. Deviation recorded: effort
xhigh requested, runtime default used.

## Decisions after research (orchestrator, 2026-12-16)

- The course's Q-learner uses step size count(s,a)^−0.7, not a constant α.
  Decided: keep the published learner and search its step-size exponent and
  ε (and the episode budget only if useful), so the published spread
  (σ ≈ 3.17 over 4,000 seeds) stays usable as a reference.
- The page says the evaluation seeds give an unbiased estimate of the chosen
  configuration's score, never of "the best configuration's" score (Patterson
  et al. 2024 §3.2).
- The σ/√n · E[max of k] formula holds for independent estimates with equal
  true means. The run must either give each configuration its own seeds, or
  measure and report how shared seeds correlate the configurations' means; the
  page states that correlation and unequal means shrink the bias (Smith and
  Winkler, with the 2007 correction).
- Do not cite Henderson et al. for the separate-seeds practice; only for the
  top-N-trials point if used. Do not present the k = 2 case as new (a
  double-q-learning problem worked it).
