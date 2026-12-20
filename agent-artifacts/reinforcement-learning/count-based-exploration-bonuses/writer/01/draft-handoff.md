# Draft handoff: count-based-exploration-bonuses (writer 01)

## Main idea (29 words)

Optimism inside Q-learning's target travels back through the max, so an agent heads for untried moves many steps away; a count bonus β/√N keeps that optimism alive under noise.

## Original work

The lesson derives ε-greedy's exact per-episode chance (ε/2)^n of crossing a chain whose left move ends the episode, proves by induction that optimistic Q-learning crosses it on exactly episode n + 1, and isolates the cause with two removal runs no source reports. With the bonus and start values kept out of the target, the agent needs at least twice as many episodes per added cell. With the bonus dropped and the goal paying at random, it gives up in exactly the runs whose first payment was 0.

## Proof

`nb check ... --series reinforcement-learning --repo /home/user/the-nightly-build`, links included, after `nb stamp`: **BLOCK 0, WARN 2.**

- W-CITE-DENSITY on `out-of-the-target` and `coin`, left on purpose. Both sections consist only of the lesson's printed runs and their arithmetic. The series prompt says such a section needs no citation and W-CITE-DENSITY needs no action there.

The listings were extracted from the article HTML and run in an empty folder with `uv run runs.py`. The output matched the printed output byte for byte, in about 50 s.

## The two results reported

1. **Episodes to first reach the goal, 1 to 16 cells.** ε-greedy (ε = 0.5, 40 runs) tracks (2/ε)^n = 4^n within a quarter at every n up to 9. The bonus agent (β = 0.5) and optimism alone (β = 0) both take n + 1. The removal, `in_target=False` (bonus and start values out of the target, UCB1's use of a bonus in every cell), needs 2 at one cell and at least doubles per cell after that, reaching 302,650 at 16.
2. **Coin at the goal (10 cells, 200 runs of 1,000 episodes).** With β = 0 the runs that gave up are exactly the 104 whose first payment was 0. β = 0.05 gives the same, which is the limit: β has to exceed 0.1 + 0.01/n. With β = 0.5 no run gave up.

## Seed and removal checks (rerun from `writer/01/checks` with `uv run --with numpy python <file>`; seeds from `writer/01/code` with `uv run runs.py 1` and `2`)

- **Fresh seeds 1 and 2** (`code/runs-seed1.txt`, `runs-seed2.txt`). The ε-greedy means stay within about a quarter of 4^n; the largest gaps are seed 2 at n = 8 (+26%) and n = 6 (−22%). The deterministic agents give identical counts at every seed. On the coin chain, β = 0 gave up in every first-zero run, plus one extra at seed 1. β = 0.05 gave up in exactly the first-zero runs, and β = 0.5 in none. Conclusions unchanged.
- **The extra give-up** (`checks3.py`). Seed 1 run 105, and seed 7 run 3 in `checks.py`, were paid 1 and then nine 0s. That leaves the estimate at 0.099, under left's 0.1. This is the page's "occasional run" sentence.
- **Removal on the page:** `in_target=False` (result 1) and β = 0 (results 1 and 2) are both printed.
- **No optimistic start, bonus in the target** (start 0, β = 0.5; `checks.py`). The agent never reaches the goal within 20,000 episodes for n = 1 to 8. This supports the page's claim that untried moves need a start value.
- **Worst case for the give-up explanation** (`checks.py`). With a goal paying 0.2 or 0.8, never below 0.1, optimism alone gave up in 0 of 200 runs.
- **Other lengths** (n = 2, 5, 20; `checks.py`). With β = 0, gave-up runs equal first-zero runs, plus one extra at n = 20. With β = 0.5 none gave up.
- **Just above the β floor** (`checks.py`). β = 0.1 gave up in all 99 first-zero runs. β = 0.12 gave up in 48 of 99, after two or three 0s, and β = 0.2 in none. This backs "just above the floor it can still give up".
- **Longer runs** (5,000 episodes, 50 runs; `checks.py`). β = 0: 22 first-zero runs, 22 gave up, 22 both. β = 0.5: none gave up.
- **Ties broken at random** (`chain_randomties.py`, `checks2.py`). The bonus agent's first reach becomes about n/2 + 1 (mean 9.6 at n = 16), still linear. Out of the target it still roughly doubles per cell (17, 301 and 6,481 at n = 4, 8, 12). ε-greedy and the coin results are unchanged.
- **The course's step size N^-0.7** (`chain_step.py`, `checks2.py`). Deterministic results are unchanged: n + 1, and 16, 267 and 5,190 out of the target. On the coin chain β = 0 gave up more often (111 runs against 97 first-zero runs; later 0s weigh more), and β = 0.5 never.

## Open questions

- **Length.** By my count the prose is about 2,290 words without headings, or 2,350 with headings and table cells, against the template's cut line of about 2,200. Already cut for length: E3, R-max, the pseudo-count pointer, Osband and Van Roy's n^5, Sutton and Barto's "inherently temporary", Koenig and Simmons's reversible-move result (now in Go deeper only), and an unexplained growth-ratio remark. If your count also runs over, the next whole idea I would cut is the β floor: the coin section's last paragraph, the Bonus 0.05 column and Problem 2. I kept it because it is the one limit of bonuses the commission allowed, and it is derived on the page.
- **Mention-only items.** R-max, E3 and pseudo-counts are now absent from the body; the commission allowed "a sentence and a pointer at most". Random network distillation appears only in Why this matters.
- **Source metadata.** The first names for Strehl, Littman, Koenig, Simmons, and Jin and co-authors are from the papers as I know them; the evidence record gives surnames only. bsuite is listed as "Ian Osband et al.".
- **Unexplained.** Out of the target, the ratio between successive lengths climbs from about 2 to 3.3 by n = 16. The cause is untested, and the remark is off the page.
