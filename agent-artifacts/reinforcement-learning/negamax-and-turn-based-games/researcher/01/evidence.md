# Evidence: reinforcement-learning/negamax-and-turn-based-games (researcher 01)

The sources support the lesson's one idea and all four of the commission's
asks. Knuth and Moore (1975, eq. 1, p. 295) print the negamax recursion in
exactly the commission's form: the value to the player to move at a terminal
position, otherwise the maximum of the negated values of the successors. They
prove it equal to the two-function Max/Min form, with G(p) = −F(p). Von
Neumann and Morgenstern (1944, §15) give the backward-induction proof. Every
zero-sum two-person game of perfect information is "strictly determined",
meaning it has a value reached with pure strategies (a saddle point), and
their recursion (15:8) averages at chance moves, maximizes at player 1's moves
and minimizes at player 2's. That operator-per-move-type form is the bridge to
the Bellman optimality equation (Sutton and Barto, eq. 3.19). The commission
credits Zermelo (1913) with backward induction, and the evidence breaks that
credit. Zermelo asked whether a position's "value" (Wert) and best move can be
defined objectively, and proved bounds on how many moves a forced win takes.
Schwalbe and Walker show he did not use backward induction, and they date the
first proof by backward induction to von Neumann and Morgenstern (1944).
Independent checks are strong for both candidate games. For tic-tac-toe,
OpenSpiel's test suite asserts 549,946 tree nodes, 5,478 distinct positions
and game value 0. Lomont's and Bottomley's independent enumerations agree with
OpenSpiel and with each other, and Lomont also reports that a memoized search
examines 16,168 nodes. For Nim, Bouton's 1901 paper states and proves the
binary-column rule and lists the 35 three-pile safe combinations below 16.
The thin spots are these: no source opened coined the word "negamax". No
peer-reviewed or book source was opened for tic-tac-toe's draw value, which
rests on a library test, independent enumerations and a secondary note. No
published value was found for 4×4 connect-three. One more finding bears on
the experiment choice. Under win/draw/loss scoring every one of tic-tac-toe's
nine first moves has value 0, so a value map of X's first moves is flat. The
informative map is O's replies.

## Sources

### Zermelo (1913), original German

```text
URL:         https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1912.2/ICM1912.2.ocr.pdf
             (International Mathematical Union scan of Proceedings of the Fifth
             International Congress of Mathematicians, Cambridge 1912, vol. II,
             Cambridge University Press 1913; the paper is at printed pp. 501–504)
Kind:        primary. Zermelo's own paper; it owns what Zermelo claimed and how
             he argued it.
Establishes: Zermelo's question and setting, firsthand. His argument itself is
             read through the Schwalbe–Walker translation below.
Paraphrase:  "Über eine Anwendung der Mengenlehre auf die Theorie des
             Schachspiels", by E. Zermelo. The considerations hold for all
             "similar games of reason" between two opponents without chance;
             chess is only the example. The question is whether the value of an
             arbitrary position for one of the parties, and the best possible
             move, can be determined or at least defined mathematically and
             objectively, without reference to a "perfect player". Positions
             count as different depending on whether White or Black is to move
             (and on castling rights, promotions and so on).
Locators:    p. 501, opening paragraph and the paragraph defining the set P of
             positions.
Quote:       "kann der Wert einer beliebigen während des Spiels möglichen
             Position für eine der spielenden Parteien sowie der bestmögliche Zug
             mathematisch-objektiv bestimmt oder wenigstens definiert werden"
             (p. 501). The exact wording matters because it shows Zermelo framed
             the problem as the value of a position.
```

### Schwalbe and Walker, "Zermelo and the Early History of Game Theory" (translation and analysis)

```text
URL:         https://ageconsearch.umn.edu/record/263784 (reachable copy:
             University of Canterbury Department of Economics Discussion Paper
             No. 9703, August 1997; PDF at
             https://ageconsearch.umn.edu/record/263784/files/canterbury-nz-092.pdf).
             Published version: Games and Economic Behavior 34(1), 123–137
             (2001), https://doi.org/10.1006/game.2000.0794 (publisher copy
             gated; not read).
Kind:        primary for the English translation of Zermelo and for the authors'
             historical finding; secondary for what Zermelo, König and Kalmár
             themselves wrote (they report on it from outside).
Establishes: (a) Zermelo did not use backward induction, contrary to textbook
             claims they quote (Binmore 1992; Mas-Colell et al. 1995). (b) The
             first proof by backward induction "seems to be" in von Neumann and
             Morgenstern (1944). (c) Kuhn (1953) first linked Zermelo to
             induction. (d) What Zermelo actually proved.
Paraphrase:  Ulrich Schwalbe (Department of Economics, University of Mannheim)
             and Paul Walker (Department of Economics, University of
             Canterbury). Zermelo studied two-person games without chance
             moves, with strictly opposed interests and finitely many
             positions, but he allowed infinite play. He characterized a
             winning position by a non-empty set of continuations that win
             whatever the opponent does. His main interest was how many moves
             a forced win takes: never more than the number of positions,
             argued by non-repetition (a winning player who sees a position
             twice could have played the second continuation the first time).
             König (1927) found a gap in that argument (it treats Black's play
             as fixed). Kalmár (1928/29) closed it using Zermelo's
             non-repetition idea, and stated the win/loss/draw trichotomy for
             positions. The modern statement "every finite game of perfect
             information has a pure-strategy equilibrium found by backward
             induction" is not what Zermelo wrote.
Locators:    §1 p. 1 (textbook versions of "Zermelo's theorem"); §2 pp. 2–3
             (Zermelo's two questions; the backward-induction finding); §3
             pp. 3–4 (König); §4 pp. 4–8 (Kalmár, his trichotomy quoted p. 7);
             §5 p. 8; Appendix pp. 10–13 (translation of Zermelo).
Quote:       "Notice that in Zermelo's paper, in contrast to what is often
             claimed, no use is made of backward induction. The first time a
             proof by backward induction is used seems to be in von Neumann and
             Morgenstern (1944)." (§2, p. 3). The exact wording matters because
             the authors hedge ("seems to be").
```

