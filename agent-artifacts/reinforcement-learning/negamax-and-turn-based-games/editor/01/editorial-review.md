# Editorial review: reinforcement-learning/negamax-and-turn-based-games (editor/01)

## Correct

Thesis, from the draft alone: when two players alternate in a zero-sum game and
both see the whole position, the mover's value is the maximum over moves of the
opponent's negated value, which is the Bellman optimality equation with the
opponent's choice where the transition average was; one pass solves tic-tac-toe,
and one fixed best move per position is sure of the value. Claims under it:

1. Negamax is the Bellman optimality equation with O's reply replacing the
   average. The three-line derivation holds. Fixed-policy line matches Sutton
   and Barto §1.5 p. 8 (reopened: dynamic programming "can compute an optimal
   solution for any opponent" given its move probabilities). One break: the page
   said Knuth and Moore "prove" the Max/Min and negamax forms agree. P. 295 only
   says "It is easy to prove by induction". Narrowed to "note that an easy
   induction shows".
2. The solver values tic-tac-toe at 0 with 549,946 calls, or 16,168 calls and
   5,478 positions with a table. Held. I extracted all four listings from the
   page HTML. They are byte-identical to writer/01/code, and `uv run solve.py`,
   `uv run solve.py --history` and `uv run nim.py` reproduce every printed
   output byte for byte under Python 3.15.0b4 and 3.13.18, with no OpenSpiel.
   The --history removal test prints 549,946 calls and 549,946 entries, as the
   page says. Lomont's page (reopened) prints 549,946, 16,168, 5,478, 765 and the
   100,000-game draw series. OpenSpiel's two test files (read through
   raw.githubusercontent.com) assert 549,946, 5,478, value 0, +1 after 4,1 and
   −1 after 5,4,3,8. I reran checks/checks.py from code/. Every line matches
   checks.out except timing (0.80 s against 0.90 s).
3. A fixed best move guarantees the value, so a pure optimal strategy exists.
   The proof in the pure-strategies section is sound in both seats. The page
   says "A pure optimal strategy always exists, though it need not be the only
   one" and never says optimal strategies are pure. Von Neumann and Morgenstern
   §14.4.2, §15.6.1 and §15.8.2 reopened in the archive.org text and all say
   what the page cites them for. One unclear sentence ("The proof relied on…")
   could be read as describing their proof. Rewritten to say that at each step
   of the page's argument the mover has seen the opponent's last move.
4. O's replies (Fig. 3) match the output cell for cell. Fig. 1 matches a hand
   check of every edge and node. Its caption said "From solve.py", but solve.py
   prints only the three top edges. The caption now says that.

Every number on the page traces to printed output, to the earlier lesson
(0.740), or to a derivation. The one printed number the page did not use was
OpenSpiel's −1 test position. The output paragraph now says OpenSpiel asserts
the next two values as well.

Zermelo: the page credited him only with the question, and Schwalbe and Walker
with the "seems to be" hedge, so nothing was wrong. I cut the paragraph anyway
(see Reads well). No body text now names Zermelo. Backward induction is
credited to von Neumann and Morgenstern.

Links: every source href resolves except two that this session's proxy blocks.
mitpress.mit.edu returns an Akamai 403 to curl, and github.com blob pages are
refused by the session's GitHub policy. The same OpenSpiel paths load from raw,
so the printed blob addresses point to files that exist. The proof's link check
passes. All `data-nb-kind="primary"` labels hold: each source is cited for its
own statement, count or test. The two OpenSpiel files are one author, and the
page never counts them as independent.

## Reads well

Cut:
- The Zermelo paragraph (two sentences, two sources). The main idea doesn't
  need it. It also answers a misattribution the page never states, so a reader
  who has not met "Zermelo's theorem" can't tell why it is there. The Go deeper
  row for Schwalbe and Walker now carries the point in one line.

Rewritten:
- Why this matters, third part. "You will solve…, match…, and prove…" used the
  stock opening of the last lesson, RND and count-bonus lessons. It now says
  what the solver does for any game that supplies the three functions, and what
  the reader can check and prove on tic-tac-toe.
- "Game programs call such a store…" (programs calling things) became a plain
  definition.
