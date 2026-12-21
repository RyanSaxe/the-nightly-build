# Draft handoff: reinforcement-learning/random-network-distillation (writer 01)

Article: `.nb-work/reinforcement-learning/random-network-distillation/library/reinforcement-learning/random-network-distillation.html`

## Main idea (30 words)

A predictor fit to a fixed random network errs less where it has trained, so it ranks novelty without counts, but training, not visits, sets how fast its error falls.

## Original work

The lesson derives that RND's noise-free target removes the noise floor and with it the averaging that ties a prediction error to 1/N, then measures RND's error against true visit counts and runs PPO on RND's bonus in front of TVs of different variety, which no cited source has done.

## Proof

`nb stamp` then the brief's command (links checked by default): `BLOCK: 0`, `WARN: 0`, PUBLISHABLE. No warning left on purpose. Stamped 2026-12-21, 4,963 words (code and output included), 3 sources, 22 min.

Prose by the template's definition, my own count (bookends, captions, table cells, problems; no code, output, equations, SVG text, reading bands or sources): about 2,250. That is at the template's "about 2,200" line. I cut the 1,000-picture TV, the Mavor-Parker paragraph, the Montezuma's Revenge sentence, observation whitening and the second value head to get here; the next cut would be a whole variant (the table, or problem 2) if the editor's count runs higher.

## Where the files are

Scripts and their outputs: `.nb-work/reinforcement-learning/random-network-distillation/work/lesson/` (`rnd.py`, `counts.py`, `grid.py`, `tv.py`, `out_counts.txt`, `out_tv.txt`). Each listing on the page is that file, escaped. The page is assembled by `work/build.py` from `work/article_src.html` (rebuilding drops the stamp unless `--keep-stamp`; restamp after). Off-page figure code: `work/figs/figdata.py` (seed-0 data) and `work/figs/make_svgs.py` (all four SVGs; Fig. 3 parses `out_counts.txt`). Off-page check outputs: `work/checks/`.

## Runs, checks and what they found

All commands run from `work/lesson/` with `export UV_SYSTEM_CERTS=1; unset UV_NATIVE_TLS`.