### von Neumann and Morgenstern, Theory of Games and Economic Behavior

```text
URL:         https://archive.org/details/in.ernet.dli.2015.215284 (Digital
             Library of India scan of the third edition, Princeton University
             Press, 1953; full text at
             https://archive.org/stream/in.ernet.dli.2015.215284/2015.215284.Theory-Of_djvu.txt).
             First edition 1944. Per the prefaces, the second (1947) and third
             (1953) editions differ from the first in minor respects and in
             misprints (plus an appendix on utility in the second).
Kind:        primary. The authors' own theorem and proof.
Establishes: The backward-induction proof that perfect-information zero-sum
             two-person games are strictly determined; the sign symmetry behind
             negamax; the recursion with chance, Max and Min moves.
Paraphrase:
  - §14.4.2 (p. 106): a game is "strictly determined" when
    Max_τ1 Min_τ2 H = Min_τ2 Max_τ1 H over pure strategies τ1, τ2, i.e. when it
    does not matter which player "finds out" the other's strategy. This is
    equivalent to a saddle point of H existing. (This is the previous
    lesson's value of a game, attained without mixing.)
  - §14.6 (p. 109): interchanging the players replaces H(τ1, τ2) by
    −H(τ2, τ1). "The change of sign has the effect of interchanging the
    operations Max and Min", so v1, v2 become −v2, −v1.
  - §15.1.1 (p. 112): aim: show that when perfect information prevails, the
    game is strictly determined, "also when chance moves too are present".
  - §15.5.2–15.5.3 (p. 122): if the first move is player 2's, the formulas
    for player 1's moves hold with Max replaced by Min (by the interchange of
    §14.6). Formula (15:8): v_k = M_k1 v_(σ1/k), where the operator M is
    Σ p1(σ1) f(σ1) for a chance move, Max over σ1 for a personal move of player
    1, and Min over σ1 for a personal move of player 2.
  - §15.6.1 (p. 123): proof by "complete induction" on the game's length ν.
    A game of length 0 pays fixed amounts w, −w; if all games of length ν−1
    are strictly determined, (15:8) gives v1 = v2 for length ν.
  - §15.6.2 (pp. 123–124): formula (15:12) applies the operators from the
    last move back to the first, giving "an explicit formula for its value".
  - §15.7 (pp. 124–125): chess outcomes restricted to 1, 0, −1, so v is one
    of 1, 0, −1: White forces a win, both can force at least a tie, or Black
    forces a win. Existence is shown "only in the abstract"; the method is too
    lengthy for effective use. If the theory of chess were fully known "there
    would be nothing left to play".
  - §15.8.2 (p. 126): the "alternative, verbal discussion" proceeds "by
    starting with the last move and then going backward".
  - §15.8.2 footnote 1 (p. 127): the procedure assumes fixed length; variable
    length is made constant with "dummy moves". "Possibly some very simple
    games, like Tit-tat-toe, could be effectively treated in either manner."
  - §15.8.3 (pp. 127–128): objection: the backward argument presupposes
    rational behaviour of both players. In a zero-sum two-person game "the
    irrationality of his opponent can never harm a player", since every loss
    the opponent inflicts on himself is an equal gain to the other; footnote:
    "This is not necessarily true if the sum is not constantly zero, or if
    there are more than two players."
  - §17.10.1 (pp. 162–163): α(ξ) = v' − Min_η K(ξ, η) measures a strategy's
    "distance from goodness", the loss it risks relative to the value (the
    previous lesson's exploitability).
  - §17.10.2 (p. 164): good strategies "are perfect from the defensive point
    of view, they will (in general) not get the maximum out of the opponent's
    (possible) mistakes".
  - §17.10.3 (p. 164): in perfect-information games "permanently optimal"
    strategies exist, and a modification of the §15 proof "would give
    permanently optimal pure strategies" (see Contradictions before using).
Locators:    as listed, pages of the 1953 printing; section numbers are stable
             across editions.
Quote:       "Possibly some very simple games, like Tit-tat-toe, could be
             effectively treated in either manner." (p. 127 n. 1). Exact wording
             kept because the spelling "Tit-tat-toe" is theirs.
```

### Knuth and Moore, "An Analysis of Alpha-Beta Pruning"

