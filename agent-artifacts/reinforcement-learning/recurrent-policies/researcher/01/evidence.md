# Evidence: reinforcement-learning/recurrent-policies (researcher 01)

The sources support every citation the lesson is likely to make, and some of the support needs careful wording. Bakker's paper fixes the T-maze: a cue appears only at the start, every corridor cell gives the same observation, and the corridor length N ran from 5 to 70. His LSTM agent learned every run up to N = 50 and fewer after that. It was an online Advantage(λ) value learner, not a policy-gradient agent. Bakker never ran a history window. He only asserts that a window fails once the cue falls outside it. The AAAI version of DRQN contains the flickering-Pong comparison against 4-frame and 10-frame DQN, but the current arXiv version has dropped that figure. DRQN describes sequential updates that carry the hidden state forward, but every result it reports uses zero-state random 10-step updates, and the authors found the two schemes perform about the same. sb3-contrib RecurrentPPO 2.9.2 is the current release, and GitHub master points at that tag as of 2026-12-22. I read the source and ran it. It stores the LSTM state at every step and applies the reset inside the forward pass from an episode-start flag. It cuts minibatches into in-order sequences at episode starts and environment changes and pads them. Replaying from the stored states reproduces the rollout log-probabilities exactly, and replaying from zeros does not. R2D2 supports a one-line pointer. The evidence is thin or cuts against the commission in three places. Nothing published measures a k-frame stack on this T-maze, so the lesson's run has to produce that contrast. Keeping the cue inside the window is necessary for a frame stack, and DRQN shows it is not sufficient. The recurrent side also depends on L in practice: Bakker's own curve, Ni et al.'s LSTM failing at a memory length of 250, and a gradient window in sb3-contrib bounded by `n_steps` and `batch_size`.

## Sources

### Bakker, "Reinforcement Learning with Long Short-Term Memory" (NIPS 14)

```text
URL:         https://proceedings.neurips.cc/paper_files/paper/2001/hash/a38b16173474ba8b1a95bcbc30d3b8a5-Abstract.html
             (PDF: https://proceedings.neurips.cc/paper_files/paper/2001/file/a38b16173474ba8b1a95bcbc30d3b8a5-Paper.pdf)
Kind:        primary. Bram Bakker, "Dept. of Psychology, Leiden University / IDSIA", reports his own
             method (RL-LSTM) and his own experiments.
Establishes: firsthand: the T-maze design, the agent, and the success counts by corridor length.
             Asserted without a run: that fixed-size history windows fail once the cue is outside the window.
Paraphrase:  The T-maze is a grid corridor. The agent starts at S and must reach a T-junction, then move
             North or South to a goal it cannot see. The goal side is given by a "road sign" observed only
             at the start. Actions are North, East, South and West. Correct choice at the junction: +4.
             Wrong choice: −0.1. Either way the episode ends and the next goal side is drawn at random.
             Standing still: −0.1. Observations: 011 or 110 at the start, 101 everywhere in the corridor,
             010 at the junction. N was varied from 5 to 70, with 10 runs per condition. Under optimal
             actions the agent "must remember the observation from the starting position for N timesteps".
             Early in learning it takes many more actions to reach the junction, so the histories it sees
             vary from episode to episode. The agent is an LSTM (3 inputs, 12 standard hidden units,
             3 memory cells) whose outputs are Advantage values, trained online by Advantage(λ) learning
             with eligibility traces. Gradients through the memory cells use a variant of RTRL, with a
             weight update at every timestep. Exploration is Boltzmann, with the temperature set by a
             separate feedforward net trained to predict |TD error|, and Bakker calls this directed
             exploration crucial on the T-maze. Baselines: an Elman network trained by BPTT, and a
             table-based agent with one memory bit that it can switch and that appears in its observation.
             A run is a success if the agent picks the correct junction action in over 80% of cases.
             Result: "RL-LSTM has perfect performance up to N = 50, after which performance gradually
             decreases." Conclusion: "minimal time lag dependencies of up to 70 timesteps".
Locators:    Intro, p. 1475 (history windows). Sec. 2 "Learning", p. 1477 (RTRL, per-step updates).
             Sec. 3, pp. 1477–1478 (Advantage learning, traces, exploration). Sec. 4 and Fig. 2,
             p. 1479 (T-maze setup). Fig. 3 and the success criterion, p. 1480. Noisy T-maze and Fig. 4,
             pp. 1480–1481. Sec. 5, p. 1482. The PDF has no printed page numbers. PDF page n is
             proceedings page 1474 + n.
Quote:       p. 1475: "If the relevant piece of information to be remembered falls outside the history
             window, the agent cannot use it."
             p. 1480: "The long-term dependency nature of the task virtually rules out history window approaches."
             (Both are assertions. No history-window agent was run.)
```

### Hausknecht and Stone, "Deep Recurrent Q-Learning for Partially Observable MDPs" (AAAI 2015 Fall Symposium)

