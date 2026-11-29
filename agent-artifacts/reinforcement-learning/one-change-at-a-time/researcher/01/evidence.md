# Evidence: reinforcement-learning/one-change-at-a-time (researcher 01)

Henderson et al. (AAAI 2018) are the primary for the seed claim. They ran ten TRPO seeds with one configuration on HalfCheetah, split them into two groups of five, and plotted two learning curves that end far apart (p. 3211, Fig. 5). The same paper is a primary for measuring a choice one at a time: it varies hyperparameters "one at a time, while using a default setting for all others", with the same five seeds in every condition (p. 3208). Andrychowicz et al. (arXiv 2020, ICLR 2021), named in the brief, do not run one-change-at-a-time ablations. They warn that varying one choice while holding interacting choices fixed "may be misleading", and they sample interacting choices together instead (arXiv v1, §2, p. 3). That passage supports the commission's point about interacting changes, and it also limits what a single change measured from one baseline can claim. Patterson et al. (JMLR 2024) add two cautions the project should follow: give the agent and the environment separate random streams so that paired runs see the same environment draws, and remember that hyperparameters tuned for one configuration may not suit another (pp. 31, 42). Kanervisto et al. (IEEE CoG 2020) name and test "remove actions" as an action-space transformation, and their own results show removal speeding learning in some environments and slowing it in others. The Gymnasium 1.4.0 facts are confirmed from the released wheel and the versioned documentation. The record is thin in three places. No source gives a seed count that a claim needs. No reinforcement learning primary shows that the order of cumulative changes changes the measured gains, so the lesson's runs have to show it. And the one-idea sentence, as worded, compares a difference with the seed-to-seed spread, where the course's earlier lesson compared it with the standard error of a mean (see Contradictions).

## Sources

### Henderson et al., Deep Reinforcement Learning that Matters (AAAI 2018)

```text
URL:         https://ojs.aaai.org/index.php/AAAI/article/view/11694
             (PDF read: https://ojs.aaai.org/index.php/AAAI/article/download/11694/11553;
             also arXiv:1709.06560v3, https://arxiv.org/abs/1709.06560, read for the supplement)
Kind:        primary. The authors ran the seed experiment and the one-at-a-time sweeps
             and report their own results.
Establishes: firsthand: (a) ten seeds of one TRPO configuration on HalfCheetah-v1, split
             5/5, give two averaged learning curves that do not overlap; (b) their method
             varies one hyperparameter at a time from a default, using the same set of
             seeds in every condition; (c) they recommend many seeds and significance
             testing, and state that no specific seed count can be recommended.
Paraphrase:  Setup (p. 3208): five trials per evaluation, each with a different preset
             seed, and all experiments use the same set of seeds. Default settings are used
             wherever possible and only the hyperparameters of interest are modified. For
             the network-architecture study they "vary hyperparameters one at a time,
             while using a default setting for all others".
             Random Seeds and Trials (p. 3209 sets up the question; p. 3211 gives the
             result): 10 trials with the same hyperparameters, only the seed varying, split
             into two sets of 5 and each set averaged. The two averages are "drastically
             different" and form "statistically different distributions". They say
             published results often report the top-N trials or average fewer than 5, and
             that this can mislead. They call the needed number of trials an open problem
             and suggest power analysis.
             Recommendations (p. 3213): many trials with different seeds are needed when
             comparing performance, together with significance testing; bootstrapping
             and power analysis can help pick the number of runs.
Locators:    AAAI PDF printed pages 3208 (Experimental Analysis, setup paragraph and
             Network Architecture), 3209 (Random Seeds and Trials heading and question),
             3211 (Fig. 5 and the Results paragraph, top of left column), 3213 ("What
             recommendations can we draw from our experiments?"). arXiv v3 supplement,
             p. 18, "Random Seeds", Figs. 24–25 repeat the split for TRPO and DDPG on
             HalfCheetah and Hopper.
Quote:       Fig. 5 caption, p. 3211: "TRPO on HalfCheetah-v1 using the same
             hyperparameter configurations averaged over two sets of 5 different random
             seeds each. The average 2-sample t-test across entire training distribution
             resulted in t = −9.0916, p = 0.0016."
             p. 3211: "We perform 10 experiment trials, for the same hyperparameter
             configuration, only varying the random seed across all 10 trials. We then
             split the trials into two sets of 5 and average these two groupings
             together."
             p. 3211: "While there can be no specific number of trials specified as a
             recommendation, it is possible that power analysis methods can be used to
             give a general idea to this extent"
             p. 3208: "We vary hyperparameters one at a time, while using a default setting
             for all others."
```