```text
URL:         https://doi.org/10.1016/0004-3702(75)90019-3 (Artificial
             Intelligence 6(4), 293–326, 1975; ScienceDirect returns 403 to this
             session, gated). Reachable scan read:
             https://kodu.ut.ee/~ahto/eio/2011.07.11/ab.pdf
Kind:        primary. The authors' own formulation, proofs and history.
Establishes: The negamax formulation and its equivalence to Max/Min form; the
             brute-force negamax procedure; alpha-beta as a pointer; the
             "conservative strategy" caveat; a history of alpha-beta.
Paraphrase:  Donald E. Knuth and Ronald W. Moore, Computer Science Department,
             Stanford University.
  - §1 p. 294: games with positions and rules, "the players moving
    alternately"; no infinite sequence of positions and finitely many moves
    from each position, so every game from p ends within N(p) moves. At a
    position with no legal moves, f(p) "represents the value of this position
    to the player whose turn it is to play from p; the value to the other
    player is assumed to be −f(p)". Footnote 2: chess does not strictly
    satisfy the finiteness assumption (draw by repetition is only an option).
  - p. 295, eq. (1): F(p) = f(p) if d = 0, max(−F(p1), …, −F(pd)) if d > 0,
    "since the value (to this player) after moving to position pi will be
    −F(pi)". Defined by induction on the length of the longest game from p.
  - p. 295, eqs. (2)–(5): the usual Max/Min formalism, with g(p) = −f(p) at
    terminal positions with Min to move; F = max of G over successors, G = min
    of F; "It is easy to prove by induction that the two definitions of F in
    (1) and (3) are identical, and that G(p) = −F(p)". The minimax framing is
    less confusing when evaluating from one player's standpoint; formulation
    (1) avoids "two (or sometimes even four or eight) separate cases" in
    proofs; eq. (1) is analogous to NOR logic.
  - pp. 295–296: F(p) "reflects a rather conservative strategy that won't
    always be best against poor players"; example: a sure draw versus a move
    that wins only if the opponent overlooks a subtle reply.
  - §2 p. 296: procedure F, a "brute force" search computing (1) directly,
    with m initialized to −∞ and t := −F(pi).
  - §2 pp. 296–298: F1 (one bound, branch-and-bound) and F2 (alpha-beta, with
    t := −F2(pi, −beta, −m)); F2(p, −∞, ∞) = F(p).
  - §3 pp. 298–299: Figs. 1–3, a uniform tree with 3 successors per node and
    3^4 = 81 leaves valued by digits of π; root value 2; F1 examines 36 of the
    81 terminal positions; F2 makes five deep cutoffs. "All of these
    illustrations present the results in terms of the 'negamax' model of
    Section 1" (p. 299). p. 300: G2(p, alpha, beta) = −F2(p, −beta, −alpha).
  - §4 p. 302: for large games, treat positions at a fixed depth as terminal
    and use an estimated f.
  - §5 pp. 302–304: McCarthy thought of alpha-beta at the 1956 Dartmouth
    conference; Hart and Edwards' 1961 MIT memo; first published account
    Brudno 1963 (in Russian); full technique in Western literature 1968–1969.
Locators:    as listed (journal page numbers).
Quote:       p. 295 prints 'the "negmax" approach of eq. (1)'; p. 299 prints
             'the "negamax" model'. Both spellings appear in the paper, checked
             on the page images.
```

### Bouton, "Nim, A Game with a Complete Mathematical Theory"

```text
URL:         https://www.jstor.org/stable/1967631 (Annals of Mathematics,
             Second Series, Vol. 3, No. 1/4 (1901–1902), pp. 35–39;
             DOI 10.2307/1967631; JSTOR page loads, full text gated). Reachable
             scan read: https://sites.ualberta.ca/~hayward/cgt/asn/bouton1901.pdf
Kind:        primary. Bouton's own theorem and proof.
Establishes: The closed-form solution of normal-play Nim and its misère
             variant; a table of safe positions to check a solver against.
Paraphrase:  Charles L. Bouton, Harvard University.
  - §1 p. 35: two players, three piles; a play takes one or more counters
    from a single pile; players alternate; "the player who takes up the last
    counter or counters from the table wins". (He suggests starting with no
    two piles equal, a convention the theory does not need.)
  - §2 pp. 35–36: write each pile in binary with units in one column; a set
    is a "safe combination" when every column sums to 0 mod 2. Example:
    9, 5, 12 (1001, 101, 1100) is safe. Any two piles determine the third.
  - Theorem I (p. 36): from a safe combination the opponent cannot leave a
    safe combination. Theorem II (pp. 36–37): whatever the opponent does, the
    player can restore a safe combination. Conclusion (p. 37): "the first
    player should win or lose according as a safe combination is not or is
    placed on the table at the beginning."
  - §3 pp. 37–38: with piles below 2^n and none zero, there are
    2^(n−1)(2^(2n) − 1)/3 possible (unordered) sets and
    (2^(n−1) − 1)(2^n − 1)/3 safe ones.
  - §4 p. 38: the 35 safe combinations with all piles between 1 and 15,
    listed in full; add the 15 of the form 0, n, n for all safe combinations
    below 16.
  - §5 pp. 38–39: the same rule for any number of piles ("The induction proof
    is so direct that it seems unnecessary to give it").
  - §6 p. 39: misère play (last counter loses): the same safe combinations
    except 1, 1, 0 is not safe and 1, 1, 1 and 1, 0, 0 are; generally an odd
    number of piles of one is safe and an even number is not.
  - Footnote p. 35: the misère form was described to him by Paul E. More in
    October 1899, who had the rule without a proof.
Locators:    as listed (journal page numbers; formulas on p. 38 checked on
             the page image because the OCR garbles them).
```

