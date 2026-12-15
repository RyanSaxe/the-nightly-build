# Commission: reinforcement-learning/gaussian-policies

Authorized by `nb duty` for 2026-12-15 (open section). Template: lesson. Word band
2500–6000 (not strict), 2–5 flex sections, min 1 source. Production is `required`:
researcher, writer and editor run at the orchestrator's model, effort xhigh.

## Where the course stands

Stage 5 (policy gradients) has taught REINFORCE, baselines, one-step actor-critic, GAE,
vector environments and autoreset, the surrogate objective, PPO's clipped objective, PPO
implementation details and PPO diagnostics. Every policy so far chose among a finite set
of actions with a softmax. Stage 5's first topic, "policies for discrete and continuous
actions", is half taught: no lesson has written a policy over a continuous action. SAC,
later in stage 5, needs one. This lesson teaches it.

## Topic and one idea

Topic: a Gaussian policy for a continuous action.

One idea: a Gaussian policy's score function, ∇ log π(a|s), can be written in closed
form for its mean and its log standard deviation, and the policy gradient built from it
stays unbiased when the environment clips the action to its bounds, provided the
log-probability is taken of the action that was sampled, not of the clipped action the
environment applied. Derive the score for μ and for log σ in full (the derivation is the
main idea), check it by a run, and show what the σ gradient does to exploration.

The writer decides the experiments, the causes to test and the page's structure. Outside
a project lesson, at most two experimental results.

## Case to start from

Gymnasium's Pendulum-v1 near upright with the dearer torque, as introduced in
`action-discretization` (link it for the environment's rules). That lesson discretized
the torque for Q-learning; this lesson lets the policy output a torque directly in
[−2, 2]. The writer may change the start distribution or torque cost if the idea needs it,
and may compare with the discretized lesson's numbers where the setups match. A 1-D
continuous bandit or one-step task is acceptable as a warm-up where it makes the
derivation checkable against an exact gradient.

Reuse the course's REINFORCE-with-baseline or actor-critic machinery (linked lessons
below). Do not introduce PPO's continuous variant, tanh squashing with its Jacobian
correction, or SAC as topics; one sentence and a pointer to the later lesson is fine for
squashing.

## Sources

A classic method cites little. The researcher supplies: Williams (1992) for the Gaussian
REINFORCE unit; Sutton & Barto 2nd ed. §13.7 (policy parameterization for continuous
actions); Gymnasium's Pendulum-v1 documentation and source for the action bounds and
whether the environment clips; how Stable-Baselines3 handles out-of-bound Gaussian
actions (clips before the env, stores the unclipped action) as a practical reference;
and, if it exists, Chou, Maturana & Scherer (2017) on clipped-action bias (Beta policy
paper) as the published account of the boundary issue. Only what the page will use.

## Recent-pattern notes (for writer and editor)

- Four of the last five lessons used CartPole-v1. This one does not.
- Recent titles are a full-sentence finding with a number or a named component
  ("PPO's clip removes the reward for leaving the band, and ratios leave it anyway"). Two
  of the last five titles join two clauses with ", and"; avoid that join.
- Recent deks open with "On CartPole-v1, ..." or "A one-line bug ...", or "Removed one at
  a time, ...". Do not open with an "On <env>," frame or a participial frame.
- Recent "Why this matters" bookends end with "You'll be able to predict ..." or a
  "Read against those limits, ..." sentence. Do not reuse either close.
- Recurring phrases to avoid carrying forward: "the course's PPO", "lands within",
  "one at a time", "within float32 rounding".
- Section headings in recent lessons are each a sentence stating a numeric result; vary
  that: some headings can name the step of the derivation in its own nouns.

## Earlier lessons the writer may link or import

- /home/user/the-nightly-build/.nb-work/library/library/reinforcement-learning/action-discretization.html — Pendulum-v1, the dearer torque, ceiling.py
- /home/user/the-nightly-build/.nb-work/library/library/reinforcement-learning/reinforce-and-the-policy-gradient.html — REINFORCE, the score function for a softmax
- /home/user/the-nightly-build/.nb-work/library/library/reinforcement-learning/baselines-for-reinforce.html — baselines and their unbiasedness
- /home/user/the-nightly-build/.nb-work/library/library/reinforcement-learning/one-step-actor-critic.html — actor-critic
- /home/user/the-nightly-build/.nb-work/library/library/reinforcement-learning/generalized-advantage-estimation.html — GAE
- /home/user/the-nightly-build/.nb-work/library/library/reinforcement-learning/policy-learning-diagnostics.html — entropy as a diagnostic (Gaussian entropy is new)
- /home/user/the-nightly-build/.nb-work/library/library/reinforcement-learning/termination-and-truncation.html — Pendulum's 200-step truncation bootstraps

## Neighbours in this edition

daily-brief/2026-12-15 and one feature; no overlap.

## Decisions after research (orchestrator)

- "Unbiased" means: an unbiased estimate of the gradient of the expected return of the
  environment as it actually behaves, i.e. with the clip inside step(), which Pendulum-v1
  applies to both dynamics and reward. State this objective explicitly on the page.
- Chou, Maturana & Scherer (2017) call the "let the environment clip, keep the unclipped
  action" estimator biased. Their bias is measured against an objective that keeps
  rewarding actions beyond the bounds. State their view in their terms, then show why
  their bias term is zero when the environment clips. Fujita & Maeda (2018) is admitted as
  a source for the unbiasedness statement.
- Where they agree (log-probability of the clipped action is biased), the page can show
  that bias in a run or an exact computation.
- The SB3 reference is limited to A2C and PPO (unclipped action and its log-probability in
  the rollout buffer); do not generalize to off-policy algorithms.
- The researcher's quadrature checks are evidence the editor can rerun, not citations.