Affiliations as the AAAI PDF prints them: Peter Henderson, Riashat Islam, Joelle Pineau, Doina Precup and David Meger, McGill University; Philip Bachman, Microsoft Maluuba (Islam is listed under both). The course's off-the-shelf-agent lesson already links this paper in its Go deeper band, pointing at pp. 3–5 and p. 6 of the arXiv version.

### Andrychowicz et al., What Matters In On-Policy Reinforcement Learning? A Large-Scale Empirical Study (arXiv 2020); ICLR 2021 version titled "What Matters for On-Policy Deep Actor-Critic Methods? A Large-Scale Study"

```text
URL:         https://arxiv.org/abs/2006.05990 (v1, 10 Jun 2020; read in full for §1–§3)
             ICLR 2021 version: https://openreview.net/forum?id=nIAxjsniDzg (gated by a
             browser check; not read). Title and venue confirmed on
             https://iclr.cc/virtual/2021/poster/2527 and
             https://research.google/pubs/what-matters-for-on-policy-deep-actor-critic-methods-a-large-scale-study/
Kind:        primary. The authors (Google Research, Brain Team) designed and ran the study
             and describe their own method.
Establishes: firsthand: their design deliberately does not vary one choice at a time
             inside a group of interacting choices. It samples every choice in a thematic
             group at random, holds all choices outside the group at a base configuration,
             trains 3 seeds per sampled configuration, and scores a configuration by the
             median of the 3.
Paraphrase:  §2 "Difficulty of investigating choices" (pp. 2–3) gives two obstacles.
             Sampling all choices at random gives mostly failed agents. And many choices
             interact, for example learning rate and minibatch size, so they must be tuned
             together, and experiments that vary a single choice while interacting
             choices stay fixed may mislead. "Basic experimental design" (p. 3): choices
             are grouped where interactions are suspected (e.g. all network-architecture
             choices), the Adam learning rate is added to every group, choices within the
             group are sampled at random, and everything else stays at a base
             configuration close to PPOv2 defaults. Two analyses per choice: the 95th
             percentile of performance for each value, and how often each value appears
             in the top 5% of configurations. "Performance measures" (p. 3): 3 seeds per
             configuration; the median across the 3 is the configuration's score "to
             reduce the impact of training noise, i.e., that certain seeds of the same
             configuration may train much better than others".
Locators:    arXiv v1 §2 Study design: "Difficulty of investigating choices" (bottom of
             p. 2 to top of p. 3), "Basic experimental design" and "Performance measures"
             (p. 3). Abstract and §1 for >50 choices, >250,000 agents, five environments.
Quote:       p. 3: "many choices may have strong interactions with other related choices,
             for example the learning rate and the minibatch size. This means that such
             choices need to be tuned together and experiments where only a single choice
             is varied but interacting choices are kept fixed may be misleading."
```

Author list as printed on arXiv v1: Marcin Andrychowicz, Anton Raichuk, Piotr Stańczyk, Manu Orsini, Sertan Girgin, Raphael Marinier, Léonard Hussenot, Matthieu Geist, Olivier Pietquin, Marcin Michalski, Sylvain Gelly, Olivier Bachem, all Google Research, Brain Team. The brief's citation pairs the arXiv title with the year 2021. Cite one version consistently. The locators here are for arXiv v1. The course's observation-scale lesson cited the arXiv title.

### Patterson, Neumann, White and White, Empirical Design in Reinforcement Learning (JMLR 25, 2024)

