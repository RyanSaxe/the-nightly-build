# Editorial review: reinforcement-learning/the-surrogate-objective (editor/02)

## Correct

The handoff's main idea: steps on one batch climb a surrogate that ratio-weights actions but keeps
the old policy's state visits, so it matches the policy gradient there and drifts as KL grows. The
reader's restatement covers every part of it. It has the ratio on each logged action alone, the old
visits, value and gradient equal to J's at θ_old, the error as change in visits times gain per
visit, growth with the square of the move, and a cap on the average KL. It adds nothing the page
doesn't say. The comparison asks for no change to the central explanation.

**Place 1 was a real error in the stated reasoning.** The code was right and the sentence explaining
it was wrong. The page said a shared b "shifts the surrogate equally at every θ" and that the
batch's average G_t "makes that shift 0". The reader is right that b's own term is −b times the
expected steps per episode, which is zero only when b is. The correct account goes like this. Given
S_t = s and A_t = a, G_t averages to q_old(s, a), so G_t − b averages to
A_old(s, a) + v_old(s) − b. The extra term doesn't depend on the action, and a cell's ratios
average to 1 under π_old, so cell s adds the constant d_old(s)(v_old(s) − b) at every θ. The
gradient is untouched. The constants sum to zero exactly when b is the visit-weighted average of
v_old, and the average of G_t over all the batch's steps estimates that value. The surrogate is
therefore off by a constant in each cell and exact in total, at every θ, which answers the reader's
"per step or only in total". I checked this with throwaway code. With v_old = (−12, −10, −6) and
d_old = (6, 4, 2), the weighted average is −10.33. The per-cell constants are −10, +1.33 and +8.67,
and they sum to 0. A surrogate built from q_old − b reproduces L's 0, 0.8 and 2.4 at p′ = 0.5, 0.6
and 0.8. The seed-0 batch's mean G_t is −10.32 over its 1,200,544 steps. The climb paragraph now
gives this account. In the surrogate section, Â_t is "an estimate of A_old from the batch" in
general, and the climb paragraph shows how a b shared by every cell departs from that.

**Place 2 was a gap, not an error.** The printed gradients are θ_R components, and
dp/dθ_R = p(1 − p). 8 × 0.25 = 2.00. At step 18, 1.82 / (0.671 × 0.329) = 8.24, and at step 60,
0.96 / (0.865 × 0.135) = 8.22. The batch surrogate's slope in p stays at 2.06 / 0.25 = 8.24, and
its θ_R gradient shrinks with p(1 − p). The climb paragraph now gives the conversion where the
numbers first meet and explains why the gradient of a straight line in p falls.

**Place 5 was a gap.** The policy-gradient lesson derived ∇J = E[Σ_t G_t ∇ ln π(A_t | S_t)] and
gave the per-state theorem only one sentence. The gradient-match caption now gets the middle line
from that expectation, grouped by state. It uses only that G_t averages to q_old and that
π ∇ ln π = ∇π. Background row 01 now names what that lesson taught.

Other checks this round:
- The TRPO theory sentence (place 4) now states the bound and its range. I reopened TRPO v5,
  pp. 2–3. The setting gives γ ∈ (0, 1), and Theorem 1 and the max-KL bound follow from it.
- The new clip clause rests on PPO §4: "we found that the KL penalty performed worse than the
  clipped surrogate objective, however, we've included it here because it's an important
  baseline." I reopened PPO v2, p. 4. The locator went from "§4, p. 4, and Table 1, p. 6" to
  "§4, p. 4", since nothing on the page uses Table 1 now.
- I touched no listing. The printed `surrogate.py` and `one_batch.py` are byte-identical to the
  writer's copies. `uv run one_batch.py` reproduces the printed output exactly.
- `nb check --check-links` passes. The new internal links reuse anchors the page already used.

No number, title, date, quotation or cited purpose changed. I made no narrowing this round.

## Reads well

For each place I first asked whether the passage could go.

1. Baseline in `collect`: kept and corrected (see Correct). Without it the reader can't tell why the
   code's surrogate value is a predicted gain.
2. Slope 8 against the gradients 2.00, 2.06 and 1.82: kept and explained in the climb paragraph.
3. "1.2 million steps" before the batch size: the clause now reads "one of the batch's 1.2 million
   steps", which needs only the count. The corrected argument no longer uses the 12 steps per
   episode.
4. TRPO's γ sentence: rewritten as one claim. TRPO proves J ≥ L minus a max-KL penalty, only for
   γ < 1, so the bound doesn't cover the corridor. The γ^t point moved to the caption of TRPO's
   equation 3, which already names the discounted visitation. It now says that visitation counts a
   visit at step t as γ^t of a visit, the factor the policy-gradient lesson noted, with that link.
   The commission's one sentence is now two pieces in two places. Both facts and the link remain.
5. Per-state theorem: explained in the caption (see Correct).
6. "Without r_t…" and the PPO "destructively large policy updates" quote: cut. The reader marked
   them skippable and nothing else uses them. The reason for the ratio stays in the orientation and
   in "The weight converts the batch's action frequencies". The infinite-variance sentence on
   reweighting states went too, also marked skippable. The d_θ sentence now says only that the
   batch's state counts estimate d_old.
7. L^CPI: cut. The caption names PPO's equation 6.
8. "The small case" and the visit counts: `one_batch.py` now "prints Fig. 1's numbers". Fig. 1's
   caption says the script gets advantages and visits from linear systems, like the cell values. I
   drafted a sentence deriving the visit counts and cut it for length, since the main idea doesn't
   need it.
