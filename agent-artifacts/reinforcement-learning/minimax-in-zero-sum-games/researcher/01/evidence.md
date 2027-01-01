# Evidence: minimax-in-zero-sum-games (researcher 01)

## Open questions for the orchestrator

1. **Palacios-Huerta (2003) full text was not read.** The Review of Economic
   Studies version is paywalled (academic.oup.com returns 403 to scripts; the
   article page offers 24-hour purchase). Auto mode blocked two attempts to read
   non-publisher copies: a course-hosted PDF at u-cursos.cl and a working-paper
   copy at dklevine.com. The author's own website lists the paper at
   `http://www.palacios-huerta.com/docs/professionals.pdf`, but every request to
   that site returned an upstream 503 from about 06:20 to 06:34 UTC on
   2027-01-01, and the Wayback Machine was unreachable through the proxy.
   **Choice made:** I recorded no 2003 figure. The clean 2 × 2 case comes from
   Chiappori, Levitt and Groseclose (2002), Table 1. A second clean 2 × 2 comes
   from Palacios-Huerta's own 2017 restatement of his extended dataset (9,017
   kicks), which I read at the publisher. If the page must quote the 2003 table,
   someone has to open the author's copy once his site is back, or approve
   access, and add the figures with their table numbers.
2. **The centre action.** No study prints a three-action payoff matrix that can
   be used as is. **Choice made:** the most defensible 3 × 3 follows CLG's own
   model matrix (p. 1141). Its four side entries come from CLG Table 1, and its
   centre entry is the 84 percent the text gives on p. 1141. The page must call
   it "built from CLG's figures under CLG's model", not "CLG's matrix". CLG
   Table 4 is a printed 3 × 3, but its goalie-stays row rests on 11 kicks (see
   Contradictions).

## What the evidence supports

Every part of the lesson can be sourced apart from the 2003 paper's numbers.
Von Neumann states the theorem on p. 305 of the 1928 paper and proves it in
Section III, which begins on p. 307. Karlin and Peres give the theorem, the two
game LPs, the LP duality theorem with its proof, and the statement that minimax
follows from duality. All of it is in one free, author-hosted PDF. Chiappori,
Levitt and Groseclose (AER 2002) print a clean 2 × 2 scoring matrix (Table 1):
kicks to the natural side score 63.6 percent when the goalie guesses right and
94.4 percent otherwise, and kicks to the opposite side score 43.7 and 89.3
percent. The equilibrium of that matrix is not uniform. The kicker goes natural
about 60 percent of the time and the goalie about 66 percent. CLG's Proposition 1
sets a threshold on centre kicks, and I checked that the threshold equals the
value of that 2 × 2 game. The centre's 84 percent exceeds it, so the centre
enters the equilibrium and the LP is needed. Palacios-Huerta's 2017 article
gives a second clean 2 × 2 from 9,017 kicks. Its observed mixes sit within one
percentage point of the minimax prediction. Exploitability is defined per
strategy, exactly as the commission frames it, in Johanson, Zinkevich and
Bowling (NeurIPS 2007) and Johanson et al. (IJCAI 2011). OpenSpiel's
"exploitability" is a profile-level average (NashConv divided by the number of
players), which is a different quantity. SciPy 1.18.1 is the current stable
release, and `linprog` defaults to `method='highs'`. The evidence is thin in
three places. The 2003 paper is unread. CLG warn that their aggregate tables
pool heterogeneous kicker-specific games, so any single matrix is a stylized
average. The 2017 article never says which of its L and R is the kicker's
natural side.

## Sources

### 1. von Neumann (1928)

```text
URL:         https://eudml.org/doc/159291  (EuDML record: J. v. Neumann, "Zur Theorie der
             Gesellschaftsspiele", Mathematische Annalen 100 (1928), 295–320).
             Free scan: https://gdz.sub.uni-goettingen.de/dms/resolveppn/?PPN=GDZPPN002272717
             (Göttingen digitization, resolves to volume PPN235181684_0100).
             DOI 10.1007/BF01448847 (Springer; redirects to a login).
Kind:        primary. The paper in which the theorem is stated and proved.
Establishes: firsthand, the statement and its setting.
Paraphrase:  Section II ("Der Fall n = 2"), ¶1 (p. 302): two players pick x and y. S1
             receives g(x, y) and S2 receives −g(x, y). ¶2 (pp. 303–304): in pure choices
             Max_x Min_y g ≤ Min_y Max_x g, and the two usually differ, so the outcome
             depends on which player is "seen through" (durchschaut). ¶3 (p. 304): each
             player picks probabilities ξ_p ≥ 0 (η_q ≥ 0) summing to 1 and draws an action
             from an urn, giving the expected payoff h(ξ, η) = Σ_p Σ_q g(p, q) ξ_p η_q,
             a bilinear form. p. 305: "we will prove in Section 3 that the relation
             Max_ξ Min_η h(ξ, η) = Min_η Max_ξ h(ξ, η) holds for all bilinear forms".
             ¶4 (p. 305): the common value is called M. 𝔄 and 𝔅 are the sets of optimal
             ξ and η, and by choosing from 𝔄, S1 is sure of at least M whatever S2
             does. p. 306: a symmetric game (skew-symmetric matrix) has M = 0. In both
             of his examples the optimal mix is uniform (1/2, 1/2 and 1/3, 1/3, 1/3).
             Footnote 9 (p. 306): Borel's January 1927 note had posed the question for
             symmetric games, and von Neumann writes that his result answers it.
Locators:    Statement: p. 305 (Section II, ¶3 end and ¶4). Proof: Section III, "Beweis
             des Satzes Max Min = Min Max", from p. 307.
Quote:       "Max_ξ Min_η h(ξ, η) = Min_η Max_ξ h(ξ, η)" (p. 305), the theorem as printed.
```