```text
URL:         https://jmlr.org/papers/v25/23-0183.html (PDF read:
             https://jmlr.org/papers/volume25/23-0183/23-0183.pdf; arXiv:2304.01315v2 has
             the same page numbers)
Kind:        primary. The authors (University of Alberta and Amii) state their own
             methodological recommendations and run their own illustrative experiments.
Establishes: firsthand: (a) 30 tabular Expected Sarsa agents on one small maze vary
             widely in performance (Fig. 3a); (b) seeding the agent and the environment
             separately lets two conditions see the same environment draws for the same
             seed, a repeated-measures design that needs fewer runs; (c) a list of common
             errors including too few runs, uncontrolled seeds, and ablating components of
             an agent tuned with those components.
Paraphrase:  §2.2 (p. 8): agents from one algorithm differ through initialization and
             through the data stream each sees, including "differences in actions selected
             by different agents"; Fig. 3a shows 30 individual E-Sarsa agents on a simple
             tabular maze with their mean. §4.4 (pp. 29–31): comparing two algorithms by a
             confidence interval on the paired difference D = A − B is more powerful than
             comparing two separate intervals. The worked example (p. 31): with one global
             seed, two agents with different random draws in initialization start the
             environment in different states for the same seed; separate agent and
             environment streams make the seed-0 runs of both conditions see the same
             observations. Summary item 7 (p. 33) repeats the advice. §7 "Common errors"
             (p. 42): averaging 3 or 5 runs is risky except when agent and environment are
             both deterministic; "Untuned agents in ablations": an agent tuned with its
             components may need different hyperparameters once one is removed or added;
             "Not controlling seeds": keep every difference between conditions except the
             one under test the same.
Locators:    p. 8 (§2.2, Fig. 3); p. 29–31 (§4.4 and "Example: Separating the random seed
             for the agent and environment"); p. 33 (recommendation 7); p. 42 (§7).
Quote:       p. 42: "Untuned agents in ablations: we may take an existing agent and
             ablate components. The agent was potentially tuned with those components,
             and there is no reason to believe the same hyperparameters will be reasonable
             for the agent with components removed or added."
             p. 42: "When we compare two experimental conditions (for instance comparing
             two algorithms), we should try to minimize the number of differences between
             the conditions"
```

The §2.2 text says Fig. 3a plots "the best and worst performance" of the agent, while the caption says "30 individual E-Sarsa agents". Describe it from the caption.

### Kanervisto, Scheller and Hautamäki, Action Space Shaping in Deep Reinforcement Learning (IEEE CoG 2020)

```text
URL:         https://arxiv.org/abs/2004.00980 (v2, 26 May 2020, the version read; the
             published paper is DOI 10.1109/CoG47356.2020.9231687, pp. 479–486, not read)
Kind:        primary. The authors define the transformations and run the experiments.
Establishes: firsthand: (a) "remove actions" (RA) named as one of three action-space
             transformations used in game RL, alongside discretizing continuous actions
             (DC) and converting multi-discrete to discrete (CMD); (b) PPO results with
             and without removed actions on a toy task, Atari, ViZDoom, Obstacle Tower and
             StarCraft II minigames; (c) no-op "bogus" actions slow a Discrete agent on
             the toy task.
             Repeats: that removing "sneak" and "backward" is common in Minecraft
             competition entries (cites [9], [10], [13], [29]).
Paraphrase:  §II-C(a) (p. 2): many games include actions unnecessary or harmful for the
             task; removing them "helps with exploration, as there are less actions to
             try", but "requires domain knowledge of the environment, and it may restrict
             agent's capabilities". §III-B (pp. 3–4): Get-To-Goal toy task; "Bogus actions"
             are extra no-op actions, standing in for actions that only work in specific
             situations such as Doom's USE. Fig. 2 (p. 4, right panel): steps to solve
             rise with the number of bogus actions under a Discrete space and stay flat
             under MultiDiscrete; ten repetitions. §III-C (p. 4): on six Atari games the
             minimal and full action sets show "no clear difference" on average, and in
             Enduro both all-button spaces beat the minimal one. §III-D (p. 5): in
             ViZDoom, more available buttons improve results in harder scenarios. §III-E
             (p. 5): in Obstacle Tower, every space that allows moving backward learns
             slower, which they read as support for removing actions that "can negate
             other actions during random exploration". §III-F and Fig. 6 (pp. 5–7): on two
             StarCraft II minigames a minimal action set improves learning; on two others
             it does not. §IV (p. 7): removing actions "can lower the overall performance
             (Doom), but it can be an important step to make environments learnable";
             their guide is to start with only the necessary actions and add removed ones
             back if the agent learns.
Locators:    arXiv v2 pp. 2 (§II-C a), 3–4 (§III-B, Figs. 1–2), 4 (§III-C, Fig. 3),
             5 (§III-D, §III-E), 5–7 (§III-F, Fig. 6), 7 (§IV).
Quote:       p. 7: "Start by removing all but the necessary actions and discretizing all
             continuous actions. Avoid turning multi-discrete actions into a single
             discrete action and limit the number of choices per discrete action. If the
             agent is able to learn, start adding removed actions for improved
             performance, if necessary."
```

