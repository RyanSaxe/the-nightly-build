# Evidence: reinforcement-learning/vector-environments-and-autoreset (researcher 01)

The current Gymnasium release on 2026-12-10 is 1.4.0 (PyPI, uploaded 2026-10-05). The source at
that tag, its rendered docs, the Farama Foundation's own write-up of autoreset, and local runs on
the hallway all support the commission's angle. `gymnasium.vector` still provides
`SyncVectorEnv`, `AsyncVectorEnv` and `gym.make_vec`. The three autoreset modes are `NextStep`,
`SameStep` and `Disabled`, and `NextStep` is the default for both vectorizers and for `make_vec`. It
still produces the extra step: on the call after an episode ends, the sub-environment ignores its
action, resets, and reports reward 0.0 with both flags False. Under `NextStep` the ended episode's
last observation is the observation returned on the ending step. Under `SameStep` it is in
`info["final_obs"]`, masked by `info["_final_obs"]`. A batched GAE that cuts at each ending and
masks the reset rows matches the 12-09 lesson's `gae()` exactly on every real row of a three-column
hallway rollout. The planted errors the commission names (training on the reset row, and
bootstrapping a truncated move from the next episode's first state) show up at the rows predicted.
One correction to the brief: `make_vec` has no `autoreset_mode` parameter. The mode goes through
`vector_kwargs`, and passing it as a top-level keyword sends it to the environment's constructor,
which raises. The evidence is thin in three places. There is no speed measurement, because this
sandbox is not the course laptop. CleanRL's PPO does not handle the default mode at all, since it
pins a pre-1.0 Gymnasium. The JAX and PufferLib pointers were outside the brief and were not
checked.

## Sources

```text
URL:         https://pypi.org/project/gymnasium/1.4.0/
Kind:        primary: the package index entry the Farama Foundation publishes to; owns the release number and date.
Establishes: 1.4.0 is the latest Gymnasium release; upload time 2026-10-05T11:02:14 UTC; requires Python >=3.10 and numpy>=1.22.0. Previous releases: 1.3.0 (2026-04-22), 1.2.3 (2025-12-18), 1.1.0 (2025-02-26), 1.0.0 (2024-10-08).
Paraphrase:  The JSON index for the project lists 1.4.0 as info.version; the release list ends at 1.4.0.
Locators:    Release history on the project page; checked through the PyPI JSON API on 2026-12-10.
Quote:       —
```

```text
URL:         https://gymnasium.farama.org/gymnasium_release_notes/
Kind:        primary: Gymnasium's own release notes (mirrors the GitHub releases, which this session could not open).
Establishes: v1.4.0 (released 2026-10-05) adds max_concurrency to AsyncVectorEnv and makes VectorEnv generic; its VectorEnv fixes concern SAME_STEP in vector RecordEpisodeStatistics and NormalizeReward, and class-level metadata when setting autoreset_mode. No change to the modes or the default. v1.1.0 added the three modes. v1.0.0 made next-step the behaviour and explains why.
Paraphrase:  v1.0.0: before 1.0, autoreset happened on the step the episode ended, with the final observation and info in the step's info; 1.0 moved to resetting on the next step, "to align with specialized vector-only projects like EnvPool and SampleFactory", and on-policy rollouts must mask the error for the first observation in a new episode. v1.0.0 also says make_vec's vectorization_mode defaults to None (vector entry point if the spec has one, else sync), and that the old gym vector.make defaulted to async. v1.1.0: "we have added support to the implemented vector environments (SyncVectorEnv and AsyncVectorEnv) and wrappers for all three possible modes: next-step, same-step and disabled", recorded in metadata["autoreset_mode"].
Locators:    Sections "v1.4.0" (New Features; Bug Fixes > VectorEnv), "v1.1.0" (second paragraph), "v1.0.0" (Vector Environments, paragraphs 3, 6 and 7).
Quote:       v1.0.0: "For on-policy rollout, to account for the autoreset requires masking the error for the first observation in a new episode (done[t+1]) to prevent computing the error between the last and first observations of episodes."
```

```text
URL:         https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/vector/vector_env.py
Kind:        primary: the library's code at the release tag (raw file identical to the PyPI 1.4.0 wheel, checked by diff).
Establishes: The AutoresetMode enum and its values; the default stated in the VectorEnv docstring; the info-dict layout built by _add_info; that VectorObservationWrapper rejects SAME_STEP.
Paraphrase:  AutoresetMode has NEXT_STEP = "NextStep", SAME_STEP = "SameStep", DISABLED = "Disabled". The docstring says rewards, terminations and truncations are NumPy arrays of shape (num_envs,), info is "a dictionary such that a key will give the data for all sub-environment", and "By default, Gymnasium's implementation uses `next-step` autoreset", with the mode in metadata["autoreset_mode"]. _add_info: for each key of a sub-environment's info it builds an array over sub-environments (np.zeros of the value's dtype for int/float/bool/NumPy scalars, an array with an extra leading axis for NumPy arrays, an object array of None otherwise), recurses for nested dicts, and writes a boolean array under "_" + key that is True for the sub-environments that supplied the key. "final_obs" is always stored as an object array filled with None. VectorObservationWrapper.__init__ raises ValueError unless metadata["autoreset_mode"] is NEXT_STEP or DISABLED.
Locators:    L41-46 (enum); L65-70 (autoreset paragraph of the class docstring); L183-187 (step's Note); L284-345 (_add_info; mask at L337-344; final_obs at L304-309); L558-569 (VectorObservationWrapper check).
Quote:       L291-292: "Every `key` of `info` is paired with a boolean mask `_key` representing whether or not the i-indexed environment has this `info`."
```

```text
URL:         https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/vector/sync_vector_env.py
Kind:        primary: the code that produces the behaviour the lesson teaches.
Establishes: SyncVectorEnv's signature and default mode; exactly what step returns under each mode; how an int reset seed is spread over sub-environments.
Paraphrase:  Signature: SyncVectorEnv(env_fns, copy=True, observation_mode="same", autoreset_mode=AutoresetMode.NEXT_STEP); a string mode is converted with AutoresetMode(value). In step, NEXT_STEP: a sub-environment flagged for autoreset calls reset() instead of step(action), and its reward is set to 0.0 and both flags to False; the flag array is then set to terminated or truncated for the next call. SAME_STEP: step(action); if the episode ended, {"final_obs": obs, "final_info": info} is added to the vector info, then reset() runs and its observation and info replace the step's. DISABLED: asserts the sub-environment is not awaiting reset and steps it; the user resets through reset(options={"reset_mask": mask}). reset(seed=int) seeds sub-environment i with seed + i. The class docstring calls it a "Vectorized environment that serially runs multiple environments."
Locators:    L28 (class docstring); L79-85 (signature); L193-273 (reset, reset_mask, seed + i at L214); L275-353 (step; NEXT_STEP L293-307, DISABLED L308-317, SAME_STEP L318-334, autoreset flag L347).
Quote:       —
```

```text
URL:         https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/vector/async_vector_env.py
Kind:        primary: library code at the release tag.
Establishes: AsyncVectorEnv's signature, default mode, and that its worker implements the same three modes.
Paraphrase:  Signature: AsyncVectorEnv(env_fns, shared_memory=True, copy=True, context=None, daemon=True, worker=None, observation_mode="same", autoreset_mode=AutoresetMode.NEXT_STEP, max_concurrency=None). "It uses ``multiprocessing`` processes, and pipes for communication." shared_memory sends observations back through shared memory, which "can improve the efficiency if the observations are large (e.g. images)". max_concurrency (new in 1.4.0) caps how many workers run reset or step at once. The worker's step: NEXT_STEP resets on the call after an ending and returns reward 0 and both flags False; SAME_STEP steps, then on an ending resets and returns info = {"final_info": info, "final_obs": observation, **reset_info} with the reset observation.
Locators:    L59-61 (docstring); L124-139 (signature); L143-167 (argument docs); L866-908 (worker step branch).
Quote:       —
```

```text
URL:         https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/envs/registration.py
Kind:        primary: library code at the release tag.
Establishes: make_vec's signature and defaults, and that autoreset_mode is not one of its parameters.
Paraphrase:  make_vec(id, num_envs=1, vectorization_mode=None, vector_kwargs=None, wrappers=None, **kwargs). vectorization_mode accepts a VectorizeMode or the strings "async", "sync", "vector_entry_point"; None means the spec's vector_entry_point if it has one, otherwise sync. vector_kwargs is passed to the vectorizer constructor ("SyncVectorEnv(..., **vector_kwargs)"); **kwargs go to the base environment's constructor. make_vec warns if the result lacks metadata["autoreset_mode"].
Locators:    L245-250 (VectorizeMode); L835-862 (signature and docstring); L889-901 (default resolution); L914-934 (sync and async construction); L981-988 (metadata warning).
Quote:       L854: "vector_kwargs: Additional arguments to pass to the vectorizor environment constructor, i.e., ``SyncVectorEnv(..., **vector_kwargs)``."
```

```text
URL:         https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/wrappers/common.py
Kind:        primary: library code at the release tag.
Establishes: TimeLimit sets truncated=True on the step that reaches the cap whatever terminated is, so a termination on the last allowed move returns both flags True.
Paraphrase:  After stepping, TimeLimit increments its counter and sets truncated = True if the counter has reached max_episode_steps.
Locators:    L117-136 (TimeLimit.step; the cap test at L133).
Quote:       —
```

```text
URL:         https://gymnasium.farama.org/v1.4.0/api/vector/  (also /v1.4.0/api/vector/sync_vector_env/, /v1.4.0/api/vector/async_vector_env/, /v1.4.0/api/registry/)
Kind:        primary: Gymnasium's documentation for the 1.4.0 release. The unversioned pages at gymnasium.farama.org render identical text (compared on 2026-12-10).
Establishes: The rendered signatures match the code above; the attribute list (num_envs, action_space, observation_space, single_action_space, single_observation_space, metadata).
Paraphrase:  The Vectorize page reproduces the VectorEnv docstring, including the autoreset paragraph and the link to farama.org/Vector-Autoreset-Mode, and documents action_space as "The (batched) action space" and single_observation_space as "The observation space of a sub-environment". The SyncVectorEnv and AsyncVectorEnv pages render the signatures given above with autoreset_mode=AutoresetMode.NEXT_STEP. The registry page renders make_vec's signature and parameter text.
Locators:    Vectorize: "gymnasium.vector.VectorEnv" class text, "VectorEnv.step" Note, "Attributes". SyncVectorEnv page: class signature and "autoreset_mode –" parameter. Registry page: "gymnasium.make_vec".
Quote:       —
```

```text
URL:         https://farama.org/Vector-Autoreset-Mode
Kind:        primary: the Farama Foundation's own explanation of its API, by Mark Towers (listed on https://farama.org/team as "Gymnasium and Arcade Learning Environment Maintainer", Core Team). Dated 20 February 2025.
Establishes: The three modes as the maintainers describe them, the default, a training-loop example per mode, and which vector wrappers support which mode.
Paraphrase:  Next-Step: "If a sub-environment terminates or truncates, it is reset in the next step call. Gymnasium's Async and Sync vector environments default to this mode." Training code must not add the boundary data to a replay buffer, or must mask the errors in rollout buffers; its example skips a transition when episode_start[i] (the previous step's terminated or truncated) is set. Same-Step: the step's observation is the reset observation and the final observation is in info["final_obs"]; every step is a valid transition; this was v0.x behaviour, where the key was info["final_observation"]. Disabled: no autoreset; reset through env.reset(options={"reset_mask": ...}). "it's not possible to convert between different modes, and training code must be written for a specific mode." A support table says VectorObservationWrapper, TransformObservation and NormalizeObservation do not support Same-Step, and a note says that table reflects v1.1 and "In the next release, these wrappers support Same-Step mode".
Locators:    Summary; Autoreset Modes (figure, wrapper table and note); Next-Step Mode; Same-Step Mode; Disabled Mode; Which mode should I use?; Conclusion.
Quote:       "Next-Step is the default and is supported by all of Gymnasium's vector wrappers, so it is the best choice for most new training code."
```

```text
URL:         https://pseudo-rnd-thoughts.github.io/blog/autoreset-nuances/
Kind:        primary for the maintainer's own reasoning: Mark Towers's personal blog ("The Nuances of Autoreset Modes and Vectorised Rollouts", 12 March 2026). Not an official Farama page.
Establishes: How each mode changes a GAE implementation, and a throughput argument for next-step. The behaviour it describes matches the 1.4.0 code.
Paraphrase:  Under Next-Step, on the call after an ending the sub-environment "is reset with the action provided ignored"; the stored next observation at a truncated step is the real last state, so the truncated TD error bootstraps from values[t+1] directly, and the row after any boundary carries a stale observation and must be masked from the PPO loss. Under Same-Step every row is valid, but a truncated row must take its bootstrap value from info["final_obs"]. Both modes cut the backward GAE accumulation with (1 - episode_over[t]). Next-step's claimed throughput advantage: in a synchronous vectorizer each sub-environment calls only one of step or reset per timestep, while same-step makes the batch wait on any reset; it says "some high-performance RL vectorizers prefer next-step". Summary table: next-step wastes 1 step per boundary.
Locators:    Sections "Next-Step mode", "Same-Step mode", "How does Autoreset-Mode Affect GAE" (two compute_gae listings), "Summary".
Quote:       "On the next vector step()call, the sub-environment is reset with the action provided ignored."
```

```text
URL:         https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/common/vec_env/dummy_vec_env.py  (and .../on_policy_algorithm.py, same tag)
Kind:        primary: SB3's code at its current release (2.9.2, PyPI upload 2026-10-26; requires gymnasium>=0.29.1,<2.0).
Establishes: SB3 uses its own VecEnv, which resets in the same step and puts the terminal observation in a per-environment info dict.
Paraphrase:  DummyVecEnv.step_wait steps each Gymnasium env, sets done = terminated or truncated, sets info["TimeLimit.truncated"] = truncated and not terminated, and on done stores the observation in info["terminal_observation"] and replaces it with env.reset()'s. The on-policy rollout adds gamma times the critic's value of info["terminal_observation"] to the reward when TimeLimit.truncated is set.
Locators:    dummy_vec_env.py L56-73 (step_wait; terminal_observation at L69-71); on_policy_algorithm.py L234-245.
Quote:       —
```

```text
URL:         https://stable-baselines3.readthedocs.io/en/v2.9.2/guide/vec_envs.html
Kind:        primary: SB3's documentation for 2.9.2.
Establishes: The one-sentence pointer the commission allows.
Paraphrase:  SB3 VecEnv returns a 4-tuple (obs, rewards, dones, infos), infos is a list of dictionaries, and at an episode's end the returned observation is the next episode's first; the ended episode's last observation is in infos[env_idx]["terminal_observation"].
Locators:    Note under the wrapper table; section "VecEnv API vs Gym API", bullets on infos and terminal_observation.
Quote:       "the observation returned for the i-th environment when done[i] is true will in fact be the first observation of the next episode, not the last observation of the episode that has just terminated."
```

```text
URL:         https://github.com/vwxyzjn/cleanrl/blob/master/cleanrl/ppo.py  (with https://github.com/vwxyzjn/cleanrl/blob/master/pyproject.toml)
Kind:        primary: CleanRL's code on its default branch.
Establishes: CleanRL's PPO does not handle the next-step boundary row. It targets Gymnasium 0.29.1, whose vector envs reset in the same step.
Paraphrase:  pyproject.toml pins "gymnasium==0.29.1" (L18). ppo.py builds gym.vector.SyncVectorEnv with no autoreset_mode (L162-164), stores obs[step] = next_obs and dones[step] = next_done, sets next_done = np.logical_or(terminations, truncations) (L206), and runs GAE with nextnonterminal = 1.0 - dones[t + 1] (L217-231). It never reads final_observation or final_obs, so a truncated episode is treated as terminated. No row is excluded from the batch (b_inds = np.arange(args.batch_size), L242). Under Gymnasium 1.x's default mode, the reset rows would enter the PPO loss; the local check below reproduces its indexing and finds them.
Locators:    pyproject.toml L18; ppo.py L81-91 (make_env), L162-164, L183-215 (rollout), L217-231 (GAE), L242.
Quote:       —
```

```text
URL:         https://github.com/vwxyzjn/cleanrl/commits/master/cleanrl/ppo.py
Kind:        primary: the repository's commit list for the file (read through a fetch summary).
Establishes: ppo.py was last changed on 2023-11-28 ("Video fix (#434)"), before Gymnasium 1.0.
Paraphrase:  The ten most recent commits run from 2022-02-26 to 2023-11-28.
Locators:    Top of the commit list.
Quote:       —
```

```text
URL:         https://github.com/Farama-Foundation/Gymnasium/blob/v0.29.1/gymnasium/vector/sync_vector_env.py
Kind:        primary: the pre-1.0 code CleanRL pins.
Establishes: In 0.29.1 the vector env reset in the same step and put the ended episode's last observation and info under info["final_observation"] and info["final_info"].
Paraphrase:  On an ending, the old observation and info are saved, env.reset() runs, and the saved values go into info["final_observation"] and info["final_info"].
Locators:    L152-155.
Quote:       —
```

```text
URL:         nb history --show reinforcement-learning/one-step-actor-critic; nb history --show reinforcement-learning/generalized-advantage-estimation
Kind:        primary for what this course has printed (the paper's own lessons of 12-08 and 12-09).
Establishes: hallway.py and gae.py as published, both pinned to gymnasium==1.4.0 and numpy==2.5.5. In the hallway, the observation returned after a move through the door is max(-1, 0) = 0, the same as the start cell. gae.py's gae() takes next_values[t] as v_hat of the state move t reached "even when the episode stopped there", cuts the recursion when terminated or truncated, and bootstraps 0 on termination.
Paraphrase:  The 12-08 listing defines Hallway (10 cells, slip 0.2, reward -1 per move) and make(cap) = TimeLimit(Hallway(), cap). The 12-09 listing defines gae(rewards, values, next_values, terminated, truncated, gamma, lam).
Locators:    12-08: "hallway.py, complete" listing and its output; 12-09: "gae.py · complete" listing.
Quote:       —
```

```text
URL:         researcher/01/checks/ (scripts beside this record; see "Local runs" under Numbers)
Kind:        primary: runs made for this record on gymnasium 1.4.0 and numpy 2.5.5.
Establishes: The step-by-step behaviour of each mode on the hallway, the info layout, the make_vec routes, the wrapper rejection, Sync/Async equality, the batched-GAE cross-check, CleanRL's indexing under the default mode, and per-column replay in a single env.
Paraphrase:  checks/hallway.py is the 12-08 environment and solve() re-indented from the published listing; it reproduces the published v_pi (-110.0 ... -20.0).
Locators:    Each script's printed output, reproduced under Numbers.
Quote:       —
```

## Contradictions

- **The brief versus `make_vec`.** The brief asks for `make_vec`'s signature "for `vectorization_mode`
  and `autoreset_mode`". `make_vec` has `vectorization_mode` but no `autoreset_mode`. The mode goes
  in `vector_kwargs={"autoreset_mode": ...}` (registration.py L854). Run: `make_vec("Hallway-v0",
  num_envs=3, autoreset_mode=AutoresetMode.SAME_STEP)` raises `TypeError: Hallway.__init__() got an
  unexpected keyword argument 'autoreset_mode'`, because extra keywords go to the environment.
- **The Farama post's wrapper note versus the 1.4.0 code.** The post says that in the release after
  v1.1 the observation wrappers "support Same-Step mode". In 1.4.0, `VectorObservationWrapper` still
  raises for `SAME_STEP` (vector_env.py L558-569). Run: `gym.wrappers.vector.TransformObservation`
  and `gym.wrappers.vector.NormalizeObservation` over a `SAME_STEP` env both raise `ValueError:
  Expected autoreset_mode to be NEXT_STEP or DISABLED, got AutoresetMode.SAME_STEP`. The code is
  current, so it governs. This matters only if the lesson wraps the vector env in an observation
  wrapper under same-step.
- **`VectorEnv.step`'s docstring versus the modes.** Its Note (vector_env.py L186-187, rendered on
  the Vectorize page) says the autoreset "will occur on the next step after `terminated or truncated`
  is True". That is true only of `NextStep`. The note predates the v1.1 modes and was not updated.
