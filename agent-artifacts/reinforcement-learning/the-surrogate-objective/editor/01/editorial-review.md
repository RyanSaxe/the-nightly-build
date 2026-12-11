# Editorial review: reinforcement-learning/the-surrogate-objective (editor/01)

## Correct

Thesis, from the draft alone: several gradient steps on one batch climb a surrogate that
ratio-weights the batch's actions and keeps the old policy's state visits. It has the return's value
and gradient at the old policy, and its error grows with the square of the policy's change, so the
steps need a KL limit. Three claims carry it.

1. **The small case.** A batch from p = 0.5 gets each cell's gain per visit right and the visits
   wrong: it predicts +2.4 for p′ = 0.8, which really loses 3.0. I recomputed every figure by hand
   from the Bellman equations. Cell values are −12, −10 and −6. Advantages are +1, −3 and +5. Gains
   per visit are 0.6, −1.8 and 3.0. Visits are 6/4/2 and 7.5/6.25/1.25, summing to the episode
   lengths 12 and 15 that J(0.5) = −12 and J(0.8) = −15 imply. The J − L caption's −5.4 and the slope
   8 = dJ/dp at 0.5 also check. Held.
2. **The derivation.** The identity, the surrogate, the match at θ_old and the gap J − L as change
   in visits times gain per visit. I reopened TRPO arXiv v5 and read §2 to §5, §8.1, the parameter
   tables and Appendix C. I also read PPO v2 §2 to §4, Ilyas §2.3, and Kakade and Langford's PDF
   p. 6 as a page image. Equations 1, 2, 3, 4, 9 and 14, the sentence after equation 3, PPO
   equations 6 and 8, the "destructively large policy updates" quote and Lemma 6.1 are where the
   locators put them. One break: the telescoping sentence had the direction reversed. It said
   A_old(S_t, A_t) "averages to" R + v(S_{t+1}) − v(S_t), but A_old is fixed once S_t and A_t are,
   and the sample is what averages. I reversed it and added that this holds whichever policy chose
   A_t, which is the step the identity actually needs.
3. **The run.** One batch doubles the true gain by a KL of 0.013 and still predicts a gain past a
   KL of 0.062, and δ = 0.01 stops with 0.33 of the 0.34 available. I extracted the printed
   `corridor.py`, `reinforce.py` and `check_gradient.py` from the policy-gradient lesson, and
   `surrogate.py` and `one_batch.py` from this page. All five are byte-identical to the writer's
   copies. `uv run one_batch.py` reproduces the printed output exactly. Seeds 1 to 6 hold the
   conclusions. The gradient at p = 0.5 falls between 1.90 and 2.06. δ = 0.01 stops after 7 or 8
   steps. The largest gain is 0.34, at KL 0.012 to 0.016, with a prediction of 0.57 to 0.72. The
   first loss comes at KL 0.060 to 0.064. I reran `offpage_checks.py` and `offpage_seeds.py`, and
   both match the handoff. I checked every Fig. 2 marker against the output by pixel scale, and the
   dashed line's slope is 8.25, the batch's 8.24. Held.

Three narrowings, each to what the record or a source supports. None was made to hide thin
reporting.
- The cross-start sentence said "between about half and four-fifths". The check gives 0.57 to 0.79,
  and the series direction says an off-page check gets its conclusion without its numbers. It now
  says the true gain falls short "by a fifth or more".
- The TRPO sentence said δ = 0.01 was "set for its locomotion tasks". TRPO's Table 3 uses 0.01 on
  Atari too, so it now says δ = 0.01 was a hyperparameter in all its experiments.
- The Go deeper row on Ilyas said the surrogate fails "because the batch is too small". §2.3 says
  more samples fix TRPO's direction but not PPO's, so the row now describes what the figures show.

Every printed href lands on its source, including the CMU PDF, the arXiv abs pages and the
`#page=` PDF URLs. `nb check --check-links` passes. All four `data-nb-kind="primary"` labels are
right: each paper is cited for its own result or notation, and the page claims no independent
corroboration. The headline, dek and headings contain no titles, roles or places. The quantities
in them match the output.

Scope: the writer flagged TRPO. I kept citations of TRPO as the paper that owns the derivation,
which the commission requires. I also kept one sentence on TRPO as an algorithm (line search, δ)
and one on its theory (the γ < 1 bound and the γ^t weight, required by the discounting decision).
I cut a second theory sentence ("Its coefficient is so large that TRPO limits the KL instead") and
its citation. Natural gradients and the Fisher matrix are absent. Clipping gets one clause with a
pointer.

## Reads well

What went, and why:
- The dek was a long sentence that paired the mechanism with five numbers: "A batch from the uniform
  policy on the switched corridor predicts…". It used the same frame, "from the uniform policy on
  the switched corridor", as baselines-for-reinforce's dek. Both match the recent record the pattern
  notes flag. I rewrote it without numbers in the article's own terms: the error as change in visits
  times gain per visit, its square growth, and the KL limit. The headline leaves all of that out.
- The opening card's "Its gradient is the policy gradient at the old policy and drifts from it as
  the new policy moves, so the steps need a limit on the KL divergence…" is the commission's
  one-idea sentence, reworded with its clause order intact. The point is the lesson's own, so I
  rewrote it around the lesson's mechanism: the new policy changes which states it visits.