Kanervisto et al. did not introduce removal. Their Table I lists it in earlier competition entries and environments, and they cite Zahavy et al. for per-state elimination. They are the first source found that names removal as a transformation and tests it on its own across several environments, so they are the paper to link for removal.

### Zahavy, Haroush, Merlis, Mankowitz and Mannor, Learn What Not to Learn: Action Elimination with Deep Reinforcement Learning (NeurIPS 2018)

```text
URL:         https://arxiv.org/abs/1809.02121 (v3)
Kind:        primary for its own method.
Establishes: firsthand: a learned, per-state action elimination network trained from an
             environment's elimination signal, tested in text games with over a thousand
             actions.
Paraphrase:  Abstract: when many actions are redundant or irrelevant it can be easier to
             learn which actions not to take; the AEN predicts invalid actions from an
             external signal and the DQN chooses among the rest.
Locators:    abstract, p. 1.
```

Zahavy et al. eliminate actions state by state, which the course taught as masking. This paper is what to cite if the page has to say that per-state elimination is a separate idea. It is not a source for removing an action from the whole set.

### Hessel et al., Rainbow: Combining Improvements in Deep Reinforcement Learning (AAAI 2018)

```text
URL:         https://arxiv.org/abs/1710.02298
Kind:        primary for its own ablation.
Establishes: firsthand: a leave-one-out ablation. Each of six variants removes one
             component from the full agent, and the paper states the measured
             contributions hold "in the context of this specific combination".
Paraphrase:  "Ablation studies" (p. 6): prioritized replay and multi-step learning were
             the most important, and removing either hurt median performance; removing
             the dueling network made no significant aggregate difference, though the
             effect varied by game; the effect of double Q-learning was limited and they
             link it to the value distribution's support of −10 to +10.
Locators:    arXiv p. 6, "Ablation studies" paragraph and Figs. 3–4.
Quote:       p. 6: "In each ablation, we removed one component from the full Rainbow
             combination."
```

Stage 4 has a lesson planned on Rainbow's ablation, so this lesson gives it a sentence at most. It is the field's standard one-change ablation, run downward from the full agent instead of upward from a baseline. A search of the text for "seed", "run" and "repeat" found no statement of how many runs per game the ablations used.

### Reda, Tao and van de Panne, Learning to Locomote: Understanding How Environment Design Matters for Deep Reinforcement Learning (MIG 2020)

```text
URL:         https://arxiv.org/abs/2010.04304 (published DOI 10.1145/3424636.3426907)
Kind:        primary for its own experiments.
Establishes: firsthand: environment design choices (initial-state distribution, state
             representation, reward structure, control frequency, termination,
             curriculum, action space, torque limits) studied one issue at a time from the
             default PyBullet environments, 10 seeds per experiment, the same seed set
             throughout.
Paraphrase:  §2 Experimental Setting (p. 2): TD3 on PyBullet locomotion tasks; "Each
             experiment is performed a total of 10 times, and averaged across seeds. The
             set of seeds is always the same." The paper then takes each design issue in
             turn.
Locators:    arXiv v1 abstract and §2, p. 2.
```

This is the nearest published precedent for the project's form: environment design choices, not agent hyperparameters, each varied from a default across a fixed seed set.

### Gymnasium 1.4.0 (Farama Foundation)