The GDZ download carries terms: "Publication and/or broadcast in any form
(including electronic) requires prior written permission from the Goettingen
State- and University Library." Cite the scan freely. Do not capture an image
from it without permission (see Source assets).

### 2. Karlin and Peres, *Game Theory, Alive* (recommended standard text)

```text
URL:         https://homes.cs.washington.edu/~karlin/GameTheoryBook.pdf  (author-hosted
             PDF, dated December 13, 2016, each page stamped "Licensed to AMS").
             Publisher: American Mathematical Society, 2017. The AMS book pages returned
             403 to every request, so I could not confirm series, volume or ISBN there.
Kind:        secondary. A textbook reporting von Neumann's theorem. It owns its own
             definitions, LP formulations and proofs.
Establishes: a modern statement, the LP formulation, LP duality with proof, and the
             link between the two.
Paraphrase:  §2.2 (pp. 36–37): an m × n payoff matrix A, mixed strategies as the
             simplices Δm and Δn, and expected payoff xᵀAy. Eq. (2.2): a player using x
             can guarantee min_y xᵀAy = min_j (xᵀA)_j "since for any z ∈ Rⁿ, we have
             min_{y∈Δn} zᵀy = min_j z_j". This supports "a best response can be a pure
             action". Definition 2.2.1: safety strategy and safety value (their names
             for maximin). Theorem 2.3.1, Von Neumann's Minimax Theorem (p. 37): for any
             m × n A there is a number V, the value, with max_x min_y xᵀAy = V =
             min_y max_x xᵀAy (2.3). Remark 2.3.2(1): the inequality max min ≤ min max
             (2.4) is the easy direction. Definition 2.5.1 (p. 43): Nash equilibrium in
             a zero-sum game. Proposition 2.5.3 (p. 43): equilibrium ⇔ the equalization
             conditions (2.11)–(2.12) ⇔ both strategies optimal. §2.6 (pp. 45–47):
             proof by the Separating Hyperplane Theorem (Theorem 2.6.2).
             Appendix A.1 (p. 333): player I's LP (A.1): maximize V subject to xᵀA ≥ Veᵀ,
             Σx_i = 1, x ≥ 0. Player II's LP (A.2): minimize V subject to Ay ≤ Ve,
             Σy_j = 1, y ≥ 0. A.2.1 (p. 335): the two LPs have the same optimal value,
             "a special case of the cornerstone of linear programming, the Duality
             Theorem". A.2.2 (pp. 335–336): primal (P) max cᵀx, Ax ≤ b, x ≥ 0 and dual
             (D) min bᵀy, yᵀA ≥ cᵀ, y ≥ 0. Theorem A.2.2: weak duality, and equal
             optima when both are feasible. Corollary A.2.4: complementary slackness.
             A.2.4 (p. 338): proof of the Duality Theorem. A.3 Notes (p. 341): "We
             showed that the Minimax Theorem follows from linear programming duality.
             In fact, the converse also holds". Exercise A.1: "Prove that linear
             programs (A.1) and (A.2) are dual to each other."
Locators:    Page numbers are those of the 2016 author PDF. Printed pagination was not
             checked.
Quote:       none needed.
```

The text does not write out the dual conversion of (A.1) into (A.2). It leaves
that step as Exercise A.1, so the lesson has to derive it in full.

### 3. Shoham and Leyton-Brown, *Multiagent Systems* (alternative text)

```text
URL:         http://www.masfoundations.org/download.html  (the authors ask that the PDF
             not be linked directly). Cambridge University Press, 2009. Free PDF is
             "Revision 1.1", with pagination different from the print book.
Kind:        secondary. A textbook.
Establishes: the names and the LP, but a proof that does not use duality.
Paraphrase:  Section 3.4.1 (p. 73): Definition 3.4.1 maxmin strategy and maxmin value,
             with the margin term "security level". Definition 3.4.2 minmax (p. 74).
             Theorem 3.4.4, "Minimax theorem (von Neumann, 1928)" (pp. 74–75): in any
             finite two-player zero-sum game, in any Nash equilibrium each player
             receives a payoff equal to both his maxmin and his minmax value. The proof
             starts from the existence of a Nash equilibrium (Theorem 3.3.22), not from
             LP duality. Consequences (p. 75): player 1's maxmin value is "the value of
             the game", and the maxmin profiles are exactly the Nash equilibria.
             Footnote 5 says von Neumann used different terminology and a different
             proof. Figure 3.13 (pp. 75–76): Matching Pennies payoff as a saddle.
             Section 4.1 (pp. 89–90): LP (4.1)–(4.4), minimize U1* subject to
             Σ_k u1(a1^j, a2^k) s2^k ≤ U1* for all j, with s2 a probability vector; this
             yields player 2's equilibrium strategy. LP (4.5)–(4.8) maximizes U1* for
             player 1 and "corresponds to the dual of player 2's program". Appendix B.1
             (pp. 469–471) defines the primal and dual LP but gives no proof of strong
             duality.
Locators:    Revision 1.1 PDF pages as given.
Quote:       none.
```

