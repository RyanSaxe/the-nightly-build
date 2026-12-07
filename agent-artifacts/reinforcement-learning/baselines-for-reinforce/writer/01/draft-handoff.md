# Draft handoff: reinforcement-learning/baselines-for-reinforce (writer 01)

## Main idea (28 words)

Subtracting a baseline fixed before the action from every return leaves REINFORCE's expected
estimate unchanged, since ∇ ln π averages to zero over actions, and changes how single estimates
spread.

## Original work

The lesson replays the previous lesson's own gradient-check episodes under four baselines, one of
which (the episode's own G_0) breaks the condition on purpose, so the derivation's three predictions
(mean unchanged, spread moved, mean erased by G_0) are tested on identical samples. It also runs
REINFORCE with and without the learned w at one step size, which separates the two things Sutton
and Barto's Figure 13.2 changes at once.

## Proof

`nb check ... --series reinforcement-learning --repo /home/user/the-nightly-build` (links on), after
`nb stamp`: BLOCK 0, WARN 1.

- W-SENTENCE-DENSITY (46 words, punctuation 21) is left on purpose. The proof reads the TeX of the
  three-line aligned equation in "Anything fixed before the action averages out" as one sentence.
  It is an equation, not prose, and splitting it would separate the three equalities its caption
  explains.

Prose by my count, using the template's rules (cards, captions, problems and headings in; equations,
code, output, drawings, bands and sources out): about 2,190 words, plus the title and dek.

All three listings were extracted from the final HTML into `writer/01/code/fresh/` beside the previous
lesson's printed files and rerun with `uv run`. Both outputs match the printed blocks byte for byte.
`baseline.py` is a module and prints nothing.

## Throwaway checks (scripts in `writer/01/code/throwaway/`, run from `writer/01/code/`)

1. `uv run throwaway/explore.py 0`: a denser grid of constants at p = 0.05 and 0.5 on the same
   seed-0 episodes. The s.d. is U-shaped in b with its lowest point at −12.37 (p = 0.5) and −91.3
   (p = 0.05), so J(p) is near the bottom but not at it, and the page says so without printing the
   minimum. The wrong-way share is not monotone in the s.d.: at p = 0.5, b = −6 gives s.d. 20.0 and
   33.2% wrong, against 16.7 and 39.3% for b = −12. The page quotes the wrong-way share only for b = 0
   against b = J(0.5) and does not explain the column for the other rows.
2. `uv run check_baseline.py 1` and `uv run check_baseline.py 2` (outputs saved as
   `throwaway/out_check_seed{1,2}.txt`): the same conclusions with other seeds. Each constant row's mean
   stays within 2 s.e. of the exact gradient (the widest is seed 1, b = −24 at p = 0.5: 1.88, s.e. 0.06).
   The G_0 means are −0.08 and −0.05 at p = 0.5, and 0.52 and −0.66 at p = 0.05. b = J(0.5) gives
   s.d. 16.4 in both seeds.
3. `uv run throwaway/explore_long.py 100` (`throwaway/out_long_seeds100.txt`) reruns the learning
   comparison on seeds 100–199. The medians agree within 0.008, and the 10–90 band is 22% narrower at
   episode 500 and 32–38% narrower from episode 1,000 on. With seeds 0–99 the narrowing is weak early:
   the band is 7% narrower at episode 200 (24% at 100, 29% at 500). That is why the page says "from
   episode 1,000 on". I have not shown why the early narrowing is weaker. One candidate is that w
   starts at 0 and, at p near 0.05, sits well above the constant that minimizes the variance.
4. `uv run throwaway/explore_learn.py 100 1000` (seeds 0–99; append `100` for seeds 100–199) adds
   α = 2^-9, 2^-10 and 2^-11. **With `reinforce.py`'s update, which sums the episode at one θ,
   plain REINFORCE also learns quickly at 2^-9**: the median p is 0.597 by episode 100, against 0.536
   with the baseline. The baseline again only narrows the band.
5. `uv run throwaway/explore_fail.py -9` (and `-8`, `-7`): counts runs that end with p below 0.3 or
   above 0.8, out of 100. At 2^-9, plain 2 and baseline 1. At 2^-8, plain 11 and baseline 4. At
   2^-7, plain 77 and baseline 23. The stuck runs hit the 1,000-step cap, so truncation bias is mixed
   into this.
6. `uv run throwaway/explore_perstep.py` (about 17 minutes) uses Sutton and Barto's boxed update
   order, with θ and w changing inside the step loop. Plain REINFORCE breaks down as the step grows:
   8 of 100 runs have a capped episode at 2^-12, and at 2^-9 the median final p is 1.0 with 88 runs
   capped. With the baseline, 2^-9 works (median 0.585, 1 run capped). At 2^-13 the per-step baseline
   version is slower than per-step plain (median 0.425 against 0.479 at episode 1,000).

## Open questions for the orchestrator

- **Figure 13.2 and step size.** The page states only what the figure does (step sizes 16 times
  apart) and what our runs show at one step size. Checks 4–6 suggest that the book's "plain REINFORCE
  needs 2^-13" depends on its per-step update. With the episode-summed update the course uses, plain
  REINFORCE also tolerates 2^-9 here, and the baseline's advantage in tolerating large steps only
  shows at 2^-8 and 2^-7. I kept this off the page: it would be a third result, it needs the
  truncation caveat, and it is not the main idea. Say if you want one sentence and a printed row.
- **No environment for a state-dependent baseline.** I did not build an extended corridor or a new
  environment. Problem 1 shows on cell 2 that one constant can match only one cell's value, and cites
  Sutton and Barto's "should vary with state". The researcher's check (a true-cell-value baseline
  spreads the corridor's estimates no less than a constant) is not on the page.
- **The contradiction.** Williams §8.3 and Chung et al. are weighed in one paragraph at the end of the
  learned-w section ("A baseline can still change where a run ends"). The paragraph closes by saying
  that in these runs the effect stayed in the spread, and the page never claims "only the variance".
- **Voice.** Nothing unresolved.
