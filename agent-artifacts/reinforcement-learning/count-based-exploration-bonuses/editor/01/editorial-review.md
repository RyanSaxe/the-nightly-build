# Editorial review: reinforcement-learning/count-based-exploration-bonuses (editor/01)

## Correct

Thesis, from the draft alone: when Q-learning's target holds optimistic values, the max copies an untried move's value back along the chain. The agent then heads for that move from many cells away, while ε-greedy has to draw every move right by chance. A count bonus β/√N keeps the agent optimistic when one payment can mislead it. Four claims sit under it.

1. On a chain where left ends the episode, ε-greedy reaches the goal with probability (ε/2)^n per episode and waits (2/ε)^n episodes on average. This held. The greedy move stays left until the goal is found, because right's target is at most 0.1 − 0.01/n. The draws are independent and the wait is geometric. The maximum over ε is 2^−n at ε = 1, which is what bsuite §2.2 p. 6 prints. I reopened that page in arXiv v3. The cost of 0.01/N for a move right is on the same page. The standard-error sentence also holds, since 1/√40 is 0.16.

2. Optimistic greedy Q-learning with 1/N steps reaches the goal on episode n + 1. I worked the induction through. Each estimate is the plain average of its targets, so the start value drops out after the first update. Left's target is exactly 0.1. Right's target is at least q_* whenever the next cell's estimates are. Untried left (1) ties or beats any tried right (at most 1 − 0.01/n), so the agent takes left in the first cell whose left is untried, and the lefts are used up in order. One gap: the induction step is written for a next cell, and the last cell has none. Right's target there is exactly 1 − 0.01/n, its q_*. I added that clause next to left's. The Koenig and Simmons sentence said they "prove the general case", which made this chain an instance of their theorem. It is not one. Their result covers tasks that pay only at the goal, with estimates started at 1 (PDF p. 4, "Using Different Initial Q-values"), and this chain also pays 0.1 for left and charges for right. I narrowed the sentence to what they prove.

3. Taking the bonus and start values out of the target (in_target=False) at least doubles the episodes needed with each added cell. This held: the printed ratios run from 2.0 to 3.25. The mechanism sentence said right's estimate "holds at most the 0.1 that left pays". The record supports a plainer statement: before the goal is found, right's estimate stays below left's 0.1 in every cell. I rewrote it that way.

4. With a coin at the goal, the agent without a bonus gives up in exactly the runs whose first payment was 0. β = 0.5 never gives up, and β has to exceed 0.1 + 0.01/n. This held. After a first 0, right's estimate in the last cell is fixed at β − 0.01/n until right is taken again. Left's estimate averages 0.1 plus shrinking bonuses, so it stays above 0.1 and tends to 0.1. The agent returns if and only if β − 0.01/n exceeds 0.1. The last-cell visit count of 990 lefts and one right also checks out: ten episodes find the last cell, one takes right, and the other 989 take left there.

Runs. I extracted chain.py and runs.py from the article and ran `uv run runs.py` in an empty folder. The output matches the printed output byte for byte in 52 s. Fresh seeds 3 and 4 leave every conclusion standing. The ε-greedy means stay within 25% of 4^n, at worst +25% and −18% for seed 3, against the writer's +26% for seed 2. The deterministic agents print identical counts. On the coin chain, the gave-up runs equal the first-zero runs (113 and 104), and β = 0.5 gives up in none. I recomputed every plotted point in Fig. 3 from the printed table, and all of them sit on the right log-scale coordinates. Fig. 2 matches the printed estimates row by row, and Fig. 1 matches chain.py. Problem 1's answer holds: 0.49 is a lower bound on right, and a start above 0.11 is enough. So does Problem 2's: with t = 3, right's bound is 1.482 and left's is 1.148, under the UCB1 convention of ucb-and-regret, where t counts pulls so far.

Sources. I opened every printed href. bsuite's arXiv page, the NeurIPS abstract and both Go deeper arXiv pages land on the papers. Koenig and Simmons's page links the author PDF, and Sutton and Barto's #page=188 opens printed p. 166, where §8.3 begins. The Strehl and Littman DOI redirects through Elsevier's linking hub to ScienceDirect article S0022000008000767, which is the right paper for anyone who clicks it. In the UC Irvine copy I checked the locators: §3.1.3 on p. 1314, Eq. (8) on p. 1316, Lemma 7 on p. 1320, Theorem 2 on p. 1321, C = 0.4 and 0.8 in §6, and the Lemma 7 proof running from mid p. 1330 to p. 1331, under a page. Jin et al. v1 has Algorithm 1 on p. 5, Theorem 1 on p. 6, the 1/t remark on p. 2 and stale weights on p. 8. The first names the writer added are right in every case, checked against each paper's byline: Ian Osband, Sven Koenig and Reid G. Simmons, Alexander L. Strehl and Michael L. Littman, Chi Jin, Zeyuan Allen-Zhu, Sebastien Bubeck and Michael I. Jordan. All four sources are primary, each for its authors' own result or definition. The two Osband papers share a first author but only bsuite is cited inline. Titles in the Background band match the three linked lessons, and the N(s, a)^−0.7 step size matches sarsa-and-q-learning.

Two Go deeper rows claimed more than their papers say. Jin's Algorithm 1 was called "chain.py's agent", but it also clips V at H and keeps per-step tables. Koenig's Theorem 2 was said to show "why the chain's exponential needs a left". I rewrote both to state what each paper does.

## Reads well