### Sutton and Barto, Reinforcement Learning: An Introduction (2nd ed.)

```text
URL:         http://incompleteideas.net/book/the-book-2nd.html (MIT Press,
             2018; authors' PDF, 2020 printing, at
             http://incompleteideas.net/book/RLbook2020.pdf)
Kind:        primary for its own statements and equations; secondary for the
             general claim about minimax it makes in §1.5.
Establishes: The Bellman optimality equation in the notation the course uses;
             the RL framing of a fixed opponent as part of the environment; the
             afterstate idea.
Paraphrase:
  - §1.5 p. 8: in tic-tac-toe "a skilled player can play so as never to
    lose". The "classical 'minimax' solution from game theory is not correct
    here because it assumes a particular way of playing by the opponent"; a
    minimax player would never enter a state from which it could lose, even
    if the opponent always blundered there. Dynamic programming "can compute
    an optimal solution for any opponent" given a complete specification of
    the opponent's move probabilities in every state.
  - §3.6 p. 63, eqs. (3.18)–(3.19): v*(s) = max_a E[R_{t+1} + γ v*(S_{t+1}) |
    S_t = s, A_t = a] = max_a Σ_{s′,r} p(s′, r | s, a)[r + γ v*(s′)] (γ checked
    on the page image; the text layer drops it).
  - §6.8 pp. 136–137: the tic-tac-toe value function of chapter 1 evaluates
    "afterstates", positions after the agent's move. Different position–move
    pairs that produce the same resulting position must have the same value.
Locators:    book page numbers as listed (PDF pages 30–31, 85, 158–159).
```

### Bottomley, "How many Tic-Tac-Toe (noughts and crosses) games are possible?"

```text
URL:         http://www.se16.info/hgb/tictactoe.htm
Kind:        primary for his own hand enumeration (derivation shown line by
             line); secondary for Steve Schaefer's symmetry-reduced counts,
             which he reports.
Establishes: 255,168 possible games, split by length and outcome, with a
             cross-check against 9!. Repeats Schaefer's 765 positions and
             26,830 games up to symmetry.
Paraphrase:  Henry Bottomley, first produced February 2001. Games end at a
             line of three or a full board. Wins on move 5: 1,440; move 6:
             5,328; move 7: 47,952; move 8: 72,576; move 9: 81,792; draws:
             46,080; total 255,168. Check: 9! − 4!·1440 − 3!·5328 − 2!·47952 −
             1!·72576 = 127,872 games reaching move 9, matching
             81,792 + 46,080. He calls a draw "the result if both players are
             perfect" without proof. Schaefer (2002, reported) found 765
             achievable positions up to symmetry and 26,830 games, broken down
             as 172/579/5,115/7,426/8,670 wins by length and 4,868 draws. Under
             a different reading of which games are equivalent, the total is
             31,896.
Locators:    sections "Number of games ending on the fifth … ninth move", "A
             check on our calculation so far", "Further comments" (both
             tables).
```

### Lomont, "Minimal Size Tic Tac Toe Trees"

```text
URL:         https://www.lomont.org/posts/2024/minimaltictactoe/
Kind:        primary for his own computed counts (his C# code, linked from the
             post to his GitHub).
Establishes: Full-tree versus memoized search sizes for tic-tac-toe; the
             outcome split of the 255,168 games.
Paraphrase:  Chris Lomont, 26 July 2024. The full game tree "hits 549,946
             nodes and has 255,168 leaf nodes": 131,184 first-player wins,
             77,904 second-player wins, 46,080 draws. Hashing positions, the
             search examines 16,168 nodes and retains 5,478 unique positions;
             also removing symmetry, it examines 2,271 and retains 765. His
             perfect players draw all 100,000 games against each other in each
             seat.
Locators:    table "Tree reduction/search method | Nodes examined | Max hash
             value | Nodes in final tree"; the paragraphs just above it; the
             "Playing strength" table.
```

### OpenSpiel (Google DeepMind), tests and minimax module

```text
URL:         https://github.com/google-deepmind/open_spiel/blob/master/open_spiel/python/algorithms/get_all_states_test.py
             https://github.com/google-deepmind/open_spiel/blob/master/open_spiel/python/algorithms/minimax_test.py
             https://github.com/google-deepmind/open_spiel/blob/master/open_spiel/python/algorithms/minimax.py
             PyPI: https://pypi.org/project/open-spiel/ (read through
             raw.githubusercontent.com and the PyPI JSON API on 2 January 2027;
             GitHub's REST API is not enabled for this session)
Kind:        primary for what the library asserts and does. Its authors own
             the test.
Establishes: An independent software check of tic-tac-toe's node count,
             position count and value; how the library's solver behaves as of
             January 2027.
Paraphrase:
  - get_all_states_test.py, test_tic_tac_toe_number_histories: all states
    with terminals, keyed by history string: assertLen(states, 549946); keyed
    by board string: assertLen(states, 5478).
  - minimax_test.py: alpha_beta_search(tic_tac_toe) returns game score 0.
    After X takes the centre (action 4) and O the top edge (action 1), the
    value is 1 for X. After X 5, O 4, X 3, O 8, the value is −1 for X.
  - minimax.py: alpha_beta_search(game, state=None, value_function=None,
    maximum_depth=30, maximizing_player_id=None) "Solves deterministic,
    2-players, perfect-information 0-sum game. For small games only!" It
    raises ValueError unless the game is two-player, deterministic, perfect
    information, sequential and zero-sum, and NotImplementedError if the
    depth limit is hit with no value_function. It is written in two-branch
    Max/Min form, not negamax form. Returns (value for the maximizing player,
    best action).
  - PyPI: latest open-spiel is 2.0.2 (uploaded 12 August 2026), requires
    Python >= 3.11; wheels exist for CPython 3.11–3.14 on Linux, macOS arm64
    and Windows; no CPython 3.15 wheel (the current Python is 3.15.3).
Locators:    test and function names as listed.
```