```text
URL:         https://cdn.aaai.org/ocs/11673/11673-51288-1-PB.pdf
             (header: "Sequential Decision Making for Intelligent Agents, Papers from the AAAI 2015 Fall
             Symposium", pp. 29–37). arXiv record: https://arxiv.org/abs/1507.06527 (latest v4, 11 Jan 2017).
Kind:        primary. Matthew Hausknecht and Peter Stone, "Department of Computer Science, The University
             of Texas at Austin", report their own architecture and experiments.
Establishes: firsthand: DRQN (an LSTM in place of DQN's first fully connected layer, one 84×84 frame
             per step), the two replay update schemes, and the flickering-Pong comparison.
Paraphrase:  Two update schemes (p. 31). "Bootstrapped Sequential Updates": sample an episode, start at its
             beginning, and carry the hidden state forward to the end. "Bootstrapped Random Updates": start
             at a random point and unroll a fixed number of steps, with the initial state "zeroed at the
             start of the update". The authors note that zeroing makes it harder for the LSTM to learn
             functions longer than the BPTT span. They report that both schemes are viable with "similar
             performance", and "all results herein use the randomized update strategy". DRQN is trained
             with BPTT over the last ten timesteps (p. 32). Flickering Pong (p. 31): each screen is fully
             shown or fully obscured with p = 0.5. They train a 1-frame DRQN, a standard 4-frame DQN and a
             10-frame DQN. More frames help DQN, "Nevertheless, even with 10 frames of history, DQN still
             struggles to achieve positive scores". DRQN "regularly achieves scores exceeding 10 points out
             of a maximum of 21" (p. 32). Policies trained at p = 0.5 and evaluated at other p: DRQN
             improves as observability rises, while 10-frame DQN peaks near the training probability
             (p. 32, Fig. 4b). Across ten flickering games, "Pong represents an outlier" and recurrency
             gives "no systematic improvement" (p. 35).
Locators:    Intro, p. 29 (DQN cannot master games needing memory beyond four screens). POMDP definition,
             p. 30. "Stable Recurrent Updates", p. 31. "Flickering Pong POMDP", pp. 31–32. Fig. 4,
             p. 33. Table 2 (flickering scores), p. 34. "Discussion and Conclusion", p. 35.
Quote:       p. 32: "Flickering Pong provides an example in which a recurrent deep network performs better
             even when given access to the same number of past observations as the non-recurrent network."
Version note: arXiv v4 (2017) removed Fig. 4 (the 1-frame DRQN vs 4- and 10-frame DQN curves), the
             "We train 3 types of networks" paragraph and the "Can DRQN Mimic" section. Its abstract and
             conclusion were rewritten. Cite the AAAI PDF (or arXiv v3) for the 10-frame comparison.
```

### sb3-contrib RecurrentPPO, source code at release 2.9.2

```text
URL:         https://github.com/Stable-Baselines-Team/stable-baselines3-contrib/blob/v2.9.2/sb3_contrib/common/recurrent/buffers.py
             https://github.com/Stable-Baselines-Team/stable-baselines3-contrib/blob/v2.9.2/sb3_contrib/common/recurrent/policies.py
             https://github.com/Stable-Baselines-Team/stable-baselines3-contrib/blob/v2.9.2/sb3_contrib/ppo_recurrent/ppo_recurrent.py
             Release: https://pypi.org/project/sb3-contrib/2.9.2/ (uploaded 2026-10-26)
Kind:        primary. This is the code of the maintained implementation (Stable-Baselines-Team).
Establishes: firsthand: how the current release stores, resets and replays LSTM state.
Currency:    sb3-contrib 2.9.2 is the latest on PyPI (requires stable_baselines3 >=2.9.2,<3.0; Python
             >=3.10). On 2026-12-22, `git ls-remote` showed HEAD = refs/tags/v2.9.2 = a8af636, so master
             has no changes after the release. The PyPI sdist files are byte-identical to the GitHub
             files at v2.9.2. github.com returns 403 to curl here but loads in a browser-style fetch.
Paraphrase:  Storing. The buffer allocates hidden and cell arrays for actor and critic with shape
             (n_steps, n_layers, n_envs, hidden) (ppo_recurrent.py L174, buffers.py L131–136). `add`
             stores the LSTM state for every step (buffers.py L138–147). The collection loop passes
             `self._last_lstm_states`, the state going into step t, with `self._last_episode_starts`, the
             done flag from step t−1 (ppo_recurrent.py L287–299). The state starts at zeros
             (L161–172). It then carries across rollouts and is not reset at a rollout boundary (L231).
             Resetting. `_process_sequence` multiplies the incoming state by (1 − episode_start) before
             each step, both at collection and during training (policies.py L162–210, reset at L199–204).
             When no sequence in the batch contains an episode start, it runs the LSTM in one call
             (L188–193). The stored array therefore holds the pre-reset carried state at an episode start.
             The zeroing happens in the forward pass.
             Sequences. `get` swaps (n_steps, n_envs) to env-major order and flattens while keeping time
             order (buffers.py L153–176). It rotates the flat index by a random split point and yields
             contiguous minibatches of `batch_size` flat indices (L182–199): "Trick to shuffle a bit:
             keep the sequence order but split the indices in two". `create_sequencers` starts a new
             sequence at every episode start, at every environment change (the first step of each env's
             rollout is flagged) and at the first index of the minibatch (L66–97). Each sequence is
             padded to the longest in the minibatch (L17–40). Its initial LSTM state is the stored state
             at its first index (L216–231). A mask of ones over real steps (L243) drops padding from the
             losses (ppo_recurrent.py L343 and later). Because sequences never cross an episode start,
             a sequence that begins at one is zeroed by the flag at its first step.
             Defaults: n_steps=128, batch_size=128 (in timesteps), n_epochs=10 (ppo_recurrent.py
             L79–81). lstm_hidden_size=256, n_lstm_layers=1, shared_lstm=False, enable_critic_lstm=True
             (policies.py L82–85), so actor and critic have separate LSTMs by default. With shared_lstm the
             critic reuses the actor LSTM's output with gradient detached (L240).
             Truncation (timeout) bootstrap: on a truncated done, the terminal value is computed from the
             critic LSTM state of that env with episode_start = 0 (ppo_recurrent.py L268–285).
Locators:    file and line numbers as given, at tag v2.9.2.
Quote:       ppo_recurrent.py L358: "# ratio between old and new policy, should be one at the first iteration"
```

