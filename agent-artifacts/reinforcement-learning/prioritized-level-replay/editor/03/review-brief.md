# editor brief: reinforcement-learning/prioritized-level-replay (03)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/editorial-direction.md: the generated editorial direction
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/commission.md: the commission and every "Decision" section
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/writer/01/brief.md: the exact writer brief
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/writing-coach/01/voice-guide.md: the series' pinned voice guide
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/researcher/01/evidence.md: the evidence record
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/writer/01/draft-handoff.md: the handoff, including your editor/02 notes on the checks
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/editor/02/editorial-review.md: your previous review
- The article: /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/library/reinforcement-learning/prioritized-level-replay.html
- Linked earlier lessons as needed, at /home/user/the-nightly-build/.nb-work/library/library/reinforcement-learning/<slug>.html
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/editor/03/editorial-review.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/library/reinforcement-learning/prioritized-level-replay.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me.

This round answers the second and final reader check (press/templates/lesson/identity.md,
"Reader check"): answer it by cutting or correcting text. You may rerun the lesson's code but
start no new experiments, and cut any explanation the existing runs can't support. Record the
action on each place. Compare the restatement with the main-idea sentence.

Orchestrator notes on the report:
- Item 2 is the one that matters most: the "about R levels" step needs either the reason the top
  level changes each rollout (from what the page or existing printed output already supports) or
  narrowing to what the 36-and-32 counts show. Do not leave an argument the reader can't follow.
- Item 4: if the 2,000 bound does no work on the page, cut it.
- Item 3 and 6: define draw / replay / seen, and when a score updates, where they first appear.
- Items under section 4 asking why PLR gained nothing: the commission forbids generalizing the
  null result and the runs don't show the cause. Do not add a speculative explanation; a plain
  statement that five seeds at this resolution can't rule out a small effect is allowed if the
  printed output supports it.
- Keep prose at about 2,200 words; additions need matching cuts. Cutting the reader's
  "skippable" sections is allowed where the main idea survives.
After your edits run nb stamp and the proof until BLOCK: 0 and look at the rendered page.

## Reader report (second check)

# Reader check: "Prioritized Level Replay as tuned for Procgen gives nine replays in ten to one level"

## 1. Main idea

PLR scores each training level by the mean |GAE| of its latest episode and replays levels in proportion to (1/rank)^(1/β). At the paper's β = 0.1 that is almost greedy: the top-ranked level gets more than 0.999 of the score-based probability, whatever the pool size. Scores only refresh when a rollout ends, so without the staleness term a run replays roughly one level per rollout. Staleness (ρ) guarantees every level at least ρ/N per replay. On 200 LevelGrid barrier levels, PLR with staleness trained no faster than uniform sampling.

## 2. Where I got lost (worst first)

1. **The level-kind setup never pays off in the results.** "Why this matters" and the barrier section build the pool around "three kinds at once: levels the agent already solves, levels it cannot solve yet, and levels it solves some of the time". They show uniform draws give "3- to 5-cell barriers half, whatever the agent can do on them". The results then report only how many levels were replayed and steps to 0.95. I never learn which kinds of level PLR actually favored, or whether it picked the "sometimes" levels the hypothesis predicts. So I can't say why the barrier construction is there, and the closing line "These runs don't show why PLR gained nothing here" leaves me with nothing to reason from. One obvious candidate goes unmentioned: uniform already reaches 0.95 in nine rollouts, which leaves a curriculum little room to help.

2. **"replays only about R levels" rests on an unstated step.** "Then the level ranked first when a rollout begins takes 0.999 of that rollout's replays, so a run of R rollouts replays only about R levels." This holds only if a different level takes first place at each rollout. Nothing says why the top level's score should fall after it is replayed (say, its critic error shrinking). Without that, the argument suggests the same level could stay on top and the count could be far below R. The measured 36 levels in 30 rollouts is also above R, and the text doesn't explain the extra six. I also had to work out for myself that 61,440 / 2,048 = 30 rollouts.

3. **"replay", "draw" and "seen" are used before they are defined.** The title, the "Why this matters" box and the rank section all talk about "replays" and "seen levels". Only at the end of the staleness section do I learn that "At each draw PLR replays with probability equal to the share of the pool already seen, and otherwise draws an unseen level uniformly." Until then I read "nine replays in ten" as nine episodes in ten, which it isn't: early in a run most draws are of unseen levels. I also can't tell when in the 30 rollouts all 200 levels became seen, which affects how to read "about one level per rollout".

