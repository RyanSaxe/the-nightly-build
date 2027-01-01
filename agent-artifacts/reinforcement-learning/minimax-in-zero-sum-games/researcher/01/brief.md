# researcher brief: reinforcement-learning/minimax-in-zero-sum-games (01)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/minimax-in-zero-sum-games/agent-artifacts/reinforcement-learning/minimax-in-zero-sum-games/editorial-direction.md: the generated editorial direction
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/minimax-in-zero-sum-games/agent-artifacts/reinforcement-learning/minimax-in-zero-sum-games/commission.md: the assignment
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/minimax-in-zero-sum-games/agent-artifacts/reinforcement-learning/minimax-in-zero-sum-games/researcher/01/evidence.md

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

A lesson cites little; gather only what the page will use:
1. The minimax theorem: von Neumann (1928), "Zur Theorie der Gesellschaftsspiele", with a stable locator, and one standard modern text that states the theorem, the LP formulation of a zero-sum matrix game and its duality proof (for example Shoham and Leyton-Brown, "Multiagent Systems", or Nisan et al., "Algorithmic Game Theory", or Maschler, Solan and Zamir), with chapter and section. Prefer a text whose PDF is free and stable.
2. The penalty kick as a zero-sum game: the field studies (Chiappori, Levitt and Groseclose 2002, American Economic Review; Palacios-Huerta 2003, Review of Economic Studies). Record the scoring-probability matrix each reports, exactly as printed with table numbers, the empirical mixing frequencies, and what each concluded about minimax play. Note whether either gives a three-action (left, centre, right) matrix usable as printed. If neither gives clean figures, say so.
3. Exploitability as the standard measure in computational game theory (for example its definition in a CFR or PSRO paper, or in Lanctot et al. on OpenSpiel), with a locator, so the page can say where the term comes from.
4. scipy.optimize.linprog as of January 2027: current SciPy version, the default method, and the argument names for inequality and equality constraints and bounds. Check against the current docs.
Check that every name and version still holds today, 2027-01-01.