### sb3-contrib RecurrentPPO documentation (2.9.2)

```text
URL:         https://sb3-contrib.readthedocs.io/en/v2.9.2/modules/ppo_recurrent.html
Kind:        primary. The maintainers document their own algorithm.
Establishes: that RecurrentPPO exists in 2.9.2 with MlpLstmPolicy, CnnLstmPolicy and MultiInputLstmPolicy,
             and that, apart from recurrent support, "the behavior is the same as in SB3's core PPO".
             It also gives the inference-time contract.
Paraphrase:  At inference, `predict()` must receive `state` (the LSTM states) and `episode_start`, and the
             example feeds `dones` back as `episode_starts`. Dict action spaces are unsupported. The Results
             section links a report comparing PPO and RecurrentPPO on masked-velocity tasks, with and
             without frame stacking.
Locators:    "Recurrent PPO" intro. "Example" (note box and loop). "Results". Constructor signature under
             "Parameters".
Quote:       "It is particularly important to pass the lstm_states and episode_start argument to the
             predict() method, so the cell and hidden states of the LSTM are correctly updated."
```

### Stable-Baselines3 2.9.2, "Vectorized Environments"

```text
URL:         https://stable-baselines3.readthedocs.io/en/v2.9.2/guide/vec_envs.html
Kind:        primary. The maintainers document the VecEnv contract that RecurrentPPO collects through.
Establishes: SB3's autoreset convention, which determines which step carries the reset flag.
Paraphrase:  SB3 VecEnvs reset a finished sub-environment within the same `step` call. The observation
             returned with done[i] = True is the first observation of the next episode. The real final
             observation is in infos[i]["terminal_observation"]. `step` returns 4-tuples, with
             dones = terminated or truncated, and infos[i]["TimeLimit.truncated"] marks truncation.
Locators:    note box under "Vectorized Environments". Section "VecEnv API vs Gym API".
Quote:       "the observation returned for the i-th environment when done[i] is true will in fact be the
             first observation of the next episode"
```

### Kapturowski, Ostrovski, Quan, Munos, Dabney, "Recurrent Experience Replay in Distributed Reinforcement Learning" (ICLR 2019)

```text
URL:         https://openreview.net/forum?id=r1lyTjAqYX
Kind:        primary. Authors at "DeepMind, London, UK" report their own agent (R2D2) and ablations.
Establishes: firsthand: replaying from a zero start state misestimates values. Storing the recurrent
             state in replay, with or without a burn-in prefix, reduces the error. R2D2 uses both.
Paraphrase:  R2D2 stores fixed-length sequences (m = 80) that overlap by 40 steps and never cross episode
             boundaries (p. 2). Section 3 restates DRQN's two schemes and DRQN's finding of little
             difference. It hypothesizes that zero start states suffice in mostly observable Atari but
             block long-term dependencies in memory-critical tasks (p. 3). It proposes "Stored state"
             (initialize from the stored recurrent state, which can go stale as parameters drift) and
             "Burn-in" (unroll on a prefix without updates, then train on the rest) (p. 4). It measures the
             Q-value discrepancy ΔQ against the true stored states at the first and last training step of
             each sequence. Zero state gives the largest discrepancy, stored state is much smaller, and
             both combined give the smallest discrepancy and the most robust gains. The agent uses burn-in
             l = 40 (pp. 4–5). Agents trained with stored state lose more when their history is cut at
             evaluation, which the authors read as evidence they use memory more (pp. 8–9). On-policy
             precedent: IMPALA "stores sequences of transitions along with an initial recurrent state" and
             trains on each once, so the data stays close to the learner parameters (p. 2).
Locators:    Sec. 2.2–2.3, p. 2. Sec. 3, pp. 3–5, Fig. 1 on p. 4. Sec. 5, pp. 8–9. Sec. 6, p. 9.
             Hyper-parameter table, Appendix p. 14. Page numbers follow the camera-ready ("Published as
             a conference paper at ICLR 2019"). OpenReview served an automated-access challenge, so I
             read the camera-ready through a copy at typeset.io. The citation should be the forum URL.
Quote:       p. 9: "either the context-dependent recurrent state should be stored along with the trajectory
             in replay, or an initial part of replayed sequences should be reserved for burn-in"
```

### Huang, Dossa, Raffin, Kanervisto, Wang, "The 37 Implementation Details of Proximal Policy Optimization" (ICLR Blog Track, 2022-03-25)

