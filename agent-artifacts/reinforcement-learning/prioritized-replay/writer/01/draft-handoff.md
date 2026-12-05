# Draft handoff: reinforcement-learning/prioritized-replay (writer 01)

## Main idea (lesson identity, 28 words)

Replaying transitions in proportion to a power of their last TD error speeds learning from a rarely stored reward, and importance-sampling weights undo the bias this sampling adds.

## Original work

The lesson derives that the uncorrected fixed point of one table entry is a P(i)w_i-weighted average of its stored targets, that it depends on α and β only through α(1 − β), and that at β = 1 the expected update is uniform replay's times c = N·min_j P(j). It checks all three on a rebuilt Blind Cliffwalk and a coin-flip variant, and neither paper tabulates or runs these.

## Proof

`nb stamp`, then the brief's exact command with links checked: `BLOCK: 0`, `WARN: 0`, PUBLISHABLE. No warning left.

## Choices the evidence left open

- PER gives no α, β or ε for the Cliffwalk. The page uses α ∈ {0, 0.5, 1}, ε = 0.001 and β = 0, and runs β = 1 as the removal test.
- N(0, 0.1) is read as a standard deviation. That is stated in a code comment and in the prose ("standard deviation 0.1").
- The max in w_i is taken over the whole memory, because a minibatch of one makes a batch max give w = 1. The page says the paper leaves this open (Contradiction 8).
- coin.py uses η = 0.05 rather than 1/4, because the prediction is for the expected update. The page says so.
- Rainbow's Figure 3 is captured as asset-1.png (arXiv v1 p. 6, clip 50,52,240,224 pt). The 25M and 200M readings in the prose are the researcher's pixel readings, and the page marks them as read from the plot.
- The three mention-only parts get one gloss sentence each and a link to the paper. The glosses are common ground and carry no citation, because the record didn't read those papers.

## Checks (throwaway code, rerunnable)

1. Unseen seeds 10–19 for updates.py at n = 4, 8, 12, 14, all four settings. Same conclusions: uniform/α=1 ≈ 10× at n = 14 (432,432 vs 40,553). β = 1 was slower than uniform at every n. Its median count with |wδ| > 0.1 was 0.
2. Unseen seeds 5–9 for coin.py. Every setting matched the printed means to within 0.002 on Q(3, right) (0.249, 0.368, 0.325, 0.250).
3. The case the explanation fits worst: the paying move pays in 2 of 4 plays (coin=2). Uncorrected α = 1 stayed at 0.500, as the derivation predicts. This became Problem 1.
4. α(1 − β) claim: α = 0.5, β = 0 settled at 0.323–0.327 (η = 0.05, 3 seeds), the same as the α = 1, β = 0.5 row. This became Problem 2.
5. Step size: with η = 1/4 the uncorrected run average was 0.388 against the predicted 0.366. With η = 0.05 and η = 0.02 it was 0.368 and 0.367. That is why coin.py uses 0.05.
6. ε sensitivity of the β = 1 result (3 seeds each): with ε = 0.01 and 0.1, full correction's median still exceeded uniform's at n = 4–12. At n = 12, both ε values overlap uniform's seed range. The page claims "more than uniform" only for its printed ε = 0.001 run and gives c's formula.
7. A cause I first suspected and dropped: prioritized replay's count stays near N. Initializing priorities to the true |δ| in place of the max priority changed nothing, and nearly every slot was still replayed. The page makes no claim about why.
8. DQN integration in per.py's docstring: a throwaway per_dqn.py (dqn.py's train with per.add / per.sample(rng, 64, β) / weighted loss / per.update, α = 0.6, β 0.4→1) trained CartPole for 30,000 steps without error, with returns 250–300 near the end. It is not on the page.

All four printed listings were rerun from the files as printed, and their outputs match the page byte for byte.

## Open questions for the orchestrator

- **DQN version.** The commission's "before the DQN version" is met by per.py's minibatch interface and a docstring with the four dqn.py changes, smoke-tested (check 8). The page carries no DQN run, to stay within two results and the word budget. Say if a DQN listing and run should be added.
- **Length.** Prose is about 2,300 words by my count (cards, captions, legends, problems; headline and dek excluded). That is a little over the identity's 2,200. Rainbow's section (≈350 words) is commissioned. A further cut would come from the Fig. 12 sentence or Problem 2.
- **Headline.** It states the β = 1 identity, which holds for the expected update. The body reports PER's Figure 12, where full correction from the start beat uniform on average on a few Atari games, and says the tabular runs can't explain that.
