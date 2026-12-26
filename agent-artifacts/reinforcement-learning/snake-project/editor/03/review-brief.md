# editor brief: reinforcement-learning/snake-project (03)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/editorial-direction.md: the generated editorial direction (see "Reader check")
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/commission.md: the assignment and the decisions after research
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/writer/01/draft-handoff.md: the writer's handoff and rerun commands
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/editor/02/editorial-review.md: your previous review
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/researcher/01/evidence.md: the evidence record
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/writing-coach/01/voice-guide.md: the pinned voice guide
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/code/: the code, the outputs (including out_project_8-15.txt and checks/), article_src.html and build_article.py
Article: /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/library/reinforcement-learning/snake-project.html
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/editor/03/editorial-review.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/library/reinforcement-learning/snake-project.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Where something you need is missing, ask me.

This is the second and final reader check, run on the page after your editor/02 changes. Answer it only by cutting or correcting text. You may rerun the lesson's code, but start no new experiments, and cut any explanation the existing runs cannot support. Record your action on every place in the review.

Highest priority: place 1 is a factual contradiction on the page. Check against out_project_8-15.txt which designs were trained on seeds 8 to 15, then make every sentence about seeds agree with it.

Also check the headline against place 4. If the headline credits the moving window with the whole gain, but the page shows that centring the food explains only the laps, narrow the headline to what the page establishes. Stay within 6,000 words. Rebuild, rerun nb stamp and the proof until BLOCK: 0.

## Reader check report 2 (verbatim)

# Reader check: "A trained snake circles beside its food until the window it sees moves with its head"

## 1. Main idea

MaskablePPO at default settings plays a 6 × 6 Snake badly. Its greedy policy loops beside food it can see until the move limit ends the game. Bugs are ruled out first and the learner's settings are held fixed, so design changes can be tested one at a time against the same-design split. A hunger rule turns the loops into starvation but leaves the score where it was. Centring the observation window on the head raises the score from about 9 to 24 foods a game and ends the loops. Most of that gain comes from centring the walls, head and body. Centring the food plane as well is what ends the loops, because only then is "food beside the head" the same single input wherever the snake is.

## 2. Where I got lost (worst first)

1. **Seeds 8 to 15 for designs that were trained only on seeds 0 to 7.** "Seeds 8 to 15 repeat all three comparisons, and there the food plane's share clears the split and is still the smaller one." Earlier the lesson says: "project.py trains the board view with seeds 0 to 15 and each later design with seeds 0 to 7." By that account the head-view and fixed-food designs have no runs on seeds 8 to 15, so I can't see how the comparisons were repeated there. No numbers are given for the repeat either. That makes this the sentence the "food plane's share" verdict rests on, and I can't check it.

2. **"Counted once per state."** "Counted once per state, so that a lap's repeated misses count as one, the board-view agents take it about as often." The same idea comes back in the fixed-food section. Neither the lesson nor the earlier lessons define this measure. I don't know what a "state" means here: the full observation, or the head and food cells? I also don't know whether the rate is the share of distinct states in which the agent eats, or something else. No numbers are given for the per-state rate, only "about as often" and "less often". The fixed-food argument ("the pair of inputs explains ... the missed food") depends on this measure.

3. **Mismatched comparisons for "eats beside".** The hunger agents eat adjacent food "0.60 to 0.72 of the time". The board view's per-move rate is never given, only "about as often" per state. Then the head view's "0.83 to 0.94" is set against the hunger agents rather than the board view, which is the design it changes. I had to guess that the board view's per-move rate is distorted by laps and that the hunger agents stand in for it. The lesson never says so.

4. **The mechanism story undercuts itself, and the lesson leaves it there.** The section "Every agent beats toward_food..." argues that a fixed board makes food-beside-head a pair of inputs that sits in a different place for every head cell. But the fixed-food result shows that centring the walls, head and body, with the food left fixed, gives most of the gain (9.3 to 21.2) while the laps stay. "These runs don't show why centring the other planes helps so much." So the lesson's one explanation covers the laps but not most of the score, and the headline credits the moving window for the whole gain. I was left unsure what I'm supposed to believe causes the big improvement.

5. **The same-design split is not the earlier lesson's split.** The earlier lesson defines the split as the range of means over eight groups of ten runs (6.6 to 10.8, so 4.2). Here it is the gap between just two groups of eight (9.3 against 7.4, so 1.9). The lesson doesn't say why two groups are enough here. It also doesn't say what "beat clearly" means: is 2.7 against 1.9 "too close" by some rule? With only two groups, I'd expect the true spread to be larger than 1.9, and that weakens every "inside the split" and "clears the split" claim.

6. **"Every game the limit cut had done this."** It's not said how this was checked (state repetition detected in project.py's output?). The output is in a collapsed section, so I can't see it.

7. **"egocentric"** ("advises keeping positions egocentric where possible"). It isn't defined. The surrounding sentences make it clear enough, so this one is minor.

8. **Baseline table columns.** "sd" and "moves" are never explained. I guessed the standard deviation of food per game and the mean moves per game. Fig. 3's caption later uses mean moves per game, which supports the second guess.

## 3. Skippable

- The paragraph after Fig. 1 ("MaskablePPO, from sb3-contrib, is ... could still be the defaults'"). It mostly repeats "Why this matters".
- Most of "snake.py passes its checks before any training". This covers the survey of published Snakes, the reasons for each design choice, the full snake.py listing, the note on Gymnasium 1.4.0's new-object test, and the play-by-hand output. Fig. 2 alone is enough to understand the two views.
- Much of the baselines section. Only toward_food's score (12.4) is needed as a reference point. random_move, cycle and the automaton remark are context.
- "A hunger rule ends the laps and leaves the score where it was". I could explain the main idea without it. It rules out one alternative explanation and supplies the eats-beside rates, but the head-view result stands on its own.

## 4. Results without meaning

- "The sampled policy can leave a loop ... and only 7 of its 1,600 games reach the limit." The sampled policy's score is never reported. It's never said whether escaping loops makes it eat more, or what this means for how the greedy evaluation should be read.
- "starvation ends 1 to 49 of each agent's 100 games." The range is very wide, and the lesson doesn't say what it means. Do some agents learn to avoid starving and others not?
- "the limit ends 9 to 40 of each agent's games" (fixed-food). It's not compared with the board view's rate per agent (876 of 1,600 overall, about 55 per agent), so I had to work out myself that this is fewer laps, not "the circling returns" in full.
- "Seeds 8 to 15 repeat all three comparisons, and there the food plane's share clears the split." This gives no numbers, so it's a verdict without a result, besides the seed contradiction above.
- "Counted once per state ... take it about as often" and "less often than the head-view agents". These are qualitative results with no figures, so I can't judge their size.
- "Version 1.4.0 added a test that reset and step return new observation and info objects every time." This is a result about the checker. Its only point, that snake.py builds a fresh array, sits in a code docstring, and I can't say why the sentence is in the prose.