```text
URL:         https://pypi.org/project/gymnasium/1.4.0/ (release);
             https://gymnasium.farama.org/v1.4.0/api/env/ (Env.reset);
             https://gymnasium.farama.org/v1.4.0/api/spaces/fundamental/ (Discrete,
             MultiDiscrete);
             https://gymnasium.farama.org/v1.4.0/api/wrappers/action_wrappers/
             (TransformAction). Source checked in the released wheel
             gymnasium-1.4.0-py3-none-any.whl (sha256 1cb947c5…fdf0e from PyPI).
Kind:        primary. The maintainers' own documentation and code.
Establishes: firsthand: the API facts below, for the current release.
Paraphrase:  Release: 1.4.0 is the newest release on PyPI, uploaded 2026-10-05, and it
             requires Python 3.10 or later. Recent course lessons (action-masking-in-q-learning,
             held-out-levels, factored-action-spaces, time-awareness) pin gymnasium==1.4.0.
             Env.reset(*, seed=None, options=None) returns (observation, info). An integer
             seed resets the environment's generator np_random even if it already
             exists. With seed=None and an existing generator, the generator is not reset
             and np_random_seed is unchanged. With seed=None and no generator yet, a seed
             is drawn from an entropy source. The docstring advises calling reset with a
             seed right after creating the environment "and then never again", and says a
             custom environment's reset should begin with super().reset(seed=seed).
             reset does not seed the action space. The Env docstring says a seed for
             reproducible action sampling "can be set with env.action_space.seed(123)",
             and Discrete.sample draws from the space's own np_random, not the env's.
             Discrete(n, seed=None, start=0, dtype=np.int64) is the set {start, ...,
             start + n − 1}. Discrete.sample(mask=...) takes an int8 array of shape (n,)
             with 1 for allowed actions, and returns start if every entry is 0.
             MultiDiscrete(nvec, dtype=np.int64, seed=None, start=None) is the Cartesian
             product of Discrete spaces with counts nvec. Its positional order differs
             from Discrete's: dtype is second, so pass seed and start by keyword.
             TransformAction(env, func, action_space) applies func to each action before
             step and replaces the wrapper's action_space. With a smaller Discrete space
             and a function mapping each new index to an old action, it removes actions
             without editing the environment. No 1.4.0 wrapper is named for removing
             actions (wrapper list in gymnasium/wrappers/__init__.py).
Locators:    gymnasium/core.py, Env.reset docstring and body (lines 124–171 in the 1.4.0
             wheel) and Env class docstring Note (line 55); spaces/discrete.py, __init__
             and sample; spaces/multi_discrete.py, __init__; spaces/space.py, seed;
             wrappers/transform_action.py, TransformAction. Docs pages above, sections
             "gymnasium.Env.reset", "Discrete", "MultiDiscrete", "TransformAction".
Quote:       core.py reset docstring: "If you pass an integer, the PRNG will be reset even
             if it already exists. Usually, you want to pass an integer *right after the
             environment has been initialized and then never again*."
```

### Arcade Learning Environment documentation (Farama Foundation)

```text
URL:         https://ale.farama.org/environments/ (section "Action Space")
Kind:        primary. The maintainers state their environments' defaults.
Establishes: firsthand: Atari environments default to a reduced action set per game,
             and full_action_space=True restores all 18 console actions.
Quote:       "By default, most environments use a smaller subset of the legal actions
             excluding any actions that don't have an effect in the game. If users are
             interested in using all possible actions, pass the keyword argument
             full_action_space=True to gymnasium.make."
Locators:    "Action Space" section, below the 18-action table.
```

This is a familiar case of removal: the default Atari environments drop the actions that do nothing in each game. The page is unversioned. ale-py's current release on PyPI is 0.12.1 (2026-08-16).

### Published course lessons (from `nb history`, library checkout under .nb-work/library)

Each entry gives the slug, the headline, and what the lesson taught that this project uses. A lesson is behind a design choice where the Key and Door baseline faults in the commission map to it.

