# Evidence: reinforcement-learning/snake-project (researcher 01)

Checked 2026-12-26. The toolchain the lesson needs is current and every name it will use exists: sb3-contrib 2.9.2 and Stable-Baselines3 2.9.2 (both released 2026-10-26) and Gymnasium 1.4.0 (2026-10-05). I installed all three together and ran each class, function and argument named below against a small Snake environment. The sources establish how MaskablePPO gets its mask, what evaluation has to do to keep it, and what Gymnasium 1.4.0's `check_env` now tests. One of those tests is new in 1.4.0, and one fails a common Snake bug with a misleading message. They also establish how five published Snake definitions (Jumanji, PufferLib, Wei et al. 2018, AlphaSnake, Kaggle's Hungry Geese) chose board, observation, reward, death, time limit and the reverse move. The five disagree on every one of those choices, so the writer can cite them as alternatives but not as a standard. Three things are thin. No source isolates one Snake design choice and measures it across seeds: each paper uses Snake as a testbed for some other method, with three seeds at most and sometimes a single run. No source measures Snake training on a laptop CPU at small board sizes, so the only budget figure is my own timing on this session's 4-vCPU cloud container. And the bring-up advice the brief asked for qualifies the commission's angle. Andy Jones names hyperparameters and network architecture as causes of failure in a bug-free implementation, the SB3 docs say default hyperparameters will not suit every environment, and Suarez and the PufferLib docs point first at bugs in the environment's data. None of those is a design choice.

## Sources

### Toolchain: MaskablePPO, Stable-Baselines3, Gymnasium

#### S1. sb3-contrib on PyPI

```text
URL:         https://pypi.org/project/sb3-contrib/2.9.2/
Kind:        primary. The maintainers' own release record for the package.
Establishes: The current release is 2.9.2, uploaded 2026-10-26, and it requires Python >= 3.10.
             The release history before it: 2.9.0 (2026-06-15), 2.8.0 (2026-04-01),
             2.7.1 (2025-12-05). Its only declared dependency is stable_baselines3>=2.9.2,<3.0
             (checked in the installed wheel's METADATA).
Paraphrase:  sb3-contrib 2.9.2 is the latest release as of 2026-12-26. No pre-release newer
             than 2.9.2 is published.
Locators:    Release history panel; versions and upload times also read from the JSON API
             at https://pypi.org/pypi/sb3-contrib/json (a fetch route, not the page to cite).
```

#### S2. sb3-contrib changelog, 2.9.2 documentation

```text
URL:         https://sb3-contrib.readthedocs.io/en/v2.9.2/misc/changelog.html
Kind:        primary. The maintainers' own changelog.
Establishes: Nothing about how masks are supplied or used has changed from 2.7.1 through 2.9.2.
             The recent entries are dependency floors and bug fixes.
Paraphrase:  2.9.2 (2026-10-26) only raises the floor to SB3 >= 2.9.2, and it warns that this
             is the last release supporting Python 3.10. 2.9.0 (2026-06-15) raises the floor to
             SB3 >= 2.9.0. 2.8.0 (2026-04-01) drops Python 3.9 and fixes three bugs that touch
             MaskablePPO: inaccurate n_updates counting when target_kl stops the epoch loop
             early (MaskablePPO and RecurrentPPO); forward and predict not reshaping the action
             before clipping it (both); and MaskableCategorical.apply_masking() crashing with
             "ValueError: Simplex" when cached probabilities drift from summing to 1 in float32
             with large action spaces on torch 2.9+. 2.7.1 (2025-12-05) fixed the TensorBoard log
             name for MaskablePPO. 2.6.0 fixed SubprocVecEnv with MaskablePPO "by using
             vec_env.has_attr() (pickling issues, mask function not present)". 2.3.0 added
             MaskablePPO's rollout_buffer_class and rollout_buffer_kwargs arguments and
             documentation notes on evaluation and multiprocessing.
Locators:    Sections "Release 2.9.2 (2026-10-26)", "Release 2.9.0 (2026-06-15)",
             "Release 2.8.0 (2026-04-01)", "Release 2.7.1", "Release 2.6.0", "Release 2.3.0".
```

#### S3. Maskable PPO documentation page, 2.9.2

```text
URL:         https://sb3-contrib.readthedocs.io/en/v2.9.2/modules/ppo_mask.html
Kind:        primary. The maintainers' API documentation. The master URL
             (https://sb3-contrib.readthedocs.io/en/master/modules/ppo_mask.html) is the docs
             default and was identical in text on 2026-12-26.
Establishes: The two ways to supply a mask, the two evaluation helpers that must replace SB3's,
             the SubprocVecEnv restriction, the check_env caveat, and the constructor signature.
Paraphrase:  MaskablePPO is SB3's PPO with invalid-action masking added and otherwise the same
             behaviour. The environment either has an action_masks() method that returns a
             boolean array (True means valid), or it is wrapped in
             ActionMasker(env, mask_fn), where mask_fn takes the environment and returns the
             mask. During learn() the masks are retrieved automatically. Outside learn(),
             masking is "manual and optional": predict(obs, action_masks=...) applies a mask
             only when one is passed. Evaluation must use evaluate_policy from
             sb3_contrib.common.maskable.evaluation and MaskableEvalCallback from
             sb3_contrib.common.maskable.callbacks in place of the SB3 versions. To use
             SubprocVecEnv, action_masks must be implemented inside the environment, because
             ActionMasker cannot be used there. check_env steps the environment with
             action_space.sample(), ignoring the mask (issue #145). Supported action spaces are
             Discrete, MultiDiscrete and MultiBinary. Recurrent policies are not supported.
             Signature: MaskablePPO(policy, env, learning_rate=0.0003, n_steps=2048,
             batch_size=64, n_epochs=10, gamma=0.99, gae_lambda=0.95, clip_range=0.2,
             clip_range_vf=None, normalize_advantage=True, ent_coef=0.0, vf_coef=0.5,
             max_grad_norm=0.5, rollout_buffer_class=None, rollout_buffer_kwargs=None,
             target_kl=None, stats_window_size=100, tensorboard_log=None, policy_kwargs=None,
             verbose=0, seed=None, device='auto', _init_setup_model=True).
             learn(total_timesteps, callback=None, log_interval=1, tb_log_name='MaskablePPO',
             reset_num_timesteps=True, use_masking=True, progress_bar=False).
             predict(observation, state=None, episode_start=None, deterministic=False,
             action_masks=None). Policy aliases: MlpPolicy -> MaskableActorCriticPolicy,
             CnnPolicy -> MaskableActorCriticCnnPolicy, MultiInputPolicy ->
             MaskableMultiInputActorCriticPolicy.
Locators:    "Can I use?" table; the two "Warning" boxes after it; "Example" (the
             InvalidActionEnvDiscrete listing and the ActionMasker listing with its comments);
             the "Note" on check_env; "Parameters" (class signature, learn, predict).
Quote:       "You must use MaskableEvalCallback from sb3_contrib.common.maskable.callbacks
             instead of the base EvalCallback to properly evaluate a model with action masks.
             Similarly, you must use evaluate_policy from sb3_contrib.common.maskable.evaluation
             instead of the SB3 one."
Quote:       "# Note that use of masks is manual and optional outside of learning,
             # so masking can be "removed" at testing time"
```

#### S4. sb3-contrib 2.9.2 source