- "To price X's three moves" became "To find what X's three moves are worth",
  in the lesson's one word for value.
- The negamax section's last sentence joined two unrelated clauses with "and".
  It is now two sentences, the first saying why the recursion ends.
- "Value iteration swept the grid until its values stopped changing" was
  inexact, since the earlier lesson stopped at a tolerance. It now says the
  values only approached the optimum.
- "Section 1.5 learns…" and the Background row whose "which" clause attached
  to exploitability instead of the value.

The draft was close to the guide's register. Its prose is plain, says what each
step is for, and goes from the worked case to the equation. Headings are built
differently from each other and from the recent sentence-heading run. The
headline is short, unlike the last three long comparatives. The gerund-subject
shape last appeared on 17 December ("Paying for entropy turns…"), outside the
recent three. The dek is not a comma triad (an appositive plus two clauses).

## The experience

Checked in `nb preview` with Playwright at 390 px and 1100 px, light and dark.
Nothing overflows. Fig. 2's caption said "Left… Right…" and "the black dot",
but the panels stack on a phone and the dot turns light in dark mode. The
caption now says "First panel… Second panel…" and "each small dot". Fig. 1,
Fig. 3 and all three equations read cleanly at both widths.

The takeaway left out the first result, the table. It now states it, with the
one comparison that shows it (549,946 to 16,168 calls). It also limited "positions
never repeat" to tic-tac-toe, since chess positions repeat.

Prose on the rendered page, counted as the identity defines it (inline math as
one word each, citation numerals excluded): 2,193 words. It was 2,160 before the
edits. Cutting Zermelo saved words, but the takeaway's new result sentence and
the OpenSpiel clause added more.

Beyond its sources: the page derives negamax from the Bellman optimality
equation the course taught. It proves from that recursion that one fixed move
per position reaches the value the penalty kick needed mixing for. It maps O's
replies, which no opened source prints. It shows by a removal test that the
table's saving comes from move orders meeting. That matches the handoff's
original-work sentence. The headline, the page's largest claim, is supported.

## Edits

- Why this matters: replaced the "You will…" third part with what the solver does and what the reader can check and prove.
- Background row 01: moved "which this lesson reaches without mixing" onto the value.
- Orientation ¶3: "To price X's three moves" → "To find what X's three moves are worth".
- Fig. 1 caption: "From solve.py." → "solve.py prints the values on the top three edges."
- Negamax section: split the closing sentence and said why the recursion ends.
- Bellman section: "Knuth and Moore prove that the two forms agree" → "Knuth and Moore note that an easy induction shows the two forms agree."
- Fig. 2 caption: Left/Right → First/Second panel, "the black dot" → "each small dot".
- Bellman section: value-iteration sentence now says its values only approached the optimum.
- Bellman section: cut the Zermelo paragraph and removed sources s4 (Zermelo) and s5 (Schwalbe and Walker). Renumbered s6–s10 to s4–s8.
- Pure-strategies section: replaced "The proof relied on…" with two sentences about the page's own argument.
- Solver section: "prints every number from here on" → "every tic-tac-toe number".
- Solver section: OpenSpiel sentence now covers the two test positions, with the locator extended to test_win and test_loss. Lomont split into its own sentence.
- Solver section: "what happens next depends only on the board" → "a position's value depends only on the board".
- Solver section: "Game programs call such a store a transposition table" → "In game search such a store is called a transposition table".
- Replies section: OpenSpiel clause tied to the first of the two output positions.
- Takeaway: scoped non-repetition to tic-tac-toe, added the table result, dropped the repeated discount clause.
- Go deeper row 03 (Schwalbe and Walker): rewritten to carry the backward-induction finding.
- Go deeper row 05 (Sutton and Barto): "Section 1.5 learns…" → "Section 1.5 has an agent learn…".
- Ran `nb stamp`: words=4166, reading_minutes=18, sources=8. The nb-meta dek still equals the rendered dekline.

Final proof: `nb check … --series reinforcement-learning` with link checks on returns BLOCK 0, WARN 0, PUBLISHABLE.

## Decision

approve. The argument is right and every number reproduces. I made the fixes
above directly, and none of them needs a new writer round.
