# Draft handoff: reinforcement-learning/ucb-and-regret (writer 01)

## Main idea (29 words)

Regret is each bad arm's gap times its expected pulls; a fixed ε pulls bad arms
in proportion to T, while UCB1's Hoeffding bonus holds each to O(ln T/Δ²).

## Original work

The lesson runs the regret decomposition and the UCB1 pull-count proof on one
four-armed Bernoulli bandit and draws each rule's regret as gap-by-pulls area,
showing that fixed ε's loss sits on the farthest arm while UCB1's counts stay
near a quarter of the 8 ln T / Δ² bound and put most of the regret on the
closest arm.

## Proof

`nb check … --series reinforcement-learning --repo /home/user/the-nightly-build`
with links: BLOCK 0, WARN 0. No warning left standing.

Prose comes to about 2,200 words by my own count of the rendered page, which
leaves out inline and display math, code, output, SVG text, the reading bands
and the sources list. That sits at the template's limit, so the editor's count
decides. To get there I cut one whole idea (see below) and the third problem.

## Checks the editor can rerun (all with code/regret.py, which takes a seed argument)

- **New seeds.** `uv run regret.py 1` and `uv run regret.py 2` (seed 0 is on the
  page). Every page conclusion held on both:
  - The fixed-ε slope was 0.0225.
  - UCB1's counts stayed under the bound at every T.
  - UCB1's pulls·Δ²/ln T at 10⁶ ran from 1.78 to 1.97.
  - UCB1's regret shares were 0.63–0.64 / 0.22–0.23 / 0.14, and fixed ε's
    were 0.11 / 0.33 / 0.55–0.56.
  - From 10³ on, UCB1's regret rose by 100–121 for each tenfold increase in T.
  - Run 0's upper bounds were within 0.001 of each other at 10⁶ on every seed.
    At 10³ the spread was within 0.005–0.016.
  - The c = 0 rule left 24% and 28% of runs stuck (28% on seed 0). Its regret
    was 28,006 and 40,003 at 10⁶, linear on both seeds, so the page says "about
    a quarter" and gives seed 0's 35,002.
- **Removal test, on the page.** Setting c = 0 removes the bonus, which is the
  cause the page gives for "no arm is dropped for good". The runs stall and
  regret turns linear.
- **Worst case for the bound.** That is arm 1, with a gap of 0.1. The page
  states that its bound (5,530) exceeds T at 1,000 pulls. A throwaway run of
  100 runs × 10⁶ pulls gave arm 1's pulls·Δ²/ln T as 0.95, 1.52 and 1.83 at
  10⁴, 10⁵ and 10⁶. It is still rising, so the page says "measured" and "still
  rising" and claims no limit.
- **Fixed ε.** The derived slope (ε/K)ΣΔ = 0.0225 matches the measured slope
  over the last 900,000 pulls on all three seeds.
- **Listings.** I extracted bandit.py and regret.py from the finished HTML into
  a clean folder and ran `uv run regret.py`. Its output is identical to the
  printed output block, apart from the leading blank line the block trims.
  The run takes about 1.5 minutes.
- **Figures.** The off-page scripts are in code/figures/. `python3 series.py
  series.json` reruns seed 0 at dense checkpoints, and `python3 figures.py
  <dir>` draws the SVGs from series.json and output.txt. The decade points
  match the printed output exactly. Every figure was checked at 390 px and
  1280 px in light and dark: no horizontal scroll and no overlaps after fixes.

## Decisions and open questions

- **Originators (please confirm).** Hoeffding (1963) and Lai–Robbins (1985)
  were never opened, so they are not in the Sources list. Hoeffding's
  inequality is cited to Lattimore and Szepesvári eq. (5.8) and Auer et al.
  Fact 1. Lai and Robbins are named once, as the work Lattimore and Szepesvári
  trace their Theorem 16.2 to, and that sentence is cited to L&S. Neither
  Hoeffding's year nor his first name appears on the page. If the commission's
  "cited only as the originators" meant Sources entries with a not-opened note,
  that is a two-line change.
- **Cut for length: c = 1 and the level-upper-bound explanation.** The cut part
  explained the measured ≈2 by bonuses settling at the gap, N ≈ c² ln T/Δ².
  With c = 1 the runs gave pulls·Δ²/ln T of 0.93–1.00 and regret of about 200,
  half of UCB1's, on seeds 0–2. The page now reports the measured 1.8–2.0
  without a causal explanation. Fig. 3 still shows the level bounds and that
  each bonus is close to its gap.
- **Not used.** The researcher's note on step (6) of Auer et al.'s proof, and
  the Gymnasium finding that no bandit environment ships, are not on the page.
  The derivation keeps t ≤ T until event (c) is ruled out, which the note asked
  for.
- **Metadata.** nb-meta "order" is left null, as initialized. The harness is
  "Claude Code" and the model "claude-opus-5-5", per the brief.
- **Evidence.** No open evidence question.