```text
URL:         https://github.com/Stable-Baselines-Team/stable-baselines3-contrib/tree/v2.9.2/sb3_contrib
Kind:        primary. The implementation the documentation describes.
             Read from the 2.9.2 wheel installed from PyPI. The tag paths were confirmed
             through raw.githubusercontent.com, and the copy of maskable/evaluation.py at the tag
             is byte-identical to the wheel's. The session proxy refuses github.com HTML pages,
             which makes the blob pages gated, not dead.
Establishes: Exactly how masks are found, applied and dropped.
Paraphrase:  sb3_contrib/common/maskable/utils.py fixes the method name as
             EXPECTED_METHOD_NAME = "action_masks". get_action_masks(env) calls
             env.env_method("action_masks") on a VecEnv and stacks the results; on a plain
             environment it calls env.get_wrapper_attr("action_masks")(), which searches
             through wrappers. is_masking_supported(env) tests for the same attribute.
             common/wrappers/action_masker.py: ActionMasker(env, action_mask_fn) accepts a
             callable or the name of a method on the wrapped environment, and its action_masks()
             returns action_mask_fn(self.env), the environment directly beneath the wrapper, not
             env.unwrapped. ppo_mask/ppo_mask.py: collect_rollouts raises ValueError
             "Environment does not support action masking. Consider using ActionMasker wrapper"
             when use_masking is True and no mask method exists (line 216); it fetches masks
             with get_action_masks(env) before every policy call (lines 226-230); it bootstraps
             truncated episodes by adding gamma * V(terminal_observation) to the reward when
             info["TimeLimit.truncated"] is set (lines 249-258). common/maskable/distributions.py
             replaces masked logits with -1e8 (HUGE_NEG, line 59); masks=None restores the
             original logits. common/maskable/policies.py applies the mask only "if action_masks
             is not None" (lines 138-139). common/maskable/evaluation.py: evaluate_policy(model,
             env, n_eval_episodes=10, deterministic=True, render=False, callback=None,
             reward_threshold=None, return_episode_rewards=False, warn=True, use_masking=True)
             calls get_action_masks(env) before each predict (lines 94-102).
             common/maskable/callbacks.py: MaskableEvalCallback(*args, use_masking=True,
             **kwargs) subclasses EvalCallback and calls the maskable evaluate_policy.
Locators:    File paths and line numbers as given, in the v2.9.2 tag.
```

#### S5. Stable-Baselines3 changelog, 2.9.2 documentation

```text
URL:         https://stable-baselines3.readthedocs.io/en/v2.9.2/misc/changelog.html
Kind:        primary. The maintainers' changelog.
Establishes: SB3 2.9.x accepts Gymnasium 1.4.0, and the unreleased 2.10 drops Python 3.10.
Paraphrase:  2.9.0 (2026-06-15) relaxed the Gymnasium range from ">=0.29.1,<1.3.0" to
             ">=0.29.1,<2.0", made pandas and matplotlib optional, and raised the torch floor to
             2.8. 2.9.2 (2026-10-26) warns it is the last release supporting Python 3.10. The
             master docs (https://stable-baselines3.readthedocs.io/en/master/misc/changelog.html)
             list "Release 2.10.0a0 (WIP)", whose breaking change removes Python 3.10 support.
             The installed 2.9.2 wheel declares gymnasium>=0.29.1,<2.0; numpy>=1.20,<3.0;
             torch>=2.8,<3.0; cloudpickle.
Locators:    "Release 2.9.2 (2026-10-26)", "Release 2.9.0 (2026-06-15)" Breaking Changes;
             master page "Release 2.10.0a0 (WIP)".
```

#### S6. Stable-Baselines3 2.9.2 source: env_checker.py and dummy_vec_env.py

```text
URL:         https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/common/env_checker.py
             https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/common/vec_env/dummy_vec_env.py
Kind:        primary. Read from the installed 2.9.2 wheel. The tag path of env_checker.py was
             confirmed via raw.githubusercontent.com (github.com pages are refused by the session
             proxy).
Establishes: SB3's own check_env is a separate checker from Gymnasium's, and it shows how SB3
             passes truncation to MaskablePPO.
Paraphrase:  stable_baselines3.common.env_checker.check_env(env, warn=True,
             skip_render_check=True) (line 467) does not call Gymnasium's checker. It asserts
             isinstance(truncated, bool), a Python bool exactly (line 403). It warns that a 3-D
             Box observation "is an image" when its dtype is not uint8 or its bounds are not
             [0, 255] (lines 68 and 76). DummyVecEnv.step_wait sets done = terminated or
             truncated and info["TimeLimit.truncated"] = truncated and not terminated (lines
             63-66). MaskablePPO reads that key to decide whether to bootstrap (S4).
Locators:    File paths and line numbers as given.
```

#### S7. Stable-Baselines3 "Reinforcement Learning Tips and Tricks", 2.9.2

```text
URL:         https://stable-baselines3.readthedocs.io/en/v2.9.2/guide/rl_tips.html
Kind:        primary. The library authors' own guidance to users.
Establishes: What the authors of the implementation the course uses say about bringing up a
             custom environment and evaluating on it.
Paraphrase:  For a custom environment: normalize the observation space when its bounds are
             known; start with a shaped (informative) reward and a simplified version of the
             problem; debug with random actions and check_env. Avoid breaking the Markov
             assumption, and return truncated = True on a timeout (TimeLimit does this
             automatically). Evaluate on a separate test environment, periodically, over 5 to 20
             episodes, and check the wrappers. Try deterministic=True with predict(), which
             "frequently leads to better performance". Results vary when only the seed changes,
             so do several runs. Default hyperparameters will not work in every environment.
Locators:    "General advice when using Reinforcement Learning" (TL;DR and the paragraphs
             after it); "How to evaluate an RL algorithm?"; "Tips and Tricks when creating a
             custom environment" ("Some basic advice" list and the timeout paragraph).
Quote:       "start with a shaped reward (i.e. informative reward) and a simplified version of
             your problem"
Quote:       "Recent algorithms (PPO, SAC, TD3, DroQ) normally require little hyperparameter
             tuning, however, don't expect the default ones to work in every environment."
```

#### S8. Gymnasium on PyPI, and the v1.4.0 release notes

```text
URL:         https://pypi.org/project/gymnasium/1.4.0/
             https://gymnasium.farama.org/v1.4.0/gymnasium_release_notes/
Kind:        primary. The Farama Foundation's release record and notes.
Establishes: Gymnasium 1.4.0 is current (2026-10-05; 1.3.0 was 2026-04-22). It requires
             Python >= 3.10. Its checker gained a test that older lessons will not have met.
Paraphrase:  The v1.4.0 notes say check_env and the passive checker run by make "now verify
             that reset and step return distinct observation and info objects each timestep",
             to stop buffers being overwritten in replay and rollout buffers (#1683). The same
             release fixed the checker's determinism tests to snapshot reused observations and
             to compare the current RNG state in check_step_determinism (#1682, #1705). 1.3.0
             replaced pygame with pygame-ce and moved Taxi to v4.
Locators:    Release notes page, "v1.4.0" > "New Features" (fifth bullet) and "Bug Fixes" >
             "Utilities"; "v1.3.0" > "Core Changes".
Quote:       "The environment checkers (check_env and the passive checker run by make) now
             verify that reset and step return distinct observation and info objects each
             timestep, preventing buffers being silently overwritten in replay/rollout buffers."
```

#### S9. Gymnasium Env API, v1.4.0

