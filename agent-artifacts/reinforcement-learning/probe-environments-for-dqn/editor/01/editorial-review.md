# Editorial review: reinforcement-learning/probe-environments-for-dqn (editor/01)

## Correct

Thesis, from the draft alone: a DQN whose CartPole return is low cannot say
whether its update is wrong, its step size is too small, or its seed was
unlucky. Probe environments with hand-derived q*, ordered so that each adds one
part of the update, turn that into a pass/fail check that names the broken
part, and a corridor graded against value iteration checks the parts together.

The claims under it, and how each held:

1. **CartPole returns can't tell the bugs apart.** `cartpole.py`, rerun from a
   fresh folder with `dqn.py` and `chains.py` extracted from the published
   lessons, printed the page's output exactly. The wording around it did not
   hold in one place: "The done and theta runs land among the correct
   learner's" is wrong for `theta`, which scored 468/298/175 against the
   correct learner's 324/275/173 and so beat it on all three seeds. Now "score
   as well as the correct learner's or better".
2. **The first rung a bug fails names the part it broke.** `ladder.py` rerun
   from the fresh folder printed the page's output exactly. I reran the
   handoff's check 1 (seeds 5-9): the same first failure for every bug, the
   correct learner passes everything, and every bug misses its first failed
   rung by at least 0.87. `mask` on rung 1 ended at 2.40-2.44 against the
   derived 2.44. The calibration flag `--probe-steps 1250` makes the correct
   learner fail rung 3 on every seed (0.72-1.08), against 0.80-1.03 for the
   `state` bug at 2,000 steps, as the page says.
   Each bullet's mechanism (broadcast to the minibatch mean, Q(0) = γQ(0), the
   max trained toward the paid reward) checks against `agent.py` and the
   printed errors.
3. **The truncation bug passes every rung and fails only a corridor that cuts
   often.** Held on seeds 5-9 (5-move corridor 0.37-0.42, 200-move 0.01-0.02),
   so the 200-move column still works as the removal test. One description
   broke: "The shortfall grows with distance from the goal" is false in the
   printed row. The gap between q* and the estimate peaks at cell 5 (0.59
   against 0.21) and narrows to 0.31 at cell 0. What does fall steadily with
   distance is the share of q* the estimate keeps. Rewritten to say that.
   "With a 200-move limit few episodes are cut" was unmeasured; narrowed to
   "far fewer".
4. **Reading the target from θ moves the path and not the resting point.** The
   argument holds. The page described the bug's corridor errors from the five
   printed seeds only, and Fig. 2 shows it passing the 200-move corridor. On
   seeds 5-9 at least one seed failed that corridor, with errors up to 0.13.
   The paragraph now says an unseen seed failed the 200-move corridor too. I
   reran the handoff's check 5 (20,000 steps, seeds 0-9, both limits): every
   seed passed, with largest errors of 0.017 and 0.020, which supports "with
   longer training every seed passed".

Reruns, for whoever checks this next: the fresh-folder listings and their
outputs, the seeds 5-9 ladder, the seventh-bug run and the long `theta` run are
under the editor scratch folder `rl-editor/` (`fresh/`, `check1/`, `check6/`,
`check5/`).

Other breaks, each fixed:

- Problem 1's answer gave q*(x, left) = 0.9^(12 − x) for every cell. Cell 0
  has a wall in `chains.py`, so moving left there stays put and q*(0, left) =
  0.9^11. A throwaway run printed the correct learner's Q(0, left) = Q(1, left)
  = 0.31. The answer now gives the formula for cells 1 to 10. The same run
  planted the problem's seventh bug: rungs 1-4 pass, both corridors fail
  (0.76-0.84), and Q(x, left) ends at 0.00 in every cell, as the answer says.
- "His notes ... were written for a value network and a policy loss, which DQN
  doesn't have." DQN's Q-network is a value network. Now "written for those
  two networks. DQN has one".