- **v1.0.0 release notes typo.** Their "before" example reads `infos["next_obs"][j]`. The 0.29.1 code
  used `info["final_observation"]` (v0.29.1 sync_vector_env.py L154), as the Farama post also says.
  Do not quote the release-notes snippet.
- **Towers's blog listings have bugs.** Both `compute_gae` listings call
  `np.zeros_like((rollout_length, num_envs))`, which returns a length-2 array, not a
  `(rollout_length, num_envs)` buffer, and they use `terminated`/`truncated` where the parameters are
  named `terminations`/`truncations`. The prose is consistent with the code. Do not copy the listings.
- **CleanRL versus the current default.** CleanRL's ppo.py pins Gymnasium 0.29.1 and has no
  reset-row masking. It is correct for the library it pins, apart from treating truncation as
  termination, which the 12-09 lesson already noted. Under 1.4.0's default it would train on the
  reset rows. The lesson can say that CleanRL's PPO was written for the same-step behaviour of
  Gymnasium 0.29. It should not say CleanRL handles next-step. An open CleanRL pull request (#448,
  read only through a fetch summary) adds truncation bootstrapping using 0.29's
  `final_observation`, which confirms the repository has not moved to 1.x.
- **Both flags at once.** With `TimeLimit`, a move through the door on the capped move returns
  `terminated=True` and `truncated=True` together. Seen in the runs: row 24 columns 1-2 of
  `autoreset_trace.py` (cap 12), and rows 34 and 57 of the same-step trace in `trace_random.py`
  (cap 20). The 12-09 `gae()` handles it, because `terminated` decides the bootstrap. SB3 makes the
  flags exclusive (`TimeLimit.truncated = truncated and not terminated`). Code that tests
  `truncated` first and bootstraps would bootstrap past the door.
