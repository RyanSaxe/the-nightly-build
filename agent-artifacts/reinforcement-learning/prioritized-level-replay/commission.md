# Commission: reinforcement-learning/prioritized-level-replay

Series: reinforcement-learning (lesson template). Duty: open section, 2026-12-25, no commissions.
Run: scheduled edition of 2026-12-25 with daily-brief/2026-12-25 and one feature.

## Topic and placement

Stage 6, "Curricula through level prioritization". The published course has finished
stage 6's bandits and UCB, count bonuses, random network distillation, recurrent
policies, masking in policy gradients and fast environments. Stage 3 taught held-out
levels (LevelGrid, seed-keyed levels, generalization gap) and domain randomization.
Stage 5 taught PPO, GAE, vector environments, diagnostics and tuning seeds. This lesson
may rely on all of those and must link each the first time it uses it.

## The one idea

Sampling training levels in proportion to a score of how much the agent can still learn
on each, such as the average magnitude of its GAE advantages there, with a staleness term
so unvisited levels get rescored, spends experience on levels at the edge of the agent's
ability and reaches a given held-out return in fewer steps than uniform sampling.
This is Prioritized Level Replay (Jiang, Grefenstette and Rocktäschel, 2021). The writer
sharpens the sentence to 30 words in draft-handoff.md.

## Case to start from

Extend LevelGrid from the held-out-levels lesson (link it) with a level difficulty that
varies across seeds, so that a fixed training pool mixes levels that are already solved,
levels the agent cannot yet solve, and levels in between. A uniform sampler spends most
steps on the first two kinds. The writer chooses the exact generator change, the score,
the agent (an off-the-shelf PPO as earlier lessons used, or the course's own), and the
experiments, within the series prompt's limits: laptop CPU, a few minutes each, at most
two reported results plus their removal tests, new-seed reruns, and the worst-fit case.

Decisions already made:
- Teach the rank-based prioritization with temperature and the staleness mixture as the
  paper defines them, and derive why a pure score distribution without staleness can
  starve a level whose score went stale.
- The candidate removal test for any causal claim is the staleness weight set to zero
  and the score replaced by a constant (which recovers uniform sampling).
- Mention only, one sentence at most each: PAIRED and unsupervised environment design,
  ACCEL, Procgen. Do not install Procgen.
- Do not teach "robust" PLR's gradient-skipping variant as a second idea; at most a
  sentence and a pointer.

## Sources the researcher should supply

Only what the page uses: the PLR paper's definitions (score functions, rank prioritization,
temperature β, staleness coefficient ρ, the replay decision probability), with section
or equation locators; any default hyperparameters the paper reports; the paper's own
headline result on Procgen stated with its locator, for one sentence of context; a current
check that any library the writer may use (Stable-Baselines3, Gymnasium) still behaves as
the lesson will say (versions as of December 2026). Optional: the robust PLR / dual-curriculum
paper only for the one-sentence pointer.

## Recent patterns to break

Last five lesson headlines: "A NumPy CartPole steps 4,096 copies ...", "Masking keeps
REINFORCE unbiased because ...", "PPO trains an LSTM policy by replaying ...", "A cart that
can't see its load brakes for the heaviest one", "Held-out levels catch a grid agent that
memorized ...". Deks recently open with a conditional or instrumental clause ("With the state
zeroed after each reset row, ...", "Scoring each move with the unmasked softmax instead ...",
"Domain randomization over Dock's load costs ...", "Each copy that SyncVectorEnv steps costs
..."). Avoid a dek built on "With X, Y" or "X instead adds"; avoid a headline built as
"<method> <verb>s ... because ...". Section heads recently state a measured number as a
sentence ("CartPole's arithmetic needs at most 1% of ..."); vary at least half of them.

## Production record

Production policy (required: true): researcher, writer, editor at inherit model, effort xhigh;
writing-coach skipped because the series pins its voice guide (writing-coach/01 is
pre-populated). Roles run as isolated subagents on the orchestrator's model.

## Decisions after researcher/01

- The removal test is replaced. Under rank prioritization a constant score does not recover
  uniform sampling, because ties are broken by index (researcher/01, finding 1). The baseline
  and removal test is a sampler that draws training levels uniformly, with the same agent,
  pool and budget. A second removal test, for the staleness claim, sets the staleness weight
  ρ to 0 and leaves the score in place.
- Wording of the idea: staleness raises the chance of levels not replayed recently. A level
  never visited enters through the decision to sample a new level, not through staleness.
- "Fewer steps to a held-out return" is the lesson's own claim from its own runs. The paper
  gives curves, not steps-to-threshold. Cite the paper only for what it reports.
- "Edge of ability" is the paper's Value Correction Hypothesis. Present it as the paper's
  hypothesis, not as an established mechanism, and mention in one sentence that a later study
  (arXiv 2408.15099) measured weak correlation between the L1 score and success in another
  environment, if the evidence record supports that wording.
- Design LevelGrid's hard levels as hard but solvable, not impossible, so a high score cannot
  come only from a value overestimate on a level no policy solves. Including a few impossible
  levels is allowed only as the worst-fit case, and the page then reports what PLR did with them.
- β and ρ: the paper's defaults (β = 0.1, ρ = 0.1) concentrate replay on very few levels in a
  small pool. The writer may use them or a milder setting the paper's grid search covers. Either
  way the page shows how concentrated the replay distribution became.
- The lesson implements the sampler itself (inside the environment's reset, as the evidence
  describes for SB3 2.9.2 / Gymnasium 1.4.0) and does not use the facebookresearch code, which is
  CC-BY-NC and no longer runs on current NumPy.

## Decision after writer/01

The writer's runs did not support "fewer steps than uniform" on the lesson's levels (equal
medians on seeds 0 to 4, PLR slower on seeds 5 to 9; about 15 variants explored, recorded in
the handoff). Decided: the lesson stands with the claim withdrawn. Its idea is how PLR's
sampler works (rank prioritization at temperature β, the staleness mixture) and what the two
derivations predict about its concentration and starvation, checked by the runs; the
held-out comparison is reported as found. The page must not generalize the null result into
"PLR does not work": it reports what happened on these levels at these settings beside what the
paper reports for Procgen and MiniGrid, and the weak score-to-learnability correlation as a
measurement on these levels. No new environment is commissioned tonight.

## Decision after editor/01

The editor's open question is decided: no score-to-learnability measurement on the final barrier
levels is added (it would be a third result). The page keeps the 2024 study's r = 0.07, framed as
that study's measurement in its own environment. The commission's earlier wording 'as a measurement
on these levels' is withdrawn.
