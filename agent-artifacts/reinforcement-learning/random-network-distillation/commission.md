# Commission: reinforcement-learning/random-network-distillation

Authorized by `nb duty` for Monday 21 December 2026 (UTC), open section. Template:
lesson. Word band 2,500–6,000 (code and output count), 2–5 flexible sections, at least
one source. Production policy is required: researcher, writer and editor run at the
orchestrator's model and extra-high effort. The voice guide is pinned by the series and
was written into writing-coach/01 by `nb start-article`; no coach runs.

## Where the course stands

Stage 6 (harder environments) is under way. `ucb-and-regret` (19 Dec) taught bandits,
UCB1, Hoeffding and regret. `count-based-exploration-bonuses` (20 Dec) taught optimistic
start values, a β/√N count bonus inside the Q-learning target, a chain where ε-greedy
needs (2/ε)ⁿ episodes, and a coin-flip goal where optimism alone gives up. Its intro
promises: "Random network distillation, the next lesson, carries the bonus to
observations too many to count." This lesson keeps that promise.

Earlier lessons the writer may lean on with links: semi-gradient TD and function
approximation (`semi-gradient-td`), DQN (`dqn-replay-and-target-networks`),
observation scale and normalization (`observation-scale`), reward scale
(`reward-scale`), PPO (`ppo-clipped-objective`), the deadly triad.

## Topic and the one idea

Topic: random network distillation (Burda, Edwards, Storkey and Klimov, 2018) as a
count bonus for observations the agent cannot count, and the limit of any novelty
bonus.

The one idea: a predictor trained to match a fixed, randomly initialized network on
the observations the agent has seen has an error that falls as an observation is seen
more often, so the error stands in for 1/√N where N cannot be kept. Because the target
is a deterministic function of the observation, nothing about stochastic transitions
keeps the error up; an observation that itself never repeats (a "noisy TV" drawn fresh
each step) keeps it up forever, and that is where a novelty bonus stops being a count.

Teach why the target is random and fixed (removing the error sources Burda et al. list
in their Section 2.2, the stochastic-target and misspecification sources), why the
paper normalizes observations and the intrinsic reward, and how intrinsic and
extrinsic returns are combined, only where the lesson's runs need each piece.

## The case to start from

An environment whose states are too many for the previous lesson's table: a grid large
enough that a tabular count is not what the agent keeps, observed as a vector (for
example scaled coordinates or a small rendered patch), with a sparse distant reward.
Show the RND error against true visit counts first, on data where the counts are
known, so the derivation is checked by a run. The noisy-TV case is an added cell or
observation channel whose content is drawn fresh each visit.

The writer owns the experiments, the causes to test, the agent wiring (the previous
lesson's Q-learning with the bonus in the target, a small DQN, or the course's PPO from
`ppo-clipped-objective`), and the page's structure. Everything runs on a laptop CPU in
minutes; torch 2.15.0, numpy and gymnasium 1.4.0 are the course's pinned stack. At most
two experimental results, each with its removal test.

## Boundaries

- Do not re-teach UCB1, Hoeffding or the chain from the last two lessons; link them.
- Mention only (per curriculum): ICM, Go-Explore, HER. A sentence and a pointer at most.
- Montezuma's Revenge results are the paper's claim to cite, not to reproduce; GPU-scale
  Atari is not run.
- Check that any package or API the lesson names still works as written.

## Recent shapes to break

The last two lessons both opened on a failure of the previous method (ε-greedy on arm
3, ε-greedy on the chain), both had a Hoeffding-derivation section, and both closed the
body with a theorem-attribution section before the problems ("The guarantees belong
to..."). Their headlines both state a scaling law with a count ("in n + 1 episodes",
"logarithmically many pulls"). Do not repeat any of those four shapes.

## Neighbouring articles tonight

- daily-brief/2026-12-21 (no overlap)
- feature (topic pending)

## One idea as re-decided after researcher/01

No source shows RND's error falling as 1/√N, and Lobel et al. (2023), Yang et al.
(2024) and Zanger et al. (2026) show the decay rate is set by the predictor's training
dynamics, not by the count. The lesson does not claim RND is a 1/√N count.

Decided one idea: a predictor fit to a fixed random network on visited observations
has an error that falls as an observation (and its neighbours) are visited, so it
ranks observations by novelty where no count can be kept, but its scale and decay rate
come from the predictor's training, not from N. That is why the bonus is normalized
(Burda et al. §2.4) rather than given a Hoeffding-sized β as in the last lesson. The
derivation the page can carry is why a fixed deterministic target removes the
stochastic-target source of error (§2.2.1) and what that leaves; the run checks error
against true visit counts on data where counts are known, and the page reports the
relation the run shows (ordering, spread, rate) without forcing a power law.

The limit: generalization cuts both ways. RND's error falls on unseen observations
similar to seen ones (their MNIST Figure 2), so a fresh-noise channel keeps the bonus up
only when it varies more than the predictor can generalize over. The noisy-TV case
must show that with a removal or variety test (for example a low-variety versus a
high-variety noise channel), not assume "forever". The authors' "immune to the noisy
TV" statement concerns stochastic targets/transitions and must be squared with this on
the page, in their words, before the lesson qualifies it.

Headline and the dek must not claim a 1/√N law.

## Decisions after writer/01

- PPO (the course's, from `ppo-clipped-objective`) is accepted as the agent in place of
  Q-learning, for the reason the handoff gives; the page must link that lesson.
- Leaving out the task reward, the second value head and observation whitening is
  accepted, provided the page says in a sentence that the paper uses them and why these
  runs do not need them.

## Decision after editor/01

- The 4-channel TV case is cut from the default runs and Table 1, as the editor did: per seed it ranged from 0% to 59%, so no single figure described it. The page keeps one sentence saying it varies by seed and the command that runs it.