- **No contradiction found on the angle itself.** `NextStep` is the default in 1.4.0 for
  `SyncVectorEnv` (L84), `AsyncVectorEnv` (L138) and `make_vec` (run below), and on Gymnasium's
  `main` branch (raw `main` sync_vector_env.py L84, `__version__ = "1.4.0"`). It still produces the
  extra step.

## Numbers

```text
Figure: Gymnasium 1.4.0, uploaded 2026-10-05T11:02:14 UTC; latest release on 2026-12-10
Owner:  PyPI project page (https://pypi.org/project/gymnasium/1.4.0/)
Scope:  all Gymnasium releases; previous 1.3.0 on 2026-04-22
```

```text
Figure: next-step autoreset made the behaviour in v1.0.0 (2024-10-08); the three selectable modes added in v1.1.0 (2025-02-26)
Owner:  Gymnasium release notes
Scope:  Gymnasium 1.x
```

```text
Figure: Stable-Baselines3 2.9.2, uploaded 2026-10-26; requires gymnasium>=0.29.1,<2.0
Owner:  PyPI project page (https://pypi.org/project/stable-baselines3/2.9.2/)
Scope:  current SB3 release
```

```text
Figure: CleanRL pins gymnasium==0.29.1; ppo.py last changed 2023-11-28
Owner:  cleanrl pyproject.toml L18; GitHub commit list for cleanrl/ppo.py
Scope:  master branch on 2026-12-10
```