### 4. Chiappori, Levitt and Groseclose (2002)

```text
URL:         https://www.aeaweb.org/articles?id=10.1257/00028280260344678  (American
             Economic Review 92(4), September 2002, pp. 1138–1151. DOI resolves to
             pubs.aeaweb.org, which is gated.) Full text read at the author-hosted copy
             https://pricetheory.uchicago.edu/levitt/Papers/ChiapporiGrosecloseLevitt2002.pdf
Kind:        primary. The authors assembled the data and own every table.
Establishes: firsthand: the game model, the matrices, the mixing frequencies and the tests.
             Affiliations (p. 1138 note): P.-A. Chiappori and S. Levitt, Department of
             Economics, University of Chicago. T. Groseclose, Graduate School of
             Business, Stanford University.
Paraphrase:  Data: 459 kicks, "virtually every penalty kick" in the French first league
             over two years and the Italian first league over three (p. 1144). The
             Table 3 note gives French 1997–1999 and Italian 1997–2000. 162 kickers and
             88 goalies. Directions are reversed for left-footed kickers, so "left" means
             the kicker's natural side. About 85 percent of kickers are right-footed
             (p. 1140). Model (p. 1141): both strategy spaces are {L, C, R}. The kicker's
             scoring probability is P_S when the goalie picks the same side S, p_S > P_S
             when the goalie goes the other way or stays, μ for a centre kick when the
             goalie jumps, and 0 for a centre kick when the goalie stays. Proposition 1
             (p. 1142): the equilibrium is unique. If μ ≤ (p_L p_R − P_L P_R)/(p_R + p_L
             − P_L − P_R), both players randomize over {L, R} only. Otherwise both
             randomize over {L, C, R}. The proof is referred to a 2000 working paper.
             Proposition 2 (p. 1142): among other properties, the kicker chooses C more
             often than the goalie and chooses his natural side less often than the
             goalie. Sections I.C and II (pp. 1142–1143): with heterogeneous kicker–goalie pairs, equal
             scoring across sides does not survive aggregation, and selection bias should
             make aggregate scoring higher for centre kicks. Observed (p. 1147): kickers
             go centre 79 times and goalies stay 11 times. Goalies go left on 56.6 percent
             of kicks and kickers on 44.9 percent. Left–left is the most common cell.
             Footnote 21: conditional on a side, goalies go left 58 percent and kickers
             54 percent. p. 1148: goalies' success varies only between 72.7 and 76.2
             percent across actions. Kickers score most when kicking centre (above 80
             percent), which the authors attribute to the selection bias. Tests (Tables
             5–6, pp. 1149–1150): the authors cannot reject identical goalies, and cannot
             reject equal scoring across directions jointly at 5 percent. For individual
             kickers, 5 of 27 reject at 10 percent against 2.7 expected by chance, "there
             is evidence that a subset of individual kickers may not be playing
             optimally". The authors note "some of our tests have relatively low power"
             (p. 1140).
Locators:    Model matrix p. 1141. Table 1 p. 1141. Centre figure: text p. 1141.
             Proposition 1 p. 1142. Table 3 p. 1146. Frequencies text p. 1147.
             Table 4 p. 1148. Table 6 p. 1150. Conclusion Section IV, p. 1150.
Quote:       "The empirical results are consistent with the predictions of the model. We
             cannot reject that players optimally choose strategies, conditional on the
             opponent's behavior." (Section IV, p. 1150), which is their verdict on
             minimax play.
```

Table 1, "Observed scoring probabilities, by foot and side" (p. 1141), exactly
as printed:

| Kicker | Goalie: correct side | Goalie: middle or wrong side |
|---|---|---|
| Natural side ("left") | 63.6 percent | 94.4 percent |
| Opposite side ("right") | 43.7 percent | 89.3 percent |

Text, p. 1141: the scoring probability when the goalie makes the wrong choice "is
92 percent for a kick to one side versus 84 percent for a kick in the middle."

Table 3, "Observed matrix of shots taken" (p. 1146). Rows are the goalie and
columns the kicker; counts as printed:

| Goalie \ Kicker | Left | Middle | Right | Total |
|---|---|---|---|---|
| Left | 117 | 48 | 95 | 260 |
| Middle | 4 | 3 | 4 | 11 |
| Right | 85 | 28 | 75 | 188 |
| Total | 206 | 79 | 174 | 459 |

Table 4, "Observed matrix of outcomes: percentage of shots in which a goal is
scored" (p. 1148). Rows are the goalie and columns the kicker, as printed:

| Goalie \ Kicker | Left | Middle | Right | Total |
|---|---|---|---|---|
| Left | 63.2 | 81.2 | 89.5 | 76.2 |
| Middle | 100 | 0 | 100 | 72.7 |
| Right | 94.1 | 89.3 | 44.0 | 73.4 |
| Total | 76.7 | 81.0 | 70.1 | 74.9 |

