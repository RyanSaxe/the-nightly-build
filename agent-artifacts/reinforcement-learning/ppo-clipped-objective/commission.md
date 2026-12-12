# Commission: reinforcement-learning/ppo-clipped-objective

Run date: 2026-12-12 (scheduled). Template: lesson. Voice guide: pinned by the
series (`writing-coach/01/voice-guide.md`, written by `nb start-article`).

## Where the course stands

The course is in stage 5, policy gradients. Published so far in that stage:
REINFORCE and the policy gradient (12-06), baselines (12-07), one-step
actor-critic (12-08), generalized advantage estimation (12-09), vector
environments and autoreset (12-10), and the surrogate objective with a KL limit
(12-11). Stage 4 lessons (DQN with replay and target networks on CartPole,
double Q, multi-step targets, probe environments, reporting across seeds,
prioritized replay) and the off-the-shelf lesson that trained Stable-Baselines3's
PPO on SlipperyGrid as a library call are published. The course has not taught
continuous-action policies, PPO's update, minibatch epochs, entropy bonuses or
any PPO implementation detail.

## The assignment

- Topic: PPO's clipped surrogate objective, and a minimal PPO built from the
  course's own pieces and checked against a reference run.
- The one idea: clipping each importance ratio to [1 − ε, 1 + ε] inside a
  minimum with the unclipped term removes the objective's reward for pushing a
  ratio further once it has left the band in the direction its advantage
  favours, so the clipped objective lies at or below the surrogate and its
  gradient is zero for those samples. That lets several epochs of minibatch
  steps reuse one batch without solving for a KL limit. The clip removes an
  incentive; it does not bound the policy, and ratios can leave the band. The
  lesson should derive that and show whether it happens in its own run.
- Case to start from: the switched corridor from the policy-gradient lesson and
  the previous lesson's surrogate, where L(p′) is the tangent to J at p = 0.5, as
  the place to draw the clipped objective against L and J. Then CartPole-v1 (the
  environment the DQN lesson used) for a minimal PPO that reuses gae.py's
  backward pass, the autoreset handling from the vector-environment lesson and
  the surrogate, compared against a reference run: Stable-Baselines3's PPO with
  matched hyperparameters, across several seeds, the library the off-the-shelf
  lesson introduced. The writer chooses the experiments, the causes to test and
  the page's structure within the series prompt's limits (at most two
  experimental results).
- Boundary: PPO's other implementation details (advantage normalization, value
  clipping, orthogonal initialization, learning-rate annealing, gradient-norm
  clipping, entropy bonus) belong to the next lesson. This lesson names the ones
  its own code includes because matching the reference requires them, in a
  sentence each, and does not test them. Continuous actions, TRPO's machinery
  and monotonic-improvement theory are mention-only or later.

## Decisions

- Models and effort: the series sets `required: true`. Researcher, writer and
  editor run at the orchestrator's model (inherit) at xhigh effort. The writing
  coach is not launched because the voice guide is pinned.
- Package pins: reuse the course's pins (gymnasium 1.4.0, numpy 2.5.5, torch
  2.15.0, stable-baselines3 2.9.2) unless the researcher finds a newer release
  the code needs; the researcher confirms each still installs.
- Listings may import files printed in earlier lessons (gae.py, vector_gae.py,
  surrogate.py, corridor.py, reinforce.py) if the lesson links those lessons.

## Recent patterns to break

Recent headlines in the course state a finding about the lesson's own small
environment, often with a number ("A critic that overrates every cell by 50
misleads its actor only beside the door", "Gymnasium's default autoreset records
a move that never happened"). Several recent deks open with a figure from the
run. Recent lessons open their first section with "We start on ..." and end the
takeaway with a KL or figure from the corridor. The phrases "gain per visit" and
"switched corridor" carry over legitimately as course terms; do not let "the
surrogate's error grows with the square" recur as a refrain.

## Decisions after researcher/01

- Whether the clipped objective lies below J (not only below L) on the
  corridor is the writer's to compute from corridor.py and surrogate.py; the
  page states the bound as one on the surrogate L, and says so where the PPO
  paper's introduction phrases it as a bound on performance.
- Reference: Stable-Baselines3 2.9.2's PPO at its defaults on CartPole-v1, not
  the RL Zoo's tuned settings (which anneal ε to 0). The lesson's PPO matches
  SB3's defaults, so it includes advantage normalization per minibatch,
  orthogonal initialization, gradient-norm clipping at 0.5, Adam eps 1e-5 and
  the truncation bootstrap. Each gets one sentence naming it as needed for the
  match; the next lesson tests them. Learning-rate annealing, value clipping
  and the entropy bonus stay off, as in SB3's defaults.
- Autoreset: the lesson keeps the course's Gymnasium 1.4.0 next-step autoreset
  handling from the vector-environment lesson; where SB3 differs (same-step
  reset with terminal_observation), the writer says in a sentence why the two
  produce the same training data, or shows where they differ.
- Measuring ratios outside the band needs the lesson's own measurement (a
  forward pass after the last epoch); SB3's clip_fraction and approx_kl are
  logged before each step and cannot stand in for it.
- Fairness: Engstrom et al. 2020 matched PPO's reward with no clipping by
  tuning the learning rate and clipping gradients, and the same MIT group's
  2018 preprint and 2020 paper disagree on whether PPO without its other
  details keeps the KL small. The lesson states the clip's role as the
  derivation supports it and does not claim it alone keeps the KL small.

## Decision after writer/01

- ppo.py imports batched_gae from vector_gae.py, which imports hallway.py at
  module level. Linking the one-step actor-critic lesson for hallway.py is
  accepted: the series prompt allows a later lesson to import a printed file
  if it links that lesson, and keeping gae.py's backward pass is worth the
  extra link.

## Decisions after editor/01

- The editor's three working assumptions are accepted: the GitHub source
  links stand on the local link check and the raw-file match at tag v2.9.2;
  ppo.py's printed outputs stay in a collapsed section beside Fig. 4; 2,232
  words with headings meets the template's "about 2,200".
