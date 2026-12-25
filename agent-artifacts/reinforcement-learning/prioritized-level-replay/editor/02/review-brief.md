# editor brief: reinforcement-learning/prioritized-level-replay (02)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/editorial-direction.md: the generated editorial direction
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/commission.md: the commission; read every "Decision" section at the end, including after editor/01
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/writer/01/brief.md: the exact writer brief
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/writing-coach/01/voice-guide.md: the series' pinned voice guide
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/researcher/01/evidence.md: the evidence record
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/writer/01/draft-handoff.md: the writer's handoff, with rerun commands and seed checks
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/editor/01/editorial-review.md: your previous review
- The article: /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/library/reinforcement-learning/prioritized-level-replay.html
- Linked earlier lessons as needed, at /home/user/the-nightly-build/.nb-work/library/library/reinforcement-learning/<slug>.html
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/editor/02/editorial-review.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/library/reinforcement-learning/prioritized-level-replay.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me.

This round answers the template's reader check (press/templates/lesson/identity.md, "Reader
check"). A fresh reader saw only the rendered page, the four linked earlier lessons and the press
background. Its report follows verbatim. Compare its restatement with the main-idea sentence.
For each place, first ask whether the passage can be cut; add explanation only where the main
idea needs it; record the action on each place in the review. You may rerun the lesson's code;
do not start new experiments, and cut any explanation the existing runs cannot support.
Keep prose at about 2,200 words: any addition needs a matching cut. Item 1 (the unsolvable-
levels paragraph) is the reader's worst; cutting it is allowed if the worst-fit check moves to
the handoff record (the series prompt allows checks to stay off the page). After your edits run
nb stamp and the proof until BLOCK: 0 and look at the rendered page.

## Reader report

# Reader check: "Prioritized Level Replay as tuned for Procgen gives nine replays in ten to one level"

## 1. The main idea, in my own words

PLR scores each training level by the mean |GAE| of the last episode played on it. It then replays levels by the rank of that score. At the paper's β = 0.1 almost every replay (more than 0.999 of P_S, whatever the pool size) goes to the top-ranked level, so a low-ranked level would almost never be re-scored. The staleness term guarantees the longest-waiting level at least ρ/N of every replay. On 200 LevelGrid barrier levels, PLR with staleness trained no faster than uniform sampling, and without staleness about four levels in five were never replayed.

## 2. Where I got lost (worst first)

**1. The unsolvable-levels experiment contradicts the lesson's own reasoning about the score, and nothing explains why.**
> "On a level the agent always solves, the critic learns the return and the TD errors go to 0. On one it never solves, the critic learns to predict 0, and they go to 0 again."

> "We also tried the case the Value Correction Hypothesis fits worst: ten levels whose barrier spans the row, so no policy reaches the goal. PLR gave them less than their uniform share while the agent learned. In most runs it gave them more for a stretch after the agent had solved the rest, though the hypothesis expects a level no policy solves to score low."

The first passage assumes the critic can tell levels apart. From the held-out-levels lesson, though, I know the policy (and presumably the critic) sees only the six-number view. Different levels, and solvable and unsolvable cells, can show the same view. A view-based critic cannot "learn to predict 0" on one level while predicting a high value on a level that looks the same. That would explain the high scores late in training, but the lesson never says so. It reports a result that contradicts its own argument and moves on.

The setup also goes undescribed. barriers.py draws barriers of 0 to 5 cells on a 7-wide grid, so "a barrier that spans the row" isn't something the listed code can produce. I can't tell how the ten levels were added, whether the pool became 210 levels, or what "their uniform share" is. compare.py is collapsed, so its code may answer some of this, but the prose doesn't.

**2. "The runs agree with both derivations" doesn't show the agreement.**
> "At the end of the PLR runs the top level held 0.900 of Preplay on average, and the average rollout gave 77% of its episodes to one level."

The first number follows almost by definition: (1 − ρ) × 0.999 plus a small staleness share. The second number, 77%, is what actually tests the prediction, and it isn't 90%. The lesson doesn't say why. The gap could come from draws of unseen levels, from the staleness share, or from counting episodes rather than draws (short solved episodes versus 40-move failures). The "staleness" derivation predicted a wait of at most N/ρ = 2,000 draws. The runs report only "With ρ = 0.1 every level was replayed". I'm never told how many draws 61,440 steps amounts to, so I can't check that against 2,000.

**3. "One level": which one, and does it stay the same one?**
The headline says "nine replays in ten to one level". The staleness section argues:
> "A level's score changes only when it is drawn, and while the levels ranked above it keep their scores, a level ranked r is drawn with probability below r^−10."

The top-ranked level is re-scored almost every draw. The worked example says a half-solved level "reads 0.47 or 0.05 by how its last one went". So the top level's score can collapse after one failed episode, and the ranking reshuffles. Then "the levels ranked above it keep their scores" fails exactly where it matters. I couldn't tell whether "one level" means one fixed level for the whole run or whichever level is on top at the moment. Item 4 contains the sentence that seems to answer this, but the lesson doesn't connect them.