CLG print the goalie as the row player. Transpose before using the kicker as the
maximizing row player.

### 5. Palacios-Huerta (2003), bibliographic record only

```text
URL:         https://academic.oup.com/restud/article/70/2/395/1586790
             (DOI 10.1111/1467-937X.00249)
Kind:        primary for its dataset and tests. Full text NOT read (see Open questions).
Establishes: only the bibliographic facts and the abstract, from the OUP page and the
             RePEc record (https://econpapers.repec.org/RePEc:oup:restud:v:70:y:2003:i:2:p:395-415).
Paraphrase:  "Professionals Play Minimax", Ignacio Palacios-Huerta (Brown University at
             the time), Review of Economic Studies 70(2), April 2003, 395–415. The
             abstract says it tests the minimax theorem with penalty kicks, a one-shot
             two-person zero-sum game played by experts. Winning probabilities are
             statistically identical across strategies, choices are serially
             independent, and the tests have power against disequilibrium alternatives.
             It calls this the first time both implications are supported under natural
             conditions.
Locators:    abstract only. No table number, matrix or frequency verified.
Quote:       none.
```

### 6. Palacios-Huerta (2017), "Strictly Competitive Strategic Situations"

```text
URL:         https://www.mintur.gob.es/Publicaciones/Publicacionesperiodicas/EconomiaIndustrial/RevistaEconomiaIndustrial/403/PALACIOS%20HUERTA.pdf
             (Economía Industrial no. 403, 2017, pp. 19–28, on the publisher's site.
             WebFetch got 403. A browser-agent request returned the PDF.)
Kind:        primary. The author presents his own extended dataset and tests. Note 1 says
             the survey draws on his book Beautiful Game Theory (Princeton, 2014),
             "although it differs, sometimes markedly, from the original publication".
Establishes: firsthand, a 2 × 2 matrix, predicted and actual mixes, and the tests on 9,017
             kicks. It repeats the 2003 claim in its own words.
             Affiliation: London School of Economics and Ikerbasque Foundation at UPV/EHU.
Paraphrase:  p. 20: states the minimax theorem and sets up the 2 × 2 model, with π_ij
             the kicker's scoring probability for kicker choice i ∈ {L, R} and goalkeeper
             choice j ∈ {L, R} ("L = left, R = right"). p. 21: the game has a unique mixed
             equilibrium when π_LR > π_LL < π_RL and π_RL > π_RR < π_LR. The goalkeeper's
             g_L equalizes the kicker's two payoffs, and the kicker's k_L equalizes the
             goalkeeper's. p. 22: 9,017 kicks, September 1995 – June 2012, from
             professional games in Spain, Italy, England and other countries. The
             observed mix is "virtually identical to the theoretical predictions".
             pp. 23–24, Table 1 "Pearson and Runs Tests" (source Palacios-Huerta 2014):
             40 players (20 kickers, 20 goalkeepers). Equal payoffs are rejected for 2
             players at 5 percent (David Villa, Frank Lampard) and for 4 at 10 percent.
             The aggregate Pearson statistic is 36.535 (p = 0.627), 20.96 for kickers
             (p = .399) and 15.58 for goalkeepers (p = 0.742). The runs test rejects
             randomness for 3 players at 5 percent and 4 at 10 percent. p. 25: "the
             results of the tests are remarkably consistent with equilibrium play in
             every respect ... These results, which extend Palacios-Huerta (2003),
             represent the first time that both implications of von Neumann's (1928)
             Minimax Theorem are supported in real life." Note 2 (p. 27): "It could
             perhaps be modelled as a 3x3 game as well. Chiappori et al. (2000),
             however, study the aggregate predictions of this zero-sum game ... and
             conclude that the availability of C as an action is not an issue ... This
             means that a penalty kick may be basically described as a two-action game."
Locators:    2 × 2 template "TABLE 1", p. 20. Numeric matrix and frequencies unnumbered,
             p. 22. A second table also labelled "TABLE 1" (Pearson and Runs Tests), p. 24.
Quote:       the p. 25 sentence above, where the wording is the author's claim.
```

Unnumbered matrix, p. 22, exactly as printed. Rows are the kicker's k_L and
1 − k_L, columns the goalkeeper's g_L and 1 − g_L. Each cell gives (kicker
scores %, goalkeeper no-score %):

| | g_L | 1 − g_L |
|---|---|---|
| k_L | 59.11, 40.89 | 94.10, 5.90 |
| 1 − k_L | 93.10, 6.90 | 71.22, 28.78 |

Frequencies, p. 22, exactly as printed:

| | g_L | 1 − g_L | k_L | 1 − k_L |
|---|---|---|---|---|
| Nash predicted | 40.23% | 59.77% | 38.47% | 61.53% |
| Actual | 41.17% | 58.83% | 38.97% | 61.03% |

### 7. Johanson, Zinkevich and Bowling (2007), the per-strategy definition

