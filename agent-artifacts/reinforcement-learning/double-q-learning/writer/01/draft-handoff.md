# Draft handoff: reinforcement-learning/double-q-learning (writer 01)

## Main idea (28 words)

Q-learning's target is a maximum of noisy estimates, which averages above the largest true value; choosing with one estimate and valuing with an independent one removes that bias.

## Original work

The lesson takes Example 6.7, which Sutton and Barto report only as a share of left moves, and makes it a test of van Hasselt's independence condition. It shows one run's estimates at B being picked and valued, tracks Q(A, left) against right's 0, and adds a removal test that neither source runs: two tables fed the same samples, which reproduce Q-learning's bias exactly.

## Proof

`nb check ... --series reinforcement-learning --repo /home/user/the-nightly-build` (links included): BLOCK 0, WARN 0, PUBLISHABLE. No warning was left in place. Two warnings came up while drafting and were fixed. W-PLACEHOLDER fired on five capitalized constants in a row in `double_dqn.py`'s import, so the import order changed (the rerun output was identical). W-SENTENCE-DENSITY fired on the TeX of the first derivation, so its pointwise line moved into the prose.

Prose, counted my way (cards, captions, legends and problems; code, output, equations, SVG text, bands and sources left out): about 2,180 words. That is under the 2,200 cut line and above the 2,000 target. The stamp's 4,347 also counts code.

Rendered with `nb preview` and captured with Playwright at 390 px and 1280 px, in light and dark. No page scrolls sideways, and every equation and SVG fits at 390 px. Three equations went onto two or three lines for the phone.

## Runs and checks (rerunnable; the scratch copies sit in /tmp/claude-0/rl-writer/)

- `uv run double_q.py`, as printed: 35 s on 4 cores. Its output is on the page.
- `uv run double_dqn.py` (the default seed 0, 50,000 steps), as printed after the import reorder: 49 s, and the output matched the run before the reorder. `--target dqn --seed 0` reproduces `uv run dqn.py --seed 0`'s max_a Q(s0, a) column exactly (6.1, 16.1, 25.4 ... 97.7), so the copied training loop trains identically.
- Unseen seeds for the tabular result: runs 10,000-19,999 (import double_q and pass those seeds to `curves`). The conclusions held. Q-learning peaks at 93.1% left in episodes 21-30 and ends at 11.9%. Double Q-learning falls from 49.0% to 6.8%. `same` matches Q-learning (93.2%, 11.8%). Largest mean Q(A, left): q 0.105, double 0.004, same 0.106.
- The case where the explanation's cause can't act: one action at B (set `double_q.ACTIONS["B"] = 1`, seeds 0-9,999). With no max to take, Q-learning's left share never rises. It peaks at 40.8% in episodes 1-10, and its largest mean Q(A, left) is 0.007. Q-learning and `same` then behave like Double Q-learning. A small positive bump (up to 0.007) appears early even with one action. Double Q-learning's 0.004 on the page is therefore not evidence of a maximization bias, and the page claims nothing for it beyond "never rises more than 0.004 above 0".
- Longer runs, for the sentence "Neither average reaches −0.1 within 300 episodes": 2,000 runs of 3,000 episodes. Mean Q(A, left) at 300/1,000/2,000/3,000 episodes was q −0.028/−0.066/−0.086/−0.101 and double −0.039/−0.116/−0.184/−0.229. The 300-episode level is a transient of the zero start, as the page says. Past about 1,000 episodes, though, Double Q-learning's average keeps falling well below −0.1. I did not test why. One plausible cause is that the agent updates Q(A, left) mostly when the estimate is high, so low estimates are seldom corrected. That is not the downward bias of Lemma 1, because B's actions all have equal value. The page stops at 300 episodes and says nothing about it.
- CartPole Double DQN against DQN (commission decision). My check ran `double_dqn.py`'s `train` on unseen seeds 10-14, both targets, 100,000 steps. Late is the mean of the last 4 evaluations; the gap is late estimate minus late discounted return, with the limit lifted to 1,000 steps.
  - At 50,000 steps the mean gap was DQN 2.7 and Double DQN 2.2, and Double DQN's gap was smaller on 2 of 5 seeds.
  - At 100,000 steps the mean gap was DQN 24.6 and Double DQN 21.2, smaller on 3 of 5 seeds. Late estimates were DQN 120-125 and Double DQN 110-125.
  - Together with the researcher's seeds 0-9 (gap halved on 0-4, unchanged on 5-9), the comparison doesn't settle. The page says so in two sentences without numbers. Ten 100,000-step runs took 4 min 48 s on 4 cores.

## Choices the editor may question

- Example 6.7 uses Sutton and Barto's settings and 10 actions, from the authors' Lisp code. Ties are broken at random, inside targets too. The Lisp code breaks ties inside a target by taking the first best action. The page doesn't compare its numbers with Figure 6.5, whose values exist only as a plot.
- The snapshot run is run 2 at episode 30, for both methods. I chose it because Q-learning's maximum there is clearly lucky and Q₁'s pick is clearly revalued by Q₂. The captions name the run. Double Q-learning's run 2 still went left 27 times in 30 episodes; the page doesn't mention that, and Fig. 2 shows only the estimator.
- Fig. 4 is the top row of van Hasselt, Guez and Silver's Figure 3, captured with `nb asset pdf` (page 5, clip 128,46,368,100), 736×200 px. Its legend text is small at phone width but stays legible. All four panels are kept, because the prose says "four games".
- Source 2 (Sutton's code page) has an https href, which the proof requires, but that host's certificate is self-signed. Its note says so, and the cite links open the http file.
- The section labels are short slugs (largest-estimate, double-estimator, same-samples, double-dqn), not copies of the headings.

## Open questions

None for evidence or voice. Thrun and Schwartz, Smith and Winkler, and TD3 were used only as the commission allows: Thrun and Schwartz as the first statement for Q-learning, Smith and Winkler not at all, and TD3 only in the Go deeper band.