```text
URL:         https://gymnasium.farama.org/v1.4.0/api/env/
Kind:        primary. The specification of the contract.
Establishes: The termination and truncation contract and the seeding rule, in the
             maintainers' words.
Paraphrase:  Env.step returns (observation, reward, terminated, truncated, info). terminated
             says whether the agent reached a terminal state as defined by the task's MDP, good
             or bad. truncated says whether a condition outside the MDP ended the episode,
             typically a time limit. After either, the user must call reset(). A new note: each
             call must return new observation and info objects, which check_env checks. For a
             custom environment, the first line of reset() should be super().reset(seed=seed),
             which seeds self.np_random.
Locators:    "gymnasium.Env" > "Methods" > Env.step (Returns list and the Note after it);
             Env.reset (seed parameter and the paragraph above it).
Quote:       "terminated (bool) – Whether the agent reaches the terminal state (as defined under
             the MDP of the task) which can be positive or negative."
Quote:       "truncated (bool) – Whether the truncation condition outside the scope of the MDP is
             satisfied. Typically, this is a timelimit, but could also be used to indicate an
             agent physically going out of bounds."
Quote:       "Users commonly keep the data from every timestep, most obviously in a replay or
             rollout buffer, so each call must return new observation and info objects rather
             than modifying and returning the same buffer.
             gymnasium.utils.env_checker.check_env() checks this."
```

#### S10. Gymnasium utility functions, v1.4.0 (check_env)

```text
URL:         https://gymnasium.farama.org/v1.4.0/api/utils/
Kind:        primary. API documentation.
Establishes: The current check_env signature and its documented purpose.
Paraphrase:  gymnasium.utils.env_checker.check_env(env, warn=None, skip_render_check=False,
             skip_close_check=False) -> None checks the observation and action spaces, then calls
             reset(), step() and render() with a variety of values. The warn argument is ignored
             ("previously silenced particular warnings"). The page recommends running it after
             constructing an environment and in a project's continuous integration.
Locators:    "Environment Checking" section, check_env entry.
```

#### S11. Gymnasium 1.4.0 source: utils/env_checker.py and utils/passive_env_checker.py

```text
URL:         https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/utils/env_checker.py
             https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/utils/passive_env_checker.py
Kind:        primary. The tag copy of env_checker.py (via raw.githubusercontent.com) is
             byte-identical to the installed 1.4.0 wheel. github.com pages are gated by the
             session proxy.
Establishes: What check_env actually runs and in what order, including the details that decide
             whether a Snake environment passes.
Paraphrase:  check_env (line 406) warns when given a wrapped environment and recommends
             env.unwrapped (lines 444-447). It checks the spaces, then reset: seed deprecation,
             info deprecation, return type, check_reset_seed_determinism, check_reset_options.
             Next it runs the passive reset and step checks with env.action_space.sample(), then
             check_step_determinism and check_returned_data_not_reused, then render and close
             checks when a spec exists (lines 454-509). check_reset_seed_determinism (line 79)
             requires reset(seed=...) to call super().reset(seed=seed) and compares
             observations only when env.spec is not None. check_step_determinism (line 204)
             seeds the action space, resets with seed 123, takes one sampled action twice,
             compares observation, reward, terminated and info, and asserts
             "trunc_0 is False and trunc_1 is False" (line 259), an identity test that a NumPy
             bool fails. check_returned_data_not_reused (line 273) resets, takes up to two
             sampled steps and resets again, and fails if any two returned observations or infos
             share an object. The passive step checker accepts terminated and truncated of type
             bool or np.bool_ (passive_env_checker.py lines 317-323).
Locators:    Function names and line numbers as given.
```

#### S12. Gymnasium "Handling Time Limits" tutorial, v1.4.0

```text
URL:         https://gymnasium.farama.org/v1.4.0/tutorials/gymnasium_basics/handling_time_limits/
Kind:        primary. Maintainers' tutorial.
Establishes: When a step limit counts as termination and when it counts as truncation.
Paraphrase:  Termination includes a time limit inherent to a finite-horizon task, and then the
             remaining time must be in the observation to keep the Markov property. Truncation is
             an externally imposed limit outside the MDP, for which learning code should
             bootstrap from the last state's value. Correct target:
             vf_target = rew + gamma * (1 - terminated) * vf_next_state.
Locators:    Sections "Termination", "Truncation", "Importance in learning code", "Solution".
Quote:       "Note that to preserve Markov property, a representation of the remaining time must
             be present in the agent's observation in finite-horizon environments."
```

#### S13. Gymnasium "Create a Custom Environment", v1.4.0

```text
URL:         https://gymnasium.farama.org/v1.4.0/introduction/create_custom_env/
Kind:        primary. Maintainers' tutorial.
Establishes: The documented way to impose a step limit as truncation, and the documented
             bring-up checks.
Paraphrase:  gym.register(id=..., entry_point=..., max_episode_steps=300) adds a time limit
             ("Prevent infinite episodes"). gym.make then wraps the environment as
             OrderEnforcing<PassiveEnvChecker<...>>. The tutorial samples positions with
             self.np_random.integers. Its "Debugging Your Environment" section runs check_env,
             then steps a seeded environment with known actions and prints positions.
Locators:    "Registering and making the environment"; "Debugging Your Environment" >
             "Check Environment Validity" and "Manual Testing with Known Actions".
```

### Snake as a published environment

#### S14. Jumanji documentation, "Snake Environment"

```text
URL:         https://instadeepai.github.io/jumanji/environments/snake/
Kind:        primary. InstaDeep's documentation of its own environment.
Establishes: The registered Jumanji Snake's board, observation, actions, reward and time limit.
Paraphrase:  An implementation of the Snake environment from Bonnet et al. (2021): collect as
             many fruits as possible on a 12x12 grid by default without colliding with the
             snake's own body. Observation: grid of shape (num_rows, num_cols, 5), feature maps
             for fruit, head, body and tail; step_count; action_mask of shape (4,). Actions
             [0, 1, 2, 3] -> [Up, Right, Down, Left]. Reward +1 for a fruit, 0 otherwise.
             Registered version Snake-v1: 12x12 board, time limit 4000. The current package is
             jumanji 1.1.2 (PyPI, 2026-07-31: https://pypi.org/project/jumanji/1.1.2/).
Locators:    Sections "Observation", "Action", "Reward", "Registered Versions".
```

#### S15. Jumanji 1.1.2 source: Snake env.py, types.py, training config

```text
URL:         https://github.com/instadeepai/jumanji/blob/v1.1.2/jumanji/environments/routing/snake/env.py
             https://github.com/instadeepai/jumanji/blob/v1.1.2/jumanji/types.py
             https://github.com/instadeepai/jumanji/blob/v1.1.2/jumanji/training/configs/env/snake.yaml
Kind:        primary. Read from the 1.1.2 wheel on PyPI. The env.py tag copy (via
             raw.githubusercontent.com) is byte-identical. github.com pages are gated by the
             session proxy.
Establishes: The design choices the documentation does not state.
Paraphrase:  The snake starts at length 1, with its head at a uniformly random cell (reset,
             lines 140-153). The fruit is sampled uniformly over cells not occupied by the body
             (_sample_fruit_coord, lines 307-327). The fifth feature map, norm_body_state,
             orders body cells from head to tail as floats in [0, 1] (lines 44-45, 292). The
             action mask marks invalid any move that leaves the board or enters a body cell
             other than the tail, which moves away on that step (_get_action_mask, lines
             329-357). The mask therefore excludes every immediately fatal move, not only the
             reverse move. The episode ends when the taken action was invalid, when the body
             fills the board, or when step_count reaches time_limit (line 223). All three use
             termination(...) (lines 228-234), which sets discount 0 (types.py lines 165-194),
             though types.py also provides a truncation(...) helper with discount 1 (lines
             200-232). Reward is 1.0 when a fruit is eaten (line 225), with no death penalty.
             Benchmark training config snake.yaml: num_epochs 200, num_learner_steps_per_epoch
             500, n_steps 20, total_batch_size 128; A2C with discount_factor 0.997,
             bootstrapping_factor 0.95, entropy weight l_en 0.01, learning_rate 3e-4; network
             num_channels 32, policy_layers [64, 64], value_layers [128, 128].
Locators:    File paths and line numbers as given (env.py lines are from the 1.1.2 file).
```

