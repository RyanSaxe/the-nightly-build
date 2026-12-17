# Editorial review: reinforcement-learning/maximum-entropy-rl (editor/01)

## Correct

Thesis, from the draft alone: paying the agent α times its policy's entropy at
every step turns value iteration's max into α·log-sum-exp, and the optimal
policy picks each move with probability proportional to exp(Q_soft/α). Under
it sit three claims.

1. In one cell the Boltzmann policy maximizes expected value plus α·entropy,
   with worth α ln Z. The KL identity carries this, and soft policy improvement
   extends it to the soft Bellman equation. Held. I rederived the identity, the
   one-cell bounds, the improvement chain, and π*(up) = 1/(1 + e^(−1.009/0.5)) =
   0.883 at S. Route values −(1 − 0.9^n)/0.1 give −4.686 and −5.695, which
   match the output.
2. On the ring, soft value iteration's values equal the directly evaluated J of
   their Boltzmann policy. Boltzmann exploration (Boltzmann on Q*) scores lower
   in every cell. As α → 0 the answer returns to value iteration, except at the
   tie cell, which splits evenly. Held. The printed output gives
   max|V − J| ≤ 3.8e−12 and min(V − J_Boltz) > 0 at α = 0.3, 0.5 and 1, 12 of 12
   uniquely-best cells above 0.99, and 0.500/0.500 at the tie cell. The tie
   cell is diametrically opposite G on a 14-cell cycle where every cell has the
   same two moves and the same cost. Reflecting the ring maps the MDP onto
   itself, so that cell splits evenly at every α, and "splitting over paths and
   over moves agree there" is exact (orchestrator decision 3).
3. Past α = 1/ln 2 the agent beside G steps in with probability below one half,
   whatever γ is, and the KL-to-uniform flag removes the effect. Held. At
   α = 1/ln 2, V ≡ 0 is a fixed point because every legal Q is −1 and
   α ln 2 − 1 = 0, and γ multiplies only V = 0. Above it, iterating the
   monotone backup from 0 gives V ≥ T(0) = α ln 2 − 1 > 0 in every live cell,
   so turning back (−1 + γV) beats stepping in (−1). Below it the inequality
   reverses. My own run of the printed `soft_grid.py` with GAMMA set to 0.3,
   0.5, 0.9 and 0.99 gives V = 0 and P(step in) = 0.50000 exactly at 1/ln 2,
   all values negative 0.001 below it and all positive 0.001 above it. V rose
   strictly with α in every live cell over 80 values from 0.05 to 4. The
   writer's `variants.py` reproduced its saved output byte for byte: crossing
   between 1.44 and 1.45 at γ = 0.5, 0.9 and 0.99, the wall-bump ring crossing
   at 1/ln 4 (backing Problem 2), divergence at γ = 1 between α = 1.49 and 1.51
   (ρ = 1.9499), and "differ most at S".

