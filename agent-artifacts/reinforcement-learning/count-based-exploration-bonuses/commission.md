# Commission: reinforcement-learning/count-based-exploration-bonuses

Authorized by `nb duty` for 2026-12-20: open series, no commissions queued. One lesson. Template `lesson`. Word band 2500–6000 (code and printed output count), 2–5 flex sections, at least one source. Voice guide pinned by the series (`writing-coach/01/voice-guide.md`); no coach runs.

## Where the course stands

Stage 5 is complete. Stage 6 opened yesterday with `ucb-and-regret` (19 December): the K-armed Bernoulli bandit as a one-state MDP, regret as gap times pulls, Hoeffding's inequality, and UCB1's bonus √(2 ln t / N_t(a)). Its opening band ends "The next lesson puts the same kind of bonus on states." The course has also taught ε-greedy exploration (`epsilon-greedy-exploration`), tabular Q-learning (`sarsa-and-q-learning`), n-step returns, value iteration (`finding-optimal-policies`), and DQN. No published lesson puts an exploration bonus on states, or uses a chain environment.

The stage-6 topic is "Optimism in MDPs through count bonuses and random network distillation, with the limits of bonuses". It holds more than one idea, so it splits: this lesson is count bonuses in a tabular MDP; random network distillation and the limits of bonuses in large observation spaces come in a later lesson. Do not teach RND here beyond a closing pointer.

## Topic, idea, case

- Topic: count-based exploration bonuses in tabular MDPs.
- The one idea: in an MDP, a bandit-style bonus on each state-action pair, added to the reward as β/√N(s,a), works because the agent bootstraps it. Through the Bellman backup the bonus of an untried pair many steps away raises the values of every pair on the path to it, so the agent plans its way toward the unknown. ε-greedy dithers one step at a time; on a chain of length N that needs a specific action at every step, its chance of reaching the far end in one episode falls exponentially with N, while a bonus-driven agent's episodes to reach it grow polynomially. Derive the ε-greedy (or random-walk) reach probability on the chain in full and use a run to check it; derive why the bonus propagates (the optimistic backup), and state the sample-complexity guarantee from the literature without proving it.
- The case to start from: a new environment, a deterministic chain (in the family of the "deep sea" or combination-lock chain), where the reward-maximizing path needs the same costly action at every step and a small immediate reward tempts the agent to stop or turn back. Choose N so a laptop run shows ε-greedy failing and the bonus succeeding, and run several lengths so the growth rate is visible. Start ε-greedy Q-learning from the course's own Q-learning (link `sarsa-and-q-learning`). Link `ucb-and-regret` for the bonus and Hoeffding.
- Show what the agent learned, not only whether it improved: for example the bonus and the Q-values along the chain as the run proceeds, or the visit counts over states, drawn as inline SVG.
- Leave the experiments, the causes to test, and the page's structure to the writer, within the series prompt's limit of two reported results outside a project lesson. One limit of bonuses that the chain itself can show (for example β too small to overcome the tempting reward, or a bonus left large keeping the agent exploring after it has found the goal) may appear as part of a result, not as a third result.
- Mention only (a sentence and a pointer at most): R-max and E3 as the older optimism-in-the-face-of-uncertainty algorithms; pseudo-counts (Bellemare et al. 2016) and random network distillation as the route to large state spaces, the next lesson in this stage.

## Research needed

Only what the page will use, with locators:
- Strehl and Littman (2008), "An analysis of model-based Interval Estimation for Markov Decision Processes" (MBIE-EB): the bonus β/√n(s,a), its constant and the PAC/sample-complexity statement.
- Jin, Allen-Zhu, Bubeck and Jordan (2018), "Is Q-learning provably efficient?": the Hoeffding bonus on model-free Q-learning and the regret statement, as the model-free counterpart.
- A primary for the chain's exponential difficulty under undirected exploration: Osband et al. on deep sea (bsuite 2019 or "Deep Exploration via Randomized Value Functions", 2019), or Whitehead (1991) / Thrun (1992) on undirected exploration, whichever can be opened.
- Bellemare et al. (2016) pseudo-counts and Brafman and Tennenholtz (2002) R-max: one locator each for the pointers.
- Sutton and Barto, 2nd ed.: where they discuss optimism/exploration bonuses in planning (for example §8.3 Dyna-Q+ with its κ√τ bonus), as the course's textbook anchor.
Do not chase tooling; the code is NumPy-only.

## Recent patterns to break (last three lessons: ucb-and-regret, soft-actor-critic, maximum-entropy-rl)

