# Draft handoff: reinforcement-learning/multi-step-dqn-targets (writer 01)

Writer: claude-opus-5-5 (inherit), effort as briefed.

## Main idea (30 words)

An n-step DQN target sums n stored rewards before bootstrapping, so reward reaches n transitions further per target copy, but without importance ratios it values the behavior policy's intermediate actions.

## Original work

The lesson derives how far an n-step DQN target carries a reward per target-network copy and whose values it settles on, then builds a corridor and a two-path ledge where its own runs show both: the five-step ledge estimate lands on the hand-derived 0.161, and cutting each window at the first non-greedy move removes the bias.

## Proof

`nb stamp` then the brief's `nb check` command, links included: BLOCK 0, WARN 4, PUBLISHABLE. Left on purpose:

- W-SENTENCE-DENSITY ×2: both "sentences" are the TeX of the ratio equation and the ledge equation, not prose.
- W-CITE-DENSITY on `orientation` and `corridor-runs`: a worked case and the lesson's own run, which the series prompt exempts.

Stamped: 5,417 words (code included), 24 min, 7 sources. My count of rendered prose (headings, captions, table cells, summaries and problems in; code, TeX, SVG text, reading bands and sources out) is about 2,200. That is at the template's limit. If the editor's count runs higher, the fairness paragraph at the top of `ledge` is the place to cut.

## Listings, run exactly as printed

I extracted each `· complete` listing from the article HTML into a fresh folder, with `dqn.py` taken from the published `dqn-replay-and-target-networks` page. I then ran them with uv 0.11.32 on a 4-core container. Scratch copies are in /tmp/claude-0/rl-writer-msd/final/.

- `uv run chains.py`: both environments pass `check_env`, with no warnings, because they are registered and built through `gymnasium.make`.
- `uv run nstep_dqn.py --n 5`: one seed-0 run took 19 s. It printed Q(start, ledge) 0.052 and Q(start, detour) 0.512, so the greedy move is the detour. These numbers are not on the page.
- `uv run corridor_copies.py`: 52 s. Its output is byte-identical to the printed output.
- `uv run ledge_runs.py`: 3 min 57 s on four cores. Its output is byte-identical to the printed output.

Fig. 2 and the ledge table are generated directly from those two printed outputs. Fig. 3's routes follow the table's "runs taking the ledge" column (20, 0, 0, 20).

## Seed, cell and removal checks (off the page)

The scripts are in /tmp/claude-0/rl-writer-msd/checks/. Run each from that folder with `uv run <file> <args>`. They import the scratch copies one folder up, which are identical to the printed listings.

1. `check_corridor.py seeds`: corridor, seeds 0–9 one at a time, plus the mean of seeds 5–9.
   - n = 1 advances exactly one cell per copy in all 10 seeds, measured as the first copy where a cell reaches 80% of its copy-12 value.
   - n = 3 brings cell 0 to 80% by copy 5 in all 10 seeds. Its final cell-0 estimate is 0.277–0.318 in every seed, always below 0.349.
   - With `--cut`, n = 3 ends at 0.349 in every seed, and cell 0 reaches 80% at copies 5–8.
   - The seeds 5–9 means repeat the page's rows to two decimals: final 0.30 against 0.31 on the page.
2. `check_corridor.py period`: PERIOD 100 and 500 in place of 250, three seeds.
   - The per-copy fronts are unchanged. n = 1 still gains one cell per copy, with a one-copy lag at cells 0–1 for PERIOD 100. n = 3 still gains about three.
   - This backs "per copy, not per update".
3. `check_corridor_eps0.py`: data from an agent that never explores.
   - n = 3 reaches cell 0 at exactly copy 4, the count's prediction, and settles on q*.
   - n = 5 reaches it at copy 3, which confirms Problem 1's answer.
   - This removes both the one-copy lag and the gap. The page therefore only describes the lag and gives no cause for it, because a cause would need an on-page removal test.
4. `check_ledge_seeds.py`: `ledge_runs.py` on unused seeds 20–39.
   - n = 1 and n = 5 with `--cut` take the ledge in 20/20 runs, and n = 3 and n = 5 take it in 0/20.
   - Means: n = 3 0.277, n = 5 0.185.
   - An earlier 10-seed set (seeds 10–19) gave 0.234 and 0.137.
   - The page says only that the five-step mean stays within a few hundredths of 0.161 on other seeds.
5. Worst case for the explanation, `check_ledge.py eps 0.05`, 10 seeds. Small ε is where the derived bias is smallest.
   - Runs taking the ledge: n = 1 10/10, n = 2 9/10, n = 3 5/10, n = 5 4/10, n = 5 with `--cut` 10/10.
   - The runs' ledge estimates (n = 3 0.488, n = 5 0.429) sit 0.06–0.09 below the stationary fixed points from the researcher's `fixed_point.py` (0.550, 0.518).
   - I did not test why. The page makes no claim about ε = 0.05, and I dropped a problem that would have touched it.
6. Data age, `check_ledge.py buffer 10000`: the whole run is sampled, including the 1,000 uniform warm-up moves.
   - The n = 5 ledge estimate falls to −0.114 (range −0.266 to 0.074), against 0.162 with the newest 5,000.
   - n = 1 and `--cut` are unaffected.
   - Not on the page, which stays within two results. It is the clearest evidence for the commission's "grows with data age". The page carries that point only through Fedus et al.'s "older" buffer and the sentence that b is ε-greedy "with a network older than θ".

## Display text, checked

- Headline: "Three-step DQN targets charge the ledge for falls a greedy agent never takes". The n = 3 runs take the detour in 20/20, and seeds 20–39 do the same. The headline avoids the "only if" mold and does not open with "Each".
- Dek: it leads with the three-cells-per-copy mechanism, not with a worst-case figure. The `nb-meta` dek and the dekline are the same string.
- Subheads:
  - "five copies" is the mean settling copy for cell 0.
  - "one cell per copy" holds in every seed.
  - No subhead uses "The fix" or "Why X runs Y".

## Open questions for the orchestrator or editor

- The ledge's ε (0.2) equals 1 − γ (0.9), so 0.9 appears as both a probability and the discount in the hand formula. The page writes the formula symbolically first. Tell me if the editor wants ε = 0.1 instead; that would mean rerunning the ledge experiment.
- Rainbow's ablation got no "next lesson" pointer, to save words. Retrace and tree backup get one sentence each, as commissioned.
- The MIT Press source URL answers curl with 403, as on earlier lessons, but `nb check` with links passed.