```text
URL:         https://iclr-blog-track.github.io/2022/03/25/ppo-implementation-details/
Kind:        secondary for what openai/baselines does (the authors report someone else's code with line
             links). Primary for CleanRL's ppo_atari_lstm.py, which the authors wrote.
Establishes: a compact, citable list of the LSTM bookkeeping the commission names, with links to the
             baselines source.
Paraphrase:  "5 LSTM implementation details": LSTM layer initialization. Zero initial LSTM states. Reset
             LSTM states at the end of the episode, through an end-of-episode flag "During rollouts or
             training". Mini-batches fetch sequential data from sub-environments, because order matters
             for an LSTM. Reconstruct LSTM states during training from a saved `initial_lstm_state`, which
             "ensures that we reconstructed the probability distributions used in rollouts". The Atari LSTM
             runs remove the frame stack (one frame).
Locators:    section "5 LSTM implementation details".
Quote:       "the ordering of the training data does matter in the LSTM setting. As a result, the
             mini-batches fetch the sequential training data from sub-environments."
```

### CleanRL `ppo_atari_lstm.py` (pinned commit) and its docs

```text
URL:         https://github.com/vwxyzjn/cleanrl/blob/fe8d8a03c41a7ef5b523e2e354bd01c363e786bb/cleanrl/ppo_atari_lstm.py
             (master HEAD on 2026-12-22). Docs: https://docs.cleanrl.dev/rl-algorithms/ppo/#ppo_atari_lstmpy
Kind:        primary. The project's own single-file implementation.
Establishes: a second, simpler bookkeeping scheme that matches the commission's wording closely.
Paraphrase:  The LSTM state is cloned once per rollout as `initial_lstm_state`. During the update each
             minibatch is a set of whole environments (num_envs // num_minibatches of them). Each one
             replays its full num_steps rollout in order from its slice of `initial_lstm_state`. The reset
             is `(1.0 - d) * lstm_state` per step, with d the done flag stored for that step, i.e. the done
             from the previous step. Defaults: num_envs = 8, num_steps = 128, num_minibatches = 4,
             update_epochs = 4, LSTM(512 → 128). The docs say the frame stack is reduced to 1 "To help
             test out the memory".
Locators:    get_states, file lines 140–158. Rollout loop, lines 233–257. Minibatch construction,
             lines 296–311. Args, lines 51–63. Docs: "ppo_atari_lstm.py" section.
```

### Ni, Ma, Eysenbach, Bacon, "When Do Transformers Shine in RL? Decoupling Memory from Credit Assignment" (NeurIPS 2023)

```text
URL:         https://arxiv.org/abs/2307.03864 (v4, 3 Nov 2023, camera-ready header "NeurIPS 2023")
Kind:        primary. Authors at Mila, Université de Montréal (Ni, Ma, Bacon) and Princeton University
             (Eysenbach) report their own experiments.
Establishes: firsthand: an LSTM agent on a T-maze in Bakker's style fails beyond a memory length of a
             few hundred steps, even with backpropagation over the full horizon. It also states the
             return of the best memoryless policy.
Paraphrase:  The Passive T-Maze (Example 1) has a corridor from the oracle state O, where the goal side is
             observed at t = 1, to the junction J. Every other cell gives the same null observation, with
             L = T − 1. The optimal policy returns 1.0, and "The optimal Markovian policy can only guess
             the goal position, ending with an expected return of 0.5" (p. 6). The agents are DDQN with an
             LSTM or a GPT-2 sequence model on observation and action histories, with context length set to
             the full horizon T (p. 7). Transformers solve memory lengths from 50 to 1500. "LSTM-based
             agents start to falter at a memory length of 250, underperforming the optimal Markovian
             policies with a return of 0.5" (p. 8). At a memory length of 1000, about 30% of LSTM runs hit
             NaN gradients (p. 8, footnote 8). Appendix B.2 says Bakker's T-maze differs in that moving
             left in the corridor is not penalized, and gives Bakker's largest horizon as 70 (p. 18).
Locators:    Sec. 3, Example 1 and Fig. 1, p. 6. Sec. 5 intro, p. 7. Sec. 5.1 and Fig. 3, p. 8.
             Appendix B.2, p. 18.
```

### Kaelbling, Littman, Cassandra, "Planning and acting in partially observable stochastic domains," Artificial Intelligence 101 (1998) 99–134

```text
URL:         https://doi.org/10.1016/S0004-3702(98)00023-X (open author copy:
             https://people.csail.mit.edu/lpk/papers/aij98-pomdp.pdf)
Kind:        primary for the POMDP formalism and the belief state as stated by its authors.
Establishes: a definition to cite if the lesson defines a POMDP or a belief state. Checked only for that.
Paraphrase:  A POMDP is a tuple ⟨S, A, T, R, Ω, O⟩, an MDP plus a finite observation set Ω and an observation
             function O(s′, a, o), the probability of observation o after action a lands in s′ (p. 105).
             The agent's belief state, a distribution over states, is "a sufficient statistic for the past
             history and initial belief state" (p. 106). The agent splits into a state estimator SE, which
             updates b from (b, a, o), and a policy π on b (Fig. 2, p. 106). The Bayes update is on p. 107.
             A memoryless stochastic policy can beat a deterministic one in aliased states, but "it is
             necessary to use memory of previous actions and observations" to disambiguate (Sec. 3, p. 105).
Locators:    Sec. 3 and 3.1, p. 105. Sec. 3.2 and Fig. 2, p. 106. Sec. 3.3, p. 107.
```

