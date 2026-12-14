# Draft handoff: reinforcement-learning/policy-learning-diagnostics (writer 01)

## Main idea (28 words)

Entropy, approximate KL and explained variance each estimate a quantity whose correct value
follows from its definition, so a reading pinned off that value names the broken variable.

## Original work

The page works out from each definition what PPO's three logged diagnostics should read. That
includes the law-of-total-variance ceiling on explained variance, which no source states. It then
tests those values against two bugs planted in the course's own ppo.py and reports every
diagnostic for both. No source measures that.

## Proof

- Final: `nb stamp`, then `nb check <article> --series reinforcement-learning --repo
  /home/user/the-nightly-build` with link checks. Result: **BLOCK: 0, WARN: 0, PUBLISHABLE**.
  Stamped: 4,337 words (code included), 19 min, 8 sources.
- No warnings were left on purpose.
- Prose by the template's definition is about 2,240 words, headline and dek included, or about
  2,190 without them. It leaves out code, output, equations, SVG text, reading bands and
  sources. The counter is `scratch/prose_count.py`. To get under the template's 2,200 I cut four
  whole ideas: k3's variance caveat (Amini), Spinning Up's target_kl guidance, scikit-learn's
  offset note and a third problem. The commission's band of 2,500 to 6,000 is the engine count,
  and 4,337 sits inside it.

## Course's ppo.py (decision 4)

- `measure` computes the exact KL(π_old ‖ π_new). It sums over both actions on every batch
  state, after the update, from the log-probabilities stored at the rollout.