```text
URL:         https://proceedings.neurips.cc/paper/2007/hash/6e7b33fdea3adc80ebd648fffb665bb8-Abstract.html
             ("Computing Robust Counter-Strategies", Advances in Neural Information
             Processing Systems 20, NIPS 2007)
Kind:        primary for the definition as these authors state it. It is not evidence
             that they coined the term.
Establishes: firsthand, the definition used in computer poker by 2007.
             Authors: Computing Science Department, University of Alberta.
Paraphrase:  The value of the game to player 1, v1, is player 1's expected utility in
             equilibrium. "In a zero-sum extensive game, the exploitability of a
             strategy σ1 ∈ Σ1 is: ex(σ1) = max_{σ2∈Σ2} (v1 − u1(σ1, σ2))." A strategy
             exploitable by no more than ε is ε-safe. An ε-Nash equilibrium is a pair of
             ε-safe strategies. The paper reports poker programs' exploitability in
             mb/h (e.g., a program "exploitable for over 2000 mb/h").
Locators:    Section 2 "Background", Eq. (2), second page of the paper.
Quote:       the definition above, as printed.
```

### 8. Johanson, Waugh, Bowling and Zinkevich (2011)

```text
URL:         https://www.ijcai.org/proceedings/2011/54  ("Accelerating Best Response
             Calculation in Large Extensive Games", Proceedings of IJCAI 2011,
             pp. 258–264. PDF: https://www.ijcai.org/proceedings/2011/0054.pdf)
Kind:        primary for its definitions.
Establishes: firsthand, both the per-strategy and the profile definitions.
Paraphrase:  Two-player zero-sum games have a game value v_i. "we use the term
             exploitability to refer to the difference ε_i(σ_i) = v_i − u_i(σ_i,
             b_−i(σ_i))" (Eq. 2), where b_−i(σ_i) is a best response. For a profile,
             when players alternate positions so that the value of the pair is zero,
             ε(σ) = [u2(σ1, b2(σ1)) + u1(b1(σ2), σ2)] / 2 (Eq. 3). Computing a best
             response gives a strategy's worst-case performance.
Locators:    Section 2 "Background", p. 259, Eqs. (2)–(3).
Quote:       "The exploitability of a strategy is thus how much additional utility is
             lost to a worst-case adversary by playing σi, instead of a strategy that
             achieves the game's value. A strategy is unexploitable, or optimal, if this
             difference is zero." (p. 259). It matches the commission's idea word for word.
```

### 9. Lanctot et al., OpenSpiel

```text
URL:         https://arxiv.org/abs/1908.09453  ("OpenSpiel: A Framework for
             Reinforcement Learning in Games", arXiv v6, 26 Sep 2020. Authors from
             DeepMind, Google and the University of Alberta.)
Kind:        primary for OpenSpiel's definitions.
Establishes: the profile-level metric the field now reports.
Paraphrase:  δ_i(π) = u_i(π_i^b, π_−i) − u_i(π) is player i's gain from deviating to a
             best response. NashConv(π) = Σ_i δ_i(π). "In two-player constant-sum (i.e.
             k-sum) games, a similar metric has been used": Exploitability(π) =
             NashConv(π)/|N| = (u_1(π_1^b, π_2) + u_2(π_1, π_2^b) − k)/2. "Nash
             equilibria are often considered optimal in two-player zero-sum games,
             because they guarantee maximal worst-case returns against any other
             opponent policy."
Locators:    Section 3.2.5, paragraph "Best Response and NashConv", p. 13.
Quote:       none beyond the formula.
```

### 10. SciPy `linprog` documentation (current stable)

```text
URL:         https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linprog.html
             (page title "linprog — SciPy v1.18.0 Manual" on 2027-01-01)
Kind:        primary. The project's own API reference.
Establishes: signature, default method and argument names.
Paraphrase:  scipy.optimize.linprog(c, A_ub=None, b_ub=None, A_eq=None, b_eq=None,
             bounds=(0, None), method='highs', callback=None, options=None, x0=None,
             integrality=None). It minimizes c @ x subject to A_ub @ x <= b_ub, A_eq @ x
             == b_eq, lb <= x <= ub. bounds is a sequence of (min, max) pairs, or one
             pair applied to every variable, with None for no bound, and the default
             (0, None) makes every variable non-negative. Methods: 'highs' (default),
             'highs-ds', 'highs-ipm', and 'interior-point', 'revised simplex', 'simplex'
             marked legacy. The result has x, fun, slack, con, success, status (0
             success, 1 iteration limit, 2 infeasible, 3 unbounded, 4 numerical
             difficulties), nit and message. The worked example reads res.ineqlin
             (residual and marginals, "AKA dual values / shadow prices / Lagrange
             multipliers").
Locators:    Parameters and Returns sections. The marginals appear in the Examples section.
Quote:       none.
```

### 11. SciPy on PyPI, and the SciPy 2.0.0 draft release notes

```text
URL:         https://pypi.org/project/scipy/  (JSON API read 2027-01-01)
Kind:        primary. The project's release index.
Establishes: latest stable scipy 1.18.1, uploaded 2026-08-21, requires Python >= 3.12.
             1.18.0 was uploaded 2026-06-19. A pre-release 2.0.0rc1 was uploaded 2026-12-20.
Paraphrase:  as above.
Locators:    release list.

URL:         https://scipy.github.io/devdocs/release/2.0.0-notes.html
Kind:        primary. The project's draft notes.
Establishes: "SciPy 2.0.0 is not released yet!" 2.0.0 requires Python 3.12–3.15 and
             NumPy >= 2.0.0. The optimize improvements, deprecations, expired
             deprecations and backwards-incompatible changes list no change to linprog's
             signature or default. The vendored HiGHS is now upstream release 1.16.1.
Locators:    "scipy.optimize improvements", "Deprecated features", "Expired
             Deprecations", "Backwards incompatible changes", "Other changes".
```