#### S16. Bonnet, Caron, Barrett, Davies, Laterre (InstaDeep), "One Step at a Time: Pros and Cons of Multi-Step Meta-Gradient Reinforcement Learning", arXiv 2111.00206v1, 30 Oct 2021

```text
URL:         https://arxiv.org/abs/2111.00206
Kind:        primary for its own Snake environment and results. It is the paper the Jumanji
             docs name as the origin of Jumanji's Snake. All five authors are listed as
             InstaDeep.
Establishes: The original definition of this Snake and a three-seed result on it.
Paraphrase:  A JAX Snake on a 12x12 grid. Reward 1 per fruit, else 0. The observation is five
             stacked feature maps: body, head, tail, fruit, and body order ("body_state"). The
             episode ends if the snake exits the board, hits itself, or after 5000 steps. The
             snake's length grows by 1 per fruit, "making it critical for the agent to
             establish long-term strategies to survive". The theoretical maximum return is
             12x12 - 1 = 143. Snake is the testbed for meta-gradient A2C. Table 1 reports final
             return averaged over 3 seeds (std in brackets): fixed meta-parameters 67 (3); n=1
             85 (28); n=3 114 (15); n=5 97 (7); n=10 86 (9); 3-mix 115 (2); 5-mix 113 (12).
             Network: two blocks of conv (3x3, stride 1, 32 maps) + 2x2 max pool, a linear layer
             of 40, then heads (30, 4) and (30, 1). gamma 0.99, lambda 0.99, lr 6e-4 with linear
             annealing to 0, batch 32.
Locators:    p. 4, Figure 2(b) caption; p. 5, Section 3.1 (end-of-episode rule), Table 1,
             Figure 3 caption (max return 143); p. 11, Appendix B.2 and Figure 6; p. 12,
             Appendix C.3 Table 2 and the architecture paragraph.
```

#### S17. Bonnet et al. (InstaDeep; University of Cambridge; University of Amsterdam; Imperial College London), "Jumanji: a Diverse Suite of Scalable Reinforcement Learning Environments in JAX", arXiv 2306.09884v2, ICLR 2024

```text
URL:         https://arxiv.org/abs/2306.09884
Kind:        primary for the Jumanji suite's own benchmark protocol and Snake specification.
Establishes: How the suite's authors baseline Snake, and what it cost them to train.
Paraphrase:  The Snake specification table lists observation "Grid, action mask, and step
             count"; reset "Randomly places snake's head position and fruit on the grid";
             reward +1 per fruit, 0 otherwise; optimal return 143; version Snake-v1. Each
             environment is benchmarked with A2C against "a random policy that uniformly samples
             actions from the set of valid actions", over three seeds, reporting the median
             with min/max shading (Figure 2). Training ran on a TPUv3-8. Snake-v1 took 1 h of
             wall-clock time (Table 2). A training epoch is num_learner_steps_per_epoch rounds of
             collecting n_steps on total_batch_size parallel environments. The Snake network is
             a CNN over the 5 feature maps followed by an MLP. The paper says optimality gaps
             remain "in most environments".
Locators:    p. 6, Section 4.2 and Figure 2 caption; p. 19, "SNAKE" specification table;
             p. 22, Appendix B ("Snake" paragraph); p. 23, Appendix C.1 and its Table 2.
```

#### S18. PufferLib Snake source: branch 5.0, and the pinned 3.0.0 release

```text
URL:         https://github.com/PufferAI/PufferLib/blob/5.0/ocean/snake/snake.h
             https://github.com/PufferAI/PufferLib/blob/5.0/config/snake.ini
             https://pypi.org/project/pufferlib/3.0.0/ (sdist: pufferlib/ocean/snake/snake.h,
             snake.py; pufferlib/config/ocean/snake.ini)
Kind:        primary. The environment's own code. The 5.0 files were read via
             raw.githubusercontent.com at the same branch and path. github.com pages are gated
             by the session proxy, and 5.0 is a branch, so its content can move. The 3.0.0
             sdist is the latest PyPI release (2025-06-23), pinned.
Establishes: A many-agent Snake built for throughput, whose choices on death, the reverse
             move, observation and reward all differ from Jumanji's.
Paraphrase:  The 5.0 default config: a 640x360 grid with 256 snakes and 4096 food,
             vision 5, leave_corpse_on_death 1, reward_food 0.1, reward_corpse 0.1,
             reward_death -1.0, max_snake_length 1024. Training: total_timesteps 499,908,996,
             gamma 0.850782, hidden_size 1024. The sweep ranges put reward_food in [0, 1] and
             reward_death in [-1, 0]. Each snake observes an egocentric 11x11 crop
             ((2*vision+1)^2) around its head, one-hot over 8 tile types (snake.h lines 9-19,
             117-144). Actions 0-3 are up, down, left, right. A move into the snake's own neck
             is redirected to continue straight ("Disallow moving into own neck", lines
             256-265). Hitting a wall or any snake body (tile >= WALL) gives reward_death and
             respawns the snake, and the terminal flag is left commented out (line 270:
             "//env->agents[i].terminals[0] = 1;"). There is no step limit on a snake. The
             logged perf is min(length/120, 1) (line 273). Food respawns at a random empty or
             corpse cell. The 3.0.0 release has the same movement, death and respawn rules and
             the same environment defaults (640x360, 256 snakes, 4096 food, rewards
             0.1 / 0.1 / -1.0). It differs in training settings (total_timesteps 500,000,000,
             gamma 0.9997) and logs perf as score divided by episode length. Its Python wrapper declares a (2*vision+1)^2 int8 Box observation
             and Discrete(4) actions, with the docstring "High-perf many-agent snake".
Locators:    5.0 snake.h lines 9-19, 117-144, 237-318; 5.0 config/snake.ini [env], [train],
             [sweep.*]; 3.0.0 snake.h lines 205-238; 3.0.0 snake.py lines 1-40;
             3.0.0 config/ocean/snake.ini.
```

#### S19. PufferLib Ocean environment page

```text
URL:         https://puffer.ai/ocean.html
Kind:        primary. PufferLib's own listing. The descriptions load from
             https://puffer.ai/games.js, which is the route I read.
Establishes: How PufferLib describes its Snake.
Paraphrase:  "Multiagent Snake", silver tier ("Community improvement requested"): "Play with
             one snake or thousands. By Joseph Suarez." Observations "2D crop of nearby tiles
             (discrete)"; actions "Discrete. Move". The page runs the trained agents in the
             browser.
Locators:    Ocean page tier legend; games.js entry "snake" (lines 339-352).
```

#### S20. Wei, Wang, Zhang, Tan, Miao, Zhou (Jilin University; Nanyang Technological University), "Autonomous Agents in Snake Game via Deep Reinforcement Learning", 2018 IEEE International Conference on Agents (ICA), pp. 20-25

