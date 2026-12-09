# Writer handoff: generalized-advantage-estimation (01)

## Main idea (27 words)

GAE(γ, λ) averages the n-step advantage estimates with weights (1 − λ)λ^(n−1),
which equals the (γλ)^k-weighted sum of TD errors, so λ sets how far back each TD
error reaches.

## Original work

The lesson puts one-step actor-critic's and REINFORCE's hallway results at the
two ends of one λ axis, and shows by exact computation and a removal test that a
critic error shared by every cell reaches the actor only through the terminating
move's TD error, so intermediate λ biases every cell instead of shrinking the
bias.

## Proof

`nb check ... --series reinforcement-learning --repo ...` with links: BLOCK 0,
WARN 2, both left on purpose.

- W-SENTENCE-DENSITY (40 words, punctuation 38): the "sentence" is the TeX
  source of the first `nb-math` equation (the λ-return definition). There is no
  prose to split.
- W-CITE-DENSITY, orientation: the section is the worked case, built from
  `gae.py`'s printed output. The series direction says a section made of the
  lesson's own runs needs no action.

## Length

Prose is about 2,400 words by my count, which includes numerals, table cells,
captions, problems and both cards, so it is over the template's 2,200 cut line.
I have already cut whole items: the CleanRL/SB3 truncation paragraph (now only a
Go deeper pointer to Huang et al.), the TD(λ)-for-the-critic mention, an aside
quoting the GAE paper's "generally becomes smaller" sentence, and a summary
table. If the editor's count also runs over, the next candidates are Fig. 2 with
its paragraph's numbers, or a shorter Problem 1 answer.

## Checks behind the results (throwaway, rerunnable)

Scripts and outputs are in `.nb-work/reinforcement-learning/generalized-advantage-estimation/code/`.
`figs.py` draws the three SVGs from the scripts' own numbers and stays off the
page.

- Listings as printed: I extracted all four listings from the HTML into a clean
  directory with `hallway.py` from one-step-actor-critic and ran each with
  `uv run`. All outputs (including `bias_by_lambda.py door`) are byte-identical
  to the printed ones.
- Researcher's numbers: `bias_by_lambda.py` reproduces the evidence record's
  +50 table and cell-8 row exactly (15.00, 25.98, 44.54, 60.58, 72.01, 55.87, 0;
  12.00 … 0.55, 0).
- Exact critic: `average_update(v_π, λ)` equals the gradient to 1.4e−14 at all
  seven λ, so GAE with the exact critic is unbiased at every λ.
- Removal test (on the page): the `door` flag makes the +50 critic read 50 past
  the door. The bias is 0.00 in every cell at every λ.
- Sampled confirmation (on the page): every sampled average is within 2.4 s.e.
  of the exact value, for both critics at every λ.
- Seeds: `spread_by_lambda.py 1` and `2` reproduce seed 0's spreads within 1% for
  λ ≤ 0.99. At λ = 1 the spread varies 462–466. The largest gap reaches 3.0 s.e.
  (a maximum over ten cells). The page says only that other seeds give the same
  spreads.
- Other cells: a −10 error in each single cell 0–9 gives a summed bias that
  falls at every λ on a finer grid (0, .25, .5, .7, .8, .9, .95, .98, .99,
  .999, 1). Five N(0, 10²) random critics (seeds 0–4) also fall at every λ.
- Worst case for the explanation: the zero critic, whose error −v_π(s) is large
  in every cell, behaves like a shared error. Its summed bias stays near 231
  until λ = 0.9 (220) and is still 204 at 0.95 and 120 at 0.99. This fits the
  "an error in every cell collects the whole sum" account.
- Sign: the −50 critic gives exactly the +50 bias with the sign flipped (+15.00
  in cell 9 at λ = 0; positive in every cell at λ = 0.9), which Problem 2's
  answer uses.
- Peak: on a fine grid the +50 summed bias peaks near λ ≈ 0.97 (73.6), so the
  page does not call 0.95 the peak.
- λ = 1 spread 462 against check_bias.py's 461 for REINFORCE: the episodes are
  identical (same RNG sequence; λ = 0 gives 82 in both), but two of the 100,000
  seed-0 episodes hit the 1,000-move cap. GAE bootstraps there, and
  check_bias.py's return stopped. Treating the cut as terminal reproduces 461.
  The page has no flag for this cause, so it cites only the λ = 0 match.
- Problem 1 was checked with `gae()`: cut [16.25, 6.5, −17], and cut treated as
  terminal [29.75, 33.5, 37].

## Visual check

`nb preview` plus Playwright at 390 px and 1,100 px, light and dark. The page
does not overflow. On a 390 px phone, Table 1's last column scrolls a few pixels
inside the runtime's table wrapper. KaTeX renders, and the figures read in both
themes.

## Open questions for the orchestrator

- Is length the right trade, or should a whole item go (see Length)?
- Library truncation behaviour (CleanRL treats a time limit as an ending; SB3
  bootstraps) is now only a Go deeper pointer. The researcher's pinned locators
  would support about 70 words on the page if you want it back.
