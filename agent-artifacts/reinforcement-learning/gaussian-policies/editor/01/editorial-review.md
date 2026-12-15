# Editorial review: reinforcement-learning/gaussian-policies (editor/01)

## Correct

Thesis, read from the draft alone: a Gaussian policy's score has a closed form for the
mean's weights and for λ = ln σ. Taking that score at the torque the policy drew gives an
unbiased estimate of the gradient of the return Pendulum-v1 delivers with its clip.
Taking it at the clipped torque does not. Four claims sit under it.

1. **The score.** The derivation checks line by line. ln π = −λ − ½ ln 2π − ½(a − μ)²e^(−2λ).
   Differentiating the last term in μ gives (a − μ)e^(−2λ) = (a − μ)/σ², and the chain rule
   through μ = wᵀx multiplies it by x. In λ the first term gives −1 and the last gives
   (a − μ)²e^(−2λ). With a = μ + σε the parts are ε/σ and ε² − 1, both mean zero, and
   ∂/∂σ = (ε² − 1)/σ. `score()` in gaussian.py computes exactly these. Williams p. 238
   prints eq. (12) and the σ line after it, and the page's ∂/∂λ = σ∂/∂σ conversion is
   right. Sutton and Barto print 13.19 on p. 335 and 13.20 and Exercise 13.4 on p. 336
   (PDF pp. 357–358). Held.
2. **The clip drops out.** Pr(τ | θ) factors into π at the drawn torque times
   p(·| S, clip(A)). Only the π factors hold θ, so ∇ ln Pr(τ) is the sum of drawn-torque
   scores, and the objective is stated on the page as the 200-step return of the clipping
   pendulum. Gymnasium 1.4.0's step() clips at line 134 and computes the cost (136) and
   the velocity (138) from the clipped u. I fetched the tag through git and confirmed the
   line numbers. The course's TorqueCost wrapper also charges the clipped torque.
   Fujita and Maeda p. 1598: eq. (1) is called unbiased, and eqs. (4)–(6) state the
   clipping condition. Held.
3. **Chou et al., in their terms.** I read §3.1–3.2 and Figure 2 in the PMLR PDF. The quote
   is word for word from p. 837, and so is the bias integral. Their condition reads
   "supp(π) ⊂ A or as h → ∞ ... Otherwise, there is a bias". The caption's "vanishes only
   when the policy puts no probability outside [−h, h]" is a fair compression. Figure 2
   labels the padded flat value "over estimated reward" against a reward curve continuing
   past −h. The text calls the out-of-bound region "previously undefined" and the padding
   "artificially higher rewards outside the bounds". "Even more biased" and "no longer
   integrates to 0" are on p. 838. The page states their view and quotes them before
   showing that every bracket is zero when Q(s, a) = Q(s, −2) below −2. Fair, and it
   matches the orchestrator's decision. Held.
4. **The run evidence.** I reran all three listings exactly as printed, from a fresh
   folder with pendulum.py extracted from action-discretization's printed listing. The
   printed pendulum.py, gaussian.py, check.py and learn.py are byte-identical to code/.
   gaussian.py, check.py, learn.py and learn.py --cost 0.001 print output identical to
   the page. check.py took 79 s on four cores, so the details note now says about 80 s.
   Every number in the prose, the captions, the problems and the three SVGs traces to
   that output. I checked each Fig. 3 band vertex and both predicted curves against the
   y scale. The Fig. 1 and 2 values match gaussian.py. Problem arithmetic checks out:
   4.85² − 1 = 22.5, 3/(4·323.5·3e-5) = 77, and 3/(4·3e-5) = 25,000.
   - Seed checks rerun: check_other_seeds.py reproduces the handoff, with the drawn rows
     within 1.8 s.e. and clipped λ at −8,798 and −15,365, so the smallest miss factor is
     27 and the dek's and the page's "more than 25" holds. learn_other_seeds.py with and
     without --cost 0.001 reproduces the gaps (worst 0.028 from 200 updates on; σ 0.92
     to 1.04 at cost 0.001). curvature_vs_sigma.py: clipped c is 323.5, 323.5, 321.9,
     299.5 and 255.3 at σ = 0.1 to 1.0, and unclipped c is 326.5 throughout.
   - Removal test rerun (--cost 0.001): c = 1.0, and σ stays between 0.93 and 1.03.
     Held.
   - One generalization from the other seeds: seeds 5–9 end with w2 between −4.09 and
     −3.47, so "both weights stay within 0.2" is true only of the printed run. The point
     the sentence supports ("learned to explore less and little else") survives, because
     the return gain matches the σ shrinkage alone: −9.7 − 323.5·0.22² is about −25,
     against −28.6. I left the printed figure.

