# Draft handoff: reinforcement-learning/ppo-clipped-objective (writer 01)

Main idea (30 words): PPO's clipped objective caps each move's gain at the edge of a ratio band and keeps its losses, so epochs can reuse one batch, yet ratios still leave the band.

Original work: the lesson computes PPO's clipped objective exactly on the switched corridor. There it peaks at the band's edge and lies above the true gain everywhere outside p′ = 0.622 to 0.833. The lesson then measures how many ratios each update leaves outside the band, with and without the clip, in a PPO that reproduces SB3's update to float32 rounding.

## Proof

`nb stamp` was run, then the brief's `nb check` with links: BLOCK 0, WARN 3, PUBLISHABLE. These warnings are left on purpose:

- W-SENTENCE-DENSITY (45 words, punctuation 26). The proof reads the TeX of the cases equation (`nb-math-eq`, "min(rÂ, clip(r)Â) = cases …") as a sentence. No prose sentence is flagged.
- W-CITE-DENSITY on `orientation` and `sb3-match`. Both sections are made only of the lesson's own derivation and runs, and the series prompt says this warning needs no action there.

Prose length: about 2,270 words by my count, which uses the identity's rules (cards, captions, table cells and problems counted; code, output, equations, SVG text, bands and sources left out). That is a little over the 2,200 trim line. I cut Table 2, a third problem and a redundant paragraph. I kept the J-versus-L bound paragraph, the SB3 autoreset sentence and the fairness paragraph because the commission requires them.

## Code and runs

Every listing was rerun exactly as printed from a fresh folder holding only the earlier lessons' files and these three. Apart from uv's own "Installed N packages" line, the outputs were byte-identical to the ones on the page. Code directory: `/tmp/claude-0/-home-user-the-nightly-build/5fcd35f4-2dbb-5e74-a395-820dc42a615f/scratchpad/ppo/`. Throwaway checks are in `…/scratchpad/checks/`. Figure and build scripts are in `…/scratchpad/figs/figs.py` and `…/scratchpad/build.py`. All four figures are inline SVG drawn from the printed outputs and the corridor's closed form. I looked at each one at 390 px and 1280 px, in light and dark, with `nb preview` and Playwright. Neither width scrolls sideways.

- `clip_corridor.py` (on the page) runs in about 1 s.
- `ppo.py` (on the page, both runs: default and `--eps inf`) takes about 25 s per run. It is deterministic for a given seed.
- `compare.py` (on the page) takes 1 min 44 s on 4 cores, about 6 min of CPU. Part 1 checks one update. Part 2 runs 8 seeds × 2 libraries × 25 batches.

## Checks the editor can rerun (all `uv run`, from `checks/`)

1. `match_update.py 0` and `match_update.py 1` give the same one-update result as compare.py's Part 1, written another way (monkeypatched train). The largest gap is 1.5e-07 for seed 0 and 8.9e-08 for seed 1, against parameter moves of 0.136 and 0.139.
2. `ratio_seeds.py` runs seeds 1–7 with and without the clip, 25 batches each.
   - With the clip, 96–100% of updates leave some ratio outside [0.8, 1.2]. The median share outside is 4.8–8.7% and the per-update maximum is 16–35%. Of the ratios outside, 0.56–0.62 are past their favoured edge. The largest ratio is 1.48–2.29 and the largest KL is 0.011–0.0135. Every seed ends at a return of 500.
   - Without the clip, the first-update KL is 1.24–1.67, the largest KL 1.42–3.22 and the largest ratio 103–342. The final-batch returns are 466, 500, 188, 80, 500, 111 and 279, so five of seven end below 500.
   - The page states these results as conclusions only, with no numbers.
3. `one_step.py` is the case where the clip cannot act: 1 epoch of one full-batch step, so every step starts at r = 1. Over 10 updates on seeds 0–2, clip and no clip train identically, and no ratio leaves the band. This supports Engstrom's first-step point and shows that escapes need several steps.
4. `zero_grad_moves.py 0|1|2` checks the mechanism behind "a zero gradient doesn't hold a ratio still". Some moves had zero gradient of their own at their last-epoch step, being past the favoured edge. Afterwards, 27–41% of them moved further out and 27–32% came back inside the band. About 45% of the ratios outside after each update were in that zero-gradient group. The page states only the derived claim and cites Wang Theorem 2, with no numbers.
5. Removal test, on the page: `ppo.py --eps inf`. Both runs share their first batch. With the clip, 14.6% of ratios end outside and the KL is 0.009. Without it, 93.5% end outside and the KL is 1.16.
6. Corridor:
   - `problems.py` gives the problem numbers. With no switch, L_clip is flat at 5.6 past p′ = 0.6. With ε = 0.1, 0.2 and 0.3, the peaks are at 0.55, 0.60 and 0.65, with true gains of 0.283, 0.333 and 0.132.
   - The two-action ratio cap is 1/0.9 ≈ 1.11.
   - The interval where L_clip lies below J is one contiguous run, 0.6217–0.8333, checked on a grid of 9,001 points between 0.05 and 0.95.
7. `sb3_curve.py 0..3 102400` shows SB3's default PPO reaching 500 by 30–41k moves. I used it to pick 25 batches (51,200 moves).

## Open questions for the orchestrator

- `ppo.py` imports `batched_gae` from `vector_gae.py`, and that file imports `hallway.py` at module level. The page therefore links the one-step actor-critic lesson in Background and in the actor sentence, which your brief did not list. To run the code I extracted only `hallway.py`'s listing from the local library checkout and read nothing else from that lesson. Please confirm that link is acceptable. The alternative is a five-line GAE inside `ppo.py`, which would drop the reuse.
- The "favoured" column judges each move by the sign of its advantage as the last epoch normalized it. Per-minibatch normalization can flip a sign relative to the raw GAE advantage. The docstring of `update` says this, and the prose does not.
- The commission decision on J asked for a computation, and I made one. On the corridor, L_clip is not a lower bound on J except for p′ from 0.622 to 0.833. The page says so and quotes both of the PPO paper's phrasings.
