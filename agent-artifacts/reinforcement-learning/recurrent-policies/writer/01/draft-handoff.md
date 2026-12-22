# Draft handoff: reinforcement-learning/recurrent-policies (writer 01)

## Main idea (30 words)

A recurrent policy acts on a state updated from every observation; PPO trains it by replaying each rollout column in order from its stored start state, zeroed after reset rows.

## Original work

The lesson works out recurrent PPO's bookkeeping from PPO's ratio under the course's next-step autoreset. It covers which row carries the reset, why one stored state per copy makes every first ratio exactly 1, and where the gradient stops. It then checks each point with its own T-maze runs, including the frame-stack contrast that no source measured.

## Proof

`nb check ... --series reinforcement-learning --repo /home/user/the-nightly-build` with links: BLOCK 0, WARN 2, PUBLISHABLE.

I left both warnings on purpose. They are W-SENTENCE-DENSITY on the KaTeX source of the ratio-with-replay equation and the gradient recursion. The checker counts TeX tokens and braces as words and punctuation. No prose sentence reaches 40 words.

## Choices the editor should know

- Environment: a T-maze in Bakker's style, with his three-bit observations. Every corridor action moves east, so the cue always comes exactly L moves before the turn, which removes contradiction 5. Each episode draws L from 1 to 12. The page states the difference from Bakker's four-move agent. Bakker is cited as 2001, per the decisions.
- Bookkeeping follows the CleanRL scheme from the decisions: one stored state per copy per rollout, minibatches of whole columns in row order. Under next-step autoreset the state is zeroed *after* the reset row. The reset row's input is still the old episode's last observation, so its value stays the right bootstrap for a truncated move. The new episode's first observation enters on the next row and meets zeros. That lesson is linked.
- Stored-state removal test (`--zero-state`) reports the ratio as the decisions ask. Before every update's first step the largest |r − 1| is exactly 0.00e+00 from the stored state, measured on a full-batch replay whose shapes match the rollout. From zeros it reaches 173. Returns do not move here, and the page says why.
- DRQN is cited only for the flickering-Pong comparison against a ten-frame DQN (AAAI PDF). R2D2 gets a one-sentence pointer on stored state and burn-in. sb3-contrib RecurrentPPO appears only as a Go deeper row, because no listing uses it. That row describes its per-row stored states and padded sequences.
- "Learning gets harder with L" comes from sources (Bakker Fig. 3 counts, and Ni et al.'s "falter at 250"), not from a run of mine.
- Code reuse: `rppo.py` imports `clipped_objective` and constants from `ppo.py` (linked: ppo-clipped-objective) and `batched_gae` from `vector_gae.py` (linked: vector-environments-and-autoreset), which imports `hallway.py` (linked: one-step-actor-critic). The learning rate of 1e-3 is mine, against ppo.py's 3e-4. I didn't test whether 3e-4 also learns within 60–80 updates.
- Prose is about 2,100 words by my per-section count. That count leaves out code, outputs, equations, SVG text, reading bands and sources.

## Checks off the page (throwaway code in my scratch dir; how to rerun)

Each check imports `rppo.py`. Where it needs other rollout sizes, it sets `rppo.ROWS` and `rppo.COPIES` before calling `train`. For a fixed L, it swaps in a `TMaze` subclass whose `reset` sets `length`. Checks 1, 2 and the last two parts of 4 measure P(right turn) with `junction`. Check 3 and the first part of 4 ran on an earlier revision of `rppo.py` with the same training code. That revision printed the share of right turns in each rollout, which is the number reported for them.

1. Unused seeds 5–9, 80 updates, same measurement as `runs.py`. Stack: L ≤ 3 at 0.94–1.00, L ≥ 4 exactly 0.50 in every seed. LSTM: 0.99–1.00 at every L in every seed. The conclusion holds.
2. `--zero-state` on seeds 1–4, 60 updates. The largest |r − 1| reaches 17 to 2,180 (0 with the stored state). P(right) by L ends at 1.00 for L ≥ 3 in every seed, and 0.90–0.99 at L = 1. "Returns barely move" holds across seeds.
3. Worst case for the "few rows start wrong" explanation: rollouts of 16 rows from 64 copies, so most columns start mid-episode, seeds 0–1. Stored state learns by about update 30 in both. Zero state learns by about update 40 in one seed and only by about 50 in the other (0.75 at update 40). The explanation fits: the cost grows when more rows start from the wrong state.
4. Credit window (not on the page; see the question below).
   - Every corridor 12 moves long, rollouts of 8 rows from 128 copies, so no rollout holds both cue and turn: P(right) stays 0.50 for 100 updates in 2 of 2 seeds. The control, 128 rows from 8 copies, learned by about update 60 and 90 in one RNG stream, but seed 0 had not learned by 100 in another. Fixed L = 12 is slow and seed-dependent.
   - L from 1 to 12 with rollouts of 4 rows from 256 copies, where only corridors of 3 moves or fewer fit: every seed of 4 learned every L (0.99–1.00) by update 80.
   - L from 4 to 12 with 4-row rollouts, where no corridor fits: after 100 updates two seeds were at chance and two had reached 0.71 and 0.93. With 128-row rollouts, 3 of 4 seeds were at 0.98 or more by update 40 and the fourth by update 100.

## Open questions for the orchestrator

- Credit window. The page states only what the derivation shows: a turn whose cue lies in the previous rollout gives no gradient for writing the cue. It adds that about one episode in twenty is split here, and it doesn't claim the LSTM fails past the window. Check 4 shows learning can still cross the window, probably because the weights shared across rows learn to hold the cue on shorter corridors that fit. Some seeds even learn with no corridor fitting, by a route I haven't traced. Adding this would cost about 250 words and a third run, and the explanation for those seeds is untested. My recommendation is to leave it off the page. Tell me if you want it.
- The LSTM learns L = 1 last in every seed, a few updates after L = 2–12, which it learns longest first. The page says we haven't looked into why.