- ppo.py has no entropy term (SB3's default ent_coef is 0) and logs no entropy.
- It computes no explained variance. Its targets are adv + values from the critic before the
  update, so diagnose.py's EV has SB3's timing.
- The page relies on these facts and does not restate them.

## Checks run (all scripts in the article workspace; rerun with `uv run`)

1. **Course code.** I extracted ppo.py, vector_gae.py and hallway.py from their lessons'
   HTML. `uv run ppo.py --batches 3` reproduced the published seed-0 rows exactly: KL 0.0090,
   0.0092, 0.0085.
2. **Lesson runs.** `code/diagnose.py` with no flag, with `--bug ratio` and with `--bug critic`.
   Seeds 0–7, 25 updates, about 50 s each on 4 cores. The outputs are `code/out_*.txt`, and
   two separate runs gave identical numbers.
3. **Listings as printed.** I extracted diagnose.py from the stamped article, plus the three
   imported files from their lessons, into a fresh folder (`scratch/verify/`). All three
   commands reran byte-identical to the printed outputs.
4. **New seeds 8–15** (`scratch/check_seeds.py`, per-seed over 0–15). Every conclusion holds.
   - Ratio bug: logged KL 0 on all 16 seeds. Entropy after one update 0.18–0.22 on every seed.
   - Critic bug: highest EV over updates 3–12 is 0.01–0.05 on every seed, with target sd
     8.9–10.3.
   - Healthy: highest EV over updates 3–12 is 0.83–0.98.
   - Healthy logged/exact KL: median 0.998 (10–90 %: 0.75–1.45).
   - Means over seeds 8–15 (healthy / ratio / critic):

     | measure | healthy | ratio bug | critic bug |
     |---|---|---|---|
     | entropy at update 2 | 0.685 | 0.189 | 0.686 |
     | EV, updates 3–12 | 0.59 | 0.03 | 0.005 |
     | return, last 5 updates | 498 | 40 | 311 |

5. **Removal tests.**
   - Each bug is the `--bug` flag. The healthy run, with no flag, is its removal test, and both
     are on the page.
   - The zero logged KL is a derivation, not an inference from data: `log_ratio` is
     identically 0 under the ratio bug.
6. **Worst case for the late-EV explanation (EV\* → 0 once solved).**
   - Healthy batches with mean return ≥ 499.9 (n = 191, seeds 0–15): mean EV 0.11, target
     sd 0.58. Batches below 300: EV 0.43.
   - The opposite end matches too. The ratio bug's deterministic policy gives EV 0.96.
7. **Critic bug's lower KL (throwaway, `scratch/diagnose_eachclip.py`).** I clipped each
   network separately.

   | logged KL, updates 2–12 | healthy | critic bug |
   |---|---|---|
   | shared clip | 0.0075 | 0.0057 |
   | per-network clip | 0.0077 | 0.0060 |

   The shared gradient clip is not why the KL is lower. The page says only that the KL ran
   lower and makes no causal claim.
8. **Closed-form numbers** (Python arithmetic):
   - H(0.6, 0.4) = 0.6730; KL[old‖new] = 0.020411.
   - k1 = −0.1823 / +0.2231; k3 = 0.01768 / 0.02314.
   - P(Binom(64, ½) ≥ 36) = 0.1909; P(n_L ≤ 30) = 0.3540.
   - The smallest possible mean k3 is 0.01768.
   - ln 2 − H(new) = KL[new‖old] = 0.020136.
9. **Every on-page number** against the outputs. Ranges are rounded from the printed rows:
   410/41, ~25 by update 21, 0.693→0.193, 5.0 nats, sd 4–13, 0.004–0.007 vs 0.006–0.009,
   12.6→0.07, 0.87→0.05, ≤0.0015 gap, 0.003–0.010.
10. **Visuals.**
    - `nb preview` plus Playwright, using the preinstalled chromium at /opt/pw-browsers, at
      390 px and 1280 px in light and dark.
    - No horizontal overflow (scrollWidth equals the viewport) and no console errors.
    - Fixes:
      - Fig. 1: moved labels off the tangent.
      - Fig. 3 panel C: reordered the annotation.
      - Table 1: narrowed to fit a phone.
      - Table 1 headers: dropped Greek letters, because `th` uppercases π into Π.
      - Fig. 2: enlarged the bug markers.
11. **Palette** (dataviz validator).
    - chart-1/2/3 pass every check in light.
    - In dark, chart-2 against chart-3 is normal-vision ΔE 14.0 (below 15). Dash patterns, a
      legend and direct labels in panel A compensate. The theme tokens are press-owned.
12. **Quotes rechecked on the live pages.**
    - Andy Jones: title "Debugging RL, Without the Agonizing Pain"; "Errors aren't local";
      "gets smeared throughout the system"; "most numerical errors manifest as all your metrics
      going weird at the same time". The record's "doesn't localise errors" paraphrase was cut.
    - 37 details: "We have generally found the approx_kl stays below 0.02", and the authors'
      full names.
    - Schulman: I read the live http page with curl. k1 is prose paragraph 4 and k3 is 8–9.
      The quote is verbatim.

## Open questions for the orchestrator

1. **Schulman's source URL.** The proof blocks http sources, and joschu.net resets https. The
   source and its Go-deeper row point to the Internet Archive capture of 2026-11-21
   (https://web.archive.org/web/20261121142537/http://joschu.net/blog/kl-approx.html), with a
   data-nb-note saying so. The Wayback API reports that capture as 200. This session's proxy
   could not open web.archive.org itself, so please confirm the link opens.
2. **Evidence left unused.** I did not use Amini et al. (Go deeper only), Spinning Up,
   scikit-learn, the SB3 logger docs or changelog, or SB3 issue #417 / PR #419. The page makes
   no claim about k3's variance beyond the one-state example, so the Amini caveat is not
   triggered in the body.
3. **No voice-guide questions.**

## Rebuild notes

- The article is the artifact. Edit it directly.
- `scratch/figures.py` redraws the three SVGs from `code/out_*.txt`.
- `scratch/article.tmpl.html` plus `scratch/build.py` produced the pre-stamp page. It is stale
  only in the stamped meta fields.