```text
URL:         https://doi.org/10.1109/AGENTS.2018.8460004
             (resolves to IEEE Xplore, gated. Full text read from the NTU repository copy
             https://dr.ntu.edu.sg/server/api/core/bitstreams/6a4da8fa-38e5-4b8b-a98f-6df37ca849fe/content,
             a download endpoint; the repository's record page sits behind a human-verification
             wall. Venue and pages confirmed by the AlphaSnake reference list, S21.)
Kind:        primary for its own Snake setup and results.
Establishes: A pixel-input, single-snake design with heavy reward shaping, and a report of
             where its agent died.
Paraphrase:  The map is 240x240 pixels, divided into 12x12 cells. Initial length 3, initial
             direction right, snake and apple placed at random, one apple at a time. Four
             controls. The snake keeps moving in its current direction "unless the control
             signal received is an orthogonal direction", so a reverse command does nothing. A
             collision ends the game. The input is four stacked 64x64x3 screenshots. Rewards are
             clipped to [-1, 1]: +1 for an apple, -1 for hitting the wall or the body. A distance
             reward between them is log base L_t of (L_t + D_t)/(L_t + D_{t+1}), where L_t is the
             length and D_t the distance to the apple. A timeout penalty of -0.5/L_t applies when
             no apple has been eaten in ceil(0.7*L_t) + 10 steps. A "training gap" stops learning
             for M steps after each apple. The authors report that "mostly the end of a game is
             caused by snake's collision with the wall instead of with its body". Training ran
             134,000 games, about 7 million steps, on one TITAN Xp. Over 50 evaluation games
             (epsilon 0, no training), the refined DQN averaged a score of 9.04 and 1,477.40 steps
             survived (best 17 and 5,039). Baseline DQN averaged 0.26 and 31.64; human players
             averaged 1.98 and 216.46. The paper reports one training run and says the authors
             could not re-run experiments for lack of time.
Locators:    PDF pages of the NTU copy (the proceedings run pp. 20-25): p. 2, Section II.A
             "Game Environment"; p. 3, Section III.C "Reward Mechanism" (1)-(3); p. 4,
             Section IV (setup and the wall-collision sentence); p. 5, Table II and the
             paragraph on re-running.
Quote:       "Note that mostly the end of a game is caused by snake's collision with the wall
             instead of with its body."
```

#### S21. Du (Harvard), Gemp (DeepMind), Wu (Tsinghua), Wu (Harvard CMSA; University of Houston), "AlphaSnake: Policy Iteration on a Nondeterministic NP-hard Markov Decision Process", arXiv 2211.09622v1, 17 Nov 2022

```text
URL:         https://arxiv.org/abs/2211.09622
Kind:        primary for its own environment and Table 1. Secondary for Table 2, which
             restates other papers' results rescaled to a common "average score". The PDF
             carries an AAAI 2022 copyright line; I did not confirm the venue.
Establishes: A scripted baseline that never dies, and how a step limit caps its score.
Paraphrase:  The game is on an n x n board. The head moves in "three of the four orthogonal
             directions", so the reverse move is not in the action set. The snake starts at
             2 units, and a new apple appears uniformly at random in an empty cell. Rewards are
             +1 per apple, -10 for a loss, +10 for a win, "chosen arbitrarily". Following a
             Hamiltonian cycle over the grid is guaranteed to win, with worst-case win time
             Theta(n^4). The win time is T = sum over i = 1..n^2-2 of X_i, with
             X_i ~ Unif{1..i}. Under the 1,200-step limit on 10x10, the probability that the
             Hamiltonian strategy wins is about 2.566e-15. Table 1 (10x10, wins within 1,200
             steps): AlphaZero average score 98.227, 944/1000 wins; uniform random policy 6.277,
             0/1000; Hamiltonian cycle strategy 30.026, 0/1000; naive tree search 59.09, 0/100.
             Table 2 rescales earlier results as final length over board area: Wei et al. 2018
             8% (12x12), Bonnet et al. 2021 80% (12x12), Sebastianelli et al. 2021 14% (20x20).
Locators:    p. 1, "The Snake Environment" and "Deterministic Algorithms and Complexity"; p. 2,
             Table 1 and its caption ("within 1,200 steps"); p. 3, Supplementary "Deterministic
             Algorithms for Snake", equation (1); p. 4, Table 2.
```

#### S22. Kaggle "Hungry Geese" (kaggle-environments 1.33.3)

```text
URL:         https://pypi.org/project/kaggle-environments/1.33.3/ (files
             kaggle_environments/envs/hungry_geese/hungry_geese.json and hungry_geese.py)
             Competition page: https://www.kaggle.com/competitions/hungry-geese
             Source on GitHub (master, confirmed via raw.githubusercontent.com):
             https://github.com/Kaggle/kaggle-environments/blob/master/kaggle_environments/envs/hungry_geese/hungry_geese.py
Kind:        primary. Kaggle's own environment definition.
Establishes: A multi-agent Snake variant whose rules make the reverse move fatal.
Paraphrase:  Described as "Similar to the classic snake game with multiple players". Defaults:
             a 7 x 11 board (rows 7, columns 11) that wraps at the edges (translate uses modulo,
             so there are no walls), 1 to 8 agents, episodeSteps 200, hunger_rate 40 (a goose
             loses a tail cell every 40 steps), min_food 2, max_length 99. Reward is "steps
             survived * (max goose length + 1) + current goose length". The observation lists
             every goose's cells, the food cells and the agent's index. Actions are NORTH, EAST,
             SOUTH, WEST. A goose whose action is the opposite of its last action is removed
             ("Opposite action"), as is one that hits its own body or another goose.
Locators:    hungry_geese.json "configuration", "reward", "observation", "action";
             hungry_geese.py translate() (lines 94-99) and the interpreter's opposite-action,
             self-collision and collision blocks (lines 205-255).
```

#### S23. PettingZoo 1.28.0 environment list, and PettingZoo third-party environments

```text
URL:         https://pypi.org/project/pettingzoo/1.28.0/
             https://pettingzoo.farama.org/environments/third_party_envs/
Kind:        primary. Farama's own package and list.
Establishes: PettingZoo ships no Snake environment.
Paraphrase:  The 1.28.0 wheel (2026-11-30) contains Atari, Butterfly, Classic and SISL
             environments and no file named snake. Atari "surround" is the closest relative.
             The third-party list includes "pz-battlesnake", a PettingZoo environment for the
             online multi-player game Battlesnake.
Locators:    Wheel directory listing pettingzoo/{atari,butterfly,classic,sisl}/; third-party
             page entry "pz-battlesnake".
```

#### S24. Gymnasium third-party environments list, v1.4.0

```text
URL:         https://gymnasium.farama.org/v1.4.0/environments/third_party_environments/
Kind:        primary. Farama's list.
Establishes: Gymnasium has no built-in Snake, and its curated third-party list names none.
Paraphrase:  A case-insensitive search of the page text for "snake" returns nothing.
Locators:    Whole page.
```

### Bringing up a new environment with a known-good algorithm

#### S25. Andy Jones, "Debugging RL, Without the Agonizing Pain", 1 Jan 2021

```text
URL:         https://andyljones.com/posts/rl-debugging.html
Kind:        primary for the author's own advice and anecdotes. The byline is "andy jones" on
             his own site, which states no title or affiliation. The advice rests on his
             experience and on helping people in "the RL Discord". It does not measure anything.
Establishes: Citable advice that supports the commission's method and advice that limits it.
Paraphrase:  "Work from a reference implementation": the safest use is out of the box: check
             that it works on your task, then make one small change at a time and check again.
             "Use probe agents" > automatons: a hand-written, network-free agent checks that the
             environment is solvable. His own automaton failed because he had "mucked up the
             observation generation on odd-numbered environments". Cheat agents get extra
             information as a check. "Performance is noisy": a bug-free implementation can
             still be sabotaged by "hyperparameters, architecture or your environment", and
             run-to-run variance can hide a fix. "Hand-tune your reward scale": keep targets
             roughly in [-1, +1], and anything from [-0.1, +0.1] to [-10, +10] is fine. Scale
             and clip by hand; adaptive schemes add nonstationarity. "Pursue Anomalies": chase a
             weird plot or behaviour immediately. "Avoid pixels": prefer gridworlds. "Unit test
             the tricky bits": discounting and advantages "especially around episode resets".
             "Episode length distribution": if every episode is the same length, the
             environment is broken or the network has fallen into degenerate behaviour.
Locators:    Sections "Theory > Feedback is poor" (Performance is noisy); "Debugging
             Strategies > Pursue Anomalies"; "Common Fixes > Hand-tune your reward scale",
             "Avoid pixels"; "Practical Advice > Work from a reference implementation",
             "Assume you have a bug", "Unit test the tricky bits", "Use probe agents."
             (Automatons, Cheat agents), "Log excessively. > Episode length distribution".
             Date at the page foot: 2021/01/01.
Quote:       "The safest thing to do is to use a reference implementation out-of-the-box. Check
             that it works on your task, then repeatedly make a small change and check that it
             works as it did before."
Quote:       "Automatons are agents that don't use a neural network at all. Instead, they're
             hand-written algorithms. The point of writing something like this is to check that
             your environment is actually solvable."
Quote:       "You could write a bug-free implementation the first time and other factors (like
             hyperparameters, architecture or your environment) could sabotage performance."
```