```text
Lessons behind a stage 3 design choice:
- frame-stacking-and-the-markov-property: "Q-learning values a rolling ball's cell by
  how often each speed reaches it". An observation that leaves out part of the state
  merges situations that need different moves into one table entry; a two-frame stack
  restores the speed. Behind: an observation without "key held".
- time-awareness: "Cell 5's best move points away from the goal when one move is left".
  Under a task's own time limit the moves left belong in the state; Q-learning earns the
  optimal return only when its observation includes them. Behind: no moves-left feature.
- potential-based-shaping: "A progress reward paid as a change in potential leaves the
  optimal policy alone". Shaping paid as γΦ(s′) − Φ(s) keeps the optimal arrows, and
  under a time limit the cut cell must keep its potential. Behind: a sparse reward.
- specification-gaming: "Looping through a checkpoint worth 1 beats a finish worth 10 at
  a discount of 0.99". A progress reward that pays on every crossing makes an endless
  loop optimal. Behind: the risk in adding a reward for picking up the key or opening
  the door.
- reward-scale: "A courier paid for every move never delivers". Rescaling keeps optimal
  routes, while clipping and shifting can change them. Behind: any change to step costs
  or reward size.
- action-masking-in-q-learning: "Illegal moves that Q-learning never makes still set its
  values in the Tower of Hanoi". A mask removes moves per state, and it must reach both
  the choice and the target's max. Behind: the distinction between masking an action
  per state and removing it from the set.
- action-masking-in-maskable-ppo: "MaskablePPO's network never learns which moves are
  illegal". The off-the-shelf version of masking. Behind: the same distinction.
- action-discretization: "The best number of torque levels for balancing a pendulum
  rises with the learning budget". Each added action is one more estimate per cell, so
  the best action count depends on the training budget. Behind: the cost of an extra
  action, and why a design change's effect depends on the budget.
- factored-action-spaces: "Per-component Q-tables settle wrong only on the rover's steep
  ledge". MultiDiscrete actions and per-component tables. Behind: action-set
  structure, if the writer factors Key and Door's actions.
- observation-scale: "Reporting position in raw millimetres keeps PPO from using a
  cart's velocity". Units and standardization of observation components. Not a fault
  for a tabular learner.
- action-frequency: "Deciding ten times as often leaves Q-learning a tenth of the gap
  between two pushes". Action repeat and the action gap.
- held-out-levels: "Held-out levels catch a grid agent that memorized its training
  levels". Observation contents that generalize, checked on held-out levels.
- domain-randomization: "A cart that can't see its load brakes for the heaviest one".
  Randomizing a hidden parameter yields a policy for the mixture.

Lessons behind the agent and the measurement:
- sarsa-and-q-learning: "Moving at random half the time, Q-learning still learns the
  optimal arrows". Introduced Q-learning, its target, and td_control.py.
- epsilon-greedy-exploration: "ε-greedy control settles for the best policy that keeps
  exploring". Introduced ε-greedy: every move gets probability at least ε divided by the
  number of moves, so removing a move raises that floor for the rest.
- termination-and-truncation: "Q-learning that treats its time limit as terminal learns
  the values of a different grid". Gymnasium's two flags, grid_env.py, and q_gym.py, the
  Q-learning that sees only what the environment returns (reused by time-awareness).
- checking-a-custom-environment: "Gymnasium's environment checker passes a grid with a
  backward slip". The environment checker, random and hand-drawn baselines, and a gap
  beyond 3 standard errors flagged as more than noise.
- training-an-off-the-shelf-agent: "PPO's greedy arrows outscore the sampled moves its
  training curve averages". Several training seeds, a separate evaluation environment,
  baselines, the standard error σ/√n, and n ≥ (3σ/d)² to resolve a gap d. Links
  Henderson et al. in Go deeper.
```

Course status confirmed from the listing: published stage 3 lessons run from observation-scale (2026-11-13) to time-awareness (2026-11-28). The listing has no lesson on action removal or on a design project.

## Contradictions

1. **One change at a time and interacting choices.** The commission measures each change alone from the baseline before combining any. Henderson et al. use that design (p. 3208). Andrychowicz et al. write that it "may be misleading" for choices that interact, and sample interacting choices together instead (arXiv v1 p. 3). Rainbow's authors limit their leave-one-out ablation to "this specific combination" (p. 6). The sources agree that an effect measured from one baseline is the effect at that baseline. The commission's second clause is consistent with them, provided the page says the solo measurement holds at the baseline and that a pair of interacting changes has to be measured together as well.

2. **Fixed agent settings across design changes.** Patterson et al. warn that an agent's hyperparameters, tuned for one configuration, may not suit it once a component is added or removed (p. 42). In this project the step size, ε and the episode budget stay fixed while the environment changes. The course's action-discretization lesson showed that the best action count changes with the training budget. A time-aware observation multiplies the table's rows, and removing an action changes ε-greedy's per-action floor. A change can therefore look helpful or harmful at one budget or ε and not at another. The page should name the budget and ε each comparison holds at.

