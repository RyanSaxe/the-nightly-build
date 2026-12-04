# Draft handoff: reinforcement-learning/reporting-results-across-seeds (writer 01)

## Main idea (27 words)

Show every run and a bootstrap interval; its width shrinks as 1/√n, which sets the seeds a gap
needs, and at few seeds it covers under 95%.

## Original work

The lesson derives the percentile interval's spread and its exact three-seed coverage, checks both
on 8,000 of the course's own runs, and with them settles the comparison the same-design lesson left
open: removing wait gains 0.22 starts in the mean, about 3,900 seeds per design to resolve, and 0.4
in the IQM, a gap carried by the runs that solve something.

## Proof

`nb stamp`, then `nb check ... --series reinforcement-learning --repo /home/user/the-nightly-build`
with links: BLOCK 0, WARN 0, PUBLISHABLE. No warning left on purpose.

## Environment choice

The lesson uses tabular Q-learning on Key and Door (one-change-at-a-time) instead of the course's
DQN. The coverage run and the gap need 8,000 runs. By the course's own timings a CartPole run of
`dqn.py` costs about a core-minute (`removals.py`: 25 runs, 6½ min on 4 cores) and a Ledge run of
`nstep_dqn.py` about 12 core-seconds (`ledge_runs.py`: 80 runs, ~4 min on 4 cores). Key and Door
trains all 8,000 in about 3 minutes on 4 cores. It also lets the lesson finish the removing-wait
comparison the earlier lesson left unresolved, and its runs have the skewed shape the IQM point
needs: 7.8% solve nothing, most solve 10 to 12. The page says why in one sentence.

`project.py` runs its whole experiment when imported, so `runs.py` copies its `q_learning` and
`solved` verbatim and imports `keydoor.py`. Every listing (`bootstrap.py`, `runs.py`,
`coverage.py`, `coverage.py --drop-failures`, `gap.py`) was run exactly as printed in a fresh
folder holding only those files and the published `keydoor.py`. The first script to call
`scores()` trains and caches `runs.npz` (2 min 54 s on 4 cores), and the others reuse it.

## Checks (throwaway code, not on the page)

Each check used the same learner and scoring as `runs.py`.

1. **Unseen seeds, gap.** Seeds 4000-7999, as two reports of 2,000 per design. The mean gap was
   +0.20 [−0.01, +0.41] and +0.35 [+0.13, +0.56]. The IQM gap was +0.45 [+0.31, +0.57] and
   +0.46 [+0.32, +0.59]. More runs solved nothing without wait (10.2% vs 8.6%, 9.7% vs 8.9%), and
   the median went from 10 to 11 in both. The page's conclusions hold: across four 2,000-seed
   reports the mean gap stays between 0.16 and 0.35 and about half of the intervals clear zero.
   The IQM gap stays near 0.4 and every interval clears zero, and no-wait has more zero runs in
   all four reports.
2. **Coverage on other populations.** Seeds 0-1999 (another rng), seeds 2000-3999 and seeds
   4000-7999 as the population. Coverage at 3/5/10/20/40/80/160 seeds was 0.62/0.72/0.79/0.86/
   0.92/0.94/0.95 and 0.60/0.68/0.77/0.86/0.92/0.94/0.95. The third population gave 0.67 at 3,
   0.78 at 10, 0.92 at 40 and 0.95 at 160. The derived three-seed values were 0.639, 0.629 and
   0.648. The page rounds to the precision these repeat at.
3. **Removal tests (on the page).** `coverage.py --drop-failures` removes the zero runs. Coverage
   at three seeds then rises to 0.74 against the symmetric 0.75 from the formula, and the misses
   split above and below. `gap.py`'s last line per report gives the mean gap over runs that solve
   a start: +0.39 and +0.43, the same as the IQM gap.
4. **Removal test that cut a claim.** With the zero runs dropped, width × √n at three seeds is
   still short of its large-n value (0.69 of it, against 0.61 with them). The page therefore
   doesn't blame the narrow small-n width on the failed runs. It states the shortfall, and its
   only cause is the derived √((n − 1)/n) factor.
5. **Worst case for the explanation.** The symmetric population (zeros dropped) matches the
   1 − 2/8 = 75% derivation at 0.743. The four-seed case in problem 1, where [min, max] no longer
   holds, gives [3, 12] over five rng seeds, and the share of resamples at 0 (0.3-0.5%) and at ≤ 3
   (4.6-5.4%) matches the answer's 0.4% and 5.1%.
6. **Resampling noise.** The gap intervals moved by at most 0.01 when the bootstrap rng changed.
7. **Pairing (problem 2, not on the page).** Runs on the same seed correlate at 0.18 across designs
   (seeds 0-1999). A paired one-seed gap has sd 4.18 against the unpaired 4.62, so the
   qualitative answer holds.

## Open points for the editor

- The prose comes to about 2,210 words by my count. That leaves out the title, the dek and the
  `<summary>` labels, and counts headings, captions, table cells, problems and both cards. I cut
  the Student-t width-ratio derivation, Colas's DDPG false-positive result, the Welch sentence and
  the DQN-reversal anecdote to get there. Welch's t-test survives only in Go deeper row 03.
- Table 1 is wider than a phone and scrolls sideways inside the runtime's table card, as the
  furniture documents. Every figure was checked at 390 px and 1280 px in both themes with
  Playwright. There was no page overflow and no console error.
- Both designs share seeds, so the gap's runs are paired. The page resamples them separately, as
  Colas Sec. 3.2 does, which is slightly conservative here. Problem 2 covers pairing.
- Hesterberg's locator is a section (3.2) without a page number. The evidence gives none.
- The orchestrator set `nb-meta` to `"harness": "Claude Code"` and `"model": "Claude"`, and the
  article uses those values.