#### S26. PufferLib documentation (describes PufferLib 5.0)

```text
URL:         https://puffer.ai/docs.html
Kind:        primary for PufferLib's own tooling and its authors' checklist.
Establishes: PufferLib's environment bring-up checklist, and that PufferLib as documented
             today does not train on a CPU.
Paraphrase:  The docs describe the 5.0 native backend, installed from the PufferTank 5.0
             branch, not from PyPI, whose latest release is 3.0.0 (S18). The FAQ: "As of 5.0,
             we have a solid --cpu eval mode but no CPU training option." The "Building Your Own
             Environments" checklist for an environment that will not train: wrong observation
             or action metadata; observation buffers not zeroed each step; NaN losses after one
             epoch meaning data corruption; missing resets, and staggering environments that all
             have the same episode length; rewards and terminals not zeroed. "Manually inspect
             data scale": observations and rewards roughly in [-1, 1]. [0, 1] is fine, [-5, 5]
             "kind of fine", one observation of magnitude 1000 is not.
Locators:    "Building Your Own Environments" (the checklist paragraphs); "FAQ" (first
             question).
Quote:       "You want observations and rewards to be roughly in the range of -1 to 1."
```

#### S27. Joseph Suarez, "Reinforcement Learning Quickstart Guide" (PufferLib blog, undated on the page)

```text
URL:         https://puffer.ai/blog/quickstart/
Kind:        primary for the author's own advice. Suarez is PufferLib's author ("Joseph
             Suarez" on the Ocean page and the BibTeX entry on puffer.ai). The guide measures
             nothing.
Establishes: Advice on encoding observations and scaling rewards.
Paraphrase:  "Normalize your data": one-hot or embed discrete data. Divide continuous data by
             its known maximum per channel, not by running mean statistics, and do the same for
             rewards. "Designing Rewards": pick 3-5 relevant events, guess coefficients in
             [-5, 5] ([-0.5, 0.5] for frequent ones), then tune them in a hyperparameter sweep.
             "Hyperparameter Intuition": choose gamma from the task's effective horizon, for
             example 30 frames gives 1 - 1/30 = 0.97.
Locators:    Section "Things I use a lot": "Normalize your data", "Designing Rewards",
             "Hyperparameter Intuition".
```

#### S28. Joseph Suarez, "An Ultra Opinionated Guide to Reinforcement Learning" (PufferLib blog, undated on the page; it names PufferLib 3.0 as current)

```text
URL:         https://puffer.ai/blog/ultra-guide/
Kind:        primary for the author's own advice. He describes himself as having finished a
             PhD at MIT, with PufferLib as his main project.
Establishes: The passage closest to the commission's premise, and advice on what to log and
             watch.
Paraphrase:  Section 7: decide what information the agent needs and make that the
             observation. Log a score separate from the raw reward, scaled to [0, 1] if
             possible, because reward scale gets tuned. Log sanity rates such as collisions,
             which should fall to near 0. If training does not work, "suspect your data". Make
             the environment playable, check that reward arrives when expected, and evaluate a
             checkpoint to see whether agents found "some degenerate unrecoverable state". Do
             not try new algorithms on new environments that keep changing. Keep positions
             egocentric where possible, and one-hot categorical tiles. Section 3 recommends
             reading PufferLib's Snake as "slightly more complex" clean code and aiming a first
             enhanced environment at "the level of pong or snake".
Locators:    "7. My Best Advice in One Place" ("How to approach a new problem", "How to encode
             data"); "3. Build a Slightly More Complex Environment".
Quote:       "Don't experiment with new algorithms on new environments that are constantly
             changing. Do your research on stable problems, then try it on the new environment."
Quote:       "If training does not work, suspect your data."
```

### Checks I ran against the installed packages

These are not sources. They show what the current packages do, and the writer or editor can
rerun them. Setup: Python 3.12 venv; `uv pip install sb3-contrib==2.9.2 gymnasium==1.4.0`, which
resolved stable-baselines3 2.9.2, torch 2.16.0+cu132 (the default PyPI Linux wheel, CUDA build)
and numpy 2.5.5. Test environment: a minimal Snake (Box(0, 1, (3, n, n), float32) observation of
body, head and food planes; Discrete(4); +1 food, -1 death; the reverse move masked through an
`action_masks()` method; food placed with `self.np_random`; truncation at `max_steps`). Machine:
this session's cloud container, 4 vCPUs, Intel Xeon @ 2.30 GHz. Not a laptop.

```text
C1. Every import below succeeded, with the signatures given in S3-S4 and S10:
    sb3_contrib.MaskablePPO; sb3_contrib.common.wrappers.ActionMasker;
    sb3_contrib.common.maskable.evaluation.evaluate_policy;
    sb3_contrib.common.maskable.callbacks.MaskableEvalCallback;
    sb3_contrib.common.maskable.utils.get_action_masks, is_masking_supported;
    gymnasium.utils.env_checker.check_env; stable_baselines3.common.env_checker.check_env.
C2. gymnasium check_env on the clean environment: passed, no warnings.
    Same environment returning one reused observation array: AssertionError "The observations
    returned by `env.reset() (call 1)` and `env.step() (call 2)` share an object ...".
    Same environment returning truncated as numpy.bool_: AssertionError "Environment truncates
    after 1 step, something has gone very wrong." (the identity test in S11, line 259).
    Food placed with numpy's global RNG: AssertionError "Deterministic step observations are not
    equivalent for the same seed and action" (direct instance); via gym.make, "Using
    `env.reset(seed=123)` then `env.reset()` is non-deterministic ...". A global RNG can
    coincide by chance, so the check catches it with high probability, not certainty.
C3. SB3 check_env on the same cases: the reused buffer passed unflagged; numpy.bool_ truncated
    failed with "The `truncated` signal must be a boolean"; the (3, n, n) float32 observation
    triggered the three "image" warnings (dtype not uint8, bounds not [0, 255], minimum
    resolution 36x36 for CnnPolicy).
C4. MaskablePPO on an environment without action_masks (CartPole-v1 under Monitor):
    ValueError "Environment does not support action masking. Consider using ActionMasker
    wrapper". With ActionMasker(Monitor(Snake()), fn), fn receives the Monitor, and calling
    fn's argument .action_masks() raised AttributeError "'Monitor' object has no attribute
    'action_masks'". Calling .unwrapped.action_masks() worked. An environment that defines
    action_masks() itself needs no ActionMasker: get_action_masks(Monitor(Snake())) returned
    [True True True False].
C5. A MaskablePPO model trained for only 1,024 steps (so the counts show the mechanism, not a
    trained agent), evaluated over 20 stochastic episodes on the masked environment: SB3's
    stable_baselines3.common.evaluation.evaluate_policy ran without error or warning and the
    model took the reverse move on 40 of 169 steps. sb3_contrib's maskable evaluate_policy took
    it on 0 of 185 steps. With predict() on one observation 500 times (4,096-step model),
    the reverse move was sampled 82 times without action_masks and 0 times with them.
C6. Throughput with MaskablePPO defaults (MlpPolicy, n_steps 2048, n_epochs 10, batch 64), one
    environment, device cpu, 30,000 steps: 6x6 board 1,207 steps/s (torch 1 thread) and
    1,422 (4 threads); 10x10 board 1,297 (1 thread) and 1,231 (4 threads). Board size barely
    changes the rate at these sizes. The PPO update and Python overhead dominate.
```

