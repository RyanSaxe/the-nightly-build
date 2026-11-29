# Draft handoff: reinforcement-learning/one-change-at-a-time (writer 01)

## Main idea (template sentence, 27 words)

A design change has a measured effect only when its runs differ from the
baseline's by more than two groups of the baseline's own runs, on other seeds,
differ.

## Original work

The lesson runs its own one-change-at-a-time study on a new environment. It
turns Henderson's seed split into a working rule by showing, on shared seeds,
one change beyond the split, one inside it, and a pair whose credit flips sign
with order. It then traces the flip to whether each table row fixes the shaping
potential, and tests that with a removal run.

## Proof

`nb check … --series reinforcement-learning --repo …` with links:
BLOCK 0, WARN 0, PUBLISHABLE. Stamped: 4,362 words, 19 min, 6 sources.

Prose by my count (cards, captions, table and problems; no code, output, SVG
text or bands) is about 2,240 words, a little over the template's 2,200. The
third problem was already cut for length.

Both listings were copied out of the page into an empty folder and run with
`uv run`. Both outputs match the printed output byte for byte. `project.py`
takes about 15 s.

Rendered with `nb preview` and Playwright at 1280 px and 390 px, in light and
dark. No horizontal scroll and no console errors. Every figure was inspected.

## Design decisions the editor should know

- **Yardstick.** I used eight groups of ten baseline seeds (0–79), not a single
  10/10 split. A single split's gap is itself one draw. Seeds 0–9 against
  10–19 differ by 0.3, while 50–59 against 60–69 differ by 4.2. The page uses
  the largest gap (4.2) and ties it to σ/√n. It states plainly that a change
  smaller than one run's spread can still be real.
- **No moves-left change.** The 200-move `TimeLimit` is a truncation outside
  the task, and the target bootstraps at the cut. Moves-left therefore isn't
  part of the state here. The three changes are the key bit, shaping and
  removal.
- **Potential.** Φ = γ^(moves left via the key). In a prototype, the shaping
  lesson's Φ = −moves (and −moves/14) stalled learning with or without the key
  bit. That fits "started from Φ": a start below every true value. It is a side
  result and is not on the page.
- **Learner.** `q_learning` breaks ties at random in training, and the page
  says so. With argmax-first ties, a zero table under sparse reward barely
  explores. Evaluation uses argmax.
- **Mechanism wording.** I cut an earlier claim that a wait's target is γ times
  the cell's best estimate. Under shaping, a wait also pays (γ−1)Φ, so that
  claim was wrong. The page now says the runs don't show why in detail. It
  keeps the established part (no starting table matches when a row has two
  potentials) and the removal test.

## Checks (throwaway; each is a few lines around `project.runs`)

- **Seeds 10–79, every design, in groups of ten, gaps against the same seeds'
  baseline.**
  - Key bit: +8.4 to +12.3.
  - Shaping: −5.5 to −10.3.
  - No wait: −1.0 to +4.0. That is inside 4.2 every time; +4.0 is on seeds
    60–69, the low baseline group.
  - Shaping's credit: negative when added first in every group. After the key
    bit it is +1.3 to +3.0.
  - Key bit after shaping: +19.2 to +21.6.
  - Upper-only training: shaping 12.0 against a baseline of 10.9 to 11.9 in
    every group.
- **ε 0.05 and 0.2 at 60 episodes, and 40, 100 and 200 episodes at ε 0.1
  (seeds 0–19).**
  - The signs of the key bit and shaping hold, and no-wait stays within ±2.
  - At 40 episodes, shaping's loss shrinks to −2.4, because the baseline is
    lower there.
  - At 200 episodes, every baseline run sits at the 12-start ceiling, so the
    split collapses.
- **Removal, 200 paired seeds at 60 episodes.** No-wait minus baseline is
  +0.4 ± 0.3 starts (SE). The conclusion stays "can't tell", and nothing on
  the page depends on this number.
- **Ceiling of 12 without the key bit.** This is derived on the page. No
  baseline run solves a lower-room start (40 seeds checked), and all 80 printed
  scores are ≤ 12.
- **Alternative cause for shaping's harm (the wait move).** Shaping without
  wait is as bad as shaping (−4.3 to −8.9 against the baseline). So wait is not
  the cause.
- **Worst case for "shaping is a start when each row has one potential".** I
  gave the cell-only table a potential of the cell alone (the with-key
  distances everywhere). It solves 0 starts on 40 seeds. A row-fixed potential
  is necessary but not sufficient: that start is too high for keyless states
  near the locked door. The page claims only that shaping is a start again and
  reports the upper-only result. It does not say every row-fixed potential
  helps.
- **Route figures (seed 4).**
  - The baseline fails from cell 17 in 10 of 10 seeds.
  - The key bit solves cell 17 in 8 of 10.
  - Shaping without the key bit fails from cell 9 in 10 of 10. In 9 of them the
    route stops in the upper room; in seed 8 it enters the passage and stops.
  - Key bit plus shaping solves cell 9 in 10 of 10.

## Open questions

None blocking. If the editor wants Henderson's single split on the page, a
10/10 split of seeds 0–19 gives only 0.3. That would make the yardstick look
much smaller than the eight groups show, so I kept the eight groups.
