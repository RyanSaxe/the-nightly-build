# Commission: reinforcement-learning/prioritized-replay

Series: reinforcement-learning (open, course), template `lesson`, not strict. Bands: 2,500–6,000 words including code and output, 2–5 flex sections. At least 1 source.
Authorized by: `nb duty` for 2026-12-05.
Voice: the pinned series guide (`writing-coach/01/voice-guide.md`); no writing coach was run.

## Topic and place in the course

Stage 4 (deep value methods), item "What Rainbow's ablation found about its parts". The course has taught DQN with replay and target networks (`dqn-replay-and-target-networks`), double Q-learning (`double-q-learning`), multi-step DQN targets (`multi-step-dqn-targets`), probe environments (`probe-environments-for-dqn`) and reporting across seeds (`reporting-results-across-seeds`). Off-policy importance sampling was taught in `off-policy-importance-sampling`. Prioritized experience replay has never been taught.

## The one idea

Uniform replay spends most of its updates on transitions whose TD error is near zero. Prioritized experience replay samples a transition with probability proportional to a power of its last TD error, which moves rare informative transitions (a reward seen once) into many more updates, and because that changes the distribution the expected update is taken over, it needs importance-sampling weights to correct the bias, annealed toward full correction. Rainbow's ablation is the reason the course teaches it now: removing prioritized replay or multi-step returns cost Rainbow the most of its six parts.

The lesson derives why the sampling distribution changes the fixed point of the expected update and what the weight w_i = (N·P(i))^(−β) undoes, and a run checks the derivation.

## Case to start from

The Blind Cliffwalk from Schaul et al. (2016): a chain of n states where one action moves right and the other ends the episode with reward 0, and only the last right move pays 1. Uniform replay needs a number of updates that grows exponentially with n to learn the start state's value; the paper's oracle and TD-error prioritization cut it. Build it small enough to run in minutes on a laptop CPU, and use a tabular or linear learner first if that shows the idea most plainly before the DQN version. Link the lesson whose code you reuse. The experiments, the causes to test and the page's structure are the writer's.

## Rainbow's ablation

Report what Hessel et al. (2018) found when each of the six parts was removed from the full agent, reading their figure or table: which removals hurt most, which barely mattered on the median, and the caveats the paper states (one run per game set, 57 Atari games, interactions between parts). Dueling networks, distributional RL and noisy nets are "mention only" in the curriculum: one sentence each with a pointer, no teaching. Atari is mention only; it is not run. Do not claim to reproduce the ablation.

## Neighbouring articles in this edition

A Daily Brief and a Feature; neither touches RL. No overlap.

## Recent patterns to break

The last five lessons headlined as "<number-laden finding on a named grid>" and section headings run as full-sentence findings of similar length and shape ("Three more seeds reverse the ranking", "The first rung a bug fails names the part it broke"). Keep headings as argument steps but vary their build; several should not be clause-length declaratives with a number. Recent lessons opened by restating the previous lesson's result; open from this lesson's own problem.

## Model and effort record

Production policy `required: true` for this series. Researcher, writer, editor: inherit the orchestrator's model, xhigh effort. Writing coach: not run (pinned guide).

## Decisions after research (researcher/01)

- "One run per game" is not stated by Hessel et al. Attribute it to Agarwal et al. (2021), footnote, or leave it out. Report only caveats the documents state.
- The ablation's figures are read from plots. The page says so and rounds to the precision of a plot reading. The clearest gap is early in training; at 200M frames three ablations sit close together. Report that plainly.
- Rainbow prioritized by the KL loss of its distributional agent, not by |δ|. Say so in one sentence: the ablation removed prioritization of that loss.
- Revisiting Rainbow (Obando-Ceron & Castro 2021) found prioritized replay was not among the two costliest removals on classic control and MinAtar. The lesson states the Atari ranking as Atari's and gives this result in a sentence. It does not claim prioritized replay is generally the most important part. The reason to teach it remains: it is one of the parts the course hasn't taught and Rainbow's ablation ranked it highest on Atari.
- PER calls its max-normalized weights "weighted IS", which differs from the weighted IS taught in `off-policy-importance-sampling`. The lesson names the difference where the weight is introduced and links that lesson.
- PER gives no α, β or ε for the Blind Cliffwalk. The writer chooses and states them.
- Package pins: gymnasium 1.4.0, torch 2.15.0, numpy 2.4.6 (Python ≥ 3.11) are current.

## Decisions after the first draft (writer/01)

- No DQN run on the page. The lesson keeps its two tabular results; the DQN integration stays as `per.py` with its documented changes. A DQN run would be a third result.
- Length: the series band counts code and output (2,500–6,000); the template's prose target is guidance. The editor cuts for reading, not to a count.
- Headline scope: the claim concerns the expected update; the editor judges whether the headline states that scope.