## Contradictions

- **The reverse move has five treatments, and none of them is standard.** Jumanji masks every immediately fatal move: walls and body cells other than the moving tail (S15). Its mask is therefore wider than a reverse-only mask. By my reading of `_get_action_mask` it also allows a length-2 snake to move into its own tail cell (not run). PufferLib redirects a move into the neck to continue straight (S18). Wei et al. ignore any non-orthogonal command, so the snake continues (S20). AlphaSnake leaves the reverse move out of the action set (S21). Hungry Geese removes a goose that reverses (S22). The commission's "reverse move masked" is a defensible choice among these. It is not what the reference benchmarks agree on.
- **Death and the step limit are signalled differently.** Gymnasium's contract makes a crash `terminated` and an external step limit `truncated` (S9, S12). Jumanji ends Snake on the 4,000-step limit with `termination`, discount 0, though its own types module offers `truncation` (S15). Gymnasium's tutorial allows that only when remaining time is observed, and Jumanji does put `step_count` in the observation (S12, S14). PufferLib never sets a terminal: a dead snake gets -1 and respawns inside one continuing stream, with no step limit (S18). The papers also disagree with each other about the same environment. Bonnet et al. 2021 end Snake episodes after 5,000 steps (S16), while Jumanji's registered Snake-v1, presented as that paper's environment, uses 4,000 (S14).
- **Each source scores Snake differently.** Jumanji and Bonnet et al. give +1 per fruit and nothing else, with no death penalty (S15, S16). PufferLib gives 0.1 per food and -1 per death and treats both as sweep parameters (S18). Wei et al. add distance shaping and a timeout penalty and report that their baseline DQN without them averaged 0.26 apples (S20). AlphaSnake uses +1, -10 and +10, "chosen arbitrarily" (S21). The SB3 docs advise starting with a shaped reward (S7). Andy Jones and Suarez advise hand-scaling to about [-1, 1] (S25, S26).
- **Jumanji's random baseline is a masked random policy.** It samples only valid actions (S17), and because Jumanji's mask excludes every fatal move (S15), its random baseline can die only when it is boxed in. A random baseline under a reverse-only mask still hits walls. The two "random" baselines measure different things, and a comparison with Jumanji's random curve has to say which one is meant. This is my inference from the two sources, not run.
- **Gymnasium's two checkers disagree about NumPy booleans.** The passive checker accepts `np.bool_` for `terminated` and `truncated` (S11, passive_env_checker.py lines 317-323). `check_step_determinism` then rejects an `np.bool_` `truncated` with a message about truncating after one step (S11 line 259; C2). The Env docs type both as `bool` (S9). SB3's checker rejects it with an accurate message (S6, C3).
- **The two checkers catch different faults.** Gymnasium 1.4.0's `check_env` catches a reused observation buffer and SB3's does not (C2, C3). A lesson that ran only one of them in an earlier course version may not have met the buffer test, which is new in 1.4.0 (S8).
- **The SubprocVecEnv warning may be out of date.** The 2.9.2 MaskablePPO page still says ActionMasker cannot be used with SubprocVecEnv (S3), while the 2.6.0 changelog reports fixing "issues with SubprocVecEnv and MaskablePPO" (S2). I did not test SubprocVecEnv. The laptop-scale runs need only DummyVecEnv.
- **PufferLib's documentation no longer matches its PyPI package or the course's hardware.** The docs describe 5.0, installed from a GitHub branch, and say 5.0 has no CPU training (S26). PyPI's latest is 3.0.0 from June 2025 (S18). The series lists PufferLib as a source of advice, and its docs still serve that purpose. They cannot serve as a training route for this lesson.
- **Against the commission's angle.** The commission says that with a known-good implementation, a project's failures are evidence about the environment's design. The advice sources name three other causes. Andy Jones says a bug-free implementation can be sabotaged by "hyperparameters, architecture or your environment" (S25). The SB3 docs say default hyperparameters will not work in every environment (S7). Jones's automaton anecdote and PufferLib's checklist are about bugs in the environment code, wrong observations and unzeroed buffers, not design choices (S25, S26). The Jumanji paper reports optimality gaps for its own known-good A2C "in most environments" without attributing them to design (S17). A failure can therefore point at MaskablePPO's defaults (for example gamma 0.99 and n_steps 2048, S3, and a [64, 64] MLP for each of policy and value over a flattened grid, set in sb3_contrib/common/maskable/policies.py line 92 when net_arch is None, S4) or at a bug as easily as at a design choice. The angle survives if the lesson rules those out first: check_env, baselines and play by hand for bugs, and held-fixed hyperparameters across the one-change comparisons. Suarez's "Do your research on stable problems" (S28) and Jones's out-of-the-box-then-one-change rule (S25) support the method. Neither says a failure must be the environment's design.

## Numbers

```text
Figure: sb3-contrib 2.9.2, released 2026-10-26; stable-baselines3 2.9.2, 2026-10-26
Owner:  S1, S5
Scope:  latest releases on PyPI as of 2026-12-26

Figure: Gymnasium 1.4.0, released 2026-10-05
Owner:  S8
Scope:  latest release on PyPI as of 2026-12-26

Figure: MaskablePPO defaults: n_steps 2048, batch_size 64, n_epochs 10, gamma 0.99,
        gae_lambda 0.95, clip_range 0.2, ent_coef 0.0, learning_rate 3e-4
Owner:  S3
Scope:  constructor signature, 2.9.2

Figure: masked logits set to -1e8
Owner:  S4 (distributions.py line 59)
Scope:  every masked action, sb3-contrib 2.9.2

Figure: Jumanji Snake-v1: 12x12 board, time limit 4,000 steps, start length 1, reward +1 per
        fruit, optimal return 143
Owner:  S14, S15, S17
Scope:  registered default configuration, jumanji 1.1.2

Figure: Jumanji Snake benchmark budget 200 x 500 x 20 x 128 = 256,000,000 environment steps;
        1 h wall clock on a TPUv3-8
Owner:  config values S15; epoch definition and wall clock S17. The product is my arithmetic.
Scope:  one A2C training run per seed, three seeds

Figure: Bonnet et al. 2021 final return (mean over 3 seeds, std): baseline 67 (3); n=3 114 (15);
        3-mix 115 (2); maximum possible 143
Owner:  S16, Table 1, p. 5
Scope:  12x12 Snake, 5,000-step episodes, A2C with meta-gradients

Figure: PufferLib Snake default: 640x360 grid, 256 snakes, 4,096 food, 11x11 egocentric view,
        reward_food 0.1, reward_death -1.0, about 5e8 training steps (499,908,996 in 5.0;
        500,000,000 in 3.0.0)
Owner:  S18
Scope:  per configured environment instance; training total per run

Figure: Wei et al. 2018: 12x12; 134,000 games, about 7 million steps; refined DQN mean score 9.04,
        mean survival 1,477.40 steps; baseline DQN 0.26 and 31.64; human mean 1.98 and 216.46
Owner:  S20, Section IV and Table II, pp. 4-5
Scope:  50 evaluation games after training, one training run

Figure: AlphaSnake Table 1 (10x10, 1,200-step limit): uniform random 6.277 score, 0/1000 wins;
        Hamiltonian cycle 30.026, 0/1000; AlphaZero 98.227, 944/1000
Owner:  S21, Table 1, p. 2
Scope:  1,000 games each (100 for naive tree search). "Score" counts the snake's length
        including its 2 starting units: 944 wins at length 100 cannot average 98.227 if the
        score counted only apples, whose maximum is 98. This is my inference from the table.

Figure: Hamiltonian-cycle win time T = sum_{i=1}^{n^2-2} X_i, X_i ~ Unif{1..i}; worst case
        Theta(n^4); P[T <= 1,200] about 2.566e-15 on 10x10
Owner:  S21, p. 1 and Supplementary equation (1)
Scope:  snake starting at length 2. From that distribution, E[T] = sum (i+1)/2, which is
        about 315 steps on 6x6, about 1,008 on 8x8 and about 2,475 on 10x10 (my arithmetic,
        not in the paper).

Figure: Hungry Geese: 7x11 wrapping board, 200 steps, hunger every 40 steps, min 2 food
Owner:  S22
Scope:  default configuration, kaggle-environments 1.33.3

Figure: MaskablePPO throughput about 1,200-1,400 environment steps per second
        (6x6: 1,207 and 1,422; 10x10: 1,297 and 1,231)
Owner:  my measurement, C6
Scope:  30,000 steps, defaults, one environment, 4-vCPU cloud container, not a laptop. At that
        rate a 3-minute run is roughly 220,000-255,000 steps, and Jumanji's 256 million-step
        budget would take about 50-58 hours (my arithmetic). Jumanji trained a different
        algorithm, so that figure only says the two budgets differ by about a factor of 1,000.
```

