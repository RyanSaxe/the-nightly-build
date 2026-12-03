# Commission: reinforcement-learning/probe-environments-for-dqn

Edition: scheduled run, 2026-12-03. Siblings: the Daily Brief and a Feature, neither
on reinforcement learning methods.

## Where the course stands

Stage 4 (deep value methods) has three lessons: `dqn-replay-and-target-networks`
(dqn.py on CartPole, target network, replay), `double-q-learning`, and
`multi-step-dqn-targets` (chains.py with Corridor-v0 and Ledge-v0, nstep_dqn.py).
Stage 4's remaining topics are Rainbow's ablation, small test environments with a
tabular cross-check, and reporting results across seeds. This lesson takes the
test-environment topic now, because the reporting lesson will use its
habit of checking a learner against a known answer, and Rainbow's ablation needs
prioritized replay, which the course has not taught.

## Topic and the one idea

Topic: small test environments that expose bugs in value learning, and a
tabular cross-check.

The one idea: a DQN bug usually shows up as an agent that learns slowly or not at
all, which looks the same as a bad hyperparameter. Environments small enough that
the exact action values are known by hand turn that into a pass/fail check, and
a ladder of them, each adding one part of the update (a value for a constant
reward, a value that depends on the observation, discounting across a step, a
value that depends on the action), localizes which part is broken. A tabular
cross-check against value iteration's exact Q* on a small MDP then tests the
whole learner on a case with more than one step.

## The case to start from

Start from dqn.py as printed in `dqn-replay-and-target-networks`, imported or
reused as that lesson printed it, with one or more realistic bugs planted
in a copy (candidates: the terminal mask dropped from the target, bootstrapping
through a truncation as if it were a termination or the reverse, the target
read from θ instead of θ⁻, a wrong axis in the action gather). The writer picks
the bugs that best show the ladder localizing them, and shows that the bugged
agent's CartPole curve alone does not identify the bug. The cross-check
environment is the writer's choice; reusing Corridor-v0 or Ledge-v0 from
chains.py is allowed where it fits, and value iteration is taught in
`finding-optimal-policies`.

Experiments, causes to test and page structure are the writer's. Report at most
two experimental results.

## Boundaries

- Do not teach Rainbow, prioritized replay, dueling or distributional heads.
- Do not teach seeds-and-intervals reporting; the next stage-4 lesson owns it.
  Running several seeds to check a result is still required by the series prompt.
- CPU only, each experiment a few minutes. torch from the CPU index as dqn.py does.

## Recent-pattern notes (for writer and editor)

Recent stage-4 lessons opened their first section with a concrete small case
("A fresh network and one CartPole transition", "A corridor's reward moves back
one cell per copy") and headlines stated a measured surprise with a number.
Vary that: the headline may lead with the number again only if the number is the
surprise. Recent deks were one long sentence joined by "and"; break that habit.
Template-required bookends ("Why this matters", "Background") are furniture and
not habits.

## Roles

Coach: pinned voice guide, not run. Researcher, writer, editor: inherit model,
xhigh effort (required by the series production policy).

## Decisions after research (researcher/01)

- Drop "usually" from the one idea. The page may say, with the record's
  support, that a failing run alone cannot tell a bug from bad hyperparameters
  or bad luck; it does not claim how common bugs are.
- The probe ladder comes from Andy Jones's post, written for an actor-critic
  agent; the lesson adapts it to DQN and says so, re-deriving what each rung's
  failure means for a value learner instead of reusing his labels.
- Calibrate first: a probe is pass/fail only once step count and learning rate
  make the correct learner pass on every seed tried. Show or state that
  calibration.
- Test the researcher's reasoning that reading the target from θ instead of θ⁻,
  and mishandling truncation, can pass the four rungs. If the runs confirm it,
  the lesson says which bugs the ladder catches and which it cannot, and adds
  the check that does catch the truncation bug (a probe that truncates, or the
  tabular cross-check with a time limit). A θ-for-θ⁻ bug changes stability and
  not the fixed point, so the page says what kind of check could see it, or
  states plainly that a known-answer check cannot. Keep within two reported
  results.