### Raffin, "PPO vs RecurrentPPO (aka PPO LSTM) on environments with masked velocity" (W&B report)

```text
URL:         https://forge.coreweave.com/wandb/sb3/no-vel-envs/reports/PPO-vs-RecurrentPPO-aka-PPO-LSTM-on-environments-with-masked-velocity--VmlldzoxOTI4NjE4
             (the wandb.ai link in the sb3-contrib docs now 301-redirects here). Page says "Last updated:
             October 9, 2022".
Kind:        primary. Antonin Raffin, the SB3 maintainer, reports his own benchmark runs.
Establishes: that on velocity-masked control tasks a 2-frame stack usually matches or beats RecurrentPPO.
Paraphrase:  Hyperparameters were tuned for PPO, not RecurrentPPO. PPO with frame stacking (n_stack=2) "is
             usually quite competitive if not better, and faster than recurrent PPO". Gaps remained on
             CarRacing-v0 and LunarLanderNoVel-v2. Disabling the critic LSTM helped on some environments.
Locators:    sections "PPO LSTM vs PPO (no FrameStack)" and "LSTM vs FrameStacking".
Caveat:      the page is a JavaScript app. I could not read its raw text with curl, and the quoted phrases
             came through a page-rendering fetch tool. Recheck the wording in a browser before quoting.
```

### Towers, "Deep Dive: Autoreset Modes in Gymnasium v1.1 Vector Environments" (Farama Foundation blog, 20 February 2025)

```text
URL:         https://farama.org/Vector-Autoreset-Mode
Kind:        primary. Mark Towers of the Farama Foundation, Gymnasium's maintainer, describes Gymnasium's
             behavior.
Establishes: Gymnasium's default autoreset differs from SB3's.
Paraphrase:  Gymnasium ≥1.0 vector environments default to Next-Step mode: a finished sub-environment
             resets on the next `step` call, and that step's data must be skipped or masked. Same-Step mode,
             where the returned observation is the reset observation and the final one is in
             info["final_obs"], "was the behaviour of vector environments in Gymnasium v0.x". The modes
             cannot be converted, so training code is written for one. Latest gymnasium on PyPI:
             1.4.0 (checked 2026-12-22).
Locators:    "Summary", "Next-Step Mode", "Same-Step Mode".
```

### Execution check of sb3-contrib 2.9.2 (my own run, not a citable source)

I ran this with `uv run` (sb3-contrib 2.9.2, stable-baselines3 2.9.2, torch 2.16.0+cpu) on a two-env cue task: cue at t = 0, six-step episodes, n_steps = 16, batch_size = 8, a hidden size of 8, and 3,000 training steps. Then I collected one fresh rollout and inspected it before any update.

- The stored hidden array has shape (16, 1, 2, 8), and all 32 stored states are non-zero, including those at episode starts. The reset is applied in the forward pass, not in storage.
- Each 8-step minibatch was cut into 2 or 4 sequences (starts at flat indices [0, 3] or [0, 1, 3, 5]) and padded to 10 or 12 steps.
- Replaying each minibatch from the stored states gave max |ratio − 1| = 0.0 exactly. Replaying the same minibatch with the initial states set to zero gave max |ratio − 1| between 2.4e-3 and 4.8e-3. These magnitudes come from a toy run and should not be quoted on the page. The finding is exact zero versus non-zero.

The core of the check, for the editor to rerun:

```python
cb = model._init_callback(None)
model.collect_rollouts(model.env, cb, model.rollout_buffer, n_rollout_steps=model.n_steps)
for mb in model.rollout_buffer.get(8):
    m = mb.mask > 1e-8; a = mb.actions.long().flatten()
    _, lp, _ = model.policy.evaluate_actions(mb.observations, a, mb.lstm_states, mb.episode_starts)
    z = type(mb.lstm_states)(*(tuple(th.zeros_like(x) for x in s) for s in mb.lstm_states))
    _, lp0, _ = model.policy.evaluate_actions(mb.observations, a, z, mb.episode_starts)
    print((th.exp(lp - mb.old_log_prob)[m] - 1).abs().max(), (th.exp(lp0 - mb.old_log_prob)[m] - 1).abs().max())
```

The PyTorch CPU wheel came from download.pytorch.org through `[tool.uv.sources]`. A lesson script that needs torch on CPU only can use the same pattern.

## Contradictions

1. **DRQN's results did not use the sequential, carried-state scheme.** DRQN describes sequential updates but reports every result with zero-state random 10-step updates, and it found the two schemes "viable" with "similar performance" (AAAI p. 31). Do not cite DRQN as evidence that replay must start from a stored state. R2D2 (pp. 3–5) is the source showing that zero starts misestimate values and that stored state reduces the error.

