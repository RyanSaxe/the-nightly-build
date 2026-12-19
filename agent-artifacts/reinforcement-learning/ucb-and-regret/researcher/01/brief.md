# researcher brief: reinforcement-learning/ucb-and-regret (01)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/ucb-and-regret/agent-artifacts/reinforcement-learning/ucb-and-regret/editorial-direction.md — standing directions for this lesson
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/ucb-and-regret/agent-artifacts/reinforcement-learning/ucb-and-regret/commission.md — the assignment and the research needed
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/ucb-and-regret/agent-artifacts/reinforcement-learning/ucb-and-regret/researcher/01/evidence.md

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

The writer derives the regret decomposition and the UCB1 pull-count bound on the page, so record each theorem, lemma and inequality in its source's exact form (constants, assumptions such as rewards in [0,1], the definition of t versus n), with page/section/equation locators. Note any difference between the 2002 paper's constants and later textbook statements. Check that Sutton and Barto's UCB rule (Section 2.7) uses c√(ln t / N_t(a)) and what c their figure uses. Also check that gymnasium does not ship a bandit environment the lesson should use instead of its own (record what you find).