- The headline said CartPole's returns "hide" four bugs. Three of those four
  score 9 to 17 on CartPole, below random pushes, so the return does show that
  something is wrong. What it can't do is say which bug. Headline now ends
  "that CartPole's returns can't tell apart".
- The card said a correct learner "must reach" the hand-solved values. The
  lesson's own calibration shows it doesn't at 1,250 steps. Now "trained long
  enough reaches them".
- Fig. 2's corridor columns appeared before any sentence introduced the
  corridor, and value iteration had no link at its first use in the body. The
  paragraph that introduces Fig. 2 now names Corridor-v0, links the multi-step
  lesson and value iteration's lesson, and says where q* comes from.

Citations. I opened every `href` and `data-nb-url` as printed. Irpan's sentence
is verbatim, under the heading the locator names. Jones's `#probe` anchor
lands on "Use probe environments.", and both quotations ("the smallest possible
bit of functionality", "more than an epsilon away from the correct value") are
verbatim. AgileRL's PolicyEnv row ends "or even hyperparameters", and its page
runs the probes through `check_q_learning_with_probe_env` with AgileRL's DQN,
which supports "adapts the probes to DQN". Gymnasium 1.4.0's
`#importance-in-learning-code` lands on the `# INCORRECT` block with
`(1 - done)`. In Go deeper, Pardo et al. Section 3.4 and Figure 7 sit on
pp. 7-8 and say replay hurts as the buffer grows when timeouts are terminal.
OpenAI's "Best practices" has "Be wary of non-breaking bugs" and "Fix bugs,
then hyperparameters". Jones's "Theory" section has the paragraph on errors
smeared through the loop.

Kinds: Jones, Irpan and Gymnasium are primary for their own words and docs.
AgileRL is a third party adapting Jones, so secondary is right. The page claims
no independent confirmation from it.

Labels: the background titles match the linked lessons. "Past 1,600 on every
seed" matches the target-network lesson's peaks of 1,643 to 4,786 with C = 1,
and C = 1 computes the same target as `theta`.

The writer's flagged choices. γ = 0.9 stays: at 0.99 a target that dropped γ
would miss rung 3 by 0.01, inside any usable tolerance, and the page gives that
reason. The 0.05 tolerance stays: the correct learner's errors are 0.00 on ten
seeds and the smallest first failure of a laddered bug is 0.80. The
W-CITE-DENSITY warning on `orientation` stays: that section is a derivation and
the lesson's own run, which the series prompt exempts.

## Reads well

What went or was replaced, and why:

- "An environment small enough to solve by hand removes the doubt." A figure
  of speech where a plain claim was available. Now "can tell a bug from the
  other two".
- "They point a failing learner at the code to read." The probes point the
  person debugging, not the learner. Now "they show which part of a failing
  learner's code to read".
- "Alex Irpan put the position this way." "The position" had no referent. Now
  "described the same problem in 2018".
- "Both hold, on either side of a calibration." It sounded like a finding and
  left the reader to work out what decides between Jones and AgileRL. Now
  "Which of the two holds depends on how long the learner trains".
- "A probe is a pass/fail test only once the correct learner passes it on every
  seed." This keeps the clause order of the commission's research decision
  ("a probe is pass/fail only once ... the correct learner pass[es] on every
  seed tried"). The point is the article's own, since the page runs the
  calibration, so I rewrote it in the page's words: "A failure on a probe means
  something only after the correct learner has passed that probe on every
  seed."
- "No bug misses the first rung it fails by less than 0.80." A double negative
  around a threshold. Now "every bug misses the first rung it fails by at least
  0.80", moved next to the sentence that introduces `ladder.py`'s output.
- The corridor paragraph joined the random start and the 5-move cut in one
  sentence whose "so" pointed the wrong way. It is now split into the cut, then
  why the start is random, then why the cut leaves q* alone.

I found no clause from the voice guide's quoted passages. Against the recent
record: the dek is one sentence with a participial opening and no "and"
chain, unlike the multi-step lesson's, which the commission flagged. The first heading has the same shape as the
multi-step lesson's ("small case, verb, quantity") in different words, and the
template asks every lesson to open on a small case, so I left it. The headline
does not lead with its number.

What I lifted: the main idea has two halves, and the draft taught only the
first in the body. That the corridor exercises every part at once, and that
its failure alone doesn't localize, was left for the reader to infer from
Fig. 2. A three-sentence paragraph after the four bullets now says it, and the
takeaway carries it.

## The experience

I built the page with `nb preview` and captured it with Playwright at 390 px
and 1,280 px in light and dark. No horizontal scroll and no console errors.
Fig. 1's four panels stack on the phone and sit two by two on the desktop.
Labels clear their arrows, though rung 4's lower reward label sits close to the
q* line on a phone. Fig. 2 matches `ladder.py`'s printed grid cell by cell,
including the half-filled `theta` mark for a check some seeds fail. Fig. 3's
coordinates, read back through its axis, reproduce the printed q*, correct and
`done` rows to two decimals.

Prose is about 2,200 words by my count of the rendered page: cards, captions,
problems, details summaries and the math legend, without the headline, dek,
code, outputs, SVG text, reading bands or sources. With the headline and dek it
is 2,238. My edits added about 130 words to the draft's 2,110. All of them are corrections or
the corridor paragraph the main idea needs, so I cut no result.

What the page gives beyond its sources: Jones's ladder written for DQN, run
against six planted bugs with a calibrated step count, with a printed map of
which four it localizes, which two it can't see and why, and the time-limited
value-iteration check that catches one of those two. Jones wrote for
actor-critic and AgileRL gives tables with no bug results. This matches the
handoff's original-work sentence.

The headline, reread last, now claims what Fig. 2 and the CartPole table show
together.

## Edits

- Headline (title, meta, h1): "hide" → "can't tell apart".
- Why this matters: "removes the doubt" → "can tell a bug from the other two";
  "must reach them" → "trained long enough reaches them"; "point a failing
  learner at the code to read" → "show which part of a failing learner's code
  to read".
- `cartpole-returns`: "land among the correct learner's" → "score as well as
  the correct learner's or better"; "put the position this way" → "described
  the same problem in 2018".
- `ladder`: rewrote the sentence on Jones's failure notes for a one-network DQN.
- `first-failure`: rewrote the opening sentence; replaced "Both hold, on
  either side of a calibration"; moved the tolerance sentence into the
  paragraph introducing Fig. 2 and removed its double negative; that paragraph
  now introduces Corridor-v0 with links to the multi-step lesson and to value
  iteration's lesson.
- `first-failure`: added a paragraph after the bullets saying all four bugs
  also fail the corridor, which uses every part the rungs test, and that a
  corridor failure alone doesn't say which part broke.
- `past-the-ladder`: split the cut and random-start sentence and added that a
  cut is a truncation, which leaves q* unchanged.
- `past-the-ladder`: "The shortfall grows with distance from the goal" → "The
  share of the exact value that the estimate keeps shrinks with distance from
  the goal"; "few episodes are cut" → "far fewer episodes are cut".
- `past-the-ladder`: `theta` path sentence now adds "including whether the
  estimates reach it"; its corridor sentence now says an unseen seed failed the
  200-move corridor too.
- Problem 1 answer: the 0.9^(12 − x) formula is now limited to cells 1 to 10.
- Takeaway: replaced the truncation sentence with two, one saying all four
  bugs also failed the corridor and one on the truncation bug and the 5-move
  limit.
- Ran `nb stamp` (words=4704, 20 min) and the proof: BLOCK 0, WARN 1
  (W-CITE-DENSITY on `orientation`, left as above), PUBLISHABLE.

No code changed. Every listing ran as printed from a fresh folder and
reproduced its printed output exactly.

## Decision

approve. The argument is sound and every break was a sentence I could correct
from the reruns, the printed output and the sources.