Researcher's check, not a citable source. On 2027-01-01, `uv run` with unpinned
`numpy` and `scipy` resolved scipy 1.18.1 and numpy 2.6.0.
`inspect.signature(linprog)` in 1.18.1 and in 2.0.0rc1 both print the signature
above. The legacy methods still run in both versions and emit a
DeprecationWarning. In 1.18.1 it reads "will be removed in SciPy 1.11.0" and in
2.0.0rc1 "will be removed in a future version of SciPy". The scripts are in the
scratchpad and are not needed for the page.

## Contradictions

- **CLG text against CLG Table 3.** The text on p. 1147 reads "goalies play
  'left' 200 times (56.6 percent of kicks)". Table 3 gives 260, and 260/459 =
  56.6 percent. The same page later says "260 jumps are made to the (kicker's)
  left". The 200 is a typo in the printed text. Use 260.
- **CLG Table 1 against Tables 3–4.** Table 1 and Tables 3–4 disagree in the
  third digit. Tables 3–4 give natural side, goalie correct, as 74/117 = 63.2
  percent (Table 1: 63.6). They give opposite side, goalie correct, as 33/75 =
  44.0 percent (Table 1: 43.7). Opposite side, goalie wrong or middle, works out
  to 89/99 = 89.9 percent (Table 1: 89.3). Natural side, goalie wrong or middle,
  works out to 84/89 = 94.4 percent and matches. The paper does not say how
  Table 1 ("by foot and side") was computed. Tables 3 and 4 agree with each
  other cell by cell: all margins reproduce from the counts. Cite each figure to
  its own table, and do not mix Table 1 and Table 4 cells in one matrix.
- **CLG warn against reading aggregate tables as one game.** Sections I.C and II
  (pp. 1142–1143) show that with heterogeneous kickers the equal-scoring prediction fails on
  aggregate data, and that aggregate centre kicks should score more because of
  selection. Table 4's totals show it: centre 81.0, left 76.7, right 70.1. Any
  matrix taken from these tables is an average over kicker-specific games. This
  does not sink the lesson's use of a stylized matrix, but the page should
  say the matrix is an average.
- **The individual-level evidence is mixed.** For individual kickers, CLG reject
  equal scoring in 5 of 27 against 2.7 expected (p. 1149). Palacios-Huerta
  (2017) rejects equal payoffs for 2 of 40 players at 5 percent and 4 at 10
  percent, the counts chance predicts (p. 23). "Professionals play minimax"
  holds on aggregate. CLG's own words allow that some individuals do not.
- **Palacios-Huerta's summary of CLG on the centre.** Note 2 of the 2017 article
  says CLG "conclude that the availability of C as an action is not an issue". I
  found no such sentence in CLG (2002), which is a different document from the
  2000 working paper he cites. CLG's own model puts C in the equilibrium support
  whenever μ exceeds the Proposition 1 threshold, and 79 of 459 kicks (17.2
  percent) go to the centre. Attribute the two-action simplification to
  Palacios-Huerta, not to CLG.
- **Goalies' centre play against the 3 × 3 built from CLG.** This is my
  computation, not a published claim. Under the CLG model matrix with Table 1
  entries and μ = 0.84, the equilibrium has the goalie staying 9.8 percent of
  the time, against 2.4 percent observed (11/459). The kicker's predicted centre
  share is 18.0 percent, against 17.2 percent observed. Against the observed
  goalie mix a centre kick scores 0.820, above the value of 0.758. If the page
  uses the empirical mix as its "fixed non-equilibrium strategy", this is the
  gap it shows. The matrix is a pooled average, so the page should present the
  gap as a property of that matrix, not as proof that goalies err.
- **Which side is natural in Palacios-Huerta (2017).** The article labels L and
  R only as left and right. Its runs-test passage (p. 23) says "nL + nr are the
  number of natural side and non-natural side choices", which read in order
  would make L the natural side. His matrix has π_RR = 71.22 > π_LL = 59.11, and
  kickers choose R 61 percent of the time. CLG find the reverse pairing for the
  natural side: it scores better when guessed (63.6 against 43.7) and is chosen
  more often (206 against 174). So R behaves like the natural side. The article
  does not settle the point. Call its actions L and R and make no natural-side
  claim.
- **Two definitions of exploitability.** The per-strategy form (Johanson et al.
  2007 Eq. 2 and 2011 Eq. 2) is v minus the worst case. The profile form (2011
  Eq. 3, OpenSpiel) averages both players' best-response gains, so in a
  zero-sum game a profile's exploitability is the mean of its two strategies'
  exploitabilities. OpenSpiel's form needs no knowledge of the value. The
  commission's idea is the per-strategy form, so cite Johanson et al. for it.
  Cite OpenSpiel only for the profile metric the field reports.
