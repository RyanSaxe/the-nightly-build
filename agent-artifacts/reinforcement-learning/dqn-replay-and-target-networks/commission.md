# Commission: reinforcement-learning/dqn-replay-and-target-networks

Run date: 2026-11-30 (scheduled, `nb duty`). Template: lesson. Tags: none.

## Assignment

- Topic: stage 4, first item. DQN with an experience replay buffer and a target
  network, on a small environment.
- Position in the course: stage 3 closed with `one-change-at-a-time` (29 Nov).
  The course has taught tabular Q-learning (`sarsa-and-q-learning`), semi-gradient
  updates with linear features (`semi-gradient-td`), and the deadly triad on
  Baird's counterexample (`the-deadly-triad`). It has used Stable-Baselines3 PPO as
  a library call (`training-an-off-the-shelf-agent`, `action-masking-in-maskable-ppo`).
  It has not yet trained a neural network value function by hand.
- The one idea: semi-gradient Q-learning with a neural network, updated online
  from each new transition, chases a target computed from the same weights it is
  changing and fits consecutive, correlated transitions. A replay buffer samples
  past transitions independently and reuses them. A target network holds the
  bootstrap target fixed between periodic copies. The lesson derives the DQN loss
  and update from the semi-gradient Q-learning update the course already taught,
  and shows what each of the two parts changes.
- Case to start from: Gymnasium's `CartPole-v1`, on a laptop CPU, with a small MLP
  written in PyTorch. The writer may substitute another small Gymnasium or course
  environment only if CartPole cannot show the idea within a few minutes of CPU per
  experiment, and must record the reason in `draft-handoff.md`.
- Link back: `the-deadly-triad` (a neural Q-network trained off-policy with
  bootstrapping has all three elements; replay makes it more off-policy, not less),
  `sarsa-and-q-learning` for the tabular update, `semi-gradient-td` for the
  semi-gradient form, `termination-and-truncation` for the bootstrap mask at a
  CartPole truncation.
- Out of scope for this lesson (later stage 4 lessons): double Q-learning,
  multi-step targets, Rainbow, tabular cross-checks and small bug-exposing test
  environments, and interval-estimate reporting beyond what this lesson's own two
  results need. Dueling networks, distributional RL, noisy nets and Atari are
  "mention only".
- Experiments, causes to test and page structure belong to the writer, under the
  series prompt's limits (at most two reported results, removal tests on the page,
  unseen-seed reruns logged in the handoff).

## Sources

- Required primary: Mnih et al., "Human-level control through deep reinforcement
  learning", Nature 518 (2015), Methods and Algorithm 1; Mnih et al. 2013 arXiv
  1312.5602 as the paper that introduced the method; Lin 1992 for experience replay
  as the origin of the idea. Sutton and Barto 2nd ed. for the semi-gradient form.
- Check current tool behaviour: Gymnasium `CartPole-v1` (its termination and
  truncation conditions, 500-step limit, reward per step), and PyTorch CPU install
  through `uv` inline metadata. CleanRL's `dqn.py` may be cited as reading material
  and a reference run, not copied.

## Recent patterns to break

- Headlines of the last lessons put a method name or a cell in subject position
  and state one comparison. Four of the last six deks use the mold "On <env>, <agent>
  does X only when/while Y" (`time-awareness`, `the-deadly-triad`,
  `held-out-levels` close to it). Do not use that mold for this dek.
- Section headings in recent lessons are almost all full-sentence numeric claims.
  Vary them; a short noun-phrase step is allowed where it carries the argument.
- Recurring phrasing in recent lessons to avoid repeating: "across seeds" as a
  closing phrase, "the same-design split", headings that begin "Without ...".

## Production

Required directives (series `production.required: true`): researcher, writer and
editor at model `inherit`, effort `xhigh`. Voice guide pinned, so no writing
coach. Actual model and effort recorded below per role as invoked.

- researcher/01: inherit, xhigh

## Decisions after research

- Lin 1992 is cited as the paper that named and defined experience replay, not as
  its first use. No further search for the 1993 report (orchestrator's decision).
- The target network is introduced in the 2015 Nature paper; the 2013 paper
  bootstraps from the trained weights. The page says which paper added which part.
- "Replay makes training more off-policy" is stated as a property of the data
  (transitions from past policies), cited to the DQN papers, Lin and van Hasselt et
  al. 2018. It is not written as "less stable" unless the lesson's own run shows it.
- The lesson states its target-copy period in one unit (gradient updates or
  environment steps) and keeps that unit throughout.
- Install torch from the PyTorch CPU index in the inline metadata so `uv run` does
  not pull CUDA wheels; the record has a tested header.
- Atari ablation numbers (Extended Data Table 3) may be quoted as the paper's
  result, labelled as Atari; the lesson's CartPole numbers come from its own runs.
- writer/01: inherit, xhigh
- editor/01: inherit, xhigh
- editor/01 decision: approve. Two W-SENTENCE-DENSITY warnings accepted as false positives on TeX in gathered equation blocks (orchestrator agrees).
