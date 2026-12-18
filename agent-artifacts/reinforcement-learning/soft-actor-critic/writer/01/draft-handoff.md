# Draft handoff: reinforcement-learning/soft-actor-critic (writer 01)

## Main idea (30 words)

With continuous actions SAC cannot compute exp(Q/α)/Z, so it trains a squashed Gaussian to minimize
D_KL(π ‖ exp(Q/α)/Z); log Z drops out, and reparameterized draws carry ∂Q/∂a.

## Original work

The lesson derives SAC's actor loss from the previous lesson's worth identity, then uses Pendulum-v1's
one-dimensional torque, where exp(Q/α)/Z can be tabulated exactly, to measure how far a trained SAC actor
sits from the KL projection of its own critics, which the papers do not show, and finds that freezing the
critics closes that gap.

The sentence still holds after the last revision.

## Proof

`nb check … --series reinforcement-learning --repo …` with links, after `nb stamp`: **BLOCK: 0, WARN: 2**.

Both warnings are W-SENTENCE-DENSITY on the TeX source of two display equations (the α·KL split and the
one-draw gradient). The proof reads TeX as sentences. These equations are not prose, so I left them as they
are. Already split into `aligned` lines so they fit at phone width.

Prose words by my own count, using the template's definition: about 2,170. Stamped total: 5,034.

## Runs and checks for the editor to rerun

Every listing ran exactly as printed, with `uv run`, from a fresh folder that held only the three printed
files. All five outputs on the page matched byte for byte: `squashed_gaussian.py`, the same with
`--no-correction`, `sac.py`, `sac.py --detach`, and `projection.py`. I timed them on this 4-vCPU container,
and the page says so: 50 s for one `sac.py` run, about 2.5 min for `projection.py`.

The removal tests on the page:
- `--no-correction` removes the cause of result 1, that the loss equals α·KL minus a constant.
- The frozen-critic polish in `projection.py` removes the cause of the result-2 gap, a critic that keeps
  moving.
- `--detach` cuts ∇aQ.

The checks below are throwaway code, run from `writer/01/` as `uv run checks/<file>`. Each output is saved
beside its script.
1. `checks/one_state_new_seeds.py`: seeds 1–4, starts (0,0), (−2,−2) and (3,1), with and without the
   correction.
   - Corrected: always μ 1.056–1.075, σ 0.495–0.505, KL 0.066–0.067, and loss − αKL 0.060–0.061.
   - Uncorrected: always runs off, with KL 8.7–31 and 94–99% of torques above 1.9.
2. `checks/projection_new_seeds.py`: seeds 5–9.
   - Median excess is 0.054–0.294 before freezing and 0.043–0.090 after, all below 0.1 as the page says.
   - Returns run from −270 to −146.
3. `checks/gap_over_time.py`: seeds 2 and 3, cut at 6k–10k steps. Training is deterministic, so a cut run
   is a prefix of the full run.
   - The excess swings over time: 0.06→0.17→0.10→0.66→0.40 for seed 2 and 0.28→0.76→0.96→0.81→0.60 for
     seed 3.
   - Freezing closes it at every cut, to 0.011–0.104.
   - The page gives this as "rose and fell … closed it at every point we checked", without numbers.
4. `checks/swing_up.py`: seeds 0–3 hold the pendulum within 0.3 rad of upright for the last 50 steps in
   20/20 noiseless episodes. `--detach` seed 0 does so in 0/20. This supports "swings the pendulum up and
   holds it".
5. `checks/two_bumps.py` (Problem 1):
   - The closest fit under KL(π‖π*) sits on the higher bump: μ 0.498, σ 0.203, torque about 0.92.
   - The minimizer of KL(π*‖π), μ 0.22 and σ 0.48, spreads across both bumps.
   - Adam from μ = 0, σ = 1 stops at a wider local minimum, KL 0.434 against 0.349. I cut this from the
     answer to save words.
6. `checks/diag_save.py` and `checks/diag.py` (exploratory; usage is in the header): seeds 0, 3 and 4,
   output in `diag_output.txt`. This is the worst case for the frozen-critic explanation.
   - The median gap closes, but the mean over states stays at 0.15–0.36 after polishing.
   - A minority of states keep a large gap even with the critics frozen, sometimes even when polishing on
     the visited states themselves. Seed 4 is one example.
   - I did not find out why. A likely candidate is local minima where a critic's Boltzmann policy has two
     bumps, but I did not test it. The page claims only the medians.

## Choices and open questions

- α is fixed at 0.2. I chose it once, did not tune it, and it worked on all ten seeds. The page gives
  automatic α one sentence.
- No Stable-Baselines3 reference run. Torch is pinned to 2.15.0 to match the DQN lesson; the researcher
  smoke-tested 2.16.0.
- My own algebra, not quoted from a source:
  - The critic target falls short of the log-sum-exp backup from the same target critics by γα·KL to their
    Boltzmann policy. The evidence gives the per-state identity in Contradiction 3.
  - The factor 2 in the tanh log-density for Pendulum's [−2, 2] torque. S1 App. C gives the (−1, 1) case.
  - 10¹² evaluations is plain arithmetic.
- KL direction is written in symbols throughout. S3 Eq. 4 is cited for the α form. The policy improvement
  lemma is stated with its finite-action, exact-minimizer scope (decision 2). Z dropping out and
  reparameterization are kept as separate facts (decision 3).
- The headline uses a "Why …" shape, to break the recent single-declarative pattern. The dek opens with
  "SAC trains …", which avoids both "On <environment>" and a number.
- nb-meta: harness "Claude Code", model "claude-opus-5-5", as instructed. Yesterday's page used
  "Claude Opus 5.5".
- Drafting aids, which do not need to be published:
  - `article_src.html` and `build_article.py` fill the escaped listings, outputs and SVGs into the article.
    Rebuilding overwrites the stamp, so rerun `nb stamp` afterwards.
  - `figure_data.py` reproduces `projection.run(3)` exactly and matches the printed KLs. With
    `figures_svg.py`, it draws Figs. 1 and 3.
  - `svg/fig2.svg` was drawn by hand.
  - The library article is the canonical copy.
