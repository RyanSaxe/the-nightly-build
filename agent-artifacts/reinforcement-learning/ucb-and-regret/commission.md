# Commission: reinforcement-learning/ucb-and-regret

Authorized by `nb duty` for 2026-12-19: open series, no commissions queued. One lesson. Template `lesson`. Word band 2500–6000 (code and printed output count), 2–5 flex sections, at least one source. Voice guide pinned by the series (`writing-coach/01/voice-guide.md`); no coach runs.

## Where the course stands

Stage 5 is complete; the last lesson was `soft-actor-critic` (18 December). Stage 6 opens with its first topic: bandits, UCB, and regret, as the exploration problem in its simplest form. The course has taught ε-greedy exploration (`epsilon-greedy-exploration`), which mentioned the ten-armed bandit only in passing (Sutton and Barto §2.3) and never defined regret. No published lesson teaches bandits, regret, confidence bounds, or UCB. The next lesson in this stage will be count bonuses and RND in MDPs, so this lesson should leave the reader with a bonus that shrinks with visits, ready to carry to states.

## Topic, idea, case

- Topic: the multi-armed bandit, regret, and UCB1.
- The one idea: regret splits into each suboptimal arm's gap times the number of times it is pulled, so an exploration rule is judged by how its pull counts grow. A fixed ε pulls every bad arm a constant fraction of the time and its regret grows linearly; UCB1 adds a bonus √(2 ln t / n) derived from Hoeffding's inequality, pulls each bad arm O(ln T / Δ²) times, and its regret grows logarithmically. Derive the regret decomposition and the UCB1 pull-count bound in full; a run checks the derivation.
- The case to start from: a new environment, a K-armed Bernoulli bandit with fixed means, framed as a one-state episodic problem so it connects to the MDP of `environments-and-the-rl-problem`. Link the ε-greedy lesson for ε-greedy. Choose K and the means to make the gaps matter (the bound has 1/Δ, so one close arm and some far arms show it).
- Leave the experiments, the causes to test, and the page's structure to the writer, within the series prompt's limit of two reported results outside a project lesson.
- Mention only (a sentence and a pointer at most): the Lai–Robbins lower bound as the reason ln T is the right rate; Thompson sampling; the forward link to count bonuses in MDPs.

## Research needed

Only what the page will use: UCB1 as introduced by Auer, Cesa-Bianchi and Fischer (2002), with the exact theorem statement and constants; Hoeffding's inequality in the form the proof uses; the regret decomposition as stated in a standard text (Lattimore and Szepesvári, *Bandit Algorithms*); Lai and Robbins (1985) for the lower bound; Sutton and Barto ch. 2 (UCB section) for the course's textbook anchor. Locators for each.

## Recent patterns to break (last three lessons: soft-actor-critic, maximum-entropy-rl, tuning-and-evaluation-seeds)

- Headlines: "Why soft actor-critic never computes…", "Paying for entropy turns…", "The seeds that pick a setting can't also score it". Avoid opening with "Why", and avoid the "X can't also Y" build.
- Deks open with a setting clause and a number ("On a ring with a six-move and an eight-move route…", "Fifty seeds that a grid search never touched…"). Build this dek differently.
- Two of the last three lessons have a section heading phrased as a question near the end ("How close does a trained actor come…?", "Does soft value iteration's answer score what it claims?"). Do not end the flex sections with a question heading.
- The middle section often pairs a derivation section with a code section titled after the equation. Outline from the reasoning, not that shape.

## Roles

- researcher 01: model inherit, effort xhigh, required.
- writer 01: model inherit, effort xhigh, required.
- editor 01: model inherit, effort xhigh, required.
- writing-coach: not run; pinned series guide.

## Decisions after research 01

- The contrast is with a **fixed** ε. Say "fixed ε" wherever the page compares slopes; the decaying-ε result (Auer et al. 2002, Theorem 3) needs a lower bound on the smallest gap and gets one sentence as the reason UCB1's selling point is needing no gap knowledge or tuning. Do not claim UCB1 wins every run; the 2002 paper's own experiments favour UCB1-TUNED and a tuned ε_n-greedy.
- Notation, decided: t is the total number of pulls so far, N_t(a) the arm's count, bonus √(2 ln t / N_t(a)) for rewards in [0,1]. Note Sutton and Barto's c and that c = √2 is UCB1.
- Regret on the page is pseudo-regret, Σ_t Δ_{A_t}, averaged over runs; say why the decomposition is exact for it.
- The 8 ln T / Δ² bound is loose. A run shows pull counts growing like ln T and staying under the bound; the page does not claim the constant is tight. The researcher's unsourced estimate (~2 ln n/Δ²) may only appear if the writer's own run measures it and the page labels it as measured.
- Lai and Robbins (1985) and Hoeffding (1963) were not opened (publisher blocks). They are cited only as the originators, with the statements taken from Lattimore and Szepesvári / Auer et al. where those were read; attribute accordingly. No bypass of publisher access controls.
- Sutton and Barto's caution that UCB is impractical for large state spaces belongs in the forward pointer: the next lesson's count bonuses are the answer to that problem, so state the problem honestly.
- Decision on writer 01 question: Hoeffding (1963) and Lai–Robbins (1985) stay out of the Sources list because neither was opened; they are named in prose and cited to the sources that were read (Lattimore and Szepesvári, Auer et al.). nb-meta order null matches recent lessons.
