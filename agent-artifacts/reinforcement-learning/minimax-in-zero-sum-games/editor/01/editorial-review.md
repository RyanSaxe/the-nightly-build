# Editorial review: reinforcement-learning/minimax-in-zero-sum-games (editor/01)

## Correct

Thesis, from the draft alone: in a two-player zero-sum game a mixed strategy is worth its worst case against a best response. The kicker's and goalkeeper's best worst cases are one number because each player's linear program is the other's dual. Exploitability is the shortfall from that number, and it is zero only relative to the game the strategy was solved in.

Claims under it, and how each held:

1. A best response to a fixed mix can be pure. In CLG's Table 1 game the maximin mixes are 0.597 (kick N) and 0.664 (dive N), the value is 0.740, and the even mix is exploitable by 0.049. Held. I recomputed the crossing by hand (0.456 / 0.764 = 0.5969; the goalkeeper's 0.507 / 0.764 = 0.6636; value 0.56506 / 0.764 = 0.7396). The even mix concedes 0.6905 to a dive O. Karlin and Peres eq. (2.2), p. 37, supports the pure-reply step, and I checked it in their PDF.
2. (D) is the dual of (P), the chain gives weak duality, and the LP duality theorem gives equality, which is the minimax theorem. Held, line by line. I wrote out the Lagrangian dual of (P), with multipliers y ≥ 0 on the column constraints and u on the simplex equality. It is (D) exactly: v free forces Σy = 1, and each x_i ≥ 0 gives (Ay)_i ≤ u. Each line of the chain is valid (Σy = 1, y ≥ 0 with the constraints, regrouping xᵀAy, x a probability vector). The feasibility argument for strong duality is right. I checked the K&P locators in the author PDF: (A.1) and (A.2) on p. 333, Theorem A.2.2 on pp. 335–336, the A.3 note on p. 341, Exercise A.1, Remark 2.3.2(1), Definition 2.5.1 and Proposition 2.5.3 on p. 43.
3. In the 3 × 3 built under CLG's model, the 2 × 2 goalkeeper mix is exploitable by 0.082 because μ = 0.84 exceeds the 2 × 2 value, which equals CLG's Proposition 1 threshold. The kicker's 2 × 2 mix is exploitable by 0.018 because the value rises. Held. The threshold (0.842992 − 0.277932) / 0.764 = 0.73961 is algebraically the 2 × 2 value. The removal run at μ = 0.70 brings both gaps to 0.000.