2. **A zero-state removal test acts only on sequences that start mid-episode.** In sb3-contrib and CleanRL a sequence that begins at an episode start is zeroed by the reset flag anyway (sb3-contrib policies.py L199–204, buffers.py L84). Zero-state replay differs from stored-state replay only where a sequence starts mid-episode: at a rollout boundary, at an environment change, or at a minibatch cut. My check confirms this (ratio exactly 1 versus not). In a T-maze whose episodes are much shorter than the rollout, few sequences start mid-episode, so this ablation may barely move returns. A deterministic signature that does not depend on return noise is max |ratio − 1| in the first minibatch of the first epoch: 0 with stored states, non-zero with zeros. This is derived from the code and from my toy check. It has not been tested on a T-maze.

3. **A window that contains the cue is necessary but not sufficient.** The 10-frame DQN on Flickering Pong had the same 10-screen history as the 1-frame DRQN trained with 10-step BPTT, yet stayed below zero while DRQN passed 10 points (AAAI pp. 31–33, Fig. 4a). "The frame stack solves it while L < k" is a claim the lesson's run must show for its own network. The condition L < k does not guarantee it.

4. **"Fails past k" assumes the agent cannot write the cue into its own observation.** Bakker's memory-bit agent has no recurrence and no window. It succeeded in 10 of 10 runs up to N = 15 and 4 of 10 at N = 20 (Fig. 3, p. 1480), because the bit it sets appears in its observation. The same loophole would open if the frame stack included past actions or any observation the agent's behavior changes, such as position or a wall-bump signal. A policy could then relay the cue forward indefinitely. In Bakker's maze the corridor observation is 101 whether the agent moves or stands still, so an observation-only stack has no relay. This scoping condition is derived from the setup. No source tests a frame stack with actions on this task.

