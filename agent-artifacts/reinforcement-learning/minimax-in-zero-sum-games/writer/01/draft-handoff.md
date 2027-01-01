# Writer handoff: reinforcement-learning/minimax-in-zero-sum-games (01)

## Open questions for the orchestrator

None of these blocked the draft. Each records the choice I made.

1. **Prose length.** The rendered prose, counted the way the lesson identity says (cards, captions, table
   cells and problems in; equations, code, output, SVG text, reading bands and sources out), comes to about
   2,225 words. The commission's definitions and the full LP derivation take most of that. To get down from
   about 2,900 I cut whole pieces: the complementary-slackness derivation (a side result), a paragraph
   comparing CLG's observed goalkeeper stays (11 of 459) with the equilibrium's 9.8 percent, and a third
   problem (UCB1 against the goalkeeper's LP mix). If the editor wants to be under 2,200, the next cut I
   would make is the kicker's-mix paragraph in the last section. It is the worst-case check, though, and it
   shows that exploitability is measured against the value.
2. **Locator for mirroring.** The record puts "left-footed kickers mirrored" in the scope of CLG Table 1
   and in the p. 1140 paraphrase, but gives no separate page for it. I cited Table 1, p. 1141, which prints
   "Natural side ('left')".
3. **CLG title.** The evidence record has no title for CLG (2002). I took it from the AEA article page
   (`citation_title` meta tag, fetched 2027-01-01). It reads "Testing Mixed-Strategy Equilibria When Players
   Are Heterogeneous: The Case of Penalty Kicks in Soccer", and the authors are listed in the order
   Chiappori, Levitt, Groseclose.

## Main idea (30 words)

A zero-sum strategy is worth its worst case against a best response. Both players' best worst cases
equal the value, exploitability is the shortfall from it, and dual linear programs find it.

## Original work

The article takes CLG's published scoring rates and solves the game itself. It derives the goalkeeper's
linear program as the dual of the kicker's and checks the solver against the 2 × 2 crossing and against the
LP's own multipliers. It then uses exploitability to show what CLG's centre-kick threshold means for a
goalkeeper's two-action mix, with a removal test and with the kicker-side case that the threshold
explanation does not cover.

## Proof

`/home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/minimax-in-zero-sum-games/library/reinforcement-learning/minimax-in-zero-sum-games.html --series reinforcement-learning --repo /home/user/the-nightly-build`
returned `BLOCK: 0`, `WARN: 0`, verdict PUBLISHABLE, with the link checks on, after `nb stamp` (which
recorded words=4175, reading_minutes=18, sources=6). No warning was left on purpose.

## Checks behind the results

Every command runs from `code/`. The throwaway checks live in `code/checks/`, and their outputs are saved
next to them.

- **Seeds.** Not applicable: the LP is deterministic and the lesson runs no sampling. In their place I ran
  three solver checks.
  - Solver methods: `uv run checks/checks.py`, section 1. `highs`, `highs-ds` and `highs-ipm` return the
    same 3 × 3 mix and value, (0.4897, 0.1796, 0.3308) and 0.7576.
  - Independent check: a brute-force grid over both simplices (step 1/400, section 2). It gives max-min
    0.7572 and min-max 0.7581, which bracket the LP's 0.7576.
  - Random games: 2,000 matrices up to 7 × 7 (section 3). The row LP value equals the column LP value, and
    both LP mixes have exploitability 0, to 3e-15. The row LP's multipliers always form an optimal column
    mix, to 1e-14. This checks the duality claim beyond the penalty matrices.
- **Other cells and tables (data robustness), section 4.** A 2 × 2 built from CLG Tables 3–4 cells instead
  of Table 1 gives (0.596, 0.654, 0.740), so the equilibrium stays non-uniform. CLG's printed Table 4,
  transposed, solves to value 0.7625. Inside it, the side-only goalkeeper mix taken from Table 4's corners
  is exploitable by 0.077 through the centre. The conclusions do not depend on which table is used. Only
  Table 1 is mixed into the page's matrices, as the record's contradiction note asks.
- **Removal test (on the page).** `uv run penalty.py --centre 0.70`: neither LP puts weight on the centre,
  the value is 0.740, and the two-action goalkeeper mix's exploitability is 0.000. The sweep in section 5
  covers μ from 0.60 to 0.95. At every μ the old goalkeeper mix's exploitability equals max(v₂, μ) − v₃
  exactly, and it is 0 exactly when μ ≤ 0.7396. CLG's Proposition 1 threshold, computed from Table 1,
  is 0.73961, the 2 × 2 value. The sweep also shows the kicker's centre share jumping to about 0.199 just
  above the threshold. That is not on the page.
- **Worst case (on the page), section 6.** The kicker's 2 × 2 mix in the 3 × 3: the goalkeeper's replies
  concede 0.7396, 0.9234 and 0.7396, so its worst case has not moved. Its exploitability of 0.018 comes
  from the value rising to 0.7576. This is why the page says a mix can become exploitable when either
  player gains an action, and does not blame only the opponent's new reply.
- **Observed mixes (cut from the page), section 7.** CLG's Table 3 frequencies against the 3 × 3: kicker
  0.0237, goalkeeper 0.0622. A centre kick earns 0.8199 against the observed goalkeeper mix.
- **Problem answers.** Problem 1 (section 8): Palacios-Huerta 2017 solves to 0.3847, 0.4023 and 0.8002,
  matching his printed 38.47 and 40.23 percent. His observed mixes are exploitable by 0.0017 (kicker) and
  0.0021 (goalkeeper). Problem 2: `uv run penalty.py --centre 0.90`, output saved as
  `penalty-centre-0.90.out`. The goalkeeper's stay probability goes from 0.098 to 0.148 and the kicker's
  centre share from 0.180 to 0.170.
- **Cut problem.** `uv run checks/ucb_vs_lp.py` runs UCB1 as the kicker against the goalkeeper's LP mix,
  with 5 seeds of 200,000 pulls. The pull shares wander, between 0.25 and 0.38 per arm, and the resulting
  mixes are exploitable by 0.085 to 0.19. Not on the page.
- **Listings.** I extracted `games.py`, `penalty.py` and both printed outputs from the article HTML,
  reran them in a fresh folder, and got byte-for-byte the same output. The listings are identical to the
  files in `code/`. `uv run checks/versions.py` reports Python 3.13.18, NumPy 2.6.0 and SciPy 1.18.1.
- **Visuals.** I checked both figures, the tables and the equations in `nb preview` with Playwright at
  390 px and 1100 px, in light and dark themes. I split three equations into aligned lines so they fit at
  390 px. The two output listings scroll sideways on a phone. `figures.py` draws both figures from the
  same functions and stays off the page. The second panel of Fig. 2 shows only mixes that stay at most a
  quarter of the time, because the centre-kick region is a thin wedge along the bottom edge. The caption
  says so.

## Evidence handling

- The 2 × 2 uses CLG Table 1 only. The 3 × 3 is described as built under CLG's model from Table 1 and the
  84 percent in the text, and the page says CLG do not print it. Table 2's caption carries CLG's warning
  that the tables pool heterogeneous kicker-specific games, so the matrix is an average.
- Palacios-Huerta 2017 appears only in Problem 1, with his L and R labels and no natural-side claim. The
  2003 paper is not used.
- Exploitability is the per-strategy definition, cited to Johanson, Zinkevich and Bowling (2007). The
  OpenSpiel averaged quantity appears only in the Go deeper band, with a note that it differs. The page
  makes no claim about who first used the term.
- The page states the minimax theorem from von Neumann, p. 305, and Karlin and Peres, Theorem 2.3.1.
  It derives the (P)–(D) duality itself (K&P leave it as Exercise A.1) and uses the LP duality theorem,
  K&P Theorem A.2.2, for equality.
- Display text checked against the record: 459 kicks and the French and Italian first divisions (CLG
  p. 1144). "74 goals per 100 kicks" is the 2 × 2 value 0.740 from `penalty.py`. The nb-meta dek matches
  the rendered dekline exactly. nb-meta has "harness": "Claude Code" and "model": "Claude", and no model
  version appears anywhere in the article.