One break, in the derivation of claim 4 rather than its numbers. The page fits
J(0) − cσ² with c = 323.5 and derives ∂J/∂λ = −2cσ². At σ = 1 that predicts −647, but
the check on the same page measures −322. The draft said only that J "runs a little
flatter near σ = 1", so a reader who did the multiplication would find the two sections
disagreeing. curvature_vs_sigma.py shows the flattening comes from the clip. I dropped
"a little" and wrote the comparison into the Fig. 3 paragraph, where it now explains the
early lag with numbers already on the page. This narrows the claim to what the record
supports. It does not add a fact.

Labels in the headline, dek and headings: Pendulum-v1, the ±2 bound, −2 and −4.5, the
score formulas, "more than 25-fold" (28.5× and 48.7× in the printed rows, 27× at worst in
the other seeds), and 1/√(1 + 4cαk) all match their owners.

Citations as printed:
- Springer, both PMLR pages, the Gymnasium docs page and the S&B PDF (#page=357/358)
  return 200 and land on the source.
- The GitHub blob pages return 403 from this sandbox's proxy. I confirmed through git that
  tags v2.9.2 and v1.4.0 exist with those paths. Every cited line range is correct:
  policies.py 457 and 656, distributions.py 140–153, on_policy_algorithm.py 206–218 and
  247–254, pendulum.py 134–138.
- The MIT Press href returns an Akamai 403 to this sandbox. It is the course's standard
  S&B address, used in ten earlier lessons, and the cited-passage links open the PDF.
- The Gymnasium docs contain no "clip", which supports the documentation sentence.

data-nb-kind: all nine sources are primary. Each is the code, documentation or paper that
owns the claim it is cited for, and the page claims no independent corroboration, so
there is nothing to downgrade.

Proof warnings confirmed. The three W-SENTENCE-DENSITY warnings are the TeX sources of
the density, the score and Chou's integral; I reproduced them through the proof's own
parser and no prose sentence trips. The two W-CITE-DENSITY warnings fall on finite-difference
and sigma-shrinks. Both sections now consist only of the lesson's own derivation and runs,
which the series prompt exempts. The second warning is new because I cut the Williams
§8.2 citation (see below).

## Reads well

Cut because the sentence came from the briefing:
- "Every policy in the course so far has chosen from a finite list of actions, through a
  softmax" is commission.md's "Every policy so far chose among a finite set of actions
  with a softmax", taken whole. The point belongs to the article, so I rewrote it into
  the next sentence ("instead of picking from a list with a softmax").
- "Soft actor-critic, later in stage 5" uses the curriculum's internal stage number,
  which readers never see. It now reads "later in the course".

Cut because they repeated something or said nothing:
- "That lesson's agent picked from a few torque levels" repeats the Why card and
  describes an earlier lesson, which the identity rules out.
- "as the source said" pointed at nothing in particular.
- "Their reference is a system whose reward keeps changing past the bound" restated the
  sentence before it and the Figure 2 sentence.
- The positivity sentence and Williams's note 2 restated the section's first sentence,
  where Sutton and Barto's exponential already keeps σ positive.
- Williams's per-sample rule (§8.2) repeated what Fig. 2 and the λ legend already show,
  namely negative within one σ and positive beyond it. §8.2 stays in Go deeper.

Fixed for accuracy or clarity:
- The Why card said "REINFORCE climbs the gradient of the log-density". REINFORCE climbs
  the return's gradient and needs the log-density's gradient to estimate it, so I
  rewrote the sentence.
- "drop out of ln Pr(τ)" in the takeaway and the Background band now reads ∇ ln Pr(τ),
  because only the gradient loses the dynamics.
- "Its step()" could be read as the documentation's step(), so it is now "The
  environment's step()".
- "Scoring the clipped torque breaks the product" was figurative. It now says what is
  true: no factor of Pr(τ | θ) is a density at the clipped torque.
- An undefined C in "C(μ² + σ²)" is now the stated 1.0·u².
- "the gains" was a third name for w, after "the mean's weights" and "w", so I made it
  consistent.
- "leaves both drawn-torque rows on the finite difference" is now a plain statement.

Cut for length:
- The squashing pointer. The commission allowed it but did not require it, and the
  section now ends on the point where Chou and the lesson agree.
- The beyond-±2 percentages in the Fig. 3 paragraph, because that paragraph carried five
  numbers.

Headline kept. "Drops out" is the course's own term from the REINFORCE lesson, the claim
is true of the estimate the page recommends, and it carries no ", and" join.

Dek rewritten. The old dek closed on "matches a finite difference only when a is the
drawn torque", which was the check section's heading almost word for word and the
headline's implication. The new dek keeps the score formulas and gives the one figure
the headline leaves out: the clipped torque inflates the log σ estimate more than 25-fold.
It does not open with an "On <env>," frame or a participial frame.

The headings vary as the notes asked. Two name a step of the derivation in its own nouns,
and three are sentences with a result. The Why card no longer opens or closes on a recent
formula. None of the four phrases on the avoid list appears.

Where the draft ran flat: very little. The voice matches the guide. Each derivation step
is introduced with what it is for, and the worked case returns at each stage. The closing
line, "The agent has learned to explore less and little else", passes the placeholder
test and states a finding the record supports.

## The experience

At desktop and phone width, in light and dark themes, the three SVGs render with no
overlap and no arrow falling short. There is no horizontal scroll at 390 px and no
console errors. The one crowded spot is Fig. 2's "μ ± σ" label, which shares a baseline
with the −4 and −2 ticks. It stays legible because it is coloured, so I left it. The
equations render and their legends line up.

Each chart matches the printed output it plots, and none implies more than it plots.
Fig. 3 joins the five-seed band linearly between printed counts, which the caption says.
The captions stay factual, and the interpretation is in the prose.

Prose count on the rendered page: 2,313 words, excluding headings, math legends and
details summaries (the writer's convention); 2,384 with the math legends. The draft had
2,409 by the same count. Everything left is commissioned: the derivation, the clip
argument with Chou in his own words, one check, the σ result with its removal test, and
the two problems the series requires. The remaining candidates are the SB3 σ = 1 sentence
and the documentation sentence. Each holds the only use of a source and a practical
point, and cutting both would save 32 words, so I kept them. The page is about 5% over
the identity's 2,200, and I judge that within "about".

The weight sits in the right places. The orientation reaches the two candidate torques in
three paragraphs, and the clip argument is the longest section. Adding the −647/−322
comparison makes the σ section answer the question the check section raises.

What the piece gives beyond its sources: it places Pendulum-v1's clip inside the
REINFORCE lesson's factorization of an episode's probability. That turns the Chou versus
Fujita and Maeda disagreement into a question of which objective is being
differentiated. It then shows the answer numerically on the pendulum, with a
common-random-number finite difference, and predicts σ's decay from the return's measured
curvature. That matches the handoff's original-work sentence. The headline, as the
piece's largest claim, holds.

## Edits

- Why card: rewrote the opening around the commission-lifted sentence; corrected
  "REINFORCE climbs the gradient of the log-density"; changed "later in stage 5" to
  "later in the course".
- Dek, both the dekline and nb-meta: replaced with "The policy's score is (a − μ)/σ² for
  the mean and (a − μ)²/σ² − 1 for log σ, and taking it at the clipped torque instead of
  the drawn one inflates REINFORCE's estimate for log σ more than 25-fold."
- Background band 01: "drop out of ln Pr(τ)" became "drop out of ∇ ln Pr(τ)".
- Orientation: cut "That lesson's agent picked from a few torque levels."
- Orientation: "Its step() clips" became "The environment's step() clips".
- Score: cut "A step in λ also multiplies σ by a positive factor, so no step can make σ
  negative." and "Williams proposed ln σ as the parameter to keep σ positive." along with
  its s6 citation.
- Score: cut "as the source said".
- Clip: "Scoring the clipped torque breaks the product." became "No factor in Pr(τ | θ)
  is a density at the clipped torque."
- Clip: cut "Their reference is a system whose reward keeps changing past the bound."
- Clip: cut the squashing-pointer paragraph.
- Check: "and leaves both drawn-torque rows on the finite difference" became ", while
  the drawn-torque estimate stays on the finite difference".
- Check details note: "about a minute" became "about 80 seconds", as measured.
- σ section: cut the Williams §8.2 per-sample sentence and its s6 citation.
- σ section: "runs a little flatter near σ = 1" became "runs flatter near σ = 1".
- σ section: "An unclipped torque costs C(μ² + σ²)" became "At 1.0·u², an unclipped
  torque costs μ² + σ²".
- σ section: "the gains spend more torque" became "the mean then spends more torque".
- σ section, Fig. 3 paragraph: added "because J is flatter near σ = 1. There the
  quadratic's ∂J/∂λ = −2c = −647 is twice the −322 that the check measured."
- σ section, Fig. 3 paragraph: cut "the share of torques beyond ±2 falls from 12.3% to
  0.8% and"; "the gains stay" became "both weights stay".
- Takeaway: ∇ ln Pr(τ); "it matched" became "that estimate matched"; the last sentence
  became "The λ part's average measures how the return curves around μ, and on the
  dearer pendulum that curvature shrank σ as 1/√(1 + 4cαk)."
- Go deeper 04: "§3 and Lemma 3.1" became "§3.1 and Lemmas 3.1–3.3", since the variance
  result is Lemma 3.2.
- Sources: removed note 2 and Appendix A from the s6 locator, and §5 from the s7 locator,
  because the page no longer uses them.
- Reran nb stamp: words 4,665, reading time 20 minutes, sources 9. The code, outputs and
  figures are unchanged.

Final proof: BLOCK: 0, WARN: 5 (3 W-SENTENCE-DENSITY on TeX, 2 W-CITE-DENSITY on run-only
sections), verdict PUBLISHABLE.

## Decision

approve. The argument, the derivation and every number hold against the sources and
fresh reruns, and the direct edits above resolve everything that needed changing.