Reruns: I extracted `games.py`, `penalty.py` and both printed outputs from the article HTML and ran `uv run penalty.py`, `--centre 0.70` and `--centre 0.90` in a fresh folder. The output matched the printed blocks and the saved `.out` files byte for byte, and the default run took 1.25 s. `figures.py` regenerates all four SVGs identically to the inline ones. I checked the geometry of both figures against the output: the envelope crossings, the even-mix gap, the region boundaries on each simplex edge (for example, C beats both side kicks on the goalkeeper's bottom edge for 0.338 < q < 0.884), and the dot positions. Problem 1's answers reproduce by hand from Palacios-Huerta p. 22, which I opened; matrix and frequencies are as printed.

Breaks and fixes:

- Mirroring locator (the orchestrator's question). Table 1 prints only "Natural side ('left')". The convention and the reversal for left-footers are stated in Section I.A, p. 1140, and in footnote 18, p. 1145 ("in this and all other analyses in the paper we have reversed right and left for left-footed kickers"). The claim stands. I moved its citation to those two places.
- The opening sentence, that both players choose at once because the kick is too fast, carried no citation and is the premise of the normal form. CLG p. 1140 states it (the ball arrives in about 0.2 s, and the goalkeeper and kicker both commit before seeing the other). I added that citation.
- "In the model a centre kick scores 84 percent against a dive." The model has μ. The 84 percent is CLG's data ("our data indicate", p. 1141). I separated model from data and gave the locator as Section I.B and the model matrix, pp. 1140–1141, with the text on p. 1141.
- "The worst case … could peak where any two or all three meet" left out corners and edges. I narrowed it to corner, edge or interior, which is what makes the support a guess.
- The takeaway's last sentence said a zero-exploitability strategy "keeps it only in the game it was solved for". The page's own μ = 0.70 run contradicts that: there the old goalkeeper mix keeps exploitability 0 in the larger game. I rewrote the sentence as "can make … exploitable", naming the two mechanisms the page shows.
- Go deeper, von Neumann: "its two worked examples" read as Section III's. I could not place them on a page from the record, so the row now says "the paper's two worked examples".

Citation hrefs: I opened every printed href. Each returns 200 and lands on the named work, either an AEA article page, the EuDML record, the NeurIPS abstract, the IJCAI page, arXiv, the SciPy linprog page or a publisher or author PDF. Source kinds hold. CLG, von Neumann, Johanson et al., SciPy and Palacios-Huerta 2017 own what they are cited for. Karlin and Peres is a textbook, correctly marked secondary. Headline, dek and subhead labels check against the sources: 459 kicks and the French and Italian first leagues (p. 1144), and 74 per 100 is the value 0.740 from the run.

The 3 × 3 is presented as built, never as printed, in both the prose and the Table 2 caption. The pooling caveat is in the caption. The page draws no conclusion about observed play, and Problem 1 reports the gap for Palacios-Huerta's mixes without calling it error. All the narrowing above was narrowing to what the sources say. None of it hides thin reporting.

## Reads well

Dek: the old one opened "Because each player's linear program is the dual of the other's…". It built the causal "mechanism, so figure" shape that the UCB1 dek of 19 Dec also uses, and it restated the headline's "same scoring rate" as "both guarantees … come to 74". The new dek is one clause with no trailing comma or "and" clause: "A linear program and its dual put that rate at 74 goals per 100 kicks in a two-action game built from 459 French and Italian league penalties." It carries what the headline left out: the method, the figure, the data.

Cut or rewritten, with the reason for each:

- "hands the opponent a bandit" (Why this matters). A figure where the literal phrase is just as short. It is now "leaves the opponent facing a bandit".
- "So an optimal mix can become exploitable when either player gains an action." Accurate, but "either player" does not tell a reader that the point is the mix's own player. It is now "when its own player gains an action, as well as when the opponent does", which states what the kicker case showed.
- Table 1's caption referred to "its wrong-guess column". The rearranged table has no such column, since its columns are the dives. The caption now says the source table's wrong-guess rates count a goalkeeper who stays.
- Takeaway: my first rewrite opened two consecutive sentences with "Exploitability". I dropped the redundant one.

No sentence came from the briefing files or from the voice guide's quoted passages. The takeaway's first sentence carries the commission's idea in the article's own words, which is the card's job. Headings vary in form (noun phrases, one claim, one "what" clause), and none repeats the recent full-sentence finding pattern. Why this matters does not open on earlier lessons. The closer now states what the lesson established about zero-sum games, not a run. The draft's register is close to the voice guide's, with purposes stated before steps and short reminders beside the step that uses them, so I lifted nothing further.

## The experience

I built the page with `nb preview` and captured it with Playwright at 390 px and 1100 px, light and dark, before and after the edits. Both figures, both tables and all equations fit. The only sideways scrolling is the four code and output blocks on a phone, which is intended. I changed no visual.

Prose count on the rendered page, counted the way the identity specifies: about 2,240 words by the writer's method (2,294 on my stricter tokenizer, which counts each "2 × 2" as two words). That is just over the guide. I kept the kicker's-mix paragraph that the writer offered as the next cut. It is the series' worst-case check, and it is the only evidence for the takeaway's claim that a mix's own new action can make it exploitable. Every other candidate for a whole cut is required: the UCB1 bridge, the two problems, the removal test.

What the piece gives beyond its sources: it turns CLG's scoring table into a solved game, derives the goalkeeper's program as the kicker's dual, which Karlin and Peres leave as an exercise, and uses exploitability to read CLG's centre-kick threshold as the price a two-action goalkeeper pays once kickers can aim down the middle. That matches the original-work sentence in `draft-handoff.md`. The headline, the largest claim, is the minimax theorem on this matrix, and the page proves it.

## Edits

- Dek (nb-meta and dekline) rewritten, as above.
- Why this matters: "hands the opponent a bandit" changed to "leaves the opponent facing a bandit".
- Orientation: added CLG citation "Section I.A, p. 1140" to the simultaneous-choice sentence.
- Orientation: mirroring citation locator changed from "Table 1, p. 1141" to "Section I.A, p. 1140; footnote 18, p. 1145".
- Table 1 caption now refers to CLG's wrong-guess rates, not a column this table lacks.
- Centre-kick paragraph separates the model (a goalkeeper who stays always saves a centre kick) from the data (84 percent against a dive), with locator "Section I.B and the model matrix, pp. 1140-1141; text, p. 1141".
- 3 × 3 envelope sentence now names corner, edge or interior as the possible peak.
- Kicker's-mix paragraph: last sentence names the mix's own player.
- Takeaway: last sentence narrowed from "keeps it only in the game it was solved for" to "can make an optimal strategy exploitable, by moving the value or by giving the opponent a better reply".
- Go deeper, von Neumann: "its two worked examples" changed to "the paper's two worked examples".
- Reran `nb stamp` (words=4186, reading_minutes=18, sources=6). No listing changed. After the edits, the files extracted from the page are still identical to the ones I ran.

## Decision

approve. The argument is correct and fully derived, and every publication-blocking fault was a wording or locator fix I could make from the sources. The final proof returns BLOCK 0, WARN 0, PUBLISHABLE.