5. **The cue's distance in steps depends on the agent's behavior, so the boundary is soft during training.** Bakker notes that early on the agent "takes many more actions until even the T-junction is reached" (p. 1479). A k-frame agent with k slightly above L loses the cue on every episode in which it dithers, so its learning signal is weaker than "L < k" suggests until it walks straight. Indexing matters too. With the cue observed at t = 0 and the junction decision at t = N (Bakker's "remember … for N timesteps"), the stack must hold N + 1 frames. Success then means k ≥ N + 1, which is L < k with L = N. The lesson should define L as the number of moves from cue to junction.

6. **"Fails" means 50% at the junction, not 0.** The best memoryless policy guesses: Ni et al. give an expected return of 0.5 against 1.0 for the optimal policy (p. 6). Under Bakker's rewards a guess is worth 0.5 × 4 + 0.5 × (−0.1) = 1.95 per junction (my arithmetic). KLC98 (p. 105) notes that memoryless stochastic policies can beat deterministic ones in aliased states.

7. **The recurrent side depends on L in practice.**
   - Bakker's own LSTM: 10 of 10 runs up to N = 50, 9 at 60, 3 at 70. Time to success rose from roughly 4×10⁵ steps at N = 5 to roughly 9×10⁶ at N = 50 and 70 (Fig. 3, p. 1480; chart readings).
   - Ni et al.: with backpropagation over the full horizon, LSTM agents "start to falter at a memory length of 250" (p. 8).
   - sb3-contrib: the gradient flows only within one padded sequence. That sequence lies inside one environment's `n_steps` rollout and inside one `batch_size` minibatch, and it is cut at episode starts and at the minibatch's random rotation point (buffers.py L66–97, L182–199). When an episode (L + 1 steps) is longer than min(n_steps, batch_size), with defaults 128 and 128, no sequence contains both the cue and the junction. The stored state still carries the cue forward, but no gradient trains the LSTM to write it. Below that bound, the fraction of episodes that fit in one sequence shrinks as L grows. This is derived from the code and was not run on a T-maze. DRQN says the same of zeroed states: "Zeroing the hidden state makes it harder for the LSTM to learn functions that span longer time scales than the number of timesteps reached by back propagation through time" (p. 31).
   - Conclusion for the writer: the hidden state can represent an arbitrary lag, but learning it gets harder with L. "Should not depend on L in that way" holds for the representation, and the runs should keep L well inside the BPTT span.

8. **Bakker's agent is not a policy-gradient recurrent policy, and Bakker ran no window.** RL-LSTM approximates Advantage values, learns online with per-step updates through an RTRL variant, and uses directed Boltzmann exploration that Bakker calls crucial (pp. 1477–1479). It has no rollouts, no stored states and no sequence replay. It is safe to cite for the task and for the result that an LSTM bridged N up to 50 in every run. Citing it for PPO-style bookkeeping or as a measured frame-stack failure would misstate it.

9. **sb3-contrib differs from the commission's wording in two places, and CleanRL matches it.** The commission says the rollout stores the hidden state "at the start of each training sequence" and that minibatches are "cut along environments and sequences". sb3-contrib stores the state at every step, because its minibatch cut point moves every epoch. Its minibatches are contiguous runs of the env-major buffer after a random rotation, so one minibatch can hold the tail of one environment and the head of the next. CleanRL stores one initial state per environment per rollout and makes minibatches of whole environments. Both keep time order inside every sequence, so the commission's "never shuffled across time steps" holds for both.

10. **Autoreset conventions differ, which shifts where the reset flag sits.** SB3 resets in the same step, and RecurrentPPO's `episode_start` at step t is the done from step t − 1 (SB3 VecEnv docs; ppo_recurrent.py L298). CleanRL's LSTM file stores the previous step's done as the reset flag in the same way (I did not check which Gymnasium version or autoreset mode it pins). Gymnasium ≥1.0 defaults to next-step autoreset, where the step after a done is a reset-only transition that must be masked (Farama blog). If the lesson builds on the course's own vector environment and its autoreset mode, the hidden-state reset has to line up with the first observation of the new episode under that mode. I did not read the course's autoreset lesson, because the brief said not to tour the repository.

11. **On velocity-masking tasks a short frame stack is usually enough.** Raffin's report finds a 2-frame stack competitive with RecurrentPPO and faster. DRQN finds no systematic gain from recurrency across ten flickering games, with Pong the exception (AAAI p. 35). Neither contradicts the commission's long-lag T-maze, but both argue against a masked-velocity task for this lesson's contrast.

12. **Year of Bakker.** The commission writes "Bakker (2002)". The proceedings site lists NIPS 2001, volume 14, pp. 1475–1482 (MIT Press). DRQN and Ni et al. cite "Bakker 2001". Either year is defensible, and the page should pick one and use it consistently.

13. **DRQN table ambiguity.** Table 2 (AAAI p. 34) gives Flickering Pong DRQN 12.1 (±2.2) versus "DQN" −9.9 (±3.3) without saying whether that DQN used 4 or 10 frames, and −9.9 matches neither plateau in Fig. 4a. Do not attribute −9.9 to the 10-frame DQN.

## Numbers

```text
Figure: corridor length N ∈ {5, 10, 15, 20, 25, 30, 40, 50, 60, 70}; 10 runs per condition
Owner:  Bakker, Sec. 4 and Fig. 3, pp. 1479–1480
Scope:  noise-free and noisy T-maze

Figure: rewards +4 (correct at junction), −0.1 (wrong at junction), −0.1 (standing still)
Owner:  Bakker, p. 1479
Scope:  per step or per episode end, as stated

Figure: observations 011 or 110 (start), 101 (corridor), 010 (junction)
Owner:  Bakker, p. 1479
Scope:  3-bit input vector

Figure: LSTM 3 inputs, 12 hidden units, 3 memory cells; α = 0.0002, γ = 0.98, λ = 0.8, κ = 0.1
Owner:  Bakker, p. 1479
Scope:  all T-maze conditions (Elman: 16 hidden + 16 context, α = 0.001; memory bit: 1 bit, α = 0.01)

Figure: success = correct junction action in >80% of cases under stochastic selection
Owner:  Bakker, p. 1480
Scope:  per run

Figure: successful runs out of 10, noise-free (read from Fig. 3 left)
        N:            5  10  15  20  25  30  40  50  60  70
        LSTM:        10  10  10  10  10  10  10  10   9   3
        Elman-BPTT:  10  10  10  10   8   5   0   0   0   0
        Memory bits: 10  10  10   4   0   0   0   0   0   0
Owner:  Bakker, Fig. 3 (left), p. 1480; the text confirms "perfect performance up to N = 50"
Scope:  10 runs per N; points read from the chart (no table in the paper)

Figure: LSTM mean timesteps to success ≈ 4×10⁵ (N = 5) rising to ≈ 9×10⁶ (N = 50 and 70)
Owner:  Bakker, Fig. 3 (right), p. 1480
Scope:  successful runs only; approximate bar-chart readings (axis ×10⁷, labelled "iterations")

Figure: noisy T-maze, LSTM successes 10/10 up to N = 40, then about 8, 6, 5 at N = 50, 60, 70
Owner:  Bakker, Fig. 4 (left), p. 1480
Scope:  corridor observation a0b with a, b ~ U[0,1]; chart readings

Figure: Flickering Pong obscures each screen with p = 0.5; DRQN BPTT span = last 10 timesteps
Owner:  Hausknecht and Stone (AAAI), pp. 31–32
Scope:  1-frame DRQN vs 4-frame and 10-frame DQN

Figure: Flickering Pong score DRQN 12.1 (±2.2) vs DQN −9.9 (±3.3); maximum score 21
Owner:  Hausknecht and Stone (AAAI), Table 2, p. 34; "maximum of 21", p. 32
Scope:  ±std; frame count of the DQN not stated

Figure: Fig. 4a plateaus ≈ +10 to +13 (DRQN 1-frame), ≈ −3 to −5 (DQN 10-frame), ≈ −15 (DQN 4-frame)
Owner:  Hausknecht and Stone (AAAI), Fig. 4a, p. 33
Scope:  about 5,500 training episodes; chart readings

Figure: sb3-contrib 2.9.2, uploaded 2026-10-26; master HEAD = tag v2.9.2 (a8af636) on 2026-12-22
Owner:  PyPI; GitHub (git ls-remote)
Scope:  current release, December 2026

Figure: RecurrentPPO defaults n_steps = 128, batch_size = 128 (timesteps), n_epochs = 10,
        lstm_hidden_size = 256, n_lstm_layers = 1, separate actor and critic LSTMs
Owner:  sb3-contrib v2.9.2, ppo_recurrent.py L79–81; policies.py L82–85
Scope:  constructor defaults

Figure: stored LSTM state array shape (n_steps, n_layers, n_envs, hidden), one per step
Owner:  sb3-contrib v2.9.2, ppo_recurrent.py L174; buffers.py L131–147
Scope:  per rollout, actor and critic each

Figure: CleanRL LSTM defaults num_envs = 8, num_steps = 128, num_minibatches = 4, update_epochs = 4
Owner:  CleanRL ppo_atari_lstm.py at fe8d8a0, lines 51–63
Scope:  one stored initial state per env per rollout

Figure: R2D2 sequence length m = 80, overlap 40, burn-in l = 40; minibatch of 64 sequences
Owner:  Kapturowski et al., pp. 2 and 4–5; hyper-parameter table, p. 14
Scope:  R2D2 replay

Figure: LSTM agents falter at memory length 250; Transformers solve 50 to 1500
Owner:  Ni et al., p. 8
Scope:  Passive T-Maze, DDQN, context = full horizon

Figure: optimal memoryless (Markovian) return 0.5; optimal return 1.0
Owner:  Ni et al., p. 6
Scope:  Passive T-Maze reward scale

Figure: frame stack n_stack = 2 in the RecurrentPPO vs PPO comparison
Owner:  Raffin W&B report, "LSTM vs FrameStacking"
Scope:  masked-velocity tasks and CarRacing-v0
```

## Limits

- No source measures a k-frame stack on Bakker's T-maze or a close variant. The step-shaped failure at L = k is asserted by Bakker (pp. 1475, 1480) and follows from the setup, but the lesson's own run must show it.
- I did not run RecurrentPPO or a frame-stack agent on a T-maze. The sb3-contrib gradient-window bound (contradiction 7) and the small effect expected from the zero-state ablation (contradiction 2) are derived from the code. Only the storage, sequence and ratio behavior was executed, on a toy cue task.
- Bakker's success counts and timings, and DRQN's Fig. 4 curves, are read from charts. The papers give no tables for them. The success counts are clear integers. The timings and curve plateaus are approximate.
- OpenReview blocked automated access, so R2D2 was read from a camera-ready copy at typeset.io. Locators follow that copy.
- I read the W&B report only through a rendering fetch tool, because the page needs JavaScript. Recheck its wording in a browser.
- GitHub's API was not available for sb3-contrib in this session. I confirmed currency through PyPI and `git ls-remote` and confirmed file identity against the PyPI sdist, but I could not read commit history.
- I did not read the course's earlier lessons (frame stacking, autoreset, `ppo.py`), as the brief instructed. Contradiction 10 lists what to check against the course's own autoreset mode.
- I checked KLC98 only for the POMDP and belief-state definitions.

## Source assets

```text
Asset: Bakker Fig. 2, the T-maze drawing with N = 10 (S at the left end, G above the junction, an X sign
       over S), p. 1479
Shows: the geometry of the case the lesson starts from
Crop:  keep the caption "Long-term dependency T-maze with length of corridor N = 10"; the scan is
       low-contrast, so a redrawn SVG will likely read better

Asset: Bakker Fig. 3 left, successful runs out of 10 against N for LSTM, Elman-BPTT and memory bits, p. 1480
Shows: the LSTM holds 10/10 to N = 50 and falls to 3/10 at 70, while the baselines collapse by N = 25–40
Crop:  keep both axes and the legend; omit the right panel (timings) unless timing is discussed

Asset: DRQN (AAAI) Fig. 4a, score against episode for DRQN 1-frame, DQN 10-frame and DQN 4-frame on
       Flickering Pong, p. 33
Shows: the same 10-step history used by a recurrent net and by a 10-frame stack gives different results
Crop:  keep the legend and the y-axis (−20 to 20); omit Fig. 4b

Asset: R2D2 Fig. 1a, a diagram of how ΔQ compares unrolled states with stored states, p. 4
Shows: what "stored state" means mechanically
Crop:  a one-line pointer needs no figure; None recommended

Asset: Ni et al. Fig. 1, the T-maze schematic (passive and active variants), p. 6, and Fig. 3 left,
       Passive T-Maze success against memory length for LSTM and Transformer, p. 8
Shows: the LSTM curve dropping below the 0.5 memoryless line past 250
Crop:  for Fig. 3, keep the left panel only, with its axes and legend

Asset: KLC98 Fig. 2, the agent split into a state estimator SE and a policy π, p. 106
Shows: a recurrent policy's hidden state plays the role of SE's belief
Crop:  the whole small figure with its caption

sb3-contrib source and docs, SB3 VecEnv docs, CleanRL, the 37-details blog, the Farama blog: None found
(text and code only; a listing of the cited lines is the right visual).
Raffin W&B report: None found (interactive charts with no stable image).
```

## Discarded

```text
https://arxiv.org/abs/1507.06527 (v4): not discarded as a record, but not the version to cite for the flickering-Pong comparison, because v4 removed Fig. 4 and the 10-frame text; the AAAI PDF is used instead
https://openreview.net/pdf?id=r1lyTjAqYX: returns an automated-access challenge (403); gated, not dead; the forum URL stays the citation and the content was read from the camera-ready copy
https://arxiv.org/abs/2303.01859 (POPGym, ICLR 2023): restates that frame stacking cannot learn dependencies beyond its receptive field without testing a T-maze; its positional-MLP finding concerns masked control, not a long-lag cue
Search-result secondary summaries of R2D2 (xlnwel.github.io, cloud.tencent.com, kiiiiii123.github.io): not read past the snippet, because the paper itself was read
```