- **The two textbooks prove the theorem differently.** Shoham and Leyton-Brown
  prove Theorem 3.4.4 from Nash's existence theorem and only remark that player
  1's LP is the dual of player 2's. Karlin and Peres prove it by separating
  hyperplanes and state that it follows from LP duality (A.3 Notes), but leave
  the primal–dual check as Exercise A.1. Neither prints the duality proof
  written out for games, so the lesson derives it.
- **SciPy docs against the shipped code.** The stable docs (labelled v1.18.0)
  still say the legacy methods "will be removed in SciPy 1.11.0". They remain in
  1.18.1 and 2.0.0rc1. The docs are also labelled 1.18.0 while PyPI's latest is
  1.18.1. The page should use the default 'highs' and say nothing about the
  legacy methods.
- **Citation detail in Palacios-Huerta (2017).** Its reference list gives von
  Neumann (1928) as "pp. 295-300". EuDML gives 295–320, and the GDZ scan runs to
  p. 320. Use 295–320.

## Numbers

Published figures:

```text
Figure: 63.6% / 94.4% (natural side; goalie correct / middle or wrong); 43.7% / 89.3% (opposite side; same columns)
Owner:  Chiappori, Levitt & Groseclose (2002), Table 1, p. 1141
Scope:  scoring probability per kick; French first league (1997–1999) and Italian first league (1997–2000); left-footed kickers mirrored

Figure: 84% centre kick scores when goalie jumps; 92% side kick scores when goalie goes the wrong way
Owner:  CLG (2002), text, p. 1141
Scope:  same sample. The 84% is consistent with Tables 3–4 (64 goals in 76 centre kicks with the goalie on a side)

Figure: 459 kicks; 162 kickers; 88 goalies
Owner:  CLG (2002), p. 1144
Scope:  whole sample

Figure: kicker L/M/R = 206/79/174 (44.9% / 17.2% / 37.9%); goalie L/M/R = 260/11/188 (56.6% / 2.4% / 41.0%)
Owner:  CLG (2002), Table 3, p. 1146 (percentages 56.6 and 44.9 printed on p. 1147; the others are counts/459)
Scope:  459 kicks

Figure: Table 4 scoring % (goalie rows L/M/R × kicker cols L/M/R): 63.2, 81.2, 89.5 / 100, 0, 100 / 94.1, 89.3, 44.0
Owner:  CLG (2002), Table 4, p. 1148
Scope:  cell denominators are Table 3's counts (the M row rests on 4, 3, 4 kicks)

Figure: 5 of 27 kickers reject equal scoring at 10% (2.7 expected)
Owner:  CLG (2002), text p. 1149 and Table 6, p. 1150
Scope:  kickers with five or more kicks

Figure: π_LL 59.11, π_LR 94.10, π_RL 93.10, π_RR 71.22 (kicker scores, %)
Owner:  Palacios-Huerta (2017), Economía Industrial 403, p. 22
Scope:  9,017 kicks, Sept 1995 – June 2012, Spain, Italy, England and other countries

Figure: predicted g_L 40.23%, k_L 38.47%; actual g_L 41.17%, k_L 38.97%
Owner:  Palacios-Huerta (2017), p. 22
Scope:  same sample

Figure: aggregate Pearson 36.535 (p = 0.627) over 40 players; 2 rejections at 5%, 4 at 10%
Owner:  Palacios-Huerta (2017), pp. 23–24 (Table 1, sourced to Palacios-Huerta 2014)
Scope:  20 kickers and 20 goalkeepers with 37–82 kicks each

Figure: scipy 1.18.1 (2026-08-21); 2.0.0rc1 pre-release (2026-12-20); Python >= 3.12
Owner:  PyPI
Scope:  as of 2027-01-01
```

Derived figures. These are my own LP runs (scipy 1.18.1, default HiGHS). No
source prints them. The writer's code must reproduce any of them before the page
uses it. Matrices put the kicker in the rows.

```text
Figure: CLG Table 1 as 2×2 [[.636, .944], [.893, .437]]: kicker natural 0.5969, goalie natural 0.6636, value 0.7396
Owner:  researcher computation from CLG Table 1
Scope:  the indifference solution; the LP gives the same

Figure: CLG Proposition 1 threshold with Table 1 entries = 0.7396, identical to the 2×2 value (algebraically the same expression)
Owner:  researcher computation from CLG p. 1142 and Table 1
Scope:  centre enters the support iff μ exceeds the value of the side-only game; μ = 0.84 > 0.7396

Figure: 3×3 CLG model, Table 1 entries and μ = 0.84, [[.636,.944,.944],[.84,0,.84],[.893,.893,.437]]:
        kicker L/C/R 0.4897/0.1796/0.3308; goalie L/C/R 0.6051/0.0981/0.2969; value 0.7576
Owner:  researcher computation
Scope:  all three actions in both supports; a clean LP case

Figure: 2×2 equilibrium goalie mix (0.6636, 0, 0.3364) inside the 3×3: kicker's best reply is the centre at 0.84; goalie's exploitability 0.0824
        2×2 equilibrium kicker mix (0.5969, 0, 0.4031) inside the 3×3: exploitability 0.0180
Owner:  researcher computation
Scope:  what adding the centre takes from the side-only solution

Figure: CLG observed mixes in the 3×3: kicker (0.449, 0.172, 0.379) exploitability 0.0237; goalie (0.566, 0.024, 0.410) exploitability 0.0622 (centre kick earns 0.8199)
Owner:  researcher computation from CLG Table 3 counts
Scope:  pooled frequencies against the pooled matrix

Figure: CLG Table 4 transposed as printed: kicker L/M/R 0.4289/0.2375/0.3336; goalie 0.5953/0.0922/0.3125; value 0.7625
Owner:  researcher computation from CLG Table 4
Scope:  the printed 3×3 also solves cleanly, but see Contradictions on its M row

Figure: Palacios-Huerta 2017 matrix: kicker L 0.3847, goalie L 0.4023, value 0.8002 (reproduces his 38.47% / 40.23%)
        his actual mixes: kicker exploitability 0.0017, goalie 0.0021; uniform mixes: kicker 0.0392, goalie 0.0214
Owner:  researcher computation from Palacios-Huerta (2017) p. 22
Scope:  exploitability in scoring probability (0.0017 = 0.17 percentage points)
```

