# Commission: reinforcement-learning/negamax-and-turn-based-games

Edition: 2027-01-02. Neighbouring articles tonight: daily-brief/2027-01-02 and feature/haneda-collision-unfinished-report. No overlap.

## Where the course stands

Stages 1 to 6 are complete (snake-project, 26 December, was the stage 6 project). Stage 7 opened on 1 January with minimax-in-zero-sum-games: normal-form games, mixed strategies, best response, the minimax theorem through LP duality, the value of a game, Nash equilibrium in the zero-sum case and exploitability, on a penalty-kick matrix. Earlier lessons taught MDPs, Bellman equations, value and policy iteration (environments-and-the-rl-problem, finding-optimal-policies), the Gymnasium contract, action masking (action-masking-in-q-learning, action-masking-in-maskable-ppo, masking-in-policy-gradients).

## Topic and the one idea

Stage 7, second topic, first half: turn-based, two-player, zero-sum games of perfect information, and negamax. The one idea: when players alternate and both see the whole state, the value of a position for the player to move is the maximum over legal moves of the negated value of the resulting position for the opponent, so one recursion with one sign convention solves the game, and the optimal strategies are pure (no mixing is needed, unlike the simultaneous-move game of the previous lesson). Connect it explicitly to the Bellman optimality equation the course already taught (the opponent's turn replaces the environment's transition) and to the previous lesson's value of a game.

The multi-agent environment contract (turn order, per-agent observations, masks, simulation from any state) is the next lesson's topic. This lesson may define the minimum game interface its own code needs (legal moves, apply move, terminal test, score from the mover's view) but must not teach the full contract.

## Case to start from

Build a small game whose full tree an exact solver can enumerate in seconds on a laptop CPU in pure Python. The writer chooses the game; suggestions, not requirements: tic-tac-toe, a small Connect-style board (e.g. 4x4 connect-three), or a take-away game like Nim whose known closed-form solution checks the solver. Whatever game is chosen, the lesson's solved values must be checked against an independent known result (a published value of the game or a closed-form theorem).

## Left to the writer

Experiments (at most two results), causes to test, structure. Natural candidates: memoizing positions (transposition table) versus plain tree search, and what the solved values show about the game (e.g. a value map of first moves, or which positions are wins/draws/losses). Alpha-beta pruning is in scope only as a sentence and pointer unless the writer finds it essential to the one idea; it is not listed in the curriculum.

## Researcher asks

Only what the page will use: the source that introduced or formalized backward induction/minimax for perfect-information games (Zermelo 1913, or von Neumann–Morgenstern), a standard reference for negamax (e.g. Knuth and Moore 1975, "An analysis of alpha-beta pruning", which states the negamax formulation), and the independent check for the chosen game's value (the writer may pick the game; researcher should cover tic-tac-toe's solved value and state counts and Nim's Bouton theorem so either is available). Verify that any library named on the page exists and behaves as described as of January 2027.

## Recent patterns to break

Recent lesson headlines are one long declarative sentence often with "until", "only", or a comparison of two quantities ("in n + 1 episodes, where ε-greedy needs at least 2ⁿ"). Recent outlines open with a "why" bookend then a concrete-case section then a sequence of sentence-headings each reporting a result. Keep the template's required bookends, but vary how the headline is built and how the body is ordered. The previous lesson ended its problems with a "change a flag and say which moves more" exercise; do not reuse that format.

## Production record

Required policy: researcher, writer and editor run as isolated subagents on the orchestrator's model (inherited) at xhigh effort. The voice guide is pinned by the series (writing-coach/01 written by nb start-article), so no writing-coach runs.

## Decisions after research (orchestrator)

- The one idea is restated precisely: in these games a pure optimal strategy always exists (von Neumann–Morgenstern §15), so no mixing is needed; mixing among tied best moves is also optimal. Do not write that optimal strategies are pure.
- Credit Zermelo (1913) with posing the question of a position's value, and von Neumann–Morgenstern with the backward-induction recursion, as the evidence record sets out. Do not credit Zermelo with backward induction.
- Nobody is documented as coining "negamax". Attribute the formulation to Knuth and Moore 1975 as a statement of it, without claiming they named it.
- Tic-tac-toe's nine first moves are all worth 0, so a first-move value map would be flat. If tic-tac-toe is the game, show the values somewhere they differ (for example, the replies to a first move), or choose another game. The independent checks in the evidence record (549,946 nodes, 5,478 positions, value 0, or Bouton's theorem for Nim) are sufficient.

## Decisions after writer round 01 (orchestrator)

- The code is kept outside the artifact record, at the workspace's lesson-code/ (prepare-pr accepts only the brief and handoff in a role folder). The page prints every listing in full, as the series requires, and the published article carries only images and charts.
- Length: 4,172 counted words sits inside the 2,500 to 6,000 band. The Zermelo paragraph may stay unless the editor finds it does no work.
