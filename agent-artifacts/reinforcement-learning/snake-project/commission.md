# Commission: reinforcement-learning/snake-project

Authorized by `nb duty` for 2026-12-26: open section, no commissions supplied. Template `lesson`, not strict, 2,500 to 6,000 words (code and printed output count), 2 to 5 flex sections, at least one source. The voice guide is pinned by the series (`writing-coach/01/voice-guide.md`, written by `nb start-article`); no writing coach runs.

## Where the course stands

Stage 6 has published: bandits and UCB (ucb-and-regret), count bonuses (count-based-exploration-bonuses), random network distillation, recurrent policies, masking in policy gradients, fast environments, and curricula through prioritized level replay (2026-12-25). Stage 6's remaining topic is "one complete project on a new environment, trained with an implementation already known to work". Stage 7 (games) follows and depends on it only loosely; the project closes stage 6.

## Topic, idea and case

- Topic: the stage 6 project.
- The one idea: when the training implementation is already known to work, a project's failures are evidence about the environment. The project treats each surprise in training as a question about the environment's design (observation, reward, termination and truncation, action set, level distribution) and answers it by changing that one choice and measuring across seeds, against baselines fixed before training.
- Case: Snake, a new environment for the course. A snake moves on a small grid, grows when it eats food that appears at random empty cells, and dies on hitting a wall or its own body. No earlier lesson has built it. Board size, observation encoding, reward, step limit and food placement are the writer's design choices, and the page should say why each was chosen.
- Implementation: MaskablePPO from sb3-contrib, which the course already used in action-masking-in-maskable-ppo, with the reverse move masked or any other mask the design justifies. Plain Stable-Baselines3 PPO is acceptable where masking is not the point of a comparison. Do not explain PPO's algorithm beyond what earlier lessons taught; link them.

## What the lesson owes

- The full project arc the course has taught, applied to Snake: the Gymnasium contract and `check_env` (checking-a-custom-environment), random and scripted baselines measured before any training, a separate evaluation environment and several seeds (training-an-off-the-shelf-agent, reporting-results-across-seeds), and at least one design change measured one at a time (one-change-at-a-time). Link each lesson where the page uses it rather than re-teaching it.
- As a project lesson it may report more than two experimental results. Every reported result still gets the series' seed and removal checks, logged in `draft-handoff.md`.
- Show what the agent learned, not only that its score rose: for example a drawn trajectory on the board, where its deaths happen, or how its play compares with the scripted baseline's.
- Every run fits within a few minutes on a laptop CPU. Pick the board size and training budget to make that true, and say on the page what a larger board would cost if the lesson mentions one.
- The experiments, which design surprises to test and the page's structure are the writer's. The writer decides which choice to vary after seeing the first runs; a surprise found in training is better material than one planned in advance.

## Boundaries

- Stage 7 has not begun. Do not teach game theory, self-play or search.
- Do not re-derive PPO, GAE, masking's gradient or the PLR sampler. Use them.
- Mention-only stage 6 topics (ICM, Go-Explore, HER, PAIRED, GPU speed claims) get at most a sentence.
- Prior lessons' environments (Corridor, Courier, Dock, Hallway, Hanoi, KeyDoor, Ledge, LevelGrid, Pitch, Probe, Race, Rover, ShortCorridor, SlipperyGrid, TMaze) may be linked for comparison but Snake is the subject.

## Recent patterns to break

- Recent headlines name a method and state a mechanism ("Masking keeps REINFORCE unbiased because…", "PPO trains an LSTM policy by…"). This is a project; headline what the project found about Snake's design.
- Recent deks open "On <environment>, …" or end with an empirical clause after a comma ("…, and without its staleness term about four levels in five were never replayed"). Build this dek differently.
- Recent "Why this matters" bands close on "you can then predict / time / read off…". Recent takeaways close on a sentence restating the run ("as 200,000 Hanoi episodes confirmed", "On 200 LevelGrid barrier levels, removing it…"). Close on what the project established about designing Snake.
- Phrases recurring across recent lessons: "the course's code", "a copy of the course's PPO", "built from the course's code". Avoid them.

## Neighbouring articles in this edition

Daily Brief for 2026-12-26 and a Feature on a non-accident topic. No overlap.

## Production

Series policy is required: researcher, writer and editor at model inherit and effort xhigh. No writing coach (voice guide pinned). Runs on the orchestrator's model at xhigh.

## Decisions after research (orchestrator)

- The idea is narrowed, not replaced. A known-good implementation turns a training failure into evidence about the environment only after the project has ruled out environment bugs (check_env, baselines, play by hand, the checks Gymnasium 1.4.0 adds) and holds the algorithm's hyperparameters fixed across every one-change comparison. The page says that condition where it applies and cites Jones and the SB3 tips for the other causes (hyperparameters, architecture). It does not claim that every failure must be a design failure.
- Versions on the page: Gymnasium 1.4.0, Stable-Baselines3 and sb3-contrib 2.9.2. Evaluate with sb3-contrib's maskable evaluate_policy or MaskableEvalCallback, never SB3's, and route ActionMasker's function through `.unwrapped` if a Monitor sits beneath it.
- Published Snakes (Jumanji, PufferLib, AlphaSnake, Wei et al.) are cited as alternative design choices where the lesson's own choice differs. None is a standard.
- Budget: this run's container measured about 1,200–1,400 MaskablePPO steps per second on small boards. Size each run to finish in a few minutes. Give wall-clock times on the page only as measured, with the machine named (the lesson's runs are on a 4-vCPU cloud container, not a laptop; say so).
- PufferLib 5.0 has no CPU training; it is a source of advice only.