## Limits

- The 2003 Palacios-Huerta matrix, frequencies, sample size and table numbers
  are unverified, because the full text was not read (see Open questions). Do
  not print 2003 figures. Figures for the 2003 paper circulate in search
  summaries and student work and disagree with each other.
- Neither study prints a three-action payoff matrix usable as is. CLG Table 4
  is printed, but its goalie-stays row rests on 11 kicks. The usable 3 × 3 is
  built from CLG's model, Table 1, and the p. 1141 centre figure.
- The 2017 article does not say which of L and R is the natural side, or how it
  treats centre kicks.
- I did not verify the AMS print pagination for Karlin and Peres, or the AMS
  series, volume and ISBN, because the AMS pages returned 403. Page numbers are
  those of the author PDF.
- I did not establish who first used "exploitability". The earliest definition
  I opened is Johanson, Zinkevich and Bowling (2007). The page can say the term
  comes from computer-poker research, which is as far as the evidence goes.
- I did not search the wider penalty-kick literature (for example, work on
  goalkeepers' action bias) beyond the two commissioned studies.

## Source assets

```text
Asset: CLG Table 1 (p. 1141), the 2 × 2 of scoring percentages by kicker side and goalie guess
Shows: the whole 2 × 2 game in four numbers, with the natural-side asymmetry that makes the equilibrium non-uniform
Crop:  keep the title and both column heads ("Correct side", "Middle or wrong side"); AER copyright, so redraw as a table rather than capture

Asset: CLG Table 4 (p. 1148) with Table 3 (p. 1146)
Shows: the printed 3 × 3 outcome matrix and its counts; the 0 in the Middle–Middle cell and the 11-kick Middle row
Crop:  keep the notes line stating left-footed kickers are mirrored; redraw, do not capture

Asset: Karlin & Peres Figure 2.2 (p. 35), worst-case expected gain against the mixing probability for a 2 × 2 game
Shows: the lower-envelope picture the commission asks for, with the maximum at the crossing
Crop:  a model for the lesson's own SVG drawing of the penalty 2 × 2; do not reproduce the book figure

Asset: Palacios-Huerta (2017) p. 22, the matrix and the predicted-against-actual frequency rows
Shows: predicted and observed mixes side by side from one dataset
Crop:  redraw as a table; keep the 9,017-kick sample line

Asset: von Neumann (1928) p. 305, the displayed equation Max_ξ Min_η h(ξ, η) = Min_η Max_ξ h(ξ, η)
Shows: the theorem in its original notation
Crop:  the display line only. GDZ terms require written permission for electronic publication of the scan, so typeset it instead unless permission is obtained

Asset: Shoham & Leyton-Brown Figure 3.13 (pp. 75–76), Matching Pennies payoff surface as a saddle
Shows: minimax as a saddle point
Crop:  none recommended; the lesson's own drawing serves better
```

None found for OpenSpiel, Johanson et al., or the SciPy docs: their content is
formulas and API text.

## Discarded

```text
https://www.u-cursos.cl/ingenieria/2012/1/IN701/1/material_docente/bajar?id_material=612060: course-hosted copy of the 2003 paper; auto mode blocked the download as unauthorized access; not read
http://www.dklevine.com/users/levucla/professi.pdf: working-paper copy of the 2003 paper; fetch returned 503, then auto mode blocked the download; not read
http://www.palacios-huerta.com/docs/professionals.pdf: author's posted copy of the 2003 paper; every request returned an upstream 503; not read (retry recommended)
https://www.scribd.com/doc/213904836/Professionals-Play-Minimax: unauthorized upload; page did not load
https://www1.essex.ac.uk/economics/documents/eesj/lledo.pdf: 2015 University of Essex student paper with its own small dataset; does not reproduce either study's matrix; not a citable owner of any figure
https://arxiv.org/abs/2310.04797: abstract page only; about shootout conversion rates, not the commissioned matrices
https://www.semanticscholar.org/paper/d043d6a480add3ba03af4cfaa52e080289c17b19: 403; API reports the 2003 paper as closed access
https://www.nber.org/papers/w15609: 403; Levitt, List and Reiley's lab study is outside the lesson's scope
https://www.ams.org/publications/authors/books/postpub/mbk-101: 403 to all requests
https://ideas.repec.org/p/bro/econwp/2001-17.html: 2001 working-paper listing; no full text available
```
