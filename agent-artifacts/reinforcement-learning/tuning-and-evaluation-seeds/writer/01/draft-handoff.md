# Draft handoff: tuning-and-evaluation-seeds (writer 01)

Main idea, 27 words: Keeping the best of k settings by mean over n tuning seeds
overstates the winner by about σ/√n·e_k, and scoring it on unused evaluation
seeds removes that bias.

Original work: the lesson tests the optimizer's-curse formula on the course's
own Q-learner, shows where Key and Door's score ceiling breaks it, and splits a
real grid search's overstatement into the parts that unequal settings and shared
seeds remove.

## Proof

`nb check … --series reinforcement-learning --repo /home/user/the-nightly-build`
(links included): BLOCK: 0, WARN: 3, PUBLISHABLE. Stamped words=4191 (the
engine count includes code), sources=5. My count of prose words is about 2,250.

The three warnings stay on purpose. They are W-CITE-DENSITY on `orientation`,
`copies` and `grid`. Those sections are made of this lesson's printed runs, which
the series prompt exempts.

## Code

The code lives in `.nb-work/reinforcement-learning/tuning-and-evaluation-seeds/code/`.
`keydoor.py` and `runs.py` are byte-for-byte copies of the published listings.
`copies.py` (65 lines) and `search.py` (90 lines) are printed in full and were
run exactly as printed with `uv run`. The page's outputs are `out_*.txt`.
`article.tmpl.html` plus `scratch/fill.py` regenerate the article with the
listings and outputs inserted verbatim. If you edit the template, re-run
`nb stamp` afterwards. `search.py` with eps 0.1 and p 0.7 reproduces `runs.py`'s
baseline scores on seeds 0-599 exactly (checked).

Removal tests on the page:
- k = 1 rows in `copies.py`: no choice, no lead (0.02 or less).
- `copies.py --normal`: with normal scores the leads match the formula to
  within 0.02. This supports "the score shape, a ceiling 2.45 above the mean,
  is why the formula runs high at small n".
- `search.py --separate`: correlation 0.31 → 0, and the tuning-minus-evaluation
  gap goes from 1.07 to 1.40. This supports "shared seeds shrink the bias".

Off-page checks, all throwaway, in `code/scratch/`:
- `newseeds.py` rebuilds the grid on unused seeds 600-1199 with a new search
  rng. Shared: tuning 10.91 / evaluation 9.80 / chosen-true 9.81, best (10.51)
  picked 35%. Separate: 11.21 / 9.76 / 9.77, 27%. The conclusions hold. With
  TUNE = 30 on the original table the gap shrinks to 0.13 (shared) and 0.24
  (separate), and the best is picked 83% / 70% of the time, as 1/√n predicts.
- `shape.py`, worst case for the ceiling explanation: it drops the 310 failed
  runs (σ 1.61, ceiling 1.64 above the mean). The formula still runs high at
  small n and large k (k 30, n 3: 1.49 against 1.90) and matches at n = 30.
  So the ceiling alone produces the shortfall. The failures add to it by
  inflating σ without adding upper tail, which the page's wording ("much of
  [σ] comes from runs that fail") covers. Rerunning `copies.py`'s check with
  rng 7 gives the same table to ±0.01.

## Decisions taken

- I followed the orchestrator's decision: the learner keeps count^−p, and the
  search covers ε × p (3 × 3), not a constant α. 600 seeds per setting stand
  in for each setting's distribution, as the earlier lesson treated its 4,000.
- To meet the independence decision, the copies run uses a separate seed set
  per copy. The real grid uses shared seeds by default, and its correlation is
  measured and reported, with `--separate` as the comparison. The page states
  the √(1 − ρ) factor (equicorrelated, equal-variance case, derived on the page)
  and that unequal means shrink the bias (Smith and Winkler, with the 2007
  correction).
- The page says "unbiased for the setting the search picked", never "the best
  setting's score". It shows the picked setting's evaluation mean (9.87) below
  the best setting's 10.61.
- k = 2 is not presented as new. It is credited to the Double Q-learning
  problem.
- I cut Agarwal et al. and Henderson et al. from the body for length. Agarwal
  stays in Go deeper only. Henderson's top-N point is gone. Neither is in
  Sources.
- Grid versus random search gets one sentence (Bergstra and Bengio) and a
  Go-deeper row. PPO gets one sentence, with a link to ppo-implementation-details.

## Open questions

- No evidence gap blocked the draft. The `ppo-implementation-details` link
  assumes that slug exists, as the commission lists it. The link check passed.
- Patterson et al.'s section, "Key insights … item 1, p. 33", is cited for
  "the seed is not a tunable hyperparameter". The locator comes from the
  evidence record.