### Python documentation, functools

```text
URL:         https://docs.python.org/3/library/functools.html (page title reads
             "Python 3.15.3 documentation", 2 January 2027)
Kind:        primary. The language's own documentation.
Establishes: How functools.cache and lru_cache behave, if the page uses them
             for the memoized solver.
Paraphrase:  @functools.cache is a "Simple lightweight unbounded function
             cache. Sometimes called 'memoize'"; it returns the same as
             lru_cache(maxsize=None); "Added in version 3.9". Arguments must be
             hashable because a dictionary is used. cache_info() returns a
             named tuple with hits, misses, maxsize and currsize; cache_clear()
             empties the cache. maxsize=None disables eviction.
Locators:    entries for functools.cache and functools.lru_cache.
```

### PettingZoo, Tic Tac Toe environment (only if the page points ahead)

```text
URL:         https://pettingzoo.farama.org/environments/classic/tictactoe/
             PyPI: https://pypi.org/project/pettingzoo/
Kind:        primary. The library's own documentation and release record.
Establishes: The current name and creation call, for a forward pointer to the
             next lesson's multi-agent contract.
Paraphrase:  Creation: make("aec", "classic/tictactoe-v3"); agents player_1
             and player_2; Discrete actions 0–8 with cells indexed column by
             column (0 3 6 / 1 4 7 / 2 5 8); observation is a dict with a
             (3, 3, 2) board and an action_mask that is all zeros for any agent
             whose turn it is not; winner +1, loser −1, draw 0; an illegal move
             ends the game with −1 to the mover. Latest pettingzoo is 1.28.0
             (30 November 2026), requires Python >= 3.11, < 3.15.
Locators:    "Creation", "Observation Space", "Action Space", "Rewards",
             "Version History" sections.
```

### Galvin, "[4]² Tic-Tac-Toe is a Draw"

```text
URL:         https://www3.nd.edu/~dgalvin1/pdf/tictactoe.pdf
Kind:        secondary for 3×3 tic-tac-toe being a draw (restates it and cites
             Berlekamp, Conway and Guy, Winning Ways vol. 2, ch. 22); primary
             for his own 4×4 pairing strategy.
Establishes: That the 3×3 draw is a standard result needing a case analysis.
Paraphrase:  David Galvin, September 1999. Four-in-a-row on a 4×4 grid is a
             draw by a pairing strategy for the second player. C. Y. Lee's
             shorter strategy relies on "the fact that ordinary (three by
             three) tic-tac-toe is a draw, a result which itself requires a
             case analysis."
Locators:    second paragraph, p. 1.
```

### Tromp, "John's Connect Four Playground"

```text
URL:         https://tromp.github.io/c4/c4.html
Kind:        primary for his solver's results and position counts.
Establishes: Values of Connect-Four (four in a row, with gravity) on small
             boards, if the writer picks a Connect-style game.
Paraphrase:  John Tromp. Table of game values by width 4–11 and height 4–11
             ("+ is a first player win, = a tie, and - a second player win"):
             4×4 is "=" (tie), 5 wide × 4 high is "=", 6 wide × 4 high is "-",
             7 wide × 6 high is "+". Position counts for small boards: 4 wide ×
             4 high has 161,029 positions; 5 wide × 4 high has 3,945,711. His
             solver is "an exhaustive alpha-beta search program with a
             transposition table and dynamic move ordering". Covers
             four-in-a-row only, not connect-three.
Locators:    results table under "my solver is now busy compiling results on
             different board sizes"; table under "Number of connect-4
             positions".
```

### Barker and Korf, "Solving 4x5 Dots-And-Boxes"

```text
URL:         https://ojs.aaai.org/index.php/AAAI/article/view/8046 (Proceedings
             of the Twenty-Fifth AAAI Conference on Artificial Intelligence,
             2011, p. 1756 onward; DOI 10.1609/aaai.v25i1.8046)
Kind:        primary for its rules statement, definition and result.
Establishes: A standard game where the mover can move twice in a row, so
             "negate at every ply" fails; a citable definition of a
             transposition table.
Paraphrase:  Joseph K. Barker and Richard E. Korf, Department of Computer
             Science, University of California, Los Angeles. A player who
             completes a box's fourth line captures it "and must then draw
             another line". Transposition tables "cache explored states,
             associating with each its minimax value"; a previously explored
             state's stored value is returned instead of being recomputed.
             An m×n board has 2^p distinct states against p! orderings for a
             naive depth-first search (p = number of edges). 4×5
             Dots-And-Boxes is a tie under optimal play.
Locators:    "Introduction" (rules), "Techniques" and "Transposition Tables"
             (p. 1756).
```

