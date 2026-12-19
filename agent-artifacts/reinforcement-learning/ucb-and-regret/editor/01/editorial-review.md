# Editorial review: reinforcement-learning/ucb-and-regret (editor/01)

## Correct

Thesis, from the draft alone: regret is each bad arm's gap times its expected
pull count, so exploration rules differ only in how fast they let bad arms'
counts grow. A fixed ε grows them in proportion to T, and UCB1's Hoeffding bonus
holds each to at most 8 ln T / Δ² + 1 + π²/3 expected pulls. Claims under it:

1. The decomposition R_T = Σ Δ_a E[N_T(a)], exact in every run for the
   pseudo-regret the code scores. Held. Lattimore and Szepesvári Lemma 4.5
   (§4.5) and Auer et al. eq. (5), p. 241, both reopened. The pseudo-regret
   name is L&S §4.8 note 4, as cited.
2. Under a fixed ε, E[N_T(a)] ≥ ε(T − K)/K and the regret per pull tends to
   (ε/K) Σ Δ_a = 0.0225. Held. L&S Exercise 6.7(a) reopened. The runs give
   0.0225 on seeds 0, 1 and 2.
3. The Hoeffding width √(2 ln t / s) at failure probability t⁻⁴, and the pull
   count bound. I checked the proof line by line against Auer et al.
   pp. 242–243. The page indexes the choice as A_{t+1} with ln t, t being the
   pulls already made. That matches bandit.py and avoids the t − 1 to t
   re-indexing in Auer's eq. (6). It keeps t ≤ T until event (c) is ruled out,
   which the researcher's note on step (6) asked for. The chain under "if all
   three fail" is right in each inequality. The event (c) algebra gives exactly
   Δ_i at s_i = 8 ln T / Δ_i². The union over at most t² pairs gives 2t⁻², and
   Σ 2/t² = π²/3 with ⌈x⌉ ≤ x + 1 gives the last line. Theorem 1 as printed
   matches p. 237. Problem 1's answer (16 ln T / Δ² + 1 + 2ζ(6), with
   2ζ(6) ≈ 2.03) and Problem 2's (0.8775 and 0.0225) are correct.
4. UCB1's counts stay under the bound and reach about 2 ln T / Δ² by 10⁶
   pulls, and the closest arm carries 64% of its regret. Held. Seeds 1 and 2
   gave pulls·Δ²/ln T of 1.78–1.79, 1.92–1.94 and 1.95–1.96, and shares of
   0.63, 0.23 and 0.14. The measured shares sit close to the bound's 1/Δ
   proportions (65%, 22%, 13%), which the page's last sentence on Fig. 5
   claims.

Reruns. I extracted bandit.py and regret.py from the HTML into a clean folder.
They are byte-identical to code/, and `uv run regret.py` printed output
identical to the page's block in 1 min 43 s. Seeds 1 and 2 reproduce every
figure the handoff lists for them. I checked the SVG coordinates of Figs. 2–5
against the printed output, at every bar, tick and decade point. The decade
points in code/figures/series.json match the printed output, because the
series reuses seed 0 and the checkpoints don't touch the random stream.

Breaks, and the fixes:

- Fig. 3's claim that run 0's upper bounds are "within 0.001" at 10⁶ pulls
  came from the rounded printed values. I reran UCB1 on seed 0 unrounded and
  got a spread of 0.0013. The prose now says the bounds all round to 0.904 or
  0.905, and the panel's aria-label says within 0.002. At 1,000 pulls the
  exact spread is 0.0058, so "within 0.006" stands. The handoff's seed check
  for this number reads the same rounded values.
- "The fixed ε's regret runs along a line of slope 1" holds only from 10⁴ on,
  since regret rises 4.9-fold from 100 to 1,000 pulls. I narrowed it to "from
  10,000 pulls on".
- Fig. 4 shows UCB1 with the larger regret until a few thousand pulls, and the
  prose never said so. I added one sentence from the printed output: 61
  against 34 at 1,000 pulls, and the smaller by 10,000. All three seeds agree.
- The c = 0 sentence said the greedy rule "puts most of its pulls on a bad
  arm" in a quarter of runs. The printed measure is runs with under half their
  pulls on arm 0. The sentence now uses the printed measure.