The removal test is on the page (the `kl` flag, with its columns in
`goal_avoid.py`'s output). It holds: P(step in) stays above one half at every α
tested, 0.784 at α = 3.

Listings: I extracted all three listings from the article HTML into an empty
folder and ran `uv run soft_grid.py`, `uv run soft_check.py` and
`uv run goal_avoid.py`. Each reproduced its printed output byte for byte, before
my edits and again after them. The code blocks are unchanged. Figures against
output: the Fig. 2 peak coordinates match the printed points to the pixel. The
Fig. 3 and Fig. 4 labels (0.500/0.500, 0.544/0.456, 0.066, 0.784) match the
printed output.

Breaks, each fixed:
- Takeaway's last sentence, "every step pays, and the agent turns back from the
  goal". This overstates the derivation. At α = 3 the cell above G has
  P(step in) = 0.066, so αH ≈ 0.73, and its step still nets below zero. The
  derivation shows that every soft value is positive and that the agent beside
  the goal turns back more often than it steps in. I narrowed the sentence to
  that. This narrowing matches the page's own argument. It does not cover for
  thin reporting.
- "Each sweep shrinks the largest error by a factor of γ." Haarnoja App. A.2
  proves ‖TQ1 − TQ2‖ ≤ γ‖Q1 − Q2‖, which is "at least" a factor of γ. Fixed.
- Go deeper row 1 told readers that §2 holds Theorems 1 to 3. Theorem 3 (soft
  Q-iteration) is in §3.1 (arXiv v2, checked). The evidence record's Go deeper
  line has the same slip. Rewritten to "§2 and §3.1". I also replaced "leave
  §3.2 onward for the soft actor-critic lesson": §3.2 is soft Q-learning with
  sampled updates, not SAC.
- "the squeeze shows the soft backup approaching the hard one" used a term the
  page never defined. It now names the bounds on the log-sum-exp and gives the
  α → 0 limit to Haarnoja, which is what citation 2 supports.
- Fig. 3 (α = 1) aria-label said every cell shows a thinner arrow pointing away
  from the goal. The tie cell's two arrows are equal, and at S both arrows lead
  to G. Corrected.

Citations: every printed href returned 200 and landed on the source. That
covers the thesis PDF, the PMLR page, the ICML 2010 PDF, both arXiv abstracts,
and in Go deeper arXiv 1702.08165 and the AAAI 2008 PDF. I read past each
quoted passage in the PDFs. Thesis §6.2.2 has Theorem 6.8, Fig. 6.2 ("exponentiated
gap distance") and footnote 2 on p. 78. §9.1.3 has Remark 9.4 and Fig. 9.1 on
p. 116 and Theorem 9.5 on p. 117. Haarnoja §2.1 has the Boltzmann-exploration
contrast and the "high entropy in the future" wording, and the α → 0 sentence
follows Theorem 2. Levine §5.2, p. 14, says Boltzmann exploration "does not
optimize the maximum entropy objective". Ziebart, Bagnell and Dey §3.1.1 has the
softmax-to-max sentence after eq. 8. Yu et al. §5.1 has the five-node chain and
both quoted phrases. Each says what the page cites it for.

`data-nb-kind`: all five are primary, and each passes authorship and stake. The
evidence record calls Levine's §5 secondary for history of who did what. The page
cites §5.2 for Levine's own analytic statement about Boltzmann exploration, not
for history, so primary stands. Shared authors: Levine is a coauthor of
Haarnoja et al., and both are cited about Boltzmann exploration. The page
presents them only as statements by their authors. Its "the same contrast"
refers back to the lesson's own Q_soft-versus-Q* sentence, not to Levine. So the
page claims no independent corroboration. The two Ziebart documents are cited
for different results.

Labels in headline, dek and subheads: "1/ln 2", "six-move", "eight-move", "a
five-node chain" and the earlier lesson titles in the Background band all match
the output, the grid, Yu §5.1 and the published titles. The linked anchors
`#value-iteration` and `#orientation` exist. The reward-scale lesson does show
that a constant on every reward pays longer trips more and that the courier
never delivers. The finding-optimal-policies lesson has tied cells, as Problem 1
says.

The six WARNs are acceptable as they stand.
- W-SENTENCE-DENSITY ×4: I ran the proof's own sentence splitter. All four are
  TeX display equations (KL identity, fixed-policy backups, improvement chain,
  annotated soft Bellman equation), not prose. One Go deeper row I rewrote
  briefly raised a fifth. I split it, and the count is back to four.
- W-CITE-DENSITY on `orientation`: the section is the lesson's own grid, value
  iteration and printed run, which the series prompt exempts.
- W-PLACEHOLDER 'CELLS LIVE MOVES START': module constants in the import lines
  of `soft_check.py` and `goal_avoid.py`. They are code, and renaming them
  would change listings that run as printed.

## Reads well

Nothing in the body failed the placeholder test. The draft keeps its nouns
specific and puts the purpose before each step. I found no leaked commission
clause and no clause borrowed from the voice-guide exemplars.

- The why card and the dek both opened with the same 13 words ("On a ring with
  a six-move and an eight-move route to the goal"), read back to back. The card
  now says "On a ring grid with a short and a long route to the goal". The dek
  keeps the specific lengths.
- In the dek, "the soft-optimal agent" became "an agent paid for entropy". The
  first phrase uses a term the page defines only in the body, and the dek is
  read first.
- The second heading, "Paying for entropy in one cell", was a topic. It is now a
  step of the argument: "The best mix in one cell is the Boltzmann policy".
- In the soft-policy-improvement paragraph, one 40-word sentence carried the
  inequality, the theorem's hypothesis and the chain. It is now two sentences.
- "A courier paid for every move showed that..." read as if the courier showed
  it. It now puts the mechanism first, then links the earlier case: "Such an
  amount pays longer episodes more, which is why a courier paid for every move
  never delivers."
- "Table 1 stops at α = 1" became "The check stopped at α = 1" after the cut.
  "At each α" became "At α = 0.3, 0.5 and 1", because the table had supplied
  those values.

Recent record: the headline states the main idea without a number or an
environment name. The dek starts on the grid and ends on a behaviour, not a
multiplier. The first body sentence is not a "Let's" or a "We return to". The
why card opens on this lesson's problem. The headings take four different
forms. The takeaway opens on the ring result rather than the formula. The body
ends on the γ = 1 caveat and the problems, not a scaling law. Nothing repeats
the notes.

The draft matches the voice guide's register: one person explaining to a
colleague, one step per sentence. It has none of the small personal remarks
the guide allows. I left that alone, because adding them would cost words the
lesson has no room for.

## The experience

Prose count on the rendered page after my edits is 2,292 words. That counts
the cards, body text, headings, captions, the equation legend, the two
details lines that say where to save each file, and the problems and answers.
It leaves out the headline, dek, equations, code, printed output, SVG text,
reading bands and sources. Without headings it is 2,247. By the same method
the draft was 2,313, past the template's cut line. As the brief directs, I cut
Table 1 whole. The prose already carried its α = 1 numbers and its "lower in
every cell" finding, and every value is in `soft_check.py`'s output. Neither
reported result was touched. About 90 words over 2,200 remain. I judge that
within "about 2,200". The other whole elements are either required (the γ = 1
sentence by orchestrator decision 2, the two problems by the series prompt) or
carry the main idea.

I built the page with `nb preview` and captured it with Playwright at 390 and
1280 px, in light and dark. There is no horizontal page scroll at either
width. Figs. 1 to 4 have no overlaps, their labels are legible in both themes,
and the arrows reach their cells. At phone width four display equations were
clipped and needed a sideways scroll. The worst was the very first equation,
f(p), which hid its entropy term behind a scroll. I reset f(p) on two aligned
lines. I factored α out of the KL identity's first line. I moved "| S_t = s"
out of the improvement chain into its caption and broke its long line. I set
the fixed-policy backups as gathered lines. All four now fit at 390 px. None
of these changes alters the mathematics.

The piece drags nowhere badly. The threshold paragraph is the densest, and it
is the derivation of the second result, so it stays.

What the piece gives beyond its sources: it derives the soft Bellman backup
from a one-cell KL identity plus the course's own improvement chain, checks it
by exact policy evaluation on a ring where ties are exact, and derives and
tests an exact, γ-independent threshold, α = 1/ln 2, past which the agent beside
the goal turns back. No source gives that closed form for any grid. This agrees
with the handoff's original-work sentence. The headline is the largest claim on
the page, and the derivation and Haarnoja Theorems 1 to 2 support it.

## Edits

- Dek (meta and dekline): "the soft-optimal agent uses both routes" → "an agent paid for entropy uses both routes".
- Why card: "On a ring with a six-move and an eight-move route to the goal" → "On a ring grid with a short and a long route to the goal".
- Heading 2: "Paying for entropy in one cell" → "The best mix in one cell is the Boltzmann policy".
- f(p) equation: split onto two aligned lines.
- KL identity, first line: α factored out of the bracket.
- Fixed-policy backups: aligned → gathered, bracket spacing removed.
- Soft policy improvement: split the 40-word sentence after "at least V_π(s)".
- Improvement chain: dropped "| S_t = s" from two lines and broke the third line; caption adds "and each expectation starting from S_t = s".
- Soft value iteration: "by a factor of γ" → "by at least a factor of γ".
- Soft value iteration: replaced "the squeeze shows the soft backup approaching the hard one as α → 0" with a sentence naming the log-sum-exp bounds and Haarnoja's stated limit; split from the Ziebart, Bagnell and Dey clause.
- Check section: "At each α" → "At α = 0.3, 0.5 and 1"; removed "(Table 1)".
- Check section: cut Table 1 whole.
- Goal section: "Table 1 stops at α = 1" → "The check stopped at α = 1".
- Goal section: courier sentence rewritten mechanism-first, with the same link.
- Fig. 3 (α = 1) aria-label: corrected the description of the arrows.
- Takeaway, last sentence: "every step pays, and the agent turns back from the goal" → "every soft value is positive, and the agent beside the goal turns back more often than it steps in".
- Go deeper row 1: "§2 ... Theorems 1 to 3 ... leave §3.2 onward for the soft actor-critic lesson" → "§2 and §3.1 give the objective, Theorems 1 to 3 and the α → 0 remark. From §3.2 on, the paper replaces the exact backup with sampled updates."
- Reran `nb stamp` (words=4227, reading_minutes=18, sources=5) and the proof.

## Decision

approve. The argument is correct and fully checked, the one overstated sentence
is narrowed, and the remaining work was editing, which is done.