### Zobrist, "A New Hashing Method with Application for Game Playing"

```text
URL:         https://research.cs.wisc.edu/techreports/1970/TR88.pdf (Technical
             Report #88, University of Wisconsin Computer Sciences Department,
             April 1970; image scan, read from page images)
Kind:        primary for his method and his statement of the motivation.
Establishes: The motivation for storing backed-up values of repeated
             positions, and that a hash table of positions predates his
             method.
Paraphrase:  Albert L. Zobrist. If a minimaxing program meets the same board
             configuration by different move orders, it may store the
             backed-up values in a hash table and retrieve them; "The
             Greenblatt chess program … uses a 32K hash table to store such
             information." A configuration reached at depth 5 that was fully
             evaluated at depth 3 can take the stored value. Errors come from
             unstored keys (wrong value) or overwritten entries (recomputation).
Locators:    Abstract; Introduction pp. 1–2.
```

### Researcher's throwaway cross-checks (not a citable source)

```text
What:        Pure-Python checks run in the researcher's scratch space to test
             the published figures above. They are not evidence for the page;
             the writer's own printed output replaces them.
Results:     Plain negamax on tic-tac-toe: 549,946 calls, 255,168 leaves
             (131,184 X wins, 77,904 O wins, 46,080 draws), value 0. The same
             recursion memoized on the board string: 16,168 calls, 5,478
             distinct positions, of which 958 terminal. Both runs together took
             under one second. Distinct positions by number of marks 0–9: 1, 9,
             72, 252, 756, 1,260, 1,520, 1,140, 390, 78. All nine first moves
             for X have value 0. After X takes a corner, only the centre draws
             for O (the other 7 replies lose). After X takes an edge, O draws
             with the centre, the two adjacent corners and the opposite edge (4
             of 8). After X takes the centre, O draws with any corner and loses
             with any edge. Three-pile normal-play Nim with piles 0–15: negamax
             losing positions coincide with binary-XOR zero (0 mismatches); 35
             losing sets with no empty pile and 15 of form 0, n, n, out of 680
             sets of nonzero piles, as Bouton states.
```

## Contradictions

- **Zermelo versus backward induction.** The commission names "Zermelo 1913,
  or von Neumann–Morgenstern" as the source that introduced backward
  induction. Schwalbe and Walker (§2 p. 3) find that Zermelo used a
  non-repetition argument, not backward induction, and date the first
  backward-induction proof to von Neumann and Morgenstern (1944). The textbook
  attribution they contest (Binmore 1992, quoted §1 p. 1) is the common one.
  Zermelo (p. 501) does frame the problem as a position's value and best move,
  so he can be credited with the question, not with the recursion. Schwalbe
  and Walker hedge the von Neumann–Morgenstern priority ("seems to be").
- **"Optimal strategies are pure" overstates the result.** Von Neumann and
  Morgenstern prove the game is strictly determined (§15.6.1): a saddle point
  exists among pure strategies. That shows a pure optimal strategy exists and
  no mixing is needed. It does not make every optimal strategy pure. Wherever
  two moves tie (after X takes an edge, O has four drawing replies per the
  throwaway check), any mixture of them is also optimal. The safe wording is
  that pure strategies suffice.
- **Minimax play is defensive.** Knuth and Moore (pp. 295–296), Sutton and
  Barto (§1.5 p. 8) and von Neumann and Morgenstern (§17.10.2 p. 164) all say
  the minimax move need not be best against a fallible opponent. Von Neumann
  and Morgenstern (§15.8.3 p. 128) also argue that in a zero-sum two-person
  game the opponent's irrationality "can never harm a player". The two claims
  are consistent: the minimax strategy guarantees at least the value against
  anything, but does not exploit mistakes. Sutton and Barto add that dynamic
  programming against a fully specified opponent policy gives the best reply
  to that opponent, which is the standard MDP with the opponent inside the
  transition.
- **§17.10.3's "permanently optimal pure strategies".** Von Neumann and
  Morgenstern define a permanently optimal strategy as optimal against every
  opponent strategy (§17.10.1–17.10.2, via (17:14)). They assert without
  proof that perfect-information games have permanently optimal pure
  strategies (p. 164). The researcher's reading, not a source: this cannot
  hold literally when two equally valued moves each lead to a subtree where a
  different opponent strategy blunders, because no single pure choice is best
  against both opponents. This also conflicts with Sutton and Barto §1.5. Do
  not cite §17.10.3 for "minimax is optimal against every opponent".
- **Negamax assumes strict alternation and zero-sum scoring.** Knuth and
  Moore's setting has "the players moving alternately", with the other
  player's value −f(p) (§1 p. 294). In Dots-and-Boxes a player who completes a
  box "must then draw another line" (Barker and Korf, Introduction), so the
  sign flips only when the mover changes. Von Neumann and Morgenstern note
  that the zero-sum argument fails with non-constant sums or more than two
  players (p. 128 n. 1). Chance moves are handled by averaging without a sign
  change (§15.5.3, (15:8)). Neither tic-tac-toe nor Nim has extra turns or
  chance.