**4. A sentence whose consequence is never stated.**
> "As in the authors' code, scores change only when a rollout ends, so P_S stays fixed through a rollout while staleness keeps counting."

I couldn't say why this is here until I connected it, on my own, to the "77% of its episodes to one level" per rollout. Presumably the point is that the same top level is drawn over and over for all 2,048 steps of a rollout. Its score can't drop until the rollout ends, which also answers item 3. The lesson should say that.

**5. How the callback knows which level an episode played, given same-step autoreset.**
The autoreset lesson taught me that SB3's vector class restarts a finished copy inside the same step, so the observation returned at the ending step already belongs to the next episode. Here `_on_step` records `info["level"]` at every step, and `_on_rollout_end` credits the score at a done step to `self.levels[t][j]`. Nothing explains why that info names the episode that just ended, not the one the sampler just started inside `reset`. The background blurb promises that autoreset "decides where the sampler has to live". The lesson uses it only to say nothing outside the copy can pass in a level. I also can't say why the comment "runs before this step is added to the buffer" matters.

**6. Undefined term: advantage normalization.**
> "it normalizes advantages only on minibatch copies, so the buffer still holds the raw values then."

No earlier lesson mentions that PPO normalizes advantages, so I can't judge why this matters or what would go wrong otherwise.

**7. A new fact about PPO's critic carries the "critic's error" claim.**
> "SB3's PPO trains the critic toward advantage plus value, so |Ât| is the critic's error at step t, and the paper calls the score the L1 value loss."

The off-the-shelf lesson says "nothing here depends on how PPO updates its network", and the GAE lesson never states the critic's target. I can rebuild it (Â + v̂ = the λ-return), but the lesson asserts this rather than linking it to the λ-return I already know. "L1 value loss" is also new.

**8. Fig. 2 and the timing results don't say how precise they are.**
> "It reached a held-out return of 0.95 after 18,432 steps, as uniform's median run did. Without staleness the median rose to 22,528 steps."

held_out_return runs only after each 2,048-step rollout, so these medians are 9 and 11 rollouts. With 5 seeds, a gap of two rollouts may be noise. The off-the-shelf lesson made a point of standard errors, and this one gives none. In Fig. 2, one ρ = 0 dot sits at about 61,000, right at the 61,440-step budget. I can't tell whether that run reached 0.95 on its last evaluation or never reached it and was plotted at the budget.

**9. Undefined outside terms.**
"Mean normalized test return … 128.3 ± 5.8% of uniform's": I'm not told what it is normalized by or what the ± means. MiniGrid and JaxNav are also undefined. They're only context, but the 128.3% figure is the paper's main claim, the one this lesson's runs are set against.

**10. Minor.**
- "the eight copies share it in one process": the count of eight comes before train.py defines `ENVS = 8`.
- In Table 1, B is the level drawn on the most recent draw (draws since drawn = 0), even though its P_S is 0.00002 and its P_replay about the same. The values were set by hand, but one clause saying so would stop me wondering whether I misread the table.

## 3. Sections I could skip and still explain the main idea

- **"A barrier between the start and the goal"**, including barriers.py, its output and Fig. 1. It sets up the experiment's environment. The main idea needs only the "three kinds of level" claim from "Why this matters".
- **"The sampler inside reset"**: the DummyVecEnv paragraph, the callback paragraph and train.py. This is implementation detail.
- **The plr.py listing and its output.** Table 1 already shows every number they print.
- **The paragraph on the authors' Procgen and MiniGrid results** and **the unsolvable-levels paragraph**. Both are context. The second also confuses more than it explains (item 1).
- **The Rutherford sentence** at the end of the score section.

## 4. Results reported without saying what they mean

- **"Rutherford and colleagues … found a Pearson correlation of 0.07 with a trained agent's success rate."** I'm not told whether this undercuts the Value Correction Hypothesis. The hypothesis predicts high scores at intermediate success, an inverted U that a linear correlation would miss anyway. I'm also not told which "trained agent" this refers to.
- **"On Procgen, the paper found scores alone, at ρ = 0, and staleness alone, at ρ = 1, both considerably worse than uniform sampling."** Staleness alone is close to round-robin, so it's surprising that it does worse than uniform. The lesson doesn't explain this.
- **"128.3 ± 5.8% of uniform's … 124.3 ± 4.7%"**: no explanation of normalization or error bars. There's also no explanation of why a 400-times-larger budget would produce a gain where this lesson's runs found none.
- **"The runs agree with both derivations … 77% of its episodes to one level"**: see item 2.
- **"Without staleness the median rose to 22,528 steps"**: no statement of whether this is a real effect or noise at 5 seeds and 2,048-step resolution.
- **"Seeds 5 to 9 give the same conclusion"**: no numbers are given.
- **"These runs don't show why PLR gained nothing here."** This is an honest admission, but the lesson already holds a candidate explanation: the score barely tracks learnability (the 0.07 correlation), and the critic sees only the view. It doesn't connect them.
- **The unsolvable-levels result** (more than a uniform share "for a stretch" after the rest were solved): stated as conflicting with the hypothesis, with no explanation of why.