4. **The 2,000-replay figure is left hanging.** "On average that level waits at most N/ρ replays, 2,000 for 200 levels at ρ = 0.1." That is about the size of the whole run (30 rollouts of at least 51 episodes each). So taken alone it does not explain the later "With ρ = 0.1 every level was replayed". The real reason seems to be that P_C spreads weight over many stale levels, not just the oldest. The text never says so, and I can't tell what the 2,000 is meant to show.

5. **"as the staleness derivation predicts".** In the results, "a run replayed about one level per rollout, as the staleness derivation predicts" refers to the ρ = 0 argument. But the passage the lesson actually calls a derivation in that section is the ρ/N floor. I had to go back to work out which argument was meant.

6. **Conflicting statements about when the score updates.** First: "After each episode on level i, it replaces the level's score". Later: "the new score arrives when the rollout that played the episode ends." The second statement drives the whole no-staleness result, yet the definition section states the first without qualification. I only reconciled the two at "In the authors' code, as in train.py below".

7. **The worked score example stops before its consequence.** "Only the latest episode counts, so this level reads 0.47 or 0.05 by how its last one went." Put that next to "Only the order of the scores enters", and a level's rank seems to depend mostly on whether its last episode happened to succeed. The lesson doesn't say whether that is intended, a weakness, or relevant to the null result. I can't tell why the example is there beyond the arithmetic.

8. **Why "in one process" matters.** "train.py's eight copies share it in one process." This presumably contrasts with a multi-process vector environment (the earlier autoreset lesson's AsyncVectorEnv), where one Python sampler object could not be shared. That is never said. "DummyVecEnv" also isn't named in the earlier lessons, which only mention SB3's "own vector class". I could infer the link, but only just.

9. **"an agent trained by a PLR variant"**: which variant isn't named, and I can't judge whether the 0.07 transfers to the plain PLR this lesson builds.

## 3. Sections I could skip and still explain the main idea

- **Most of "A barrier between the start and the goal"**: barriers.py, its output table, around_barrier, Fig. 1. The main idea needs only "the pool contains easy, hard and in-between levels", and the results never use the barrier lengths (see 2.1).
- **The Value Correction Hypothesis / Rutherford paragraph.** It doesn't feed any later step.
- **The DummyVecEnv info details in "The sampler inside reset"** (the reset's info is kept apart, the level comes from that step's info). These are implementation correctness, not the idea.
- **The Procgen 128.3% paragraph.** It is context, and nothing builds on it.
- Background item 04 (autoreset) supports one sentence.

## 4. Results reported without saying what they mean

- **Rutherford's correlation**: "a Pearson correlation of 0.07 ... The hypothesis predicts a peak at middling success rates, which a correlation of this kind can miss." Is this evidence against the hypothesis or not? The paragraph sets up a doubt and then withdraws it without a verdict.
- **The Procgen numbers**: "PLR scored 128.3 ± 5.8% of uniform ... 124.3 ± 4.7% over 3 runs on three MiniGrid grid worlds." And "The paper also names two Procgen games where PLR lowered training sample efficiency without improving test return." Nothing says how these relate to the LevelGrid null result. Is the 400x budget the explanation? Is LevelGrid like those two games? Why is the second sentence there?
- **The ρ = 0 runs in Fig. 2**: the figure shows ρ = 0 slower, with a median later than the other two and outliers near 37,000 and 61,000 steps. The prose never comments on ρ = 0's training speed. That makes it the only place the lesson could have backed the paper's "scores alone are worse than uniform" claim, and it is left unread.
- **"the two samplers' five runs overlap"**: there is no statement of how big a difference five seeds could detect. I can't tell whether "no sooner" means "no effect" or "too few runs to see one". The earlier PPO lesson taught exactly this standard-error check.
- **"At the end of the PLR runs the top level held 0.900 of Preplay on average, as A does in Table 1."** This confirms the formula, but the lesson doesn't draw the consequence. Even with staleness, nine replays in ten go to one level at a time. Does that near-greedy concentration plausibly explain the null result, or not?
- **"With ρ = 0.1 every level was replayed."** It doesn't say how often, or whether the replays went to hard or easy levels, so I can't tell whether staleness did more than cover the pool.