- Two climb sentences went because they piled up numbers: the step-3 comparison and the step-8
  gradient pair. The template says a paragraph needs one number. The figure shows both.
- The p = 0.803 tie-back to the small case went as a whole result, to bring the prose back under
  the length line.
- The second TRPO theory sentence went, for scope (see above).

What I lifted:
- Two steps now say what they are for before taking them. "To judge p′'s moves with the batch…"
  replaces "Now average…". The ratio appositive became its own sentence.
- The climb section never said why a b shared by every step still leaves the surrogate's value a
  predicted gain. I added one sentence from the page's own math: the ratios in each cell average to
  1, so a constant b shifts the surrogate equally at every θ.
- Problem 1's answer leaned on "whose proof covers a stochastic policy too". The linked lesson
  proved the theorem only for a deterministic π′. The answer now argues from this lesson's own
  identity, since visits are never negative. It also says what the argument proves: no policy on
  the way returns less than the uniform one. "Never falls" claimed more than that.
- The kl-limit opener's "The gap" became "The surrogate's error", so the section opens without a
  backward reference. The Ilyas sentence was one tangled clause. It is now two sentences, with the
  citation on the sentence it supports.

The draft was already close to the voice guide. It is plain, it states each step's purpose, and it
avoids flourishes. Nothing in it borrows from the quoted passages.

## The experience

I read the page rendered by `nb preview` and captured with Playwright at 390 px and 1200 px in
light and dark. There is no horizontal scroll at phone width and no console errors. Both figures
and all eight equation blocks read cleanly in both themes. Fig. 1 is the mechanism drawn: gains per
visit over the cells, paired visit bars and the two sums. It carries the lesson's first idea faster
than the paragraph does. Fig. 2's two panels show the prediction leaving the truth near the start
and over the whole climb. Its captions state facts and the prose interprets them. I added no
component and cut none.

The piece moves its weight well. The small case comes first, then the derivation, then one run,
then the limit. It ends on the KL section and its problems rather than on a code section, which
breaks the recent closing order. The derivation section is the longest at 663 words. Each of its
lines is a step the commission asked for.

Prose, counted on the rendered page, comes to 2,192 words. The count covers both cards, body
paragraphs, captions, equation legends, the details summary text, and both problems with their
answers. It leaves out headings, title, dek, equations, code, output, SVG text, the reading bands
and sources, and counts only tokens with a letter or digit. The writer's draft came to 2,195 by the
same method. My additions and cuts roughly balance, and the cut of the p = 0.803 result keeps the
page just under the 2,200 line.

Beyond the sources: they state the surrogate, its first-order match and worst-case bounds. None
measures, on a case where the truth can be computed, where one batch's prediction goes wrong. This
page splits the error into exact per-cell visit changes (+2.4 against −3.0). It then measures the
KLs at which the prediction doubles the truth (0.013) and promises a gain for a worse policy
(0.062). That matches the handoff's original-work sentence. The headline, as the page's largest
claim, is what the derivation establishes.

## Edits

- Headline, `<title>` and nb-meta title: "Several steps" became "Several gradient steps", since "steps" alone reads as environment steps.
- Dek, in nb-meta and on the page: rewritten without numbers to carry the error mechanism and the KL limit.
- Why card: "is an average over the policy that played them" became "averages over the current policy's own episodes".
- Why card: the commission-shaped drift sentence was rewritten as two sentences about the changed state visits.
- Orientation ¶1: the ratio appositive became "These factors are the per-move importance-sampling ratios" (link kept).
- Orientation ¶2: "Now average…" became "To judge p′'s moves with the batch, average…".
- Surrogate ¶2: the telescoping sentence's direction was corrected, and "That holds whichever policy chose A_t" was added.
- Climb ¶1: added the sentence on why a shared b shifts the surrogate by a constant, and joined the two baseline sentences.
- Climb ¶2: the Ilyas sentence was split in two, with the citation moved to the sentence it supports.
- Climb ¶3: cut the step-8 gradient pair and said the gradients point opposite ways once p passes 0.586.
- Climb ¶4: cut the step-3 sentence and the p = 0.803 sentence, and rounded "0.0133" to "0.013".
- Climb, last ¶: the cross-start range became a conclusion without its numbers ("falls short … by a fifth or more").
- KL limit ¶1: "The gap" became "The surrogate's error".
- KL limit ¶2: the TRPO δ sentence now reads "a hyperparameter, in all its experiments", and "each step" became "each update".
- KL limit ¶3: cut "Its coefficient is so large that TRPO limits the KL instead" and its citation (TRPO §4 and §6), and dropped "either".
- Problem 1 answer: now argues from the state-by-state identity and says the return never drops below the uniform policy's.
- Takeaway: the error sentence was restructured, and "A KL limit of 0.01…" became "From that start, a KL limit of 0.01 kept nearly all the available gain."
- Go deeper, Ilyas row: narrowed to "where a surrogate estimated from a small batch stops tracking the return on a deep RL task".
- Ran `nb stamp`: words 4227, 18 minutes, 4 sources, date 2026-12-11.

## Decision

approve. The argument is right and fully checked, and every remaining fault was fixable by editing,
so the page is ready for the reader check.