1. `uv run counts.py` (about 90 s, one core): the printed table on the page. Seeds 0, 1, 2.
2. `uv run tv.py` (about 2.5 min, 4 cores): the printed table on the page. Seeds 0, 1, 2.
3. Unseen seeds, counts: `uv run counts.py 3 4 5` → `checks/out_counts_seeds345.txt`. Same ordering in every bin; 16 epochs lower in every visited bin (2.2 to 4.9 times here, 3 to 6 times on the page's seeds); slopes −0.72 and −0.77 (page: −0.69 and −0.79); noisy floor 8.2 to 9.5 × 10⁻⁴; table's never-entered cells at their start. The page gives the conclusion without these numbers ("New seeds give the same order and the same gap").
4. Unseen seeds, TV: `uv run tv.py --seeds 3 4 5` (run before the 1,000-picture show was dropped; the remaining shows' code is unchanged) → `checks/out_tv_seeds345.txt`. Moves on TV in rollouts 201–300: nothing 0.1%, 4 pictures 0.1%, 1 channel 0.3%, 16 channels 95.6% (1,000 pictures 95.8%). Cells reached vary more on these seeds (1,080 to 1,417 for the shows that do not hold the agent, about 650 for the ones that do), so the page says "most of the grid" and "about a third", not the 99% the page's seeds show.
5. Worst case for the explanation: noise in 4 channels, `uv run tv.py --shows "noise in 4 channels"` (now in the default shows). The predictor learns this TV, but more slowly than the grid; the agent explores most of the grid and then returns to the TV (48% on seeds 0–2). On seeds 3–5 (`uv run tv.py --seeds 3 4 5 --shows "noise in 4 channels"` → `checks/out_tv_4ch_seeds345.txt`) the return comes later, 19.7% by rollouts 201–300; the page states this spread. This case is why the page's explanation is relative ("once the rest of the grid pays less") and says the runs do not settle where the line falls.
6. Further variety cases, seeds 0–2 (`checks/out_tv_worstcase.txt`): noise in 2 channels 6.6% and rising at rollout 300; 16 fixed pictures 0.5%. Consistent with the page; not on it.
7. Noise in 1 channel over 600 rollouts, seeds 0 and 1 (temporary `ROLLOUTS` override, since removed from the script): moves on TV stay at 0.3–0.4% through rollout 600, with the TV's error 10 to 25 times the rest. Supports "holds the agent for 3%" not being a slow start of a trap.
8. Entropy weight 0.01 in place of Burda et al.'s 0.001 (`checks/tv_entropy01.py`, same shows as check 4's set): same split, 16 channels 95.1%, 1,000 pictures 95.4%, the other three shows at or under 0.9% in rollouts 201–300.
9. Removal tests on the page: in `counts.py`, the `table` column removes shared weights (never-entered cells keep the start error), `noisy target` removes the noise-free label (flat floor at σ²), `16 epochs` changes only the training (curve moves at fixed counts). In `tv.py`, `--shows` changes only what the TV shows.
10. Figures against output: Fig. 3 is drawn from `out_counts.txt` directly. Fig. 2 is seed 0 of `counts.run`; its bin medians (2.7 × 10⁻³ never entered, 6.6 × 10⁻⁵ at 1–3 visits, 4.4 × 10⁻⁷ at 1,000+) match `uv run counts.py 0` (`checks/out_counts_seed0.txt`). Fig. 4 is seed 0 of `tv.train`; its TV share (95.7%) and cells reached (646, 1,681) match `uv run tv.py --seeds 0` (`checks/out_tv_seed0.txt`). Checked at 390 px and 1,200 px in light and dark.

## Decisions taken without asking

- Agent: PPO with the clipped objective and Burda et al.'s Table 5 clip, entropy, learning rate, epochs, minibatches, γI and λ, but 16 copies, small MLPs, one intrinsic value head, and the predictor on its own Adam optimizer (the released code shares one optimizer; Algorithm 1 writes them separately). I tried the previous lesson's tabular Q-learning first; with the bonus in the target and zero start values it loops on tried moves, and with optimistic starts optimism alone explores a deterministic grid, so the bonus would not be what the run shows.
- No task reward in `tv.py`, so the page gives neither the second value head nor the 2:1 advantage weights (the commission allows these only where the runs need them; Go deeper row 01 points to §2.3). `ReturnScale` stays to match Burda et al. The page explains it from the derivation and Fig. 3 (the bonus's size depends on training, so no β can be fixed in advance) and does not claim it changes these runs, which pay no task reward and normalize advantages per minibatch.
- No observation whitening: the coordinates are already in [−1, 1] and the TV channels would be blown up by per-dimension whitening, mixing a second effect into the TV result.
- Predictor and target have identical layers. Evidence contradiction 5 (the released code's predictor is deeper than its target) does not apply to these runs and does not change what the lesson says, so it is not on the page.
- Contradiction 4 (Lobel et al.'s returns under transition noise) concerns return, not error, and does not change the lesson's claim; not on the page. Contradictions 1–3 are on the page: 1 through the derivation and Fig. 3, 2 through the blog quote and the four-picture versus noise TVs, 3 through noise in 1 channel.
- Source labels for Lobel et al. and (Go deeper) Mavor-Parker et al. use surnames only, because the evidence record gives no first names. The blog quote's locator names both sections the record lists, since the record does not say which of them holds the sentence.
- `nb-meta` model is "Claude (Opus family)" as the brief instructs (the previous lesson recorded a model ID).

## Display text, checked

- Headline: "An agent paid by random network distillation ignores a four-picture TV and parks at one showing 16 channels of noise." Four pictures: 0.2% of moves; 16 channels: 95.1% (Table 1). No 1/√N or count law. Not built like the last two lessons' scaling-law headlines.
- Dek (meta and dekline identical): "RND's bonus is a predictor's error on what the agent watches, and on a 41 × 41 grid it fell a hundredfold with visits, at a pace the predictor's training set." 4.0 × 10⁻⁵ at 1–3 visits to 4.0 × 10⁻⁷ at 1,000+; pace changed by 16 epochs. No 1/√N claim.
- Headings: four steps of the argument, built differently from each other; none is a theorem-attribution section, and the body does not open on a failure of the previous method.

## Open questions

- Whether the editor counts prose at or under 2,200; see above for the next cut.
- Nothing is open on evidence or voice.