The headline was the main fault. "Optimism in Q-learning's target crosses an n-cell chain" has an abstraction doing the crossing. It also has the same method-verb-object-count build as yesterday's "UCB1 holds each bad arm to logarithmically many pulls". And it left out the comparison that makes n + 1 a surprise. The new headline puts the agent first and sets the count against ε-greedy's: "Optimistic Q-learning crosses an n-cell chain in n + 1 episodes, where ε-greedy needs at least 2ⁿ". The "at least 2ⁿ" holds for every ε and is derived on the page. The dek's "which optimism alone abandons" had the same fault, so an agent now does the abandoning. Its ", which" build differs from the last two deks' ", so" and ", and past".

What went:
- "The argument holds for any n." It announced the next paragraph and said nothing, so I folded "for any n" into the sentence after it.
- "With in_target=False the bonus only helps choose the move, which the next section uses." The next section explains the flag in full, so the sentence repeated it.
- The table caption's "Ten cells with the coin at the goal, 200 runs of 1,000 episodes per β" repeated the sentence above the table word for word in substance.
- "on the machine used here", after "takes about a minute".

The coin heading "ends exploration" was loose. The agent keeps walking the chain and only stops taking right in the last cell, so the heading now says it turns away from the goal. Why this matters said the max copies values "back toward an untried move", which runs the wrong way. It now says the max copies an untried move's value back to the moves that lead to it, and "one episode per cell" became "episode n + 1". The takeaway's "the same optimism at least doubles its count" had no clear owner for "its count". "200 agents" became "200 runs" to match the table. I replaced MBIE-EB's n(s, a) with "the same bonus", because n already names the chain length.

I found nothing lifted from the briefing files or from the voice guide's quoted passages. No phrasing from ucb-and-regret's list appears outside that lesson's own title in the Background band, and there is no question heading. The register is close to the guide throughout: purpose before step, one step per sentence, and a small case before each general rule. Nothing needed lifting.

## The experience

At 390 px and 1280 px, in both themes, the page has no horizontal scroll, and Figs. 1 to 3 and Table 1 read cleanly. The superscript n in the headline renders in the heading font. Fig. 3 drew one line for the two agents that both take n + 1, while its caption said "each agent", so the caption now says optimism alone matches the bonus in the target. Fig. 2 is the drawing that shows what the agent learned, with the estimates moving along the chain episode by episode, and it earns its space. I found no component to add or cut.

Prose count on the rendered page is 2,241 words. That covers the cards, captions, table cells and problems, with each inline math span counted as one word. It leaves out headings, equations, code, printed output, drawing text, the reading bands and Sources. The draft measured 2,228 by the same count. The writer's 2,290 also counted symbol-only tokens. I kept the β floor rather than cutting it. It is the one limit of bonuses the commission invited, Why this matters promises it, it takes three sentences, and Problem 2 is built on it. Cutting it would also mean writing a new second problem, for a net saving under 100 words. The page sits within about 2,200, and the reader check can still argue for the cut.

What the page gives beyond its sources: no source derives (ε/2)^n for a chain whose left ends the episode, proves n + 1 for this agent, or runs a removal test showing that the backup, and not the bonus in move choice, defeats the exponential. The coin run and the floor show when a bonus is needed and how large it must be. This matches the original-work sentence in draft-handoff.md. The new headline is the page's largest claim, and the derivation and the runs both stand behind it.

## Edits
- Headline rewritten in the h1, the title element and nb-meta: "Optimistic Q-learning crosses an n-cell chain in n + 1 episodes, where ε-greedy needs at least 2ⁿ".
- Dek, in the header and nb-meta: "keeps Q-learning returning" became "keeps the agent returning", and "which optimism alone abandons in every run whose first payment is 0" became "which an agent with optimism alone abandons after a first payment of 0".
- Why this matters: the max now copies "an untried move's value back to the moves that lead to it". "In one episode per cell" became "on episode n + 1", and "the next lesson in this stage" became "the next lesson".
- Backup: "The argument holds for any n. Write q_*" became "For any n, write q_*".
- Backup: added "and right's in the last cell is always its q_* of 1 − 0.01/n" to the induction.
- Backup: the Koenig and Simmons sentence was narrowed to a polynomial bound for greedy Q-learning with estimates started at 1, on deterministic tasks that pay only at the goal.
- Bonus: MBIE-EB "adds β/√n(s, a)" became "adds the same bonus".
- Bonus: Jin's start value became "H, the most an episode of H steps can pay".
- Bonus: cut the closing sentence about in_target=False.
- Out of the target: cut "on the machine used here".
- Out of the target: "its count at least doubles with each cell" became "the number of episodes at least doubles with each added cell".
- Out of the target: rewrote the mechanism sentence as right's estimate staying below left's 0.1 until the goal is found.
- Fig. 3 caption: added "Optimism alone matches the bonus in the target."
- Coin heading became "One payment of 0 turns an agent without a bonus away from the goal".
- Coin: "200 agents for 1,000 episodes" became "200 runs of 1,000 episodes".
- Table 1 caption: cut the repeated run sizes.
- Takeaway: "Used only to choose moves, the same optimism at least doubles its count with each cell" became "With the bonus used only to choose moves, the episodes needed at least double with each added cell".
- Go deeper, Jin: rewrote to say Algorithm 1 puts the bonus in the target as chain.py does, with the step size and bonus its proof needs, and split it into two sentences.
- Go deeper, Koenig and Simmons: rewrote Theorem 2 as a random walk being polynomial when every move can be undone, and split it into two sentences.
- Reran `nb stamp`: words 4,207, reading time 18 minutes, 4 sources.
- Code and printed output unchanged, confirmed against the listings extracted before editing.

Proof after edits: BLOCK 0, WARN 2. The two warnings are W-CITE-DENSITY on `out-of-the-target` and `coin`, sections made only of the page's runs, which the series prompt exempts.

## Decision
approve: the argument is right and every claim now matches its evidence, so the page is ready for the reader check.