```text
Figure: reward on a next-step reset row = 0.0; terminated = truncated = False; the action is ignored
Owner:  sync_vector_env.py L294-299; async_vector_env.py L867-870; local run
Scope:  every sub-environment on the call after its episode ended, NextStep mode
```

### Local runs (gymnasium 1.4.0, numpy 2.5.5, Python 3.13, run in `researcher/01/checks/`)

Command for every script: `uv run --with gymnasium==1.4.0 --with numpy==2.5.5 python <script>`.

`autoreset_trace.py`: three hallway copies, cap 12, every action RIGHT, `reset(seed=0)`. It prints
the spaces and each step where a column ends or resets.

```text
gymnasium 1.4.0
default autoreset_mode: AutoresetMode.NEXT_STEP | num_envs: 3
single_observation_space: Discrete(10) | observation_space: MultiDiscrete([10 10 10])
single_action_space: Discrete(2) | action_space: MultiDiscrete([2 2 2])

=== SyncVectorEnv autoreset_mode=AutoresetMode.NEXT_STEP metadata=AutoresetMode.NEXT_STEP
reset obs [0 0 0] info {}
t=11 obs=[6 8 4] rew=[-1. -1. -1.] term=[0 0 0] trunc=[1 1 1] info={}
t=12 obs=[0 0 0] rew=[0. 0. 0.] term=[0 0 0] trunc=[0 0 0] info={}
t=24 obs=[4 0 0] rew=[-1. -1. -1.] term=[0 1 1] trunc=[1 1 1] info={}
t=25 obs=[0 0 0] rew=[0. 0. 0.] term=[0 0 0] trunc=[0 0 0] info={}
t=37 obs=[0 8 8] rew=[-1. -1. -1.] term=[1 0 0] trunc=[1 1 1] info={}
t=38 obs=[0 0 0] rew=[0. 0. 0.] term=[0 0 0] trunc=[0 0 0] info={}

=== SyncVectorEnv autoreset_mode=AutoresetMode.SAME_STEP metadata=AutoresetMode.SAME_STEP
reset obs [0 0 0] info {}
t=11 obs=[0 0 0] rew=[-1. -1. -1.] term=[0 0 0] trunc=[1 1 1] info={'final_obs': array([6, 8, 4], dtype=object), '_final_obs': array([ True,  True,  True]), 'final_info': {}, '_final_info': array([ True,  True,  True])}
t=12 obs=[1 1 1] rew=[-1. -1. -1.] term=[0 0 0] trunc=[0 0 0] info={}
t=23 obs=[0 0 0] rew=[-1. -1. -1.] term=[0 1 1] trunc=[1 1 1] info={'final_obs': array([4, 0, 0], dtype=object), '_final_obs': array([ True,  True,  True]), 'final_info': {}, '_final_info': array([ True,  True,  True])}
t=24 obs=[1 1 1] rew=[-1. -1. -1.] term=[0 0 0] trunc=[0 0 0] info={}
t=35 obs=[0 0 0] rew=[-1. -1. -1.] term=[1 0 0] trunc=[1 1 1] info={'final_obs': array([0, 8, 8], dtype=object), '_final_obs': array([ True,  True,  True]), 'final_info': {}, '_final_info': array([ True,  True,  True])}
t=36 obs=[1 0 1] rew=[-1. -1. -1.] term=[0 0 0] trunc=[0 0 0] info={}

=== SyncVectorEnv autoreset_mode=AutoresetMode.DISABLED metadata=AutoresetMode.DISABLED
reset obs [0 0 0] info {}
t=11 obs=[6 8 4] rew=[-1. -1. -1.] term=[0 0 0] trunc=[1 1 1] info={}
      reset(options={'reset_mask': [1 1 1]}) -> obs=[0 0 0] info={}
t=23 obs=[4 0 0] rew=[-1. -1. -1.] term=[0 1 1] trunc=[1 1 1] info={}
      reset(options={'reset_mask': [1 1 1]}) -> obs=[0 0 0] info={}
t=35 obs=[0 8 8] rew=[-1. -1. -1.] term=[1 0 0] trunc=[1 1 1] info={}
      reset(options={'reset_mask': [1 1 1]}) -> obs=[0 0 0] info={}
Async == Sync under NextStep: obs/rew/term/trunc identical over 40 steps: True
Async == Sync under SameStep: obs/rew/term/trunc identical over 40 steps: True
```

