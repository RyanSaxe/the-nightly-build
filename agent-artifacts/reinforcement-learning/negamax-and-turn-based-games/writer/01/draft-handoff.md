# Writer handoff: reinforcement-learning/negamax-and-turn-based-games (01)

## Main idea (27 words)

In a zero-sum game where players alternate and see the whole position, the mover's value is the
maximum of negated values one move on; pure strategies suffice.

## Original work

The article runs its own negamax on tic-tac-toe and matches the solver to OpenSpiel's and Lomont's
published counts. It derives negamax from the Bellman optimality equation by replacing the average
over the environment's pick with the opponent's choice, and proves from that recursion that one fixed
best move per position reaches the value the penalty kick needed mixing for. It also maps O's replies
to each opening, which no opened source prints.

## Proof

After my last edit, `nb stamp` recorded words=4172, reading_minutes=18, sources=10. Then
`/home/user/the-nightly-build/nb check …/library/reinforcement-learning/negamax-and-turn-based-games.html --series reinforcement-learning --repo /home/user/the-nightly-build`
returned `BLOCK: 0`, `WARN: 0`, verdict PUBLISHABLE, with the link checks on. I left no warning on purpose.

## Length

Prose, counted the way the identity says, is about 2,207 words. That count skips 33 inline-math
spans, so the rendered count should land near 2,240. To get there from about 2,800 I cut whole
pieces: a Dots and Boxes problem (negate only when the mover changes), the alpha-beta sentence in the
body (the Go deeper band keeps it), von Neumann and Morgenstern's one-operator-per-move-type sentence,
the "first empty cell" comparison strategy, and a paragraph on minimax being conservative against weak
players (Knuth and Moore pp. 295–296). If the editor wants to come in under 2,200, the next cut I would
make is the two-sentence Zermelo paragraph. I kept it because the orchestrator's decision names that
credit.

## Code

The code is in `writer/01/code/`, not beside the article, because the series allows only image and
chart files beside a published lesson. Every listing is printed in full on the page. Run everything
from `code/`. `figures.py` draws the three inline SVGs into `figures/` and stays off the page. The
SVGs were pasted into the article unchanged.

- Listings: I pulled `tictactoe.py`, `negamax.py`, `solve.py` and `nim.py` out of the article HTML
  into a fresh folder. All four are byte-identical to the files in `code/`. `uv run solve.py`,
  `uv run solve.py --history` and `uv run nim.py` reproduce the printed outputs byte for byte under
  Python 3.13.18 and Python 3.15.0b4. Pure Python, no dependencies, no OpenSpiel.

## Checks behind the two results

`uv run checks/checks.py` runs them all, and `checks/checks.out` holds its output.

- **Seeds.** Not applicable, since the solve is deterministic. In their place: reversing the move
  order gives the same 5,478-entry table and the same call counts, 16,168 and 549,946 (section 1).
- **Result 1, the table (16,168 calls and 5,478 positions against 549,946 calls).** Both numbers match
  Lomont, and OpenSpiel where it reports them. Removal test on the page: `--history` keys every position
  on its move sequence, which brings back 549,946 calls and 549,946 entries. The case the explanation
  fits worst is in section 4. With 0, 1 or 2 marks, every position is reached by exactly one move
  order (ratio 1.0), so the table saves nothing there. The ratio then climbs to 514 orders per position
  at 8 marks, just as the explanation predicts. The same walk counts 958 terminal positions and
  255,168 leaves (131,184 / 77,904 / 46,080), which agree with the evidence record. None of these
  numbers are on the page.
- **Result 2, O's replies.** All nine openings are checked (section 3): every corner gives "centre
  only", and every edge and the centre give four draws, in the rotated cells. Section 2 finds zero
  symmetry mismatches across the whole table, with 765 classes, which matches Lomont's 765. On the page,
  OpenSpiel's two test positions print +1 (X 4, O 1) and −1 (X 5, O 4, X 3, O 8), which agree with
  its tests.
- **Derivation check (on the page).** `held_to` gives 0 for the first-best-move strategy in both
  seats. Section 6 adds that the last best move instead of the first also gives 0 and 0. So does the
  worst case over every mix of tied best moves, which supports "any mix of tied moves is optimal".
- **Problem 2 answer.** Section 5 runs value iteration as synchronous sweeps over the 5,478 positions.
  Starting every unfinished position at −2, the values are exact after sweep 9 and unchanged in sweep
  10, which supports the "at most nine" answer. Starting from zeros takes only 5 sweeps, because 0 is
  already correct for every drawn position. The answer says "at most", so it holds either way. The
  page leaves this out.
- **Problem 1 answer.** `nim.py` finds 51 lost positions among the 816 unordered triples below 16,
  35 of them with no empty pile, and zero disagreements with the XOR rule. The 35 is Bouton's count.
  I did not compare item by item against his printed list, so the page says "as many as Bouton lists"
  and does not claim they are the same 35.
- **Timing.** Plain solve 0.90 s, memoized 0.017 s (section 7). The page says "about a second" for
  the whole script.

## Evidence handling

- Zermelo is credited only with asking about a position's value (p. 501). Backward induction is
  credited to von Neumann and Morgenstern (§15.8.2, §15.6.1), with Schwalbe and Walker's "seems to be"
  quoted as they hedge it.
- The page says a pure optimal strategy always exists and that ties make mixes optimal too. It never
  says optimal strategies are pure.
- Negamax is attributed to Knuth and Moore as a statement ("as Knuth and Moore state it in equation
  (1)"). The page makes no claim about who named it.
- The first-move map would be flat, so Fig. 3 maps O's replies, as the decision suggests.
- Counts keep their definitions apart: calls and tree nodes are 549,946, calls with the table are
  16,168, and positions are 5,478. The page never uses 255,168.
- The evidence says minimax play is defensive. The page keeps the Sutton and Barto side (a fixed
  opponent belongs in P, and the Bellman optimality equation then gives the best response). The Knuth
  and Moore paragraph on conservative play was cut for length, as described above.
- The record's note that negamax assumes strict alternation is no longer on the page, since the Dots
  and Boxes problem was cut.
- Sutton and Barto: the source links the MIT Press page, because the authors' host fails https
  verification. The citation's `data-nb-url` opens the free copy over http at PDF p. 30 (printed p. 8),
  as earlier lessons do.
- OpenSpiel is split into two sources, `minimax_test.py` and `get_all_states_test.py`, so each locator
  lands on the file it names.
- Display text: 5,478 comes from the solver output and from Lomont and OpenSpiel. "Cannot lose" comes
  from the output (sure of 0 in either seat) and from the proof. The nb-meta dek is identical to the
  rendered dekline (checked by script). nb-meta has `"harness": "Claude Code"` and
  `"model": "claude-opus-5-5"`.

## Visuals

I checked all three figures and the equations in `nb preview` with Playwright, at 390 px and 1100 px,
in light and dark themes. Fixes made: edge labels in Fig. 1 moved off the lines, the backup diagram's
middle label moved clear of the dots, and the negamax equation shortened ("game over") so it fits at
390 px. Fig. 2 stacks its two panels on a phone. Output listings scroll sideways on a phone.

## Open questions for the orchestrator

1. The brief asks for code files "beside the article as the template requires". The series says a
   published lesson may include only image and chart files, so I kept the code in `writer/01/code/`
   and printed every listing in full. Tell me if you want copies next to the HTML.
2. The length sits just over 2,200, so the editor may want the Zermelo cut described above.
