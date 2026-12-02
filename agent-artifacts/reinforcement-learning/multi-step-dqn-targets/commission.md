# Commission: reinforcement-learning/multi-step-dqn-targets

Run date: 2026-12-02 (scheduled, `nb duty`). Template: lesson. Tags: none.

## Assignment

- Topic: stage 4, second item, second half. Multi-step targets in DQN. Double
  Q-learning and Double DQN were taught in `double-q-learning` (1 Dec), which named
  multi-step targets as a later lesson. Rainbow's ablation, the bug-exposing test
  environments with a tabular cross-check, and the reporting lesson come after.
- Position in the course: tabular n-step TD prediction was taught in
  `n-step-returns` (19-state random walk); importance sampling for off-policy
  learning in `off-policy-importance-sampling`; Q-learning and SARSA in
  `sarsa-and-q-learning`; epsilon-greedy in `epsilon-greedy-exploration`; DQN with
  replay and target network in `dqn-replay-and-target-networks` (its `dqn.py` is
  printed there and may be imported by linking that lesson); Double DQN in
  `double-q-learning` (`double_dqn.py`). The course has not taught n-step
  *control* targets, Q(λ), Retrace, or eligibility traces (mention-only topic).
- The one idea: DQN's one-step target moves reward information back one
  transition per update. A target that sums n rewards from a stored trajectory and
  then bootstraps from the target network's max at step n moves it back n
  transitions per update. The n-1 intermediate actions in that stored trajectory
  were chosen by the behavior policy that collected it (ε-greedy on an older
  network), not by the greedy policy the max-target estimates. Without an
  importance-sampling correction (which Rainbow and Ape-X omit) the n-step target
  estimates a mix of the behavior policy's and the greedy policy's values, and that
  bias grows with n, ε and the age of the data in the buffer. Derive the target, the
  speed-up in propagation, and the off-policy bias (which part of the sum is the
  behavior policy's return), and connect the bias to what `off-policy-importance-sampling`
  showed: the exact correction is a product of per-step ratios, and for a greedy
  target policy that product is zero whenever a stored action is not greedy.
- Case to start from: a sparse-reward environment where the one-step target is
  visibly slow, observed through features a small network must generalize over,
  e.g. a long corridor or chain with the only reward at the far end, run with the
  previous lessons' DQN code. A design where exploratory steps are costly (a hazard
  beside the path, as in the cliff) shows the bias: the n-step target values the
  risky path by ε-greedy behavior and can prefer a safer, longer one. The writer
  may build one environment that shows both, or use two, and picks the
  experiments within the series limits (at most two reported results, removal test
  on the page for any causal claim).
- Show what the agent learned, not only a curve: e.g. the value estimate along the
  corridor after k updates for n = 1 and n = 3 or 5, and the greedy route near the
  hazard.
- Link back: `n-step-returns`, `off-policy-importance-sampling`,
  `dqn-replay-and-target-networks`, `double-q-learning`, and `sarsa-and-q-learning`
  if the SARSA-like bias is compared.
- Out of scope / mention only: Rainbow's ablation (next lesson, may get one
  sentence pointer), Retrace and Tree Backup (one sentence and a pointer as the
  corrected alternatives), Q(λ)/eligibility traces (mention only), distributional
  RL, prioritized replay, dueling networks.

## Sources

- Required primary: Sutton and Barto 2nd ed. chapter 7 (n-step SARSA, n-step
  off-policy learning with importance sampling, section 7.3; the n-step tree
  backup, section 7.5) with page numbers; Hessel et al. 2018, "Rainbow" (AAAI),
  the multi-step loss as printed and its note that the target is uncorrected;
  Mnih et al. 2015 only where DQN's original target is cited.