With every action RIGHT, the cap ends all three columns on the same row. Use `trace_random.py` for
staggered boundaries.

`trace_random.py`: three copies, cap 20, RIGHT with probability 0.8 from `default_rng(1)`,
`reset(seed=0)`. `obs_in` is the observation the policy saw at that row. Each ending row is printed
with the row after it.

```text
=== NextStep
row 14: obs_in=[4 9 6] a=[1 1 0] -> obs=[5 0 5] rew=[-1. -1. -1.] term=[0 1 0] trunc=[0 0 0]
row 15: obs_in=[5 0 5] a=[1 1 1] -> obs=[4 0 6] rew=[-1.  0. -1.] term=[0 0 0] trunc=[0 0 0]
row 19: obs_in=[7 1 5] a=[0 0 1] -> obs=[6 0 4] rew=[-1. -1. -1.] term=[0 0 0] trunc=[1 0 1]
row 20: obs_in=[6 0 4] a=[1 1 1] -> obs=[0 1 0] rew=[ 0. -1.  0.] term=[0 0 0] trunc=[0 0 0]
row 35: obs_in=[2 7 2] a=[1 1 1] -> obs=[3 8 3] rew=[-1. -1. -1.] term=[0 0 0] trunc=[0 1 0]
row 36: obs_in=[3 8 3] a=[0 1 1] -> obs=[2 0 4] rew=[-1.  0. -1.] term=[0 0 0] trunc=[0 0 0]
row 40: obs_in=[5 1 7] a=[1 0 1] -> obs=[6 0 8] rew=[-1. -1. -1.] term=[0 0 0] trunc=[1 0 1]
row 41: obs_in=[6 0 8] a=[1 1 1] -> obs=[0 0 0] rew=[ 0. -1.  0.] term=[0 0 0] trunc=[0 0 0]
row 53: obs_in=[7 9 5] a=[0 1 0] -> obs=[6 0 4] rew=[-1. -1. -1.] term=[0 1 0] trunc=[0 0 0]
row 54: obs_in=[6 0 4] a=[1 1 1] -> obs=[7 0 5] rew=[-1.  0. -1.] term=[0 0 0] trunc=[0 0 0]

=== SameStep
row 14: obs_in=[4 9 6] a=[1 1 0] -> obs=[5 0 5] rew=[-1. -1. -1.] term=[0 1 0] trunc=[0 0 0] final_obs=[None, 0, None] _final_obs=[0 1 0]
row 15: obs_in=[5 0 5] a=[1 1 1] -> obs=[4 1 6] rew=[-1. -1. -1.] term=[0 0 0] trunc=[0 0 0]
row 19: obs_in=[7 4 5] a=[0 0 1] -> obs=[0 3 0] rew=[-1. -1. -1.] term=[0 0 0] trunc=[1 0 1] final_obs=[6, None, 4] _final_obs=[1 0 1]
row 20: obs_in=[0 3 0] a=[1 1 1] -> obs=[0 4 1] rew=[-1. -1. -1.] term=[0 0 0] trunc=[0 0 0]
row 34: obs_in=[3 9 8] a=[0 1 0] -> obs=[2 0 7] rew=[-1. -1. -1.] term=[0 1 0] trunc=[0 1 0] final_obs=[None, 0, None] _final_obs=[0 1 0]
row 35: obs_in=[2 0 7] a=[1 1 1] -> obs=[3 1 8] rew=[-1. -1. -1.] term=[0 0 0] trunc=[0 0 0]
row 37: obs_in=[2 0 9] a=[1 1 1] -> obs=[3 1 0] rew=[-1. -1. -1.] term=[0 0 1] trunc=[0 0 0] final_obs=[None, None, 0] _final_obs=[0 0 1]
row 38: obs_in=[3 1 0] a=[1 1 1] -> obs=[4 2 1] rew=[-1. -1. -1.] term=[0 0 0] trunc=[0 0 0]
row 39: obs_in=[4 2 1] a=[1 1 1] -> obs=[0 1 2] rew=[-1. -1. -1.] term=[0 0 0] trunc=[1 0 0] final_obs=[5, None, None] _final_obs=[1 0 0]
row 40: obs_in=[0 1 2] a=[1 0 1] -> obs=[1 0 3] rew=[-1. -1. -1.] term=[0 0 0] trunc=[0 0 0]
row 54: obs_in=[6 9 8] a=[1 1 1] -> obs=[7 0 9] rew=[-1. -1. -1.] term=[0 0 0] trunc=[0 1 0] final_obs=[None, 8, None] _final_obs=[0 1 0]
row 55: obs_in=[7 0 9] a=[1 1 0] -> obs=[6 0 8] rew=[-1. -1. -1.] term=[0 0 0] trunc=[0 0 0]
row 57: obs_in=[7 0 9] a=[1 1 1] -> obs=[8 1 0] rew=[-1. -1. -1.] term=[0 0 1] trunc=[0 0 1] final_obs=[None, None, 0] _final_obs=[0 0 1]
row 58: obs_in=[8 1 0] a=[1 1 1] -> obs=[9 2 1] rew=[-1. -1. -1.] term=[0 0 0] trunc=[0 0 0]
row 59: obs_in=[9 2 1] a=[1 0 1] -> obs=[0 1 0] rew=[-1. -1. -1.] term=[0 0 0] trunc=[1 0 0] final_obs=[8, None, None] _final_obs=[1 0 0]
```

