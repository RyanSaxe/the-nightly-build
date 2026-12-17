# Commission: reinforcement-learning/maximum-entropy-rl

Series: reinforcement-learning (open, course). Template: lesson. Word band 2,500
to 6,000, not strict. Two to five flex sections. At least one source. Voice guide
pinned by the series; no writing coach.

## Where the course stands

Stage 5 (policy gradients) is complete through hyperparameter search
(`tuning-and-evaluation-seeds`). The remaining stage 5 topic is soft actor-critic
and maximum entropy RL. It holds two ideas, so it splits into two lessons. This
lesson teaches the first; SAC follows in a later lesson.

## Topic and the one idea

Maximum entropy reinforcement learning. Add the policy's entropy, weighted by a
temperature α, to the reward at every step. The Bellman equations become soft
Bellman equations: the soft state value is α times a log-sum-exp of soft action
values over α, and the optimal policy is the Boltzmann (softmax) policy
π(a|s) ∝ exp(Q_soft(s,a)/α). As α goes to zero the soft equations recover the
ordinary Bellman optimality equation; as α grows the policy approaches uniform.
Derive the soft Bellman backup and the Boltzmann optimal policy in full and check
the derivation with a run.

## Prior lessons to rely on and link

- `finding-optimal-policies`: value iteration and the Bellman optimality
  equation. Soft value iteration is the same loop with max replaced by α·logsumexp.
- `policy-learning-diagnostics`: taught entropy as a measure of how random a
  policy is.
- `gaussian-policies`: mentions adding entropy to the return to hold σ up; this
  lesson delivers what that sentence pointed to.
- `epsilon-greedy-exploration` for the contrast between a fixed exploration rule
  and a policy that is random because the objective rewards it.

## Case to start from

A small tabular gridworld with two routes to the goal whose ordinary returns are
equal or nearly equal (for example one short route past a hazard and one longer
safe route, or two corridors of equal length). Ordinary value iteration picks one
route deterministically; soft value iteration keeps probability on both in
proportion to their soft values. The writer chooses or extends an environment
from earlier lessons where one fits, linking the lesson that introduced its
rules; otherwise builds a new one. Exact dynamics are known, so this is planning,
not sampling.

## What the researcher supplies

Only what the page will use: the paper(s) that introduced and named the soft
Bellman equations and maximum-entropy RL (for example Ziebart's maximum entropy
IRL thesis or paper; Haarnoja et al. 2017 "Reinforcement Learning with Deep
Energy-Based Policies"; Levine's 2018 tutorial "Reinforcement Learning and
Control as Probabilistic Inference"), with the section that states the soft
Bellman backup and the Boltzmann policy. A line on which part of each to read for
the Go deeper band. Do not supply SAC implementation detail; that lesson comes
later. Confirm the discount and terminal-state conventions each source uses, since
the lesson's code must agree with the one it cites.

## Experiments

At most two reported results, chosen by the writer. Natural candidates: the policy
and soft values across a range of α, with the α→0 limit checked against ordinary
value iteration; and a demonstration that the soft-optimal policy keeps both
routes, robust when one route is perturbed (for example blocked or made noisy),
with the removal test that sets α=0. Every reported result passes the series
prompt's seed and cause checks; tabular planning is deterministic, so "seeds"
become a check across grid variants or α values.

## Boundaries

- No SAC, no replay, no neural networks.
- Do not present the temperature tuning rule of later SAC papers; mention only.
- End with an nb-note of two or three problems with answers in details.

## Recent patterns to break

Recent lesson headlines are a full-sentence finding with a number or an
environment name ("Pendulum-v1's torque clip drops out of...", "The seeds that
pick a setting can't also score it"). Recent deks start with a number or a
quantity and end on a precise multiplier. Recent section sequences run
"setup / derivation / run that checks it / second run with formula". Keep the
derivation-checked-by-run order the prompt asks for, but vary the headings' form
and do not end the body on another closed-form scaling law.

## Roles and effort (required by the series)

- researcher: inherit, xhigh.
- writer: inherit, xhigh.
- editor: inherit, xhigh.
Actual runtime: subagents on the orchestrator's model with effort xhigh.

## Orchestrator decisions after research (supersede the sections above where they conflict)

1. Drop "as α grows the policy approaches uniform". It is unsourced and false for
   an episodic grid with a terminating goal under the entropy form (evidence
   item 1). The writer may teach the true behaviour instead: the entropy bonus
   pays for every step survived, so a large α can make the agent avoid the goal.
   That is a good candidate for one of the two results, with its removal test
   (a fixed horizon, or a KL to a uniform prior, or α = 0).
2. Use γ < 1 (or a finite horizon) in every run. With γ = 1 and a −1 step reward
   soft value iteration diverges past a threshold α (evidence item 2). A sentence
   on this with the Ziebart citation is enough.
3. Policy statement: the soft-optimal policy puts probability on actions in
   proportion to exp(Q_soft/α). With tied returns the α → 0 limit is uniform over
   optimal paths, not over first actions (evidence item 3). Pick the grid so the
   statement on the page is exactly true for it, or show the path-count effect
   deliberately.
4. Robustness to a blocked route is not established by the sources for the
   planned reward (evidence item 4). Either drop it or report it strictly as the
   lesson's own run, without a general claim.
5. If any route has stochastic transitions, take the expectation of V outside the
   log-sum-exp (soft Bellman, Haarnoja eq. 7), not the optimistic inference form.

## Recent-pattern notes (orchestrator)


From tuning-and-evaluation-seeds, gaussian-policies, policy-learning-diagnostics.

Bookend furniture (why / takeaway / Background list / Go deeper) is template-
required; do not treat it as a habit to avoid.

Optional choices that now repeat:
- Why-this-matters cards open by restating an earlier lesson's setup ("Every
  Q-learner in this course ran with...", "Pendulum-v1 takes any torque...",
  "A PPO run that learns slowly..."). Open on this lesson's problem instead.
- First body sentence: "Let's give...", "We return to the dearer pendulum...". The
  "We return to" / "Let's" opener is recurring.
- Headlines: a full declarative finding with a precise number or an environment
  name. Deks: a formula or quantity, ending on a multiplier ("more than 25-fold",
  "a full start below the 10.9").
- Section sequence: concrete setup / derivation / run that checks the derivation /
  second run that tests a closed-form scaling law. Two of three last lessons ended
  the body on a closed-form scaling result (σ/√n·e_k; σ shrinking as
  1/√(1 + 4cαk)). Do not end on another.
- Takeaways restate the formula in the first sentence, then list each piece's
  limit. Vary.
- Go deeper lines: "Author, Title: §x for ..., and §y for ...". Template-required
  form; keep, but vary the verbs.
