# Commission: reinforcement-learning/recurrent-policies

Authorized by `nb duty` on 2026-12-22 (open section). Template `lesson`. The series pins
its voice guide, so `writing-coach/01/voice-guide.md` was written by `nb start-article`
and no coach runs.

## Topic and place in the course

Stage 6, "Partial observability with recurrent policies". The course has taught, among
much else: the Markov property and frame stacking (`frame-stacking-and-the-markov-property`,
rolling ball), time awareness (`time-awareness`), REINFORCE, actor-critic, GAE, the vector
environment contract and autoreset (`vector-environments-and-autoreset`), the course's
own PPO in `ppo.py` (`ppo-clipped-objective`, `ppo-implementation-details`,
`policy-learning-diagnostics`), and in stage 6 so far UCB and regret, count bonuses and
random network distillation. It has not taught recurrent networks for RL, backpropagation
through time inside an RL update, or any memory-based policy. The reader knows RNNs, LSTMs
and GRUs as ML practitioners (press background) but not how they enter an RL algorithm.

## The one idea

A recurrent policy replaces the observation with a hidden state the network carries
forward, h_t = f(h_{t-1}, o_t), so the policy conditions on the whole history where a frame
stack conditions on a fixed window. Making that work inside on-policy training is
bookkeeping the lesson must derive and show: the rollout stores the hidden state at the
start of each training sequence, the update replays sequences in order from that stored
state rather than from zeros, the hidden state is reset where an episode ends (the
autoreset step taught earlier), and minibatches are cut along environments and sequences,
never shuffled across time steps.

## Case to start from

A memory task where the information needed to act arrives once and must be held for a
number of steps chosen by the environment: a T-maze in the style of Bakker (2002), a cue
shown only at the first step and a junction after a corridor of length L. A frame stack of
k frames solves it while L < k and fails past it; a recurrent policy should not depend on
L in that way. The writer may choose another environment if a run shows a cleaner
contrast, and should link the frame-stacking lesson where the earlier fix is compared.

## Boundaries

- Mention only, if at all: recurrent replay for value methods (R2D2's stored state and
  burn-in) as a pointer, transformers as memory as a pointer.
- Not this lesson: masking in policy gradients, curricula, speed benchmarking, which are
  later stage-6 topics.
- At most two experimental results outside the bookkeeping derivation. A removal test
  for any causal claim (for example, replaying sequences from a zero state instead of the
  stored one, or not resetting at episode boundaries) belongs on the page as a flag.
- Laptop CPU, a few minutes per experiment. Python files with inline script metadata,
  runnable with `uv run`. A later lesson may import `ppo.py` if the lesson links the
  lesson that printed it; otherwise print every file the listings need.
- If an off-the-shelf recurrent agent is used for comparison (sb3-contrib RecurrentPPO),
  check that it still exists and behaves as described in December 2026.

## Sources the lesson is likely to need

Bakker 2002 (RL with LSTM, T-maze); Hausknecht and Stone 2015 (DRQN) as the deep-RL
introduction of recurrent policies; the sb3-contrib RecurrentPPO documentation if used;
Kapturowski et al. 2019 (R2D2) only for the stored-state pointer; one source on
POMDPs/belief states (Kaelbling, Littman and Cassandra 1998) if the lesson defines a POMDP.
Cite little: derivations and runs printed on the page are their own evidence.

## Neighbours in this edition

A daily brief and a feature publish alongside. Neither covers recurrent RL.

## Recent patterns to break

Recent headlines put a concrete measured number in a long sentence ("…fell more than
fiftyfold", "…in n + 1 episodes, where ε-greedy needs at least 2ⁿ", "…a full start
below the 10.9"). Four of the last six headlines carry the contrast "where X needs Y" or
"ignores X and parks at Y". Recent deks open with "The bonus RND pays is…", "A count bonus
of…" — a definition-first dek. Recent section headings in the last three lessons begin with
a subject + present verb ("The predictor misses…", "A bonus of β/√N covers…"); vary them.
Recent lessons place the code first and the figure second in most sections.

## Model and effort record

Policy is `required`: researcher, writer and editor at the orchestrator's model and
effort xhigh. They run as subagents that inherit the session model with effort xhigh.
Writing coach not run (voice guide pinned).

## Decisions after research (orchestrator, round 01)

- Bakker's paper is NIPS 14, 2001; cite it as 2001.
- The course pins Gymnasium 1.4.0 and its vector lesson (`vector-environments-and-autoreset`)
  teaches next-step autoreset as the default, with the extra restart row dropped from the
  batch. The hidden-state reset must be consistent with that: the lesson states which row
  carries the reset under next-step autoreset and links that lesson.
- Reword the idea's claim: a recurrent policy's capacity to act on the cue does not depend on
  L the way a k-frame stack's does, but learning to hold the cue still gets harder with L.
  Keep L inside the training sequence/rollout window and say on the page why the window
  limits credit across time (no gradient connects cue to junction past it).
- The frame-stack contrast comes from the lesson's own run; no source measured it. Make the
  stack case honest: the agent cannot write the cue into its own observation.
- Bookkeeping: follow the CleanRL-style scheme the commission describes (one stored state
  per environment per rollout, minibatches of whole environments, in time order). sb3-contrib
  stores per-step states; mention it in a sentence if used.
- Removal test for the stored state: report the probability ratio on the first minibatch
  before any update (exactly 1 with the stored state, not 1 with zeros), not only returns.
- DRQN is cited for recurrent policies under flicker, not as a precedent for stored-state
  replay; its updates used zero states. R2D2 is the stored-state pointer.

## Decisions after the first draft (orchestrator)

- Credit window: the page states only what the derivation shows (no gradient links a cue
  to its turn across a rollout boundary) and does not claim that learning fails past the
  window. The writer's off-page runs, in which some seeds learned with no rollout holding
  both cue and turn, stay in the handoff and off the page; the page must not imply the
  opposite of what those runs found.
- Learning rate 1e-3 differs from ppo.py's 3e-4; the page says which it uses.
- L = 1 learning last stays as one sentence saying it was not investigated.