What the traces show, row by row:

- **NextStep, ending row** (row 19, columns 0 and 2): the returned observation is the cell where
  the episode stopped (6 and 4), with `truncated=1`. That is the truncated move's own final
  observation, in the step's `obs`, with nothing in `info`.
- **NextStep, the following row** (row 20, columns 0 and 2): `obs_in` is that final observation, the
  action is ignored, the returned observation is the reset cell 0, the reward is 0.0 and both flags
  are 0. Column 1 at row 20 is an ordinary move (reward -1). The boundaries fall at different rows
  in different columns (column 1 at rows 14/15, 35/36, 53/54; columns 0 and 2 at 19/20, 40/41).
- **NextStep, after the door** (row 14, column 1): the hallway reports the door as observation 0
  (`max(nxt, 0)`), so the reset row 15 reads `obs_in=0 -> obs=0`, reward 0.0. In the hallway, the
  zero reward is the only visible mark of a reset row after a door ending, because the door's
  observation equals the start cell.
- **SameStep**: there are no extra rows. The ending row returns the reset observation 0 in `obs`.
  The ended episode's last observation is in `info["final_obs"]`, an object array with `None` for
  columns that did not end, and `info["_final_obs"]` marks which columns ended.
- The two modes' trajectories diverge after row 15. The seeded action stream is consumed one row
  per step, and next-step spends a row on each reset.

`info_layout.py`: each sub-environment is the hallway wrapped in the single-env
`RecordEpisodeStatistics`, which adds `info["episode"]` at an episode's end. Also tested: the
`make_vec` routes and the wrapper restriction.

```text
NextStep row 14: term=[0 1 0] trunc=[0 0 0]
  info={'episode': {'r': array([  0., -15.,   0.]), '_r': array([False,  True, False]), 'l': array([ 0, 15,  0]), '_l': array([False,  True, False]), 't': array([0.      , 0.000317, 0.      ]), '_t': array([False,  True, False])}, '_episode': array([False,  True, False])}
SameStep row 14: term=[0 1 0] trunc=[0 0 0]
  info={'final_obs': array([None, 0, None], dtype=object), '_final_obs': array([False,  True, False]), 'final_info': {'episode': {'r': array([  0., -15.,   0.]), '_r': array([False,  True, False]), 'l': array([ 0, 15,  0]), '_l': array([False,  True, False]), 't': array([0.      , 0.000252, 0.      ]), '_t': array([False,  True, False])}, '_episode': array([False,  True, False])}, '_final_info': array([False,  True, False])}
make_vec: SyncVectorEnv(Hallway-v0, num_envs=3) | metadata autoreset_mode: AutoresetMode.SAME_STEP
make_vec default: SyncVectorEnv(Hallway-v0, num_envs=3) | metadata autoreset_mode: AutoresetMode.NEXT_STEP
make_vec async with string mode: AsyncVectorEnv(Hallway-v0, num_envs=3) | AutoresetMode.SAME_STEP
autoreset_mode as a top-level make_vec kwarg -> TypeError Hallway.__init__() got an unexpected keyword argument 'autoreset_mode' was raised from the environment creator for Hallw
vector TransformObservation under SAME_STEP -> ValueError Expected autoreset_mode to be NEXT_STEP or DISABLED, got AutoresetMode.SAME_STEP
vector NormalizeObservation under SAME_STEP -> ValueError Expected autoreset_mode to be NEXT_STEP or DISABLED, got AutoresetMode.SAME_STEP
```

