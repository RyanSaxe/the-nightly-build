# Draft handoff: reinforce-and-the-policy-gradient (writer 01)

## Main idea (27 words)

A policy's own episodes estimate the gradient of its expected return: sum each
step's return times the gradient of its action's log-probability, and REINFORCE
climbs that estimate.

## Original work

The lesson derives the undiscounted episodic policy gradient as an equality
from the log of an episode's probability, checks it against the switched
corridor's closed-form gradient at three policies with a removal test of the
log-derivative step, and shows that even the corridor's best episode points the
estimate the wrong way, so only the average is the gradient.

## Proof

`nb check ... --series reinforcement-learning --repo /home/user/the-nightly-build`
(links on): BLOCK 0, WARN 1, PUBLISHABLE. Stamped: 4,274 words, 5 sources.

Warning left on purpose: `W-SENTENCE-DENSITY` (43 words, punctuation 26) is the
TeX source of the three-line aligned derivation of ∇J in "Where the corridor's
rules drop out". The heuristic reads the equation as one sentence. There is no
prose to split.

Lesson prose by my count (cards, captions, legends, problems, details text;
excluding code, output, equations, SVG text, bands, sources): about 2,224 words,
just over the 2,200 line. I cut the per-state theorem equation and a third
problem to get there.

## Code

All in `writer/01/code/`: `corridor.py`, `reinforce.py`, `check_gradient.py`,
`learn.py` (printed in full on the page), and their `.out` files. Each was rerun
exactly as printed after the last edit, and the output matched. `figures.py`
draws the three inline SVGs (Fig. 3 reads `learn.out`). It is off the page.

## Throwaway checks (rerunnable, not on the page)

- `uv run check_gradient.py 1` (and 2, 3): every average stays within 2.4
  standard errors of the exact gradient (worst: seed 1, p = 0.05, 74.64 against
  75.89). The without-1/π column is 256–261, 0.95–1.01 and −4.83 to −4.90 in
  every seed. The wrong-way shares are 35.5–35.7% and 48.9–49.1%.
- `learn.py`'s loop on seeds 100–199 and 200–299: the median p at 1,000
  episodes is 0.471 and 0.459, and at 5,000 it is 0.589 and 0.586. The 10–90%
  range at 5,000 is about 0.547–0.624. The conclusion holds.
- Sign by episode length at p = 0.05 (seed 5, 100,000 episodes): episodes under
  10 steps always give a negative θ_R component. Episodes of 82–200 steps average
  +111, and longer ones +516. This backs "Long episodes, made mostly of lefts,
  push p up much harder."
- The cap: exact P(T > 1000) at p = 0.05 is 6.6e-7, and the capped J differs
  from the closed form by less than 0.0001. The check's "cut" count is 0.
- Problem 2: an exact solve of the unswitched corridor gives J(p) increasing on
  (0.01, 0.999), with a limit of −3.
- The shortest episode's θ_R component is 6p − 4 (Problem 1). It is negative
  for every p below 2/3, which is why the dek says "can point".

## Open questions for the editor

- Source 1 follows the house convention of earlier lessons: the href is the MIT
  Press page, and the passage links use the http PDF. https to
  incompleteideas.net fails here, and the proof blocks http hrefs. The evidence
  record does not list the MIT Press URL or the publisher name.
- I could not reach the gravesec GitHub repository (proxy 403 on HEAD).
  Locators name the file and function from the evidence record. The link check
  does not block on 403.
- The Williams acronym is quoted as the evidence record gives it, with "x". The
  printed paper may use "×".
- The update steps once per episode at a fixed θ. Sutton and Barto's box steps
  after every step. The page says so in one clause. In a throwaway with
  per-episode updates at α = 2^−12 (seeds 0–99, 1,000 episodes), no run reached
  the extremes: the final p ran from 0.457 to 0.660. The researcher's per-step
  reproduction had 1 to 6 runs in 100 at the extremes. The page uses the book's
  α = 2^−13 and does not mention this.