9. "The two gradients" and "the exact surrogate": the text now says "the surrogate's gradient" and
   "J's". The phrase "exact surrogate" no longer appears on the page.

Results reported without saying what they mean:
- The cross-start sentence: cut. The reader marked it skippable and couldn't square it with
  δ = 0.01.
- Fig. 2 panel B: one sentence now says what it shows, with no new numbers.
- TRPO's δ = 0.01: one sentence says the corridor tests the value from one start, which doesn't
  show that it suits other tasks.
- PPO "did worse than clipping": cut. The clause now only names clipping as PPO's main method and
  the next topic. The Go deeper row still points to Table 1.
- Fig. 1's −5.4: the caption adds that cell 1's extra visits give −4.05 of it. That ties the gap
  back to the orientation's account of cell 1.

Also cut: the TRPO equation-number sentences in the captions of the identity and its state-by-state
form. The reader marked these skippable, and the prose citation before them already names
equations 1 and 2. I kept the references to equations 3, 14 and 4, which carry the γ^t note, PPO's
first mention and the citation for the match.

I ran the placeholder test on every new sentence. None leans on the briefing or on the voice
guide's passages. The new section edges are the panel-B sentence in the climb section and the
δ-scope sentence in the KL section. Each states something checkable. The headline, dek, headings
and bookend cards are unchanged, so the recent-record comparison from editor/01 stands.

## The experience

I built the page with `nb preview` and captured it with Playwright at 390 px and 1200 px in light
and dark. There is no horizontal scroll and no console error. The edited captions, with their
subscripts and the γ^t superscript, render cleanly in both themes. The figures are unchanged.

Prose comes to 2,234 words on the rendered page, counted by editor/01's rules with collapsed
sections open. Editor/01 counted 2,192, so the page grew by 42 words and sits 34 over the 2,200
line. The fixes for places 1, 2 and 5 add explanation the main idea needs. To offset them I took
every reader-marked cut that removes no commissioned material. The one large skippable cut left is
the penalty paragraph with Problem 2, about 235 words. I kept it because the commission places the
KL penalty in this lesson and names PPO as a source for it. That is the cut to make if the page has
to finish under 2,200, and it would need a replacement problem.

Beyond the sources, the page still splits the error into exact per-cell visit changes (+2.4
predicted against −3.0 true). It also still measures the KLs at which one batch's prediction
doubles the truth (0.013) and promises a gain for a worse policy (0.062). That matches the
handoff's original-work sentence. The headline, the page's largest claim, is what the derivation
establishes.

## Edits

- Background row 01: "the per-state policy gradient theorem" became "the policy gradient as an average over the policy's own episodes".
- Fig. 1 caption: "From the output of `one_batch.py` below" became "`one_batch.py` below gets the advantages and the visits from linear systems, like the cell values, and prints them".
- Identity caption: cut "TRPO's equation 1 is the discounted version" and its citation.
- State-by-state caption: cut "TRPO's equation 2 is the discounted version" and its citation.
- Surrogate, d_old paragraph: "so it can't supply d_θ" became "so their counts estimate d_old".
- Equation 3 caption: added that TRPO's discounted visitation counts a visit at step t as γ^t of a visit, with a link to the policy-gradient lesson.
- Batch-form caption: "the L^CPI of proximal policy optimization" became "equation 6 of proximal policy optimization".
- Gradient-match caption: rewritten to get the middle line from E[Σ_t G_t ∇ ln π(A_t | S_t)], grouped by state.
- J − L caption: added "Cell 1's extra visits give −4.05 of it."
- Surrogate, last paragraph: "the batch's estimate of A_old" became "an estimate of A_old from the batch". Cut the infinite-variance sentence on converting states, the sentence on climbing without r_t, and the PPO quote with its citation.
- Climb paragraph 1: rewrote the baseline reasoning around the per-cell constant and the visit-weighted average of v_old. "Its share of 1.2 million steps" became "one of the batch's 1.2 million steps", with the baselines link. Split one 42-word sentence (W-SENTENCE-DENSITY). Cut ", which is the same in every cell" after the KL formula, since the D̄ caption says it.
- Climb paragraph 2: "prints the small case" became "prints Fig. 1's numbers". The Ilyas sentence and the batch-size sentence became one sentence, with the citation kept.
- Climb paragraph 3: rewritten. It gives the θ_R components, dp/dθ_R = p(1 − p) and 8 × 0.25 = 2.00, the batch surrogate as 3% steeper than L, and J's gradient turning negative past 0.586.
- Climb paragraph 4: added the panel-B sentence.
- Climb: cut the cross-start paragraph.
- KL limit paragraph 2: added "The corridor tests that value from one start, which doesn't show that it suits other tasks."
- KL limit paragraph 3: rewrote the TRPO theory sentence. "It found this did worse than clipping r_t" became "PPO's main method limits the steps by clipping r_t instead", with the locator now §4, p. 4.
- Ran `nb stamp`: words 4311, 19 minutes, 4 sources, date 2026-12-11. Proof: BLOCK 0, WARN 1 (W-CITE-DENSITY on orientation, left on purpose as in round 01).

## Decision

approve. The reader's restatement matches the main idea. The one error, in the baseline reasoning,
is corrected and checked. Every other place is cut or explained, and nothing left needs a different
argument. These changes did not rewrite the central explanation or any whole section. The largest
are the rewritten baseline paragraph and the rewritten gradient paragraph in the climb section, one
paragraph each. The baseline paragraph is new reasoning that no reader has seen.