The info layout is the same for both modes. Each key holds one array over columns, with
zeros (or `None` for object values) where a column has no value, and a boolean `"_"+key` array
marks which columns supplied one. Nested dicts repeat the pattern. Under `SameStep` the ended
episode's own info moves inside `final_info`, so code that reads `info["episode"]` at the top level
finds it under `NextStep` and misses it under `SameStep`. Registration in the script:
`gym.register(id="Hallway-v0", entry_point="hallway:Hallway", max_episode_steps=20)`. `make_vec`
with no `vectorization_mode` gives `SyncVectorEnv` here because the spec has no vector entry point.

`boundary_check.py`: 64 rows × 3 columns, cap 20, same action stream as `trace_random.py`, critic
`v_hat = v_pi + 50` (the 12-09 lesson's +50 critic), γ = 1, λ = 0.5. Reference: the 12-09 `gae()`
run on each column's real moves alone. "Correct" means: cut the backward sum where `terminated or
truncated`, bootstrap 0 on termination, read the next state as `obs[t+1]` (next-step) or
`final_obs` where `_final_obs` is set (same-step), and drop next-step reset rows.

```text
NEXT_STEP: 64 rows x 3 columns, 9 episode endings, 9 reset rows (reward on reset rows: [np.float64(0.0)]; on other rows: [np.float64(-1.0)])
  correct (cut + mask)      : real-row mismatches 0; first (row, col): []
  no cut at endings         : real-row mismatches 172; first (row, col): [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2)]
  bootstrap past the door   : real-row mismatches 52; first (row, col): [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1)]
  reset rows (row, col, obs_in, next obs, reward, A): [(15, 1, 0, 0, 0.0, -0.79), (20, 0, 6, 0, 0.0, -42.95), (20, 2, 4, 0, 0.0, -20.05), (36, 1, 8, 0, 0.0, -72.25), (41, 0, 6, 0, 0.0, -40.79), (41, 2, 8, 0, 0.0, -70.22)]
SAME_STEP: 9 endings (5 truncation-only), batched with final_obs vs per-column gae: max diff 0.0e+00
  next state read from obs[t+1]: mismatches 100; ending rows involved: [(19, 0, 'trunc'), (19, 2, 'trunc'), (39, 0, 'trunc'), (54, 1, 'trunc'), (59, 0, 'trunc')]
```

What this establishes for the angle:

- Under next-step, the cut at each ending is enough to keep every real row exact. The reset rows
  still get an advantage, built from a transition that never happened: from the ended episode's
  last cell to the next episode's first, reward 0. Their δ is `0 + γ·v_hat(start) − v_hat(last cell)`,
  so the reset row also bootstraps the old episode's state from the new episode's first state. The
  values are large (−42.95 at row 20, column 0), and they enter a loss unless masked.
- Read a same-step buffer as if it were next-step, taking `obs[t+1]` as the next state, and only
  the truncation-only endings go wrong (all 5 of them, plus the earlier rows of those episodes
  through the recursion). A terminated row bootstraps 0, so the wrong next state never enters it.
- Dropping the cut corrupts nearly every row (172 of 183 real rows). Bootstrapping past the door
  corrupts the rows of every door-ended episode (52 rows).
- Mismatch counts depend on this seed and λ. The pattern (which rows, and why) comes from the code
  and does not.

`cleanrl_buffer.py`: CleanRL ppo.py's storage and GAE indexing (master L183-231) with NumPy instead
of torch and `v_hat` as the critic. Same hallway columns, Gymnasium 1.4.0 default mode.

```text
rows in the PPO batch: 192; rows that are Gymnasium reset steps: 9
  row 15 col 1: obs=0 (last obs of the ended episode), reward=0.0, next obs=0, advantage=-0.79
  row 20 col 0: obs=6 (last obs of the ended episode), reward=0.0, next obs=0, advantage=-42.95
  row 20 col 2: obs=4 (last obs of the ended episode), reward=0.0, next obs=0, advantage=-20.05
  row 36 col 1: obs=8 (last obs of the ended episode), reward=0.0, next obs=0, advantage=-72.25