- Headlines: "UCB1 holds each bad arm to logarithmically many pulls", "Why soft actor-critic never computes…", "Paying for entropy turns the Bellman max into a log-sum-exp". Avoid opening with "Why" and avoid the "[method] holds/turns X into Y" build two days running.
- Deks: "Each bad arm adds its gap…, so UCB1, which…, loses the most on…" and "On a ring with…, an agent…, and past α = … it…". Avoid a dek of two clauses chained by ", so" or ", and past"; build this one differently.
- Section headings: two of the last three lessons have a question heading near the end, and ucb-and-regret opened its first flex section on the failing baseline ("A fixed ε keeps pulling arm 3…"). Do not open with the failing ε-greedy section titled after its failure, and do not use a question heading.
- The previous lesson's middle was "derivation section, then code section titled after the inequality". Outline from the reasoning, not that shape.
- Recurring phrasing to avoid copying from ucb-and-regret: "bad arm", "a failed bound", "carries most of … regret". New nouns for a new setting.

## Neighbours in this edition

Daily Brief (US news and two technology items; told not to cover exploration bonuses) and a Feature (topic pending; not RL exploration). No overlap.

## Roles

- researcher 01: model inherit, effort xhigh, required.
- writer 01: model inherit, effort xhigh, required.
- editor 01: model inherit, effort xhigh, required.
- writing-coach: not run; pinned series guide.

## Decisions after research 01 (supersede "Topic, idea, case" where they differ)

- The one idea, reframed: optimism carried back through the Bellman backup is what makes exploration deep. An agent that values untried state-action pairs highly plans toward them across many steps, while ε-greedy dithers one step at a time. The count bonus β/√N(s,a) is optimism that shrinks with evidence, at the Hoeffding rate of `ucb-and-regret`; it earns its place over optimistic initial values alone when outcomes are noisy, because a fixed optimistic start is spent after a few visits whatever those visits showed. On a deterministic chain optimism alone suffices (Koenig and Simmons 1993); say so on the page, attributed.
- Untried pairs: β/√N is undefined at N = 0. The lesson's agent gives untried pairs an optimistic value (as MBIE-EB and Jin et al. do through initialization); state that choice on the page and why it is needed.
- Environment, decided: a chain of N cells. "Left" ends the episode at once with a small reward (the temptation). "Right" moves one cell right; the writer may make it succeed with probability p < 1 (otherwise the agent stays put) and may add reward noise, so that the second result has noise for the bonus to answer. The far cell pays a large reward. Use a fixed horizon so episodes end. Because a wrong move ends the episode, the reach probability under ε-greedy with greedy action "left" is a product the writer derives in full ((ε/2)^N per episode in the deterministic case, adjusted for p if p < 1); no source derives this exact form, so the derivation and a run that matches it are the page's own evidence. Cite bsuite / Osband et al. 2019 for the 2^−N random-action case. Do not copy Osband's "over a quintillion" for 2^50.
- Results (at most two): (1) ε-greedy's episodes-to-reach against N, matching the derivation, beside a bonus agent whose count grows polynomially; (2) the removal test: drop the decaying bonus but keep optimistic initial values, and report what happens on the noisy chain. If optimism alone still succeeds there, report that and narrow the claim; do not tune the environment until the story comes out. Rerun with fresh seeds per the series prompt.
- Guarantees: state MBIE-EB's (Strehl and Littman 2008, Theorem 2) and Jin et al. 2018's (Theorem 1) for their own algorithms only; say plainly that no theorem covers the lesson's Q-learning with a fixed β added to the reward, and that the theorem's β exceeds 1/(1−γ), which is why practitioners tune β (Strehl and Littman tuned C). Polynomial can be steep; Osband and Van Roy 2017's roughly N⁵ may get one sentence if used.
- Strehl and Littman: the copy read is the published JCSS PDF hosted on a UC Irvine course page; cite the journal and DOI. Acceptable.
- Sutton and Barto's Dyna-Q+ bonus κ√τ grows with time since last tried, not with a count; if mentioned, say so.

## Decisions after editor 01

- Approved by editor 01 with direct edits; no writer round owed. The β-floor material stays: it is the one limit of bonuses the commission invited, and Problem 2 rests on it.
- The writer's throwaway check scripts, code and figure scratch were outside the artifact contract and are not part of the publication record; the checks they ran are listed in `writer/01/draft-handoff.md`, and the listings printed on the page reproduce every reported number.
