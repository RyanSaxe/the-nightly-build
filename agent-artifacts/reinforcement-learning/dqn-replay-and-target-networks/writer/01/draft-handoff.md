# Draft handoff: reinforcement-learning/dqn-replay-and-target-networks (writer 01)

## Main idea (lesson identity, 26 words)

A Q-network's update raises its own bootstrap target. DQN's target network freezes that target between copies, and its replay buffer trains on independent, reused past transitions.

## Original work

The lesson derives a first-order rule for how far one semi-gradient step moves its own target. The rule is a single gradient ratio k that places a table (k = 0), the deadly-triad lesson's w → 2w fragment (k = 2) and a CartPole network (k ≈ 1) on one scale. The lesson checks the rule on one transition, then measures a 2 × 2 removal of replay and the target network on CartPole. No primary source does that measurement.

## Proof

`nb check … --series reinforcement-learning --repo /home/user/the-nightly-build` with link checks: **BLOCK 0, WARN 2, PUBLISHABLE.**

The two WARNs I left are both W-SENTENCE-DENSITY, and both fire on TeX source, not prose. One is the `gathered` block for δ_after and k in "How far one step moves its own target". The other is the `gathered` block for L_i and y in "DQN's loss…". The proof reads the TeX inside `nb-math-eq` as a 49-word and a 42-word sentence. No prose sentence is flagged.

## Case and settings

- I kept CartPole-v1 and made no substitution. Each `dqn.py` run takes about 60 s of one CPU core. `removals.py` runs 4 versions × 5 seeds and took 5 min 33 s on the 4 cores here, about 18 CPU-minutes. The page says so.
- The target-copy period is counted in **gradient updates** throughout: C = 250. The agent takes one update per step after the first 1,000 steps.
- I used Adam instead of the paper's RMSProp, and a code comment says so. The loss is plain squared error. The page doesn't mention the paper's error clipping (Contradiction 8), because no claim depends on it.
- Tags are left `[]`, following the commission's "Tags: none". `order` is null, like the recent lessons.

## Checks (off the page; the editor can rerun them)

All scripts are in `/tmp/claude-0/rl-writer/`. The lesson files are in `lesson/`, the checks in `checks/` and `explore/`.

1. **Unseen seeds 5–9 for removals.py.** Command: `checks/removals_seeds5_9.py`, which is `removals.py` with `SEEDS = range(5, 10)`. Output is in `checks/seeds5_9.out`.

   | buffer | C | late return [range] | peak start estimate [range] |
   |---|---|---|---|
   | 50000 | 250 | 404 [226, 500] | 104 [97, 110] |
   | 50000 | 1 | 418 [353, 479] | 2855 [1133, 6152] |
   | 64 | 250 | 260 [192, 396] | 103 [95, 109] |
   | 64 | 1 | 323 [219, 498] | 305 [149, 514] |

   - The value result held. With C = 1 and the full buffer, every seed passed 1,000. With C = 250, no seed passed 112. The newest 64 with C = 1 stayed below the full buffer.
   - Replay's effect on the return held. The full buffer beat the newest 64 at both values of C, in both seed sets.
   - The target network's effect on the return did not hold: DQN scored 439 vs 378 on seeds 0–4 and 404 vs 418 on seeds 5–9. The page says "no consistent effect" and gives no numbers for the unseen seeds.

2. **Worst case for the explanation of the value blow-up.** The page explains the blow-up as "each update raises the target it aims at, and replay repeats the update". The worst case is a moving target with no repetition.

   - Command: `uv run dqn.py --buffer 1 --batch 1 --target-period 1 --seed s` for s = 0–4. Outputs are in `checks/online_*.out`.
   - Peaks were 105.2, 108.5, 108.2, 111.0 and 102.4, as close to 100 as DQN's. Late returns were 431, 406, 293, 479 and 56.
   - The explanation covers this case: without reuse there is no blow-up. The page states the conclusion without the numbers.

3. **k beyond the one transition.** Command: `explore/kappa2.py`, which imports the lesson's `dqn.py`. It used fresh networks from seeds 0, 1 and 2, with 2,000 random-action transitions each.

   - When the best action at s′ equals the updated action, k ran from 0.80 to 1.12, with medians of 0.95–0.99.
   - Otherwise k ran from −0.23 to 0.12.
   - The page says "near 1 … near 0 otherwise" without the numbers.

4. **Standalone run.** `uv run dqn.py --seed 0`, run exactly as printed, reproduces seed 0 of `removals.py`: peak 97.7, which prints as 98 in the range, and the last four evaluations all at 500. `one_update.py` was rerun and its output is identical to the page.

5. **Why there is no causal claim about the full buffer vs the newest 64 with C = 1.** The two buffers differ at once in how independent their samples are and in how old the policies behind them are. The page says the runs can't separate the two.

## Display text

- **Headline:** "Each step on a Q-network raises the target it aims at." The mechanism is the subject, not a method or a cell, and it carries no numeric comparison.
- **Dek:** I checked "past 1,000" (every seed's peak was 1,643–4,786), "ten times what any policy earns" (the bound is 1/(1 − γ) = 100) and "every 250 updates" against `removals.out`. The `nb-meta` dek and the dekline are identical.
- **Headings:** the five headings use different forms. Two are noun phrases, one is a noun clause, one is a numeric claim, and none begins "Without". The deadly-triad material and the Problems sit at the end of the removals section, not under their own heading.

## Open items for the editor

- **Length.** By my count the prose is about 2,260 words. That includes captions, math legends, `details` summaries and problems, and excludes code, output, equations, SVG text, reading bands and sources. It is still above the ~2,200 ceiling after I cut the separate deadly-triad section, the Atari detail and the van Hasselt Atari percentages. The next cuts I would make are the Atari sentence in the return paragraph and the install-size sentence.
- **DQN's peaks reach up to 110, slightly above the bound of 100.** The page points to double Q-learning, a later lesson, and claims no cause, because no removal test was run.
- **Lin 1992** is cited as the paper that "named and defined" experience replay, as the commission decided. The page does not say DQN uses Lin's replay. The Go deeper row notes Lin's restriction to policy actions.
- **CleanRL** appears only in Go deeper, with the note about its pinned Gymnasium version. It is not cited in the body.
- **The CPU-index sizes** (2.8 GiB vs 200 MiB) come from the evidence record's S9 and S10 and are cited to the PyPI release page, with a `data-nb-note`.
- **Visual check.** All three figures are inline SVG drawn from the printed outputs. The generators are in `/tmp/claude-0/rl-writer/figs/` and are not committed. I captured the page with `nb preview` and Playwright at 390 px and 1280 px, in light and dark, with no horizontal overflow. I fixed the label collisions I found in Figs. 2 and 3, and split the semi-gradient equation so it fits a phone. Screenshots are in `/tmp/claude-0/rl-writer/shots/`.