```

CleanRL's `dones[t]` marks rows whose observation follows an ending, which under next-step are
exactly the reset rows. Its GAE uses `dones` only to cut the sum, and its batch keeps every row.

`column_replay.py`: under next-step, does column i of `SyncVectorEnv(...).reset(seed=0)` equal a
single `make(cap=20)` seeded with `0 + i`, fed the same actions, calling `reset()` where the column
has a reset row?

```text
every column replays exactly in a single hallway seeded 0 + column: True
```

So the lesson's exact cross-check can replay each column in a single hallway. This works because
`SyncVectorEnv.reset(seed=s)` seeds column i with s + i (sync_vector_env.py L214), and because the
hallway's `reset` draws no random numbers.

## Limits

- No speed figure for sync versus async. This sandbox (4-core x86_64 container) is not the course's
  laptop CPU, so no timing was taken. The commission requires any speed claim to come from the
  writer's laptop run. The docs support only the qualitative description: Sync steps the copies in
  a loop in one process, and Async runs each copy in its own `multiprocessing` process with pipes,
  and optionally shared memory for large observations.
- JAX environments and PufferLib's vectorization (mention-only pointers) were not in the brief and
  were not checked. The orchestrator should commission a URL for each if the page will carry them.
- Only CleanRL's `cleanrl/ppo.py` was read. Its EnvPool variants and other scripts were not, so the
  lesson should name only `ppo.py`.
- GitHub's web pages and API for Gymnasium were blocked in this session (proxy 403). Release notes
  came from the docs mirror, and code came from raw files at the `v1.4.0` tag, diffed against the
  PyPI wheel. One blob URL was opened through a fetch tool and confirmed. The CleanRL commit list
  and PR #448 were read only through fetch summaries.
- The Farama post carries the date 20 February 2025, but its wrapper-table note refers to a later
  release. Whether it was edited after publication could not be established.
- `checks/hallway.py` is a re-indented copy of the published 12-08 listing (`__main__` block
  omitted). It reproduces the published v_pi exactly. The writer should import the lesson's own file.

## Source assets

```text
Asset: "Flowchart diagram representing the different autoreset modes", https://farama.org/assets/images/blogs/autoreset-modes.svg, in the post's "Autoreset Modes" section
Shows: three rows of observation circles joined by "step" arrows: Next-Step (Terminated Obs, then a dashed "step" to Reset Obs), Same-Step (one "step" forking to Reset Obs and to "Terminated Obs (in info["final_obs"])"), Disabled (Terminated Obs, then "reset(mask)" to Reset Obs)
Crop:  keep all three rows and their labels together, because the comparison is the point. The dashed arrow marks the extra call in Next-Step and must survive.
```

```text
Asset: two timeline diagrams and a "Property / Next-Step Mode / Same-Step Mode" table, https://pseudo-rnd-thoughts.github.io/blog/autoreset-nuances/, sections "How the Two Modes Differ" and "Same-Step mode"
Shows: where the terminated and reset observations sit in each mode's sequence; the table contrasts reset timing, next_obs at termination, where the terminal obs lives, stale-obs masking and the truncation bootstrap
Crop:  the diagrams are HTML/CSS, not images; a capture must keep the "Terminated Obs" and "Reset Obs" labels. The table is text and better rebuilt than captured.
```

```text
Asset: none found in the Gymnasium docs pages, the release notes, SB3's VecEnv guide, or CleanRL's code
Shows: —
Crop:  —
```

The press direction prefers the lesson's own drawing. A hallway-specific version of the Farama
figure is a better fit, with three columns, staggered boundaries, and the reset rows marked: the
rows of `trace_random.py` give its data.

## Discarded

```text
WebSearch result summary for "cleanrl ppo gymnasium 1.0 autoreset next step pull request": a search-engine summary, not a source; it also claimed a Gymnasium "v1.5", which PyPI does not list.
https://github.com/vwxyzjn/cleanrl/pull/448: read through a fetch summary; open and unmerged, about truncation bootstrapping under Gymnasium 0.29's final_observation; corroborates the pin but changes nothing the lesson says, so it is noted under Contradictions and not cited.
https://gymnasium.farama.org/introduction/speed_up_env/: says vectorizing "might require changes to your training algorithm" and runs copies "in parallel (on multiple CPUs)"; no figures, and nothing on autoreset beyond the API pages.
https://farama.org/team: used only to record Mark Towers's stated role; not a source for the lesson.
```

## Addendum: pointers

The orchestrator asked for these after the record above was written. Each is a one-sentence
pointer. Neither source carries a laptop-CPU speed figure, so quote no speed from either.

```text
URL:         https://roberttlange.com/gymnax/  (with https://roberttlange.com/gymnax/guides/concepts/#automatic-resets)
Kind:        primary: gymnax's own documentation (the PyPI "Documentation" link, roberttlange.github.io/gymnax/, redirects here). PyPI gymnax 1.1.0, uploaded 2026-11-22.
Establishes: A JAX environment library runs many environment copies on one accelerator by mapping pure step and reset functions, and it resets in the same call.
Paraphrase:  Home page: environments are "pure JAX functions behind the familiar reset/step API"; "every environment works with jax.jit, jax.vmap and jax.lax.scan, and thousands of episodes run in parallel on a single accelerator together with the policy." Concepts > Automatic resets: "When an episode ends, step resets the environment within the same call"; info always carries final_observation, "Equal to obs while the episode continues", for bootstrapping on truncation.
Locators:    Home page, "gymnax" section, first paragraph; Concepts page, section "Automatic resets".
Sentence it supports: JAX environment libraries such as gymnax write reset and step as pure functions, so jax.vmap runs thousands of copies on one accelerator, and gymnax resets in the same call, with the last observation in info["final_observation"].
```

```text
URL:         https://puffer.ai/docs.html
Kind:        primary: PufferLib's own documentation (the repository README says "All of our documentation is hosted at puffer.ai"). The page describes PufferLib 5.0, whose code lives on the repository's 5.0 branch. PyPI's latest pufferlib is 3.0.0 (2025-06-23), an older Python release with a different vectorization layer.
Establishes: How PufferLib 5.0 vectorizes, and that its environments reset themselves.
Paraphrase:  "About PufferLib" > Vectorization: "Environment instances are chunked into buffers, each of which is associated with a rollout worker on a separate CUDA stream. Within each buffer, environment execution is parallelized with OMP threading." Building Your Own Environments > checklist: "Your environment should handle its own resets internally" and "If every rollout has the same number of timesteps, you should stagger your environments on init." FAQ: 5.0 has CPU eval but "no CPU training option".
Locators:    Section "About PufferLib", paragraph beginning "Vectorization:"; section "Building Your Own Environments", bullet "Incorrect or missing resets"; FAQ, first question.
Sentence it supports: PufferLib 5.0 vectorizes natively, splitting C environments into buffers that each run with OMP threads beside a GPU rollout worker, and each environment resets itself. It trains only on an Nvidia GPU, so the course's laptop cannot run it.
```

Discarded for the pointers: https://pufferai.github.io/build/html/rst/landing.html, the older PufferLib
docs for its Python `pufferlib.vector` backends (Serial, Multiprocessing, Ray). The project now
points to puffer.ai, and those docs' speed comparisons with Gymnasium are not laptop-CPU runs.
Brax was not checked, because gymnax covers the claim.