- **The state must carry the side to move.** Zermelo (p. 501) counts positions
  as different depending on who is to move. In tic-tac-toe the board
  determines it (equal counts of X and O means X to move). In Nim it does not
  matter, because the game is impartial: the value for the player to move
  depends only on the piles (Bouton's rule has no player label). This bears on
  the memo key.
- **Terminal values are from the mover's view.** Knuth and Moore's f(p) is
  "the value of this position to the player whose turn it is to play from p"
  (p. 294). At a tic-tac-toe position with a completed line, the player to
  move has lost (−1). At an empty Nim table the player to move has lost (the
  opponent took the last counter, Bouton §1).
- **Counts depend on definitions.** 549,946 counts every node of the game
  tree, including internal ones; 255,168 counts complete games (leaves);
  5,478 counts distinct positions; 765 counts positions up to rotation and
  reflection (Lomont; OpenSpiel). 16,168 counts nodes examined by a memoized
  search when cache hits are counted; the cache holds 5,478 (Lomont). Games up
  to symmetry are 26,830 or 31,896 depending on which games are called
  equivalent (Bottomley, "Further comments").
- **"Negamax" spelling.** Knuth and Moore print "negmax" on p. 295 and
  "negamax" on p. 299.
- **Misère Nim.** Bouton's main rule is for normal play (the last counter
  wins). Under the misère rule (last counter loses) the safe set changes when
  only piles of one remain (§6 p. 39). A Nim solver checked against Bouton has
  to use normal-play terminal scoring, or §6's modified rule.