## Limits

- No source tests one Snake design choice at a time across seeds. Every published comparison changes the algorithm, not the environment, so the writer's experiments will be the only evidence on the page for their design conclusions.
- No source reports Snake training on a laptop CPU or at board sizes below 10x10. The only throughput figure is C6, on a cloud container. The writer must time the final runs on the course's laptop setup before stating minutes on the page.
- The papers report one to three seeds (Wei et al. one run; Bonnet et al. and Jumanji three), so none of their numbers supports a seed-robust claim about Snake itself.
- I did not run Jumanji, PufferLib or Hungry Geese. Their behaviour is read from source, and the length-2 tail move in Jumanji is my reading only.
- I could not read Jumanji's Figure 2 Snake panel numerically. The A2C and masked-random returns on Snake-v1 exist only as curves, and I recorded no number from them.
- The AlphaSnake venue is unconfirmed beyond the AAAI copyright line in the PDF. Its Table 2 rescales other papers' scores, and I did not check that rescaling.
- I could not verify Sebastianelli et al. 2021 (IEEE MED, 20x20, DQN). It is known here only through AlphaSnake's citation and was not opened.
- I did not test the SubprocVecEnv restriction on ActionMasker.
- The PufferLib quickstart and ultra guide carry no date on the page. The 5.0 Snake files are on a moving branch, and only the 3.0.0 sdist is pinned.
- The brief's requests are otherwise established: current version and release notes, mask supply, evaluation with masks, the recent changes (none to the masking API), the Gymnasium checker and contract with version, published Snake definitions, and citable bring-up passages.

## Source assets

```text
Asset: Figure 6 of Bonnet et al. 2021, p. 11: (a) a rendered 12x12 Snake board; (b) the same
       state split into the five observation planes body, head, tail, fruit, body_state.
Shows: What a multi-plane grid observation of Snake contains, and that body order is a channel
       of its own.
Crop:  Keep both panels and the five plane labels together.

Asset: Figure 3(a) of Bonnet et al. 2021, p. 5: average return against training for n-step
       meta-gradients, three-seed means, with 143 as the stated maximum.
Shows: How far a known-good A2C setup gets on 12x12 Snake relative to the maximum.
Crop:  Keep the axes, the legend and the caption's statement of the maximum. Panel (b)
       (meta-parameters) can go.

Asset: Figure 2 of the Jumanji paper, p. 6, the Snake panel: A2C median and min/max over three
       seeds against the masked random policy, with the optimal return dashed.
Shows: A published learned-versus-random comparison on Snake, with the masked random policy as
       the baseline.
Crop:  Keep only the Snake panel, its axes and the shared legend (Random, Actor-Critic, Optimal
       Performance). Say in the caption that its random baseline samples only valid actions.

Asset: Animated GIF of a Jumanji Snake episode, https://instadeepai.github.io/jumanji/env_anim/snake.gif
Shows: Jumanji's board, start length 1 and fruit respawn in motion.
Crop:  An animation, which the page may not be able to carry. A single frame would show only a
       board.

Asset: Table 1 of AlphaSnake, p. 2: average score and wins within 1,200 steps for AlphaZero,
       uniform random, Hamiltonian cycle and naive tree search on 10x10.
Shows: A never-dying scripted policy scoring 30 of 100 when a step limit applies. This bears
       directly on choosing a step limit and on reading a scripted baseline.
Crop:  Keep the caption's "within 1,200 steps". Drop the AlphaZero and tree-search rows if
       search must stay off the page (stage 7).

Asset: Figure 1 of AlphaSnake, p. 1: starting, intermediate, losing and winning states.
Shows: The win condition (the board full) and a loss by enclosure.
Crop:  All four states in order.

Asset: Table II of Wei et al. 2018, p. 5: score and survival steps for human, baseline DQN and
       refined DQN.
Shows: How much reward shaping changed one DQN's result on 12x12 Snake.
Crop:  Keep all six rows. The caption must say it is one training run.

Asset: Fig. 1 of Wei et al. 2018, p. 2: RGB frame, HSV intermediate and final network input.
Shows: The pixel route to a Snake observation, which the course's grid encoding avoids.
Crop:  All three panels.

Asset: PufferLib Ocean page, in-browser Multiagent Snake, https://puffer.ai/ocean.html
Shows: Trained many-agent snakes playing live.
Crop:  Interactive. A screenshot would need the page's attribution; none is required for the
       argument.

Sources with no visual evidence for this lesson: S1, S2, S5, S8 (release records); S3 (its
MicroRTS result plots concern masking in another game); S4, S6, S11, S15, S18, S22 (source
code); S7, S9, S10, S12, S13 (text documentation); S23, S24 (lists); S25-S28 (text posts).
None found among these.
```

## Discarded

```text
https://github.com/Farama-Foundation/Gymnasium/releases/tag/v1.4.0: refused (403) by the session proxy. The same notes are on the Gymnasium docs release page (S8).
https://api.github.com/repos/Farama-Foundation/Gymnasium/releases: GitHub API not enabled for this session. Replaced by S8.
https://sb3-contrib.readthedocs.io/en/stable/modules/ppo_mask.html and /en/latest/: 404. The project serves master and versioned paths only (S3).
https://stable-baselines3.readthedocs.io/en/master/guide/rl_tips.html: master docs are 2.10.0a0, a development version. Used the v2.9.2 page (S7).
https://puffer.ai/blog.html: only redirects readers to the homepage list.
https://gymnasium.farama.org/introduction/basic_usage/: opened while looking for the termination contract. S9 and S12 state it more precisely.
https://ink.library.smu.edu.sg/sis_research/6073: returned an empty page to fetch. Venue taken from the DOI and AlphaSnake's references instead.
https://dr.ntu.edu.sg/handle/10356/89882: human-verification wall. Full text read from the NTU download endpoint (S20).
Student and course-project Snake reports surfaced by search (Temple University slides, cis.temple.edu; mcthoma1.github.io; kaleidocli.github.io; scitepress 2024): not opened past their search snippets. They are unreviewed and add no environment definition the published ones lack.
https://github.com/zyunfeii/drl4snakegame, https://github.com/MuGeminorum/Snake-AI, https://github.com/leezhongjun/SnakeAI: personal repositories, not benchmarks; not used.
https://arxiv.org/pdf/2007.10504 (Battlesnake Challenge): multi-agent and stage 7 territory; Battlesnake is represented by the PettingZoo third-party entry (S23).
```