- Strong candidates where they own a claim the page uses: Hernandez-Garcia and
  Sutton 2019, "Understanding Multi-Step Deep Reinforcement Learning: A Systematic
  Study of the DQN Target"; Fedus et al. 2020, "Revisiting Fundamentals of
  Experience Replay" (n-step's interaction with replay size and data age); Munos
  et al. 2016, "Safe and Efficient Off-Policy Reinforcement Learning" (Retrace);
  Horgan et al. 2018 (Ape-X) if it owns the uncorrected n-step use; Peng and
  Williams 1996 only if cited. Researcher confirms each before it is cited.
- Check current tool behaviour: Gymnasium (custom env with `check_env`), PyTorch
  CPU wheels via `uv` inline metadata as the previous lessons used.

## Recent patterns to break

- Headlines of the last lessons put a mechanism or method in subject position
  with a single numeric comparison or a "only if" condition ("A second table
  removes Q-learning's upward bias only if it learns from other samples"; "Each
  step on a Q-network moves the target it aims at"). Do not use the "... only if
  ..." mold, and do not open the headline with "Each".
- Deks lead with the most extreme number in a run ("in up to 93% of runs",
  "past 1,000"). Lead the dek with something other than a worst-case figure.
- Why this matters ends with a stock "By the end you can ..." / "you will find
  ..." sentence in the last lessons. Say what the reader can do in words particular
  to this lesson without that opener.
- Section headings recently: "Why the largest estimate runs high",
  "Choosing with one table and valuing with another", "The fix needs ...". Avoid
  "The fix ..." headings and "Why X runs Y" headings.
- Recurring phrasing: "across seeds" as a sentence closer, "the same-design
  split", "past 1,000"-style threshold claims, "two sets of estimates".

## Neighbours in this edition

- feature (topic pending) and daily-brief/2026-12-02. If the feature lands on an
  RL or LLM-training topic, the lesson stays on its classic-method ground and does
  not discuss current LLM recipes.

## Production

Required directives (series `production.required: true`): researcher, writer and
editor at model `inherit`, effort `xhigh`. Voice guide pinned (written by
`nb start-article` into writing-coach/01), so no writing coach. Actual model and
effort recorded below per role as invoked.
- researcher/01: inherit, xhigh

## Decisions after research (researcher/01)

- "Uncorrected" is attributed to Ape-X, which says so in words. Rainbow appears
  only through its multi-step loss as printed (the page may note the printed loss
  carries no importance ratio, without saying the paper calls it uncorrected).
  Do not say Rainbow acted ε-greedily; it used noisy networks with ε = 0.
- Propagation speed: in DQN with a target network, reward information moves back
  n transitions per target-network refresh, not per gradient update. The page's
  derivation and any figure state it in those terms.
- The bias is derived on the page and characterised by Rowland et al.'s fixed
  point (Prop. B.1: the uncorrected target's values belong to a policy that follows
  the behaviour policy for n−1 of every n steps). No source measures the bias
  against ε or data age, so the page makes no literature claim about that trend;
  the lesson's own run may show it within the two-result limit.
- Fair to the practice: state that the systematic studies found uncorrected n-step
  targets helped (Fedus et al. 2020 with larger, older buffers; Hernandez-Garcia and
  Sutton 2019 at n = 20 on Mountain Car) before showing where the bias bites. The
  lesson's point is the trade, not that n-step DQN is wrong.
- The researcher's ledge pilot, which flips the route choice and matches the exact
  fixed point, is available to the writer; the writer owns the final environment
  and experiments.
- writer/01: inherit, xhigh
- writer/01 queries, decided: the off-page data-age check stays off the page
  (two-result limit); at most one sentence may say that older data in the buffer
  moves the estimate further, without numbers. The 0.9 that appears as both the
  forward-move probability and the discount is the editor's call: change a
  parameter or the notation so no reader can confuse them, and rerun if a
  parameter changes.
- editor/01: inherit, xhigh
- editor/01 decision: approve after direct edits; listings rerun byte-identical, unseen seeds hold.