- **First-move value map.** The commission suggests "a value map of first
  moves". For tic-tac-toe under +1/0/−1 scoring that map is all zeros
  (throwaway check; consistent with the game value 0). O's replies after a
  corner, edge or centre opening vary (see the throwaway results and
  OpenSpiel's test_win). A depth-sensitive score would also vary, but no
  source opened defines one.

## Numbers

```text
Figure: tic-tac-toe game value 0 (draw under perfect play)
Owner:  OpenSpiel minimax_test.py (alpha_beta_search returns 0.); supported by
        Lomont (perfect players draw 100,000 of 100,000) and Galvin
        (secondary, citing Winning Ways vol. 2 ch. 22)
Scope:  3×3 board, X moves first, value for the first player

Figure: 255,168 complete games of tic-tac-toe
Owner:  Bottomley (hand enumeration); matched by Lomont (leaf nodes)
Scope:  all move sequences ending at a line of three or a full board, no
        symmetry reduction

Figure: 131,184 X wins / 77,904 O wins / 46,080 draws (of 255,168 games)
Owner:  Bottomley (by length); Lomont (totals)
Scope:  same set of games; outcome counts of sequences, not probabilities of
        real play

Figure: games by length: wins on move 5: 1,440; move 6: 5,328; move 7: 47,952;
        move 8: 72,576; move 9: 81,792; draws (move 9): 46,080
Owner:  Bottomley
Scope:  same set; odd moves are X wins, even moves O wins (full series for a
        chart)

Figure: 549,946 nodes in the full tic-tac-toe game tree
Owner:  Lomont (table); OpenSpiel get_all_states_test.py (histories, terminals
        included)
Scope:  every node including root, internal and terminal

Figure: 5,478 distinct tic-tac-toe positions
Owner:  Lomont; OpenSpiel get_all_states_test.py (states keyed by board)
Scope:  positions reachable in legal play from the empty board, terminals and
        empty board included

Figure: 16,168 nodes examined by a memoized (hashed) search
Owner:  Lomont
Scope:  full solve from the empty board, counting cache hits as examined nodes

Figure: 765 positions and 2,271 nodes examined with symmetry also removed
Owner:  Lomont (both); 765 also reported for Schaefer by Bottomley
Scope:  positions up to the 8 rotations and reflections of the square

Figure: 26,830 games up to symmetry (or 31,896 under another equivalence)
Owner:  Schaefer, as reported by Bottomley (Schaefer's page not opened)
Scope:  games up to rotation and reflection

Figure: 362,880 = 9! orderings of the nine cells (upper bound on games)
Owner:  Bottomley
Scope:  orderings, not games

Figure: 958 terminal tic-tac-toe positions
Owner:  none opened; researcher's throwaway check only
Scope:  distinct positions with a completed line or a full board

Figure: 35 safe three-pile Nim combinations with all piles 1–15; plus 15 of
        form 0, n, n
Owner:  Bouton §4 p. 38
Scope:  normal-play Nim, unordered piles below 16

Figure: 2^(n−1)(2^(2n) − 1)/3 unordered sets and (2^(n−1) − 1)(2^n − 1)/3
        safe sets; for n = 4, 680 and 35
Owner:  Bouton §3 pp. 37–38
Scope:  three nonzero piles each below 2^n

Figure: Knuth–Moore example tree: 3^4 = 81 leaves, root value 2; F1 examines
        36 of 81 terminal positions; F2 makes 5 deep cutoffs
Owner:  Knuth and Moore §3 pp. 298–299
Scope:  their illustrative uniform tree with leaf values from digits of π

Figure: 4×4 Connect-Four value: tie; 161,029 positions on a 4-wide, 4-high
        board
Owner:  Tromp
Scope:  four in a row with gravity; not connect-three

Figure: open-spiel 2.0.2, 12 August 2026, Python >= 3.11, wheels to CPython
        3.14; pettingzoo 1.28.0, 30 November 2026, Python >= 3.11, < 3.15;
        Python docs 3.15.3
Owner:  PyPI JSON records; docs.python.org page title
Scope:  as of 2 January 2027
```

## Limits

- No source opened coined the word "negamax". Knuth and Moore use it (and
  "negmax") without claiming it, and contrast it with the usual Max/Min
  formalism.
- Kuhn (1953), "Extensive Games and the Problem of Information", not opened.
  It is the usual citation for pure-strategy equilibria in general finite
  perfect-information games, and per Schwalbe and Walker the first to tie
  Zermelo to induction. The lesson's zero-sum case is fully covered by von
  Neumann and Morgenstern §15.
- Tic-tac-toe's draw value rests on OpenSpiel's test, Lomont's play-off, a
  secondary note (Galvin) and Sutton and Barto's "a skilled player can play so
  as never to lose". Winning Ways was not opened.
- No published source opened gives the value of each first move or of O's
  replies. Only the throwaway check and one OpenSpiel test case (X centre, O
  edge: X wins) support them. The writer's solver output must carry these on
  the page.
- No published source opened gives the 958 terminal positions.
- No published value found for 4×4 connect-three. Tromp's table covers
  four-in-a-row only (4×4 is a tie).
- Schaefer's own pages were not opened. Figures 765 and 26,830 come through
  Bottomley and, for 765, Lomont's independent computation.
- Publisher copies of Knuth–Moore (ScienceDirect, 403), Bouton (JSTOR) and
  Schwalbe–Walker (GEB) are gated. Reachable scans or the working paper were
  read and are named in each entry. The GEB version may differ in wording
  from the 1997 discussion paper quoted here.
- Von Neumann and Morgenstern were read in the 1953 third-edition scan. Page
  numbers are that printing's; whether the 1944 pagination is identical was
  not checked.
- Who first used a transposition table is not settled by what was read.
  Zobrist (1970) credits the Greenblatt program with a 32K hash table of
  positions before his own hashing method.

## Source assets

```text
Asset: Knuth–Moore eq. (1) and eqs. (3)–(5), p. 295 of the scan
Shows: the negamax recursion printed beside the Max/Min pair and G(p) = −F(p)
Crop:  keep eq. (1) through eq. (5) with the sentence "It is easy to prove by
       induction…"; omit the page header; the scan shows a stray "V" after
       F(p) in eq. (3) that a crop should not draw attention to
```

```text
Asset: Knuth–Moore Fig. 1, "Complete evaluation of a game tree", p. 299 of the
       scan
Shows: negamax values with alternating signs propagating up a 3-ary depth-4
       tree to the root value 2
Crop:  keep the whole tree and its caption; the scan is noisy, so a redrawn
       figure citing it may read better
```

```text
Asset: von Neumann–Morgenstern formula (15:8), §15.5.3, p. 122
Shows: one operator per move type (average at chance, Max for player 1, Min
       for player 2), the bridge to the Bellman optimality equation
Crop:  keep (15:8) with its three cases; the archive.org page image is the
       source, since the OCR text is garbled
```

```text
Asset: Bouton's table of the 35 safe combinations, §4, p. 38
Shows: the complete list a three-pile Nim solver must reproduce as its losing
       positions with no empty pile
Crop:  keep the §4 heading, the full table and the sentence adding the 15
       combinations 0, n, n
```

```text
Asset: Bouton's binary column example 9, 5, 12, §2, p. 36
Shows: the safe-combination test by column parity
Crop:  keep the three binary rows and the sentence "or 9, 5, 12 is a safe
       combination"
```

```text
Asset: Sutton and Barto afterstate figure, §6.8, p. 137
Shows: two different position–move pairs producing the same tic-tac-toe
       position, the reason memoizing positions saves work
Crop:  keep both boards and the arrow to the shared afterposition; omit the
       surrounding text column
```

```text
Asset: Lomont's table of search reductions
Shows: 549,946 nodes for the full tree versus 16,168 examined and 5,478
       retained with hashing, and 765 with symmetry
Crop:  keep the header row and all three data rows
```

```text
Asset: Bottomley's table of games by length
Shows: how the 255,168 games split across moves 5–9 and draws
Crop:  keep all seven rows including the total
```

```text
Asset: Tromp's results table by board size
Shows: Connect-Four values for widths 4–11 and heights 4–11
Crop:  keep the legend line; it matters only if a Connect-style board is
       chosen
```

- Zermelo (1913): None found (text only).
- Schwalbe and Walker: None found (text only).
- OpenSpiel tests and module: None found (code; quote lines instead).
- Python functools documentation: None found.
- PettingZoo documentation: None found for this lesson.
- Galvin: None found that bears on 3×3.
- Barker and Korf: None found that bears on this lesson.
- Zobrist: None found.

## Discarded

- https://www.mathematik.uni-muenchen.de/~spielth/artikel/Zermelo.pdf: not
  Zermelo's paper but Christoph Eichhorn's 2004 German essay about it; a
  secondary summary superseded by the original and by Schwalbe and Walker.
- https://ojs.aaai.org/index.php/AAAI/article/download/8144/8003: intended
  PDF of Barker and Korf's 2012 AAAI paper; returned 404. The 2011 paper
  (article 8046) states the same rule and definition and was used instead.
- Sutton and Barto §16.2 (Samuel's checkers, "Shannon's minimax procedure"):
  read far enough to see it is history of minimax in programs, which the
  commission does not ask for.