3. **Spread between seeds against the uncertainty of a mean.** The one-idea sentence says a change has an effect "only when the difference it makes is larger than the spread between seeds of the same design". The sources and the course measure differently. Henderson et al. recommend significance testing and power analysis and give no seed count (pp. 3211, 3213). Patterson et al. compare conditions with an interval on the paired difference (§4.4). The course's off-the-shelf-agent lesson taught that a mean's standard error is σ/√n, and that a gap smaller than one run's spread can be resolved with enough runs. Taken literally, the sentence conflates whether an effect exists with whether these seeds can show it, and it contradicts what the course has taught. Wording such as "larger than seed-to-seed variation alone produces between two groups of the same design" matches Henderson's experiment and survives the earlier lesson. Stage 4 owns intervals, so the page can show the spread and point forward.

4. **Removing a never-useful action does not always help.** Kanervisto et al. found removal helpful in Obstacle Tower (backward movement) and in two StarCraft II minigames. It made no clear average difference on Atari, the full set beat the minimal set in Enduro, and more buttons helped in harder ViZDoom scenarios (pp. 4–7). Their bogus-action result, where extra no-ops slow a Discrete agent, is the closest to Key and Door's useless action. The page should claim no more than its own runs show.

5. **Wording in Kanervisto et al.** Below Fig. 1 (p. 4) they write that agents "learn slower the more actions they have available" and then "This demonstrates how removing actions can be detrimental to the performance". The figure shows fewer actions learning faster, so "detrimental" reads as a slip. Cite the figure and §IV, not that sentence.

6. **Minor, Henderson et al.** The main text says most experiments use OpenAI Baselines implementations (p. 3208). The arXiv supplement's "Random Seeds" section (p. 18) says the seed split used the rllab TRPO (Duan et al. 2016). Say "TRPO" without naming an implementation.

7. **Henderson's t-test.** The Fig. 5 test is taken "across entire training distribution", pooling points along the curves, with 5 runs per group. Use the figure to show two groups of five seeds of one design apart. Do not present t = −9.09 as a measure of effect size.

## Numbers

```text
Figure: 10 TRPO trials, one configuration, split into two groups of 5
Owner:  Henderson et al., AAAI 2018, p. 3211 (Results, Fig. 5)
Scope:  HalfCheetah-v1, 2 million timesteps, only the seed varies

Figure: t = −9.0916, p = 0.0016 (2-sample t-test between the two groups)
Owner:  Henderson et al., Fig. 5 caption, p. 3211
Scope:  "across entire training distribution" of the two averaged curves

Figure: about 4,000 and about 2,700 average return at 2 × 10^6 timesteps (read from
        the plot; the paper prints no final values for Fig. 5)
Owner:  Henderson et al., Fig. 5, p. 3211
Scope:  the two 5-seed averages at the end of training

Figure: 5 trials per evaluation, the same seed set in every experiment
Owner:  Henderson et al., p. 3208
Scope:  all of their experiments

Figure: more than 50 choices, more than 250,000 agents, 5 environments
Owner:  Andrychowicz et al., arXiv v1, abstract and §1
Scope:  the whole study

Figure: 3 seeds per configuration, scored by the median of the 3
Owner:  Andrychowicz et al., arXiv v1 p. 3, "Performance measures"
Scope:  each sampled hyperparameter configuration; 1M steps (Hopper, HalfCheetah,
        Walker2d) or 2M (Ant, Humanoid)

Figure: 30 tabular Expected Sarsa agents on one maze
Owner:  Patterson et al., JMLR 2024, p. 8, Fig. 3a
Scope:  one algorithm, one environment, 100,000 steps (x-axis of the figure)

Figure: 10 seeds per experiment, the same set throughout
Owner:  Reda et al., MIG 2020, p. 2
Scope:  every environment-design experiment in the paper

Figure: Get-To-Goal, Discrete space: about 1.1 × 10^5 steps to solve with 1 bogus action,
        about 2.0 × 10^5 with 5 (read from the plot); MultiDiscrete stays near
        0.9–1.0 × 10^5 out to 20
Owner:  Kanervisto et al., arXiv v2 p. 4, Fig. 2 right panel
Scope:  ten repetitions; the x-axis is labelled "Number of actions" and the paper does
        not define "steps to solve" or say why the Discrete curve stops at 5

Figure: Atari full action set 18; minimal sets of 4 (Breakout), 6 (Space Invaders,
        Q*bert), 9 (MsPacman, Enduro); five training seeds
Owner:  Kanervisto et al., arXiv v2 p. 4, §III-C and Fig. 3 caption
Scope:  six games, "v4" environments, PPO

Figure: six ablated variants; full Rainbow beat both the prioritized-replay and the
        multi-step ablation in 53 of 57 games
Owner:  Hessel et al., arXiv p. 6
Scope:  57 Atari games

Figure: Gymnasium 1.4.0, uploaded to PyPI 2026-10-05, requires Python ≥ 3.10
Owner:  PyPI JSON for gymnasium
Scope:  newest release as of 2026-11-29
```

