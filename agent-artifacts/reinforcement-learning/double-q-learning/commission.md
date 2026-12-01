# Commission: reinforcement-learning/double-q-learning

Run date: 2026-12-01 (scheduled, `nb duty`). Template: lesson. Tags: none.

## Assignment

- Topic: stage 4, second item, first half. Double Q-learning. (Multi-step targets
  in deep value methods are a later lesson; n-step returns were taught in tabular
  prediction in `n-step-returns`.)
- Position in the course: `dqn-replay-and-target-networks` (30 Nov) built DQN on
  CartPole with replay and a target network, and stated that "Double Q-learning, a
  later lesson, takes up estimates that settle above a policy's value." The course
  has taught tabular Q-learning (`sarsa-and-q-learning`), epsilon-greedy
  (`epsilon-greedy-exploration`), semi-gradient updates, the deadly triad, and has
  a working PyTorch DQN listing on the page of the previous lesson that this lesson
  may import by linking it.
- The one idea: the max in the Q-learning target is a maximum of noisy estimates,
  and the expected maximum of noisy unbiased estimates is at least the maximum of
  the expectations, so the target is biased upward (maximization bias). Using one
  set of estimates to choose the action and an independent set to value it removes
  that bias (it can bias downward instead). Derive the bias and the decoupled
  estimator; show it first in a tabular case, then carry the same change into DQN
  as Double DQN (online network selects, target network evaluates).
- Case to start from: a small tabular MDP built to show maximization bias, such as
  Sutton and Barto's Example 6.7 (a start state with a "left" move into a state
  with many actions whose rewards are noisy with negative mean); the writer may
  build an equivalent environment. Then the CartPole DQN from the previous lesson
  with the one-line Double DQN target change, comparing the start-state estimate
  against the policy's measured discounted return. The writer chooses the
  experiments within the series limits (at most two reported results).
- Link back: `dqn-replay-and-target-networks`, `sarsa-and-q-learning`,
  `epsilon-greedy-exploration`, `n-step-returns` only if referenced.
- Out of scope: multi-step targets in DQN, Rainbow's ablation, dueling networks
  (mention only), tabular cross-check lesson, interval-estimate reporting lesson.
- Experiments, causes to test and page structure belong to the writer, under the
  series prompt's limits.

## Sources

- Required primary: van Hasselt 2010, "Double Q-learning" (NeurIPS 2010), the
  theorem on the single estimator's bias and the double estimator; van Hasselt,
  Guez and Silver 2016, "Deep Reinforcement Learning with Double Q-learning" (AAAI),
  the Double DQN target and its overestimation evidence; Sutton and Barto 2nd ed.
  section 6.7 (maximization bias, Example 6.7). Smith and Winkler 2006 ("The
  optimizer's curse") only if it clearly owns the statistical point.
- Check current tool behaviour: Gymnasium `CartPole-v1`, PyTorch CPU wheels via
  `uv` inline metadata (the previous lesson's tested header).

## Recent patterns to break

- Last lessons' headlines put a network, a cell or a method in subject position
  with one numeric comparison ("Each step on a Q-network moves the target it aims
  at"; "Cell 5's best move points away..."). Deks often open "Stripped of",
  "Changed one at a time on", "On <env>, ...". Use neither mold.
- Section headings in recent lessons are mostly full-sentence numeric claims;
  `dqn-replay-and-target-networks` mixed them with derivation headings
  ("DQN's loss, derived from ..."). Do not reuse the "<X>, derived from <Y>" form.
- Recurring phrasing: "across seeds" as a closer, "the same-design split",
  headings beginning "Without ...", "past 1,000"-style threshold headings.

## Production

Required directives (series `production.required: true`): researcher, writer and
editor at model `inherit`, effort `xhigh`. Voice guide pinned (written by
`nb start-article` into writing-coach/01), so no writing coach. Actual model and
effort recorded below per role as invoked.
- researcher/01: inherit, xhigh

## Decisions after research (researcher/01)

- The lesson's results rest on the tabular case. The maximization-bias MDP
  (Sutton and Barto Example 6.7, 10 actions at B as in the authors' code, or an
  equivalent the writer builds) carries the reported experiment: Q-learning against
  Double Q-learning, with a removal test on the page (e.g. both estimates updated
  from the same samples, or the evaluating table equal to the selecting one) so the
  independence claim stays checkable.
- The E[max] ≥ max E step is derived on the page in one line; no paper is cited as
  owning it. Thrun and Schwartz 1993 may be cited as the first statement for
  Q-learning; Smith and Winkler only for what they prove.
- Wording: the double estimator removes the upward bias only when the two estimates
  are independent, and it can underestimate (van Hasselt 2010's grid world). Double
  DQN reduced overestimation on Atari (van Hasselt, Guez and Silver 2016, Fig. 3,
  Table 1); its target network is "not fully decoupled". Do not write that Double
  DQN removes the bias. Cite van Hasselt 2010 section 2.1 for the single
  estimator's bias, not a numbered theorem.
- Double DQN appears as the one-line target change in a listing that imports from
  the previous lesson's dqn.py, with the paper's Atari finding. A CartPole Double
  DQN comparison may be reported only if its conclusion survives unseen seeds per
  the series prompt; the researcher's 10-seed pilot did not (seeds 5 to 9 showed no
  reduction). If it does not survive, the page says in a sentence that on CartPole
  at this budget the comparison did not settle, without numbers, and the handoff
  records the check. Any CartPole evaluation of discounted return lifts the time
  limit (max_episode_steps) since 500 steps caps the return at 99.34.
- writer/01: inherit, xhigh
- editor/01: inherit, xhigh
- editor/01 decision: approve. Sutton code-page source dropped for its self-signed https certificate (orchestrator agrees).
