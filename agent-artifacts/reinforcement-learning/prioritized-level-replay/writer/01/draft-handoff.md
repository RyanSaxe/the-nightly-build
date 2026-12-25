# Draft handoff: reinforcement-learning/prioritized-level-replay (writer 01)

## Open question for the orchestrator: the commissioned claim did not hold

The commission's one idea says PLR "reaches a given held-out return in fewer steps than uniform
sampling", and the decisions call that the lesson's own claim from its own runs. My runs don't
support it. On the lesson's barrier levels, PLR at the paper's defaults (β = 0.1, ρ = 0.1) reached a
held-out return of 0.95 no sooner than uniform draws: median 18,432 steps for both on seeds 0–4, and
12,288 against 10,240 on seeds 5–9. The page says so plainly and does not claim a speedup. I changed
the main-idea sentence to match. Please decide whether this version stands or the commission changes.

Before settling I tried about 15 LevelGrid variants with SB3 PPO (scratch/proto.py, drive.py,
jobs*.json; v2/ has the first barrier version). PLR never beat uniform reliably in any of them:

- The view with goal direction, on 7×7, 11×11, 15×15 and 21×21 grids; one-hot goal offsets; a
  joint offset symbol; full-width and partial barriers; 80/20 open-to-barrier mixes. Uniform solves
  all of these in 15k–50k steps, and PLR comes out level or slower.
- Absolute positions, with and without a distance feature; full-map observations. Uniform is slower
  here (~200k steps), but PLR at β ≤ 0.5 is much worse, and β = 1, 2 only matches uniform.
- Paper-like PPO (32 envs, γ 0.999, 3 epochs, lr 5e-4, entropy 0.01; jobs20.json). PLR took about
  1.5–2× uniform's steps.
- A fixed-maze start-cell curriculum (maze15) and far-goal-only pools. Both were noisy, often bimodal
  (some seeds never learn), and showed no PLR advantage.
- diag.py: in three of these settings the stored L1 score correlated with learnability p(1 − p) at
  only r = 0.0–0.27, and solved levels scored as high as in-between ones. This matches S6.

If the orchestrator wants a page where PLR wins, I think it needs an environment built for it, not
LevelGrid. One example is a chain of stages where each level adds one, with the stage visible to the
critic. That is a new case, and it would need a new commission.

## Main idea (28 words)

Prioritized Level Replay draws training levels by the rank of their latest mean |GAE|, nearly
greedily at β = 0.1, and needs staleness so every level gets rescored.

## Original work

The lesson derives two results: rank prioritization at β = 0.1 gives the top level more than 0.999
of P_S in any pool, and staleness puts a floor of ρ/N under the longest-waiting level. It then
checks both, and the paper's sample-efficiency claim, in its own SB3 runs on new LevelGrid barrier
levels.

## Proof

`nb check … --series reinforcement-learning --repo …` with links: BLOCK 0, WARN 0, PUBLISHABLE
(after `nb stamp`: 4,592 words, 4 sources). No warning was left on purpose. My own count of rendered
prose, without code, equations, output, the reading bands or the sources, is about 2,220 words, plus
45 for the title and dek. That is at the identity's 2,200 limit.

## Checks (scratch under writer/01/scratch/)

All four listings were extracted from the built HTML into scratch/fresh/ next to the held-out lesson's
levels.py. `uv run barriers.py`, `uv run plr.py` and `uv run compare.py` reproduced the printed
output byte for byte. compare.py takes about 2 minutes on 4 cores.

- New seeds. `uv run compare.py --seeds 5 6 7 8 9` (final/out_compare_5_9.txt) gives the same order:
  uniform 10,240, PLR 12,288 and ρ = 0 14,336 median steps. Concentration was 0.78 and 0.86. The top
  level's P_replay was 0.899 and 0.999. ρ = 0 left 168 levels played at most once.
- Removal tests on the page. Uniform draws (BarrierGrid without a sampler) remove the score. ρ = 0
  removes staleness. These follow the commission's revised removal test. Problem 2 explains why a
  constant score is not a removal under rank prioritization.
- Worst fit. In checks/worst.py and checks/barriers.py, levels whose seed is 7 mod 20 get a barrier
  across the whole row, 10 of 200, and no policy can reach the goal. Seeds 0–3, PLR against uniform:
  - Share of episodes on these levels in the first half: PLR 0.2–2.4%, uniform 3.5–5%.
  - Share in a later quarter: PLR 5–10% in some seeds.
  - At the end, an impossible level held the top rank in 2 of 4 runs.
  - The page reports this without numbers, as the commission requires.
- Episode share by barrier length per quarter of the run (v2/res_b.jsonl, and final/out_0_4.txt
  before I cut it). PLR moved from open levels (40–55% in the first quarter, against uniform's 15%)
  toward 1–2-cell barriers and then longer ones. It went back to open levels in the last quarter, and
  3–5-cell barriers never got more than uniform's half. I cut this second result for length. Restore
  it as the takeaway's "what the sampler did" only if something else goes.

## Evidence and voice notes

- The score example (0.43, 0.47, 0.5 → 0.47; failure 0.05; λ = 0 values) and the H_200 and ζ(10)
  figures are hand arithmetic on the page, not run output.
- torch is pinned at 2.14.1, as in the course's earlier SB3 lessons. The researcher probed 2.16.0.
  The behaviour I rely on is SB3's, not torch's.
- Robust PLR (S5) appears only as a Go deeper row, so it is out of the sources list. PAIRED and ACCEL
  are not mentioned. Procgen gets the one context sentence.
- The Value Correction Hypothesis is presented as the paper's hypothesis. The S6 sentence gives only
  r = 0.07 with its setting. An inverted-U relation would also give a low linear r, and I don't say
  that the hypothesis is refuted.

## Editor/02 notes on the checks

- The worst-fit check (impossible levels, `checks/worst.py`, recorded under Checks above) is no
  longer on the page. Editor/02 cut its paragraph after the reader check, as the orchestrator's
  brief allowed, and this record keeps the check and what it found.
- `compare.py` no longer prints "episodes of a rollout on its commonest level" (0.77 and 0.85 on
  seeds 0–4, 0.78 and 0.86 on seeds 5–9), because the page no longer uses it. The edited listings,
  rerun from `editor/02/scratch/run/`, reprint every remaining number. Seeds 5–9 give 0, 0 and 168
  levels played at most once, and P_replay of the top level 0.005, 0.899 and 0.999.

## Editor/03 notes on the checks

- `compare.py` now also prints, for PLR and for ρ = 0, the gap to uniform in mean steps and 3
  standard errors of that gap, √(s_a² + s_b²)/√n with ddof = 1, as the course's lessons on an
  off-the-shelf agent and on reporting results across seeds compute it. No run changed. Rerun from
  `editor/03/scratch/run/`: seeds 0–4 give +3,277 and 11,625 for PLR, +15,565 and 24,406 for
  ρ = 0. `--seeds 5 6 7 8 9` gives +3,277 and 14,898, +5,325 and 20,726. Every other number
  reprints as before (seeds 0–4: 0, 0, 164 and 0.005, 0.900, 0.999; seeds 5–9: 0, 0, 168 and
  0.005, 0.899, 0.999).
- `train.py` gained one comment line; no code changed.
