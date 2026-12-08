# Draft handoff: reinforcement-learning/one-step-actor-critic (writer 01)

## Main idea (30 words)

One-step actor-critic weights ∇ ln π by the TD error, so its actor updates every move, and its gradient is off only by how the critic's next-cell error differs between actions.

## Original work

The lesson derives the exact gap between one-step actor-critic's average actor update and the policy gradient for the discounted episodic case, which no source in the record states: γ Σ_s η(s) Σ_a ∇π(a|s) ē(s,a). It checks that gap cell by cell on a hallway built for exact solves. In that check, a critic 50 too high everywhere changes only the door cell's update and reverses it, and the same three value estimates used as REINFORCE baselines leave every average on the gradient.

## Proof

`nb check … --series reinforcement-learning --repo /home/user/the-nightly-build` with link checks: **BLOCK: 0**, WARN: 4, verdict PUBLISHABLE. I left these warnings on purpose:

- W-SENTENCE-DENSITY ×3: all three flag the KaTeX source of the `aligned` equations (the box's update, E[δ_t | s, a], and the average over actions), not prose. I confirmed this with the proof's own `sentence_density` on `ed.sentence_text_parts`.
- W-CITE-DENSITY on `orientation`: the section is the lesson's own worked case, with numbers from `hallway.py`'s printed output. The series prompt says no action is needed.

The stamped count is 5,829 words, with code and output included. Under the template's definition, prose comes to about 2,350 words by my count, captions and problems included. That is a little above the identity's ~2,200 guidance and inside the commission's 2500–6000 band for the full page. The editor should count it on the rendered page.

## Code (rerunnable)

The scripts are in `/tmp/claude-0/-home-user-the-nightly-build/523213fe-ddff-504c-9ee2-ed29e7053b9a/scratchpad/rl/code/`, not in writer/01, as the orchestrator directed:

- Printed in full on the page: `hallway.py`, `actor_critic.py`, `check_bias.py` (about 25 s), `learn.py` (about 11 s). Run each with `uv run file.py`.
- Throwaway: `checks.py` and `tune_step_sizes.py`.

I extracted every listing from the article HTML into a fresh folder and ran it there. `hallway.py`, `check_bias.py` and `learn.py` reproduce the printed outputs byte for byte. `actor_critic.py` runs and prints nothing because it is a module.

Figures 1–4 are inline SVG. `/tmp/claude-0/-home-user-the-nightly-build/523213fe-ddff-504c-9ee2-ed29e7053b9a/scratchpad/rl/build/figs.py` generates them from the saved outputs in `/tmp/claude-0/-home-user-the-nightly-build/523213fe-ddff-504c-9ee2-ed29e7053b9a/scratchpad/rl/out/`, so every plotted number is a printed number. I checked them at 390 px and 1100 px in light and dark: no page overflow and no console errors. I also split the long equations so they fit at phone width.

## Checks behind the two results (series prompt)

1. **Seeds, R1.** I reran `uv run check_bias.py 1` and `2`. Actor-critic's averages stay within about 2 s.e. of the prediction, and REINFORCE's stay within about 2.5 s.e. of the gradient. With seed 1, the +50 critic's cell 9 comes out at −3.64 against a prediction of −3.60, and the zero critic averages 0 in every cell. The spreads were 466/82, 548/82 and 697/5. The page gives conclusions only.
2. **Derivation away from the uniform policy** (`checks.py`, `check_derivation`). I used random θ ~ N(0,1) (seed 7) and a critic error that differs by cell (s.d. 10), with 50,000 episodes per sample seed (0, 1, 2) and no time cap. Measured averages fall within 0.1–2.8 s.e. of the prediction, and the sign of the deviation changes between seeds. In cell 5 the prediction (−10.6) reverses the gradient (+32.5), and the run agrees.
3. **Worst case for the constant-error explanation.** In cell 0, the move into the wall lands back in cell 0, and the result stays unbiased (6.01 against 6.00). In cell 9, a move can end the episode, and the result is biased as predicted. Both are on the page.
4. **Removal test, R1.** The v_π row removes the critic's error, and the bias disappears. This is on the page.
5. **Removal test, R2.** `wait=True` holds the actor's updates until each episode ends, and the held version loses the early lead. This is on the page. I did not claim the cost depends on episode length. I checked a start in cell 7, where uniform episodes last 54 moves, and the held version still lags early.
6. **Seeds, R2.** I ran `learn.py`'s methods on seeds 100–199 (`checks.py`):
   - Actor-critic's median is −17.2 at 600 moves.
   - The held version stays at −110 through 150 moves and agrees with actor-critic by 400–600.
   - REINFORCE is at −35.7 at 4,000 moves.

   The conclusions are unchanged.
7. **Time limit.** `learn.py` with the cap raised to 10⁹ gives identical output, so no episode reached the 1,000-move limit.
8. **Step sizes** (`tune_step_sizes.py`, seeds 1000–1099). The selection rule is the highest J averaged over runs and the ten checkpoints, with α_w = 0.5. It picks 2⁻² for actor-critic and 2⁻¹⁰ for REINFORCE.
   - **Median rule:** judged by median J instead, actor-critic's best is 2⁻¹ and REINFORCE's best is a tie between 2⁻⁷ and 2⁻⁸.
   - **REINFORCE at 2⁻⁸** on the evaluation seeds: median −24.0 at 4,000 moves, but its 10th percentile falls to −182 at 400 moves. The page states this without numbers: larger steps raised the median and sank some runs.
   - **Held version at its own best step, 2⁻³:** it is slower early with a better low tail, and the conclusions are unchanged.
   - **α_w = 0.25:** REINFORCE's best mean was −86.9, against −88.9 at 0.5. This does not change the comparison.

## Open questions for the editor

- **Environment change.** The commission's case asked for a new environment. This is a ten-cell hallway with a wall, a door, a slip of 0.2 and −1 per move, with γ = 1, so I = 1. Its best policy goes right everywhere, so the per-cell table shows up in the values and the critic more than in the arrows. I first built a variant with a fee door at the left end. REINFORCE runs there fell into the fee door in about a fifth of seeds, which added a result unrelated to the main idea, so I dropped it.
- **Source used only in Go deeper.** Bhatnagar et al. (2009) carries the average-reward analogue of the bias term and appears only in Go deeper. The body does not cite it, and the derivation stands on the page's own algebra and the runs.
- **Where the record's notes went.** Compatible function approximation (Sutton et al. 2000) appears only as a Go deeper row. The warning about the 2018 printing sits in Go deeper row 01, not the body.
- **Fig. 3 overlap.** In Fig. 3 the held and REINFORCE medians coincide at −110 through 100 moves. The caption says so.