## Limits

- No source gives the number of seeds a design claim needs. Henderson et al. say no specific number can be recommended (p. 3211). The lesson has to choose its count and show every seed.
- No RL primary found shows that applying changes cumulatively in different orders gives different per-change gains. Andrychowicz et al. assert that choices interact, which implies it. The lesson's own runs must show it, with a 2×2 of the two interacting changes.
- The design-of-experiments literature on one-factor-at-a-time against factorial designs (Czitrom, "One-Factor-at-a-Time versus Designed Experiments", The American Statistician 53(2):126–131, 1999, DOI 10.1080/00031305.1999.10474445) is paywalled and was not read. Do not cite it.
- The ICLR 2021 version of Andrychowicz et al. could not be opened (OpenReview browser check), so its page and section numbers are unconfirmed. Cite the arXiv version for the locators here.
- No primary was found that studies removing a single never-useful action in tabular Q-learning. Kanervisto et al. use PPO on games. The lesson's runs are its own evidence.
- The final returns in Henderson's Fig. 5 and the values in Kanervisto's Fig. 2 are plot readings, not printed figures. Give them as approximate or describe the gap without numbers.

## Source assets

```text
Asset: Henderson et al., Fig. 5, "HalfCheetah-v1 (TRPO, Different Random Seeds)", AAAI
       PDF p. 3211, top of left column
Shows: two average learning curves of one TRPO configuration, each over 5 seeds, with
       shaded bands, separating early and ending about 1,300 apart
Crop:  keep both curves, both shaded bands, the axis labels and ticks, and the legend.
       Both legend entries read "Random Average (5 runs)", which is the point, so keep
       it. The caption with the t-test can go in the page's own caption.

Asset: Patterson et al., Fig. 3a, "Performance of reinforcement learning agents in a
       maze", JMLR p. 8, top left
Shows: 30 individual tabular Expected Sarsa runs on one small maze with their mean, a
       tabular analog of the spread Key and Door's seeds will show
Crop:  keep panel (a) only, with its axes and the mean line; omit panel (b), the rat
       data

Asset: Kanervisto et al., Fig. 2, arXiv v2 p. 4, top of right column
Shows: steps to solve against the number of extra moving actions (left) and of no-op
       "bogus" actions (right), Discrete against MultiDiscrete
Crop:  the right panel shares its y-axis ("Steps to solve", ×1e5) with the left. A crop
       of the right panel alone loses the scale, so keep the whole figure or keep the
       left panel's y-axis.

Asset: Andrychowicz et al.: None found. Their figures report per-choice results, and no
       figure draws the experimental design.
Asset: Hessel et al.: Fig. 3 (median normalized score of the full agent and six
       ablations, arXiv p. 6) exists, but it belongs to the stage 4 lesson.
Asset: Reda et al.: None found that shows the method.
Asset: Gymnasium 1.4.0 documentation: None found.
Asset: ALE documentation: None found. The 18-action table is text.
Asset: Zahavy et al.: None found that the page needs.
```

## Discarded

```text
https://arxiv.org/abs/1709.06009: Machado et al., "Revisiting the Arcade Learning Environment". Searched for a minimal-versus-full action set discussion; it only lists "Full" in its parameter table (Table 5). Nothing on removal.
https://www.tandfonline.com/doi/abs/10.1080/00031305.1999.10474445: Czitrom 1999, paywalled (403); not read, so not usable.
https://openreview.net/pdf?id=nIAxjsniDzg: ICLR 2021 PDF of Andrychowicz et al., behind a browser check; the arXiv v1 was read instead.
https://github.com/Farama-Foundation/Gymnasium/releases/tag/v1.4.0: returned 403; the release was confirmed on PyPI and in the wheel instead.
```
