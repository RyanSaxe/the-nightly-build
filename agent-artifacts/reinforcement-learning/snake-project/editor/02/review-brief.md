# editor brief: reinforcement-learning/snake-project (02)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/editorial-direction.md: the generated editorial direction (see "Reader check" under the template identity)
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/commission.md: the assignment and the decisions after research
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/writer/01/brief.md: the exact writer brief
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/writer/01/draft-handoff.md: the writer's handoff and its rerun commands
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/editor/01/editorial-review.md: your first review
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/researcher/01/evidence.md: the evidence record
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/writing-coach/01/voice-guide.md: the pinned voice guide
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/code/: the code, the outputs, article_src.html and build_article.py
Article: /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/library/reinforcement-learning/snake-project.html
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/editor/02/editorial-review.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/library/reinforcement-learning/snake-project.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs and the published lessons. Where something you need is missing, ask me.

This round's focus: the reader check below. The reader received the rendered page, the six lessons it links, and press/editorial.md, and nothing else. Compare the reader's restatement with the main-idea sentence; a mismatch means the page changes. For each place, first ask whether the passage can be cut. Add explanation only where the main idea needs it, and record your action on every place in the review. Where the reader lacked a term an unlinked earlier lesson taught (for example the critic and PPO's value estimate, taught in one-step-actor-critic, generalized-advantage-estimation and the PPO lessons), a link and a clause may be enough. Do not start new experiments. You may rerun existing code, and you cut any explanation the existing runs cannot support. Stay within 6,000 words. Rebuild, rerun nb stamp and the proof until BLOCK: 0.

## Reader check report (verbatim)

# Reader check: lesson 01, "A trained snake circles beside its food until the window it sees moves with its head"

## 1. Main idea

MaskablePPO trained on a small Snake, at default settings, learns greedy policies that circle beside visible food. The lesson first rules out bugs (check_env, play by hand, baselines) and then changes one design choice at a time, judging each change against the same-design split of 1.9 foods. A hunger rule ends the laps but does not raise the score. Centring the observation window on the head raises the score from about 9 to 24 foods. Most of that gain comes from centring the walls, head and body. The laps stop only when the food plane is centred too, because only then is "food beside the head" a single input wherever the snake is.

## 2. Where I got lost (worst first)

1. **"MaskablePPO bootstraps through it from the last state's value."** (snake.py section) and **"MaskablePPO bootstraps through the limit's cut, so circling costs only the discount on the next meal."** (hunger section). The earlier lessons teach bootstrapping only for Q-learning targets. The PPO lesson says "nothing here depends on how PPO updates its network", so I don't know that PPO keeps a state-value estimate, or what "the last state's value" is. The hunger section's whole explanation of why training doesn't punish a lap rests on this step. Even granting it, the step from "bootstraps through the cut" to "circling costs only the discount" is short: a lap still delays the next +1, so why is that delay too weak a signal? The lesson doesn't say.

2. **"What would the critic learn for that observation"** (Problem 2). No earlier lesson or this one defines a critic. I can't attempt the problem without knowing that PPO has a value network and what it is trained toward.

3. **"The rule ended the laps without teaching the agents to take that food, so the laps were a symptom of the misses."** The hunger agents' 0.60 to 0.72 is compared only with toward_food's 1.00. The board-view agents' rate of eating food beside the head is never given, so I can't tell whether the hunger rule changed it. The conclusion that the laps are "a symptom of the misses" doesn't follow from what is shown. It reads as a claim about cause, but only a correlation is given.

4. **"These runs don't show why centring the other planes helps so much. It isn't crashes into the next cell, which agents of every design avoid on almost every move that offers a safe one."** By the lesson's own numbers this is the larger part of the gain: 9.3 to 21.2, against 2.7 from the food. It is left unexplained, and the crash-avoidance claim comes with no number or table I can see. The lesson's heading puts this result first, but the text offers no mechanism for it.

5. **"Taken in that order, centring the walls, head and body raises the mean from 9.3 to 21.2, and centring the food too adds the other 2.7 ... Seeds 8 to 15 repeat all three comparisons and give the food plane a larger share of the gain, though still the smaller one."** The earlier lesson on one change at a time says that changes which interact need measuring in both orders. Here only one order is measured, and the phrase "taken in that order" hints at that without saying what the other order would show. The seeds 8 to 15 replication gives no numbers. Also, 2.7 against a split of 1.9 does not obviously "beat it clearly", the lesson's own standard, yet the gap is credited to the food plane without comment.

6. **"Andy Jones calls this working from a reference implementation."** (Why this matters). "This" seems to point at the whole procedure of telling bugs, settings and design apart. Later the lesson defines a reference implementation as starting from one that works and changing one thing at a time. Jones is also named here before the lesson says who he is. The sentence muddles the first paragraph instead of clarifying it.

7. **"Moves per food divides a printed row's moves by its food"** (Fig. 3 caption) and **"The sampled policy ... only 7 of its 1,600 games reach the limit."** Both refer to project.py output, which sits in a collapsed section. The visible text never says the sampled policy was also evaluated, or how.

8. **"The planes leave out the body's order, which Jumanji keeps as a fifth plane."** I can't say why this sentence is there. The lesson never says whether the missing order matters, for example for the agents' body crashes.

9. **"within the range of about −1 to 1 that Jones and PufferLib's documentation recommend."** The earlier lessons mention checking the scale of rewards but never say why a network wants rewards in that range. This is minor.

10. The baselines output header **"moves eats beside closer"** has five words for four columns of numbers, so it took a moment to work out that "eats beside" is a single column. The prose describes the two shares only loosely, and never says what cycle's 0.72 and 0.70 mean for a policy that ignores food.

## 3. Skippable

- **"The head-view agent spends more moves per food than toward_food and grows longer"** (the whole section and Fig. 3). Nothing in the main argument depends on it, and the takeaway doesn't use it.
- In "snake.py passes its checks", the Jumanji 256-million-step comparison and the AlphaSnake 1,200-step sentence after the baselines output. Both are context.
- Most of the snake.py listing and the play-by-hand output. The prose summary ("all four designs pass; reverse refused, eating grows, wall ends with −1") is enough to follow the argument.
- The run-time details at the start of "A greedy snake that returns to a state..." (4-vCPU container, 3 to 4.5 minutes, how to run fewer seeds).

## 4. Results without meaning

- **"The head-view agents spend 6.5 to 7.8 moves on each food ... Only about three of their moves in four bring the head closer ... They end their games about 27 cells long, where toward_food dies at about 15, though most of their games still end against their own body."** These are numbers with no conclusion. Is the extra length a strategy, such as leaving room for the body? Is the indirect route good or bad? The lesson doesn't say.
- **"Seeds 8 to 15 repeat all three comparisons and give the food plane a larger share of the gain, though still the smaller one."** No numbers, and no statement of whether this changes confidence in the 21.2 / 2.7 split.
- **"The limit cuts 3 of their 800 games, and seed 2's agent fills the board in 70 of its 100."** The lesson doesn't say whether the 3 remaining cut games are still laps, or what filling the board says beyond the mean.
- **"No game reaches the limit, and 1 to 49 of each agent's 100 end in starvation instead."** The range is huge, and the lesson doesn't say what it means: some agents learned to avoid starving and others didn't, or something else.
- **"food beside the head is eaten on only 0.13 to 0.55 of chances"** (fixed-food). There is no board-view number to compare it with, so I can't tell whether fixed-food is better or worse than the original design on this measure.
- **"The sixteen board-view agents eat 2.0 to 12.5 foods a game, and only seed 13's beats toward_food."** The lesson doesn't interpret what it means that a learned policy loses to a one-line heuristic.
