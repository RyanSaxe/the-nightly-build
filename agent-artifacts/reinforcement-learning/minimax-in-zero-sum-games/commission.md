# Commission: reinforcement-learning/minimax-in-zero-sum-games

Authorized by `nb duty` for 2027-01-01: open section, no commissions supplied. Template `lesson`, not strict, 2,500 to 6,000 words (code and printed output count), 2 to 5 flex sections, at least one source. The voice guide is pinned by the series (`writing-coach/01/voice-guide.md`, written by `nb start-article`); no writing coach runs.

## Where the course stands

Stages 1 to 6 have published, ending with curricula (prioritized-level-replay, 25 Dec) and the stage 6 project (snake-project, 26 Dec). Stage 7 (games) has not begun; no published lesson teaches any game theory. This lesson opens stage 7 with its first topic: "Normal-form games, mixed strategies, best response, minimax, Nash equilibrium in the zero-sum case, and exploitability". That topic holds more than one idea. This lesson takes the zero-sum core; a later lesson may need more of it.

## Topic, idea and case

- Topic: two-player zero-sum games in normal form.
- The one idea: a mixed strategy in a zero-sum game is judged by its worst case, the payoff a best response earns against it. That number, measured against the game's value, is the strategy's exploitability. Von Neumann's minimax theorem says the best worst case each player can guarantee is the same number, the value of the game, so a Nash equilibrium of a zero-sum game is exactly a pair of strategies each with exploitability zero, and a linear program finds one.
- The bridge from the course so far: against a fixed mixed strategy, the other player faces a bandit (ucb-and-regret), so a best response can always be a pure action, and a learner that converges against one fixed opponent can still be exploited by the next. Use that link; do not re-teach bandits.
- Case to start from: a small zero-sum game whose equilibrium is not uniform, so intuition about "mix evenly" fails. Suggested: the soccer penalty kick, kicker against goalkeeper, with scoring probabilities from a published field study (the researcher confirms which study and the exact figures), solved first as a 2 × 2 game where indifference and the lower-envelope picture show the equilibrium, then extended to a third action (for example the centre) where the equilibrium needs the linear program. A weighted rock-paper-scissors is the fallback if the published figures do not give a clean case. The writer may choose another small game if it shows the idea more plainly, and says why on the page.
- Show what the analysis finds, not only the number: for example the expected payoff of each pure reply plotted against the mix with the lower envelope marked, exploitability as a function of the mix, or the LP's feasible region.

## What the lesson owes

- Definitions, each at first use: normal form, payoff matrix, zero-sum, pure and mixed strategy, best response, security level (maximin), value, Nash equilibrium (stated for the zero-sum case), exploitability. State the minimax theorem and cite von Neumann (1928) and a standard text. Derive the LP formulation in full; the theorem's proof may be sketched or pointed to (for example via LP duality), since the series derives the main idea, and the main idea is the LP and what exploitability measures.
- Code: numpy and scipy.optimize.linprog (or another solver only if it is simpler), with inline script metadata so `uv run file.py` works. A function for exploitability of any mixed strategy, a function that solves a zero-sum matrix game by LP, and a check of one against the other. Print only numbers the page uses, with labelled columns.
- At most two experimental results. Candidates the writer may pick from: the LP equilibrium matches the 2 × 2 indifference solution and has zero exploitability; a fixed non-equilibrium strategy (for example the one a player would learn against one particular opponent, or the empirical mix a field study reports) and what a best response takes from it. Any claim that one thing causes a number gets its removal test per the series prompt.
- Reader check: two or three problems answerable from this lesson and the course, at least one on a game the lesson did not work through; answers in `details`.

## Boundaries

- Do not teach regret matching, no-regret learning, self-play, fictitious play, extensive-form games, search, or general-sum equilibria; each is a later stage 7 lesson. General-sum games may get one sentence saying where the zero-sum guarantees stop, with no pointer to a lesson that does not exist yet.
- Mention-only items from stage 7 (correlated equilibrium, PPAD, Markov games and minimax-Q) get at most a sentence each, and only if they help.
- Do not use a library game framework (OpenSpiel, PettingZoo) in this lesson; the game is a matrix.
- Prior lessons' environments (Arms and the bandits of ucb-and-regret, Corridor, Courier, Dock, Hallway, Hanoi, KeyDoor, Ledge, LevelGrid, Pitch, Probe, Race, Rover, ShortCorridor, SlipperyGrid, Snake, TMaze) may be linked only where the page uses them.

## Recent patterns to break

- Recent headlines name a method or an agent and state a mechanism or a measured effect: "UCB1 holds each bad arm to logarithmically many pulls", "A NumPy CartPole steps 4,096 copies…", "A trained snake circles beside its food until…", "Prioritized Level Replay as tuned for Procgen gives nine replays in ten to one level". Build this headline another way.
- Recent deks often pack a measured before-and-after and end on a clause after a comma or an "and". Build this dek differently.
- Recent section headings are mostly full sentences stating a measured finding ("The closest arm carries most of UCB1's regret", "Each extra copy costs SyncVectorEnv a whole step"). Vary at least some.
- Recent "Why this matters" bands open on what earlier lessons showed ("A learner that works on other environments can still fail…"). Recent takeaways restate a run. Close on what the lesson established about zero-sum games.
- Phrases recurring across recent lessons: "the course's code", "a copy of the course's PPO", "built from the course's code", "at every setting". Avoid them.

## Neighbouring articles in this edition

Daily Brief for 2027-01-01 (news, no RL or game items) and a Feature on a non-RL, non-game-theory subject. No overlap.

## Production

Series policy is required: researcher, writer and editor at model inherit and effort xhigh; writing coach not run (voice guide pinned). All roles run on the orchestrator's model at xhigh.

## Decisions after research (orchestrator)

- The case is the penalty kick from Chiappori, Levitt and Groseclose (2002). The 2 × 2 is Table 1, p. 1141, with the sides labelled natural and opposite. The 3 × 3 is built from CLG's model matrix and the text's 84% for a centre kick when the goalie dives, and the page says it was built that way and does not present it as a printed table. CLG warn that their tables pool games that differ from kicker to kicker, so a single matrix is a stylized average, and the page says so.
- Every equilibrium, value and exploitability figure is the lesson's own LP output. The researcher's numbers (2 × 2 value 0.740; 3 × 3 value 0.758; 2 × 2 goalie mix exploitable by 0.082 in the 3 × 3) are targets to reproduce, not citations.
- The bridge from the 2 × 2 to the 3 × 3 is CLG's Proposition 1 threshold, equal to the 2 × 2 value. It is optional but fits the idea: a strategy with zero exploitability in one game is exploitable once the opponent gains an action.
- Palacios-Huerta 2003 is not quoted, since it was not read. For predicted against actual play, the page may use his 2017 restatement (Economía Industrial 403, p. 22), keeping his L/R labels and making no natural-side claim.
- Observed play against equilibrium: report it as a property of a pooled matrix, not as proof that players err.
- Texts: von Neumann 1928 (p. 305 statement) and Karlin and Peres, Game Theory, Alive (Theorem 2.3.1; Appendix A). The lesson derives the duality of the two LPs itself, since the text leaves it as an exercise. No image of the von Neumann scan.
- Exploitability: the per-strategy definition, value minus worst case, cited to Johanson, Zinkevich and Bowling 2007. If the page mentions OpenSpiel's averaged quantity, it says that it differs. The page gives no first-use claim.
- SciPy 1.18.1 with linprog's default method, highs.