- Auer et al.'s "performs almost always best" (p. 247) continues with the
  exceptions: bandits with several suboptimal arms whose means differ a lot,
  because ε_n-greedy explores uniformly. That describes this lesson's bandit,
  so I added it as a clause in the same sentence. I narrowed the locator to
  Section 4.1, where the passage sits.
- Go deeper row 05 said Bubeck and Cesa-Bianchi's Theorem 2.1 "proves the same
  bound". At UCB1's bonus (α = 4) their eq. (2.4) gives 8 ln n / Δ + 2 per
  arm, which has the same leading term and a different constant (evidence
  record, source 4). The row also said §2.4.1 extends the result "to bonuses
  smaller than UCB1's". Theorem 2.1 already covers α between 2 and 4, so it
  already includes smaller bonuses. §2.4.1 lowers the requirement to α > 1. I
  rewrote the row to say both.
- The legend for events (a) and (b) said "below" and "more than" where the
  events are ≤ and ≥. Fixed.

Labels. The headline, dek and five headings agree with the derivation and the
output. "After 8 ln T / Δ² pulls" matches ℓ = ⌈8 ln T / Δ_i²⌉.

Hrefs. The Auer et al. PDF, the Lattimore and Szepesvári PDF and the arXiv
page for Bubeck and Cesa-Bianchi return 200 and land on the documents. The
Sutton and Barto link with #page=57 opens printed p. 35, §2.7. Source 1's MIT
Press address returns 403 to curl and to headless Chromium from this session
(an Akamai block), so I could not confirm where it lands. I tried pointing
source 1 at the authors' PDF that was actually read. The proof requires https,
and https://incompleteideas.net presents a self-signed certificate from here.
So I restored the MIT Press address, which the course already uses in more
than a dozen citations. Its note already says where the text was read. This is
for the orchestrator to know about, not a change for the writer.

Kinds. All three sources are primary under the authorship-and-stake test.
Sutton and Barto own the single-state framing, eq. (2.10) and their judgment
on large state spaces. Lattimore and Szepesvári own their definitions, lemma,
exercise and Theorem 16.2. Auer et al. own UCB1 and Theorem 1. The page
attributes the Lai–Robbins history to Lattimore and Szepesvári ("trace to"),
which is the part they report as secondaries. The three sources have different
authors.

Writer's open question on the originators: the commission's decision answers
it, and the page follows it. Hoeffding and Lai and Robbins are named and cited
to the sources that were read, and neither is in the Sources list.

## Reads well

What went, and why:

- The takeaway's first sentence ended with the commission's clause "so an
  exploration rule is judged by how its pull counts grow" word for word. The
  regret section said the same thing in its own sentence ("So a rule is judged
  by how its pull counts of the bad arms grow"). The point is the lesson's
  main idea, so I rewrote both in the page's terms. The bandit fixes the gaps,
  so rules differ only in how fast their bad-arm counts grow, and a rule's
  regret grows as fast as those counts.
- The card's last sentence, "The next lesson carries count bonuses from arms
  to states", reworded the commission's "ready to carry to states". I
  rewrote it as "The next lesson puts the same kind of bonus on states".
- "UCB1 needs neither the gaps nor tuning" restated the commission's decision
  ("needing no gap knowledge or tuning"). It now points back to the sentence
  before it: "a bound on the gaps".
- No sentence failed the placeholder test, so nothing was deleted for saying
  nothing. I found no clause borrowed from the voice guide's passages.
- Against the recent record: the dek's two-clause build ("[mechanism], and
  [result]") is the build of the soft-actor-critic and gaussian-policies deks.
  I rebuilt it as one causal sentence, and the nb-meta dek matches. The
  headings, the opening and the close don't repeat recent forms. No heading is
  a question and the headline doesn't open with "Why".

What I lifted: I split the card's four-clause second sentence. I recast the
card's "Derive its bound …, and the gaps alone predict …" as what the reader
can do once the bound is derived. The body's first sentence had a dangling
"The environment", which is now "This lesson's environment". The Fig. 2 widths
are "nearly equal" (24,996 to 25,115). "In units of ln T / Δ_i² the bound's
leading term is 8 for every arm" replaces "all three arms share the bound's
leading term, 8". The takeaway's "Hoeffding's inequality fails" became "a
Hoeffding bound fails", which matches the body.

The draft is close to the guide's register throughout. Each derivation says
what it will give before it starts. The opening run shows the fixed ε's cost
before the regret section names it. I found no stretch flatter than the guide
describes.

## The experience

I looked at the rendered page at 390 px and 1280 px in light and dark, top to
bottom, and at every figure on its own. There is no horizontal page scroll,
and no label overlaps or misses its target. At 390 px the union-bound equation
overflowed its box by 11 px and hid "≤ 2t⁻²". I split it into two aligned
lines, and every equation now fits its box. Fig. 4's caption and the prose
called the panels left and right, but they stack on a phone. They are now the
first and second panels.

Word count, measured on the rendered page: 2,167 words of prose. That counts
the two cards, headings, captions, problems with their answers, and the
details summaries. It leaves out math, code, printed output, SVG text, the
reading bands and the Sources list. With the headline and dek it is 2,213. The
draft measured 2,109 the same way. The 58 added words are mostly the Fig. 4
crossover sentence and the Auer et al. exception. That stays under the
template's 2,200 line, and no whole idea fails the main-idea test, so nothing
was cut.

The five figures each carry one step. The gap-times-pulls rectangles of Figs.
2 and 5 show where the loss sits faster than any sentence could, and Fig. 3
shows the bonuses closing on the gaps. The page needs no table. The proof
section is the densest stretch, and every line in it is used. It ends on the
1/Δ point that the last section then checks, so the weight already falls where
the argument needs it.

What the page gives beyond its sources: it runs the decomposition and the full
UCB1 count proof on one bandit, draws both rules' regret as area, and checks
each derivation against a run. The run confirms the fixed-ε slope exactly. It
also shows UCB1's counts at about a quarter of the bound, with most of the
regret on the closest arm in the proportions the bound's 1/Δ terms predict.
The handoff's original-work sentence says the same. The headline, the page's
largest claim, holds as a derived bound with measured counts under it.

## Edits

- Dek (page and nb-meta): rebuilt as one causal sentence: each bad arm adds its gap per pull, and UCB1 pulls a bad arm on the order of ln T / Δ² times, so it loses most on the closest arm.
- Why this matters: split the second sentence in two.
- Why this matters: "Derive its bound …, and the gaps alone predict …" became "Once you have derived its bound …, the gaps alone tell you …".
- Why this matters: last sentence rewritten as "The next lesson puts the same kind of bonus on states."
- First section: "The environment" became "This lesson's environment".
- Regret section: "So a rule is judged by …" became "The bandit fixes the gaps, so rules differ only in how fast they let the bad arms' counts grow."
- Regret section: "The widths are equal" became "The widths are nearly equal".
- Bonus section: the 10⁶ upper bounds now "all round to 0.904 or 0.905" in place of "within 0.001"; Fig. 3 second panel aria-label says "within 0.002".
- Events legend: (a) "at or below its mean"; (b) "exceeds its mean by at least its bonus".
- Union-bound equation split over two aligned lines.
- Fig. 4 paragraph: slope 1 narrowed to "from 10,000 pulls on"; added "UCB1's regret is the larger at 1,000 pulls, 61 against 34, and the smaller by 10,000."
- Fig. 4 caption: "Left/Right" became "First panel/Second panel"; prose "right panel" became "second panel".
- c = 0 paragraph: "most of its pulls on a bad arm" became "fewer than half its pulls on arm 0".
- Bound paragraph: "all three arms share the bound's leading term, 8" became "the bound's leading term is 8 for every arm".
- Decaying-ε paragraph: added Auer et al.'s exception (several bad arms with widely different means, from uniform exploration); locator "Section 4.1, p. 247".
- Decaying-ε paragraph: "UCB1 needs neither the gaps nor tuning" became "UCB1 needs neither a bound on the gaps nor tuning."
- Takeaway: first sentence rewritten off the commission's wording; "Hoeffding's inequality fails" became "a Hoeffding bound fails … at most".
- Go deeper row 05 (Bubeck and Cesa-Bianchi): same leading term rather than the same bound; §2.4.1 described as extending past what Theorem 2.1's proof allows.

Proof after edits: BLOCK 0, WARN 0, PUBLISHABLE. The listings and printed
output are unchanged.

## Decision

approve. The argument and its evidence hold, every break was a wording or
precision fix I could make from the record and the reruns, and no change
remains for the writer.
