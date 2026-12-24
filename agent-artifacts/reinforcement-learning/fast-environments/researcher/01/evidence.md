# Evidence: reinforcement-learning/fast-environments (researcher 01)

Gymnasium 1.4.0 is the current release on 2026-12-24 (PyPI, released 2026-10-05). It is the same version vector-environments-and-autoreset pinned, along with NumPy 2.5.5, which is also still current. The 1.4.0 source supports the commission's mechanism. `SyncVectorEnv.step` is a Python `for` loop that calls each copy's `step` (through that copy's wrapper chain) and adds Python bookkeeping for each copy. `AsyncVectorEnv` does a pickled pipe `send` and a pipe `recv` for every copy on every call, and shared memory carries only the observations. Both default to next-step autoreset. Gymnasium's own paper (Towers et al., NeurIPS Datasets and Benchmarks 2025) says its natively vectorized NumPy CartPole is "an order of magnitude" faster than SyncVectorEnv or AsyncVectorEnv. Its Figure 3 shows that AsyncVectorEnv beats SyncVectorEnv on LunarLander on an M3 MacBook Pro (about 1.9× at its peak) and is about 3× slower on Google Colab. EnvPool (Weng et al., NeurIPS 2022) gives laptop throughput for a Python for-loop, Python subprocesses and a C++ thread pool. Its single-environment table bounds the angle: on Atari, MuJoCo and dm_control, removing the Python call path speeds a step by only 1.27× to 2.07×. So "mostly per-call overhead" holds for light dynamics like CartPole's and fails for heavy simulators. The evidence is thin in three places. Gymnasium has no documentation page on writing a `VectorEnv` subclass, so the requirements below are assembled from a docstring, `make_vec`, release notes, a blog post and the `CartPoleVectorEnv` source. No published source gives a fixed-plus-per-copy decomposition on a laptop CPU, so the page's own measurement is the only evidence for the cost model. Gymnasium's two magnitude claims for native CartPole disagree with each other ("order of magnitude" in the paper, "thousands of times" in the v1.0.0 release notes), and neither gives hardware or N. The throwaway checks below found two traps the writer must handle. A batched NumPy environment is 5-7× slower than a scalar Python step at N = 1. Gymnasium's own `CartPoleVectorEnv` does not reproduce `SyncVectorEnv` trajectories after a reset, because it draws every copy's reset from one generator.

## What earlier lessons established (nb history)

- vector-environments-and-autoreset (2026-12-10) taught `SyncVectorEnv` (one process, copies stepped one after another), batched vs `single_*` spaces, `reset(seed=s)` seeding copy i with s + i, info dicts with `_key` masks, `AsyncVectorEnv` with one process per copy, pipes and shared-memory observations ("pays off only when stepping a copy takes longer than that exchange"), the three autoreset modes with next-step as the default, reset rows, and `gym.make_vec` with `vector_kwargs`. Its listings pin `gymnasium==1.4.0` and `numpy==2.5.5`. Its running example is the hallway (`hallway.py`, `make(cap=20)`). It cites the 1.4.0 source files `sync_vector_env.py`, `vector_env.py`, `async_vector_env.py`, `registration.py`, and Mark Towers' Vector Autoreset Mode post. The new lesson should link it for all of that rather than re-explain it.
- The course's PPO (ppo-clipped-objective, ppo-implementation-details, recurrent-policies) builds its environment as `SyncVectorEnv([lambda: gym.make("CartPole-v1")])` with one copy, and pins `torch==2.15.0`. A training result that uses PPO as a consumer of steps would reuse this agent.

## Sources

### S1. Gymnasium 1.4.0 release (version currency)

```text
URL:         https://pypi.org/project/gymnasium/1.4.0/
             (release notes: https://gymnasium.farama.org/v1.4.0/gymnasium_release_notes/ , section "v1.4.0")
Kind:        primary. The Farama Foundation publishes the package and its release notes.
Establishes: 1.4.0 is the latest Gymnasium release on 2026-12-24 (PyPI JSON lists 1.4.0 as the latest version,
             uploaded 2026-10-05; 1.3.0 was 2026-04-22). The 1.4.0 notes say: "Added max_concurrency to
             AsyncVectorEnv to cap how many sub-environments run reset / step at once, reducing CPU
             oversubscription when the number of environments exceeds the number of cores." Four vector bug
             fixes, none of which changes how a step is executed.
Paraphrase:  The current release is 1.4.0. Its only vector-execution change is an optional semaphore on
             AsyncVectorEnv.
Locators:    PyPI release page; release notes, v1.4.0, "New Features" and "Bug Fixes > VectorEnv".
```

NumPy: PyPI lists 2.5.5 as the latest version on 2026-12-24.

### S2. Gymnasium 1.4.0 `gymnasium/vector/sync_vector_env.py`

```text
URL:         https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/vector/sync_vector_env.py
             Rendered docs: https://gymnasium.farama.org/v1.4.0/api/vector/sync_vector_env/
Kind:        primary. This is the library's own implementation.
Establishes: Firsthand, what a SyncVectorEnv step executes.
Paraphrase:  The constructor defaults are copy=True and autoreset_mode=AutoresetMode.NEXT_STEP, and the
             constructor writes the mode into metadata["autoreset_mode"]. step() turns the batched action
             into a Python iterator (iterate(self.action_space, actions)). It then runs one Python for-loop
             over the copies. Inside the loop it branches on the autoreset mode, calls self.envs[i].step(action)
             (or self.envs[i].reset() on a next-step reset row, which sets reward 0 and both flags False) and
             writes reward and flags into preallocated arrays one element at a time. Each copy's info goes
             through self._add_info. After the loop, concatenate() stacks the per-copy observations into a
             preallocated array and computes _autoreset_envs = terminated | truncated. The return value is
             deepcopy(observations) (when copy=True) and np.copy of the reward and flag arrays. SAME_STEP
             resets inside the same iteration and stores final_obs and final_info. DISABLED asserts the copy
             is not awaiting a reset, and reset(options={"reset_mask": mask}) resets only the masked copies.
             Nothing crosses a process boundary.
Locators:    __init__ signature lines 79-85 (defaults at 82, 84); metadata line 119; reset with reset_mask
             lines 220-252; step lines 275-355 (iterate 289, loop 292-338, NEXT_STEP branch 293-307,
             DISABLED 308-317, SAME_STEP 318-334, concatenate 341-346, autoreset flags 347, deepcopy 350).
Quote:       module docstring: "Implementation of a synchronous (for loop) vectorization method of any environment."
```

I read this source at tag v1.4.0 through raw.githubusercontent.com and checked that it is byte-identical to `gymnasium/vector/sync_vector_env.py` in the PyPI wheel `gymnasium-1.4.0-py3-none-any.whl`. The github.com blob URL returned 403 through this session's proxy, which means the page is gated here, not missing. It is the document's own address, and vector-environments-and-autoreset cited the same file.

Each copy built by `gym.make` / `gym.make_vec` carries a wrapper chain on top of the environment: `PassiveEnvChecker` (runs its checks on the first step only), `OrderEnforcing` and `TimeLimit` (registration.py lines 802-816 in 1.4.0). Every copy's step passes through each of these Python methods.

### S3. Gymnasium 1.4.0 `gymnasium/vector/async_vector_env.py`

```text
URL:         https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/vector/async_vector_env.py
             Rendered docs: https://gymnasium.farama.org/v1.4.0/api/vector/async_vector_env/
Kind:        primary. This is the library's own implementation.
Establishes: Firsthand, what crosses the process boundary on every AsyncVectorEnv step, and the defaults.
Paraphrase:  The constructor defaults are shared_memory=True, copy=True, autoreset_mode=NEXT_STEP and
             max_concurrency=None (new in 1.4.0). It starts one multiprocessing.Process per copy, each with
             its own Pipe. step() = step_async + step_wait. step_async iterates the batched action in Python
             and calls pipe.send(("step", action)) once per copy, and each send pickles a tuple. The worker
             (_async_worker) loops on pipe.recv(), steps its environment (applying the autoreset mode inside
             the worker) and, with shared memory on, writes the observation into the shared buffer and sends
             (None, reward, terminated, truncated, info) back through the pipe. With shared memory off, the
             observation goes through the pipe as well. step_wait calls pipe.recv() once per copy in a
             Python loop, collects rewards and flags in Python lists, runs _add_info per copy, concatenates
             the observations only when shared memory is off, and returns deepcopy(self.observations) when
             copy=True plus np.array(...) of the rewards and flags. Shared memory therefore carries only
             observations. Actions, rewards, flags and infos are pickled through pipes on every call. The
             constructor's docstring says shared memory "can improve the efficiency if the observations are
             large (e.g. images)".
Locators:    __init__ signature lines 124-140 (shared_memory 127, autoreset_mode 138, max_concurrency 139);
             process start loop lines 288-311; step_async 482-505 (per-copy send loop 502-504); step_wait
             507-571 (per-copy recv loop 544-552, concatenate only if not shared_memory 557, deepcopy 566);
             _async_worker 823-976 (step command 866-922, write_to_shared_memory 911, pipe.send 921).
Quote:       class docstring: "It uses ``multiprocessing`` processes, and pipes for communication."
```

I confirmed this file byte-identical to the 1.4.0 wheel. The blob URL is gated through this session's proxy, as for S2.

### S4. Gymnasium 1.4.0 `gymnasium/vector/vector_env.py` and the Vectorize API page

```text
URL:         https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/vector/vector_env.py
             Rendered: https://gymnasium.farama.org/v1.4.0/api/vector/
Kind:        primary. This is the base class and its documentation, written by the maintainers.
Establishes: The AutoresetMode enum and its default; the contract a VectorEnv subclass must meet; the
             _add_info bookkeeping that both built-in vectorizers run per copy per call.
Paraphrase:  AutoresetMode has NEXT_STEP = "NextStep", SAME_STEP = "SameStep" and DISABLED = "Disabled". The
             class docstring says: "By default, Gymnasium's implementation uses `next-step` autoreset ...
             The mode used by vector environment should be available in `metadata["autoreset_mode"]`. Warning,
             some vector implementations or training algorithms will only support particular autoreset
             modes." Rewards, terminations and truncations are NumPy arrays of shape (num_envs,).
             Observations and actions are batched according to their space. info is a dict of per-copy
             arrays. A subclass carries num_envs, observation_space and action_space (batched),
             single_observation_space and single_action_space, metadata and render_mode, and implements step,
             reset, render and close (close_extras for cleanup). The base reset(seed=...) seeds one generator,
             self._np_random, via seeding.np_random(seed). The same docstring claims: "Vector environments can
             provide a linear speed-up in the steps taken per second through sampling multiple
             sub-environments at the same time."
Locators:    AutoresetMode lines 41-46; class docstring lines 50-127 (default mode at 66-70); base reset
             lines 144-172 (seeding at 172); _add_info lines 284-345.
```

### S5. Gymnasium 1.4.0 `gymnasium/envs/registration.py` (`make_vec`, `register`)

```text
URL:         https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/envs/registration.py
             Rendered: https://gymnasium.farama.org/v1.4.0/api/registry/
Kind:        primary. This is the library's implementation and docstrings.
Establishes: How a natively vectorized environment is registered and created, and the default
             vectorization chosen by make_vec.
Paraphrase:  register(...) accepts vector_entry_point, and at least one of entry_point and
             vector_entry_point must be given. make_vec's vectorization_mode defaults to None, which means:
             use the spec's vector_entry_point if one exists, otherwise SyncVectorEnv. Valid modes are
             "async", "sync" and "vector_entry_point". In vector_entry_point mode, make_vec rejects
             vector_kwargs, wrappers and additional_wrappers. It passes the spec's max_episode_steps as a
             max_episode_steps keyword (when the caller has not set it) and calls
             env_creator(num_envs=num_envs, **kwargs). CartPole-v0 and CartPole-v1 register
             vector_entry_point="gymnasium.envs.classic_control.cartpole:CartPoleVectorEnv". So
             gym.make_vec("CartPole-v1", num_envs=N) with no mode returns the NumPy CartPoleVectorEnv, not a
             SyncVectorEnv. The researcher check below confirmed this: type(make_vec("CartPole-v1",
             num_envs=2)) is CartPoleVectorEnv.
Locators:    register's vector_entry_point parameter line 572, docstring 592, check 598-600; make_vec lines 835-975 (mode docstring
             851-853, default resolution 889-893, vector_entry_point branch 935-965); make's wrappers lines
             802-816; CartPole registration in gymnasium/envs/__init__.py lines 18-32.
```

I read this from the 1.4.0 wheel.

### S6. Gymnasium 1.4.0 `gymnasium/envs/classic_control/cartpole.py`, `CartPoleVectorEnv`

```text
URL:         https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/envs/classic_control/cartpole.py
Kind:        primary. This is the library's only built-in NumPy-vectorized environment (the release notes for
             v1.0.0 call Cartpole "the only environment with a vector entry point built into Gymnasium").
Establishes: A worked example of what a native VectorEnv subclass does.
Paraphrase:  It subclasses VectorEnv. metadata = {"render_modes": ["rgb_array"], "render_fps": 50,
             "autoreset_mode": AutoresetMode.NEXT_STEP}. __init__(num_envs, max_episode_steps=500, ...) sets
             single_action_space = Discrete(2) and action_space = batch_space(single_action_space, num_envs),
             and the same for the observation Box. State is one (4, num_envs) float64 array. step() asserts
             action_space.contains(action), computes the Euler update for all copies with NumPy ufuncs,
             builds terminated from the thresholds and truncated = steps >= max_episode_steps, and then does
             next-step autoreset with a boolean mask, prev_done. Copies that ended on the previous call get
             fresh uniform states from self.np_random, steps 0, reward 0 and both flags False. prev_done is
             then set to terminated | truncated. It returns state.T as float32, plus rewards, flags and an
             empty info dict. reset() calls the base reset (one generator for all copies) and draws a
             (4, num_envs) uniform array. It implements no SAME_STEP or DISABLED mode, and it handles no
             reset_mask.
Locators:    class starts line 356 (metadata 359-363; spaces 412-415; step 424-494, autoreset block 483-492;
             reset 496-512, seeding 502, draw 507-509; render 516; close 609).
```

I read this from the 1.4.0 wheel. The researcher check below found that it does not reproduce `SyncVectorEnv` trajectories across resets.

### S7. Gymnasium release notes, v1.0.0 "Vector Environments"

```text
URL:         https://gymnasium.farama.org/v1.4.0/gymnasium_release_notes/  (section "v1.0.0", released 2024-10-08)
Kind:        primary. These are the maintainers' notes on their own release.
Establishes: That 1.0 split VectorEnv from Env so that users can write custom vector environments; the
             make_vec vector_entry_point default; a speed claim for CartPoleVectorEnv.
Paraphrase:  VectorEnv no longer inherits from Env. step_async and step_wait (and the reset and call
             equivalents) were removed from the base class, which "allows users to write their own custom
             vector environments". The notes say the example vector CartPole "runs thousands of times faster
             written solely with NumPy than using Gymnasium's Sync vector environment". make_vec uses a vector
             entry point first when one exists; otherwise it uses Sync, where Gym and earlier Gymnasium
             defaulted to async.
Locators:    v1.0.0 > "Vector Environments", paragraphs 1-3.
Quote:       "v1.0.0 includes an example vector cartpole environment that runs thousands of times faster written solely with NumPy than using Gymnasium's Sync vector environment."
```

The notes give no hardware, N or measurement for that claim. See Contradictions.

### S8. Mark Towers, "Deep Dive: Autoreset Modes in Gymnasium v1.1 Vector Environments" (Farama blog, 20 February 2025)

```text
URL:         https://farama.org/Vector-Autoreset-Mode
Kind:        primary. Written by a Gymnasium maintainer about the library's own API. The 1.4.0 source links it
             from the autoreset_mode docstrings.
Establishes: Mode semantics, the default, and the obligation that a vector environment states its mode.
Paraphrase:  SyncVectorEnv and AsyncVectorEnv support all three modes through autoreset_mode, and next-step is
             the make_vec default. "Vector environments should specify VectorEnv.metadata["autoreset_mode"],
             and developers should document which autoreset modes their projects support." Disabled mode
             resets through env.reset(options={"reset_mask": ...}) and "can be slower in some cases due to
             running additional functions". Code cannot convert between modes, and training code must be
             written for one mode.
Locators:    Summary paragraphs 1-2; "Disabled Mode"; "Which mode should I use?"; "Conclusion".
```

vector-environments-and-autoreset already cites this post. Here it is needed only for the metadata obligation.

### S9. Towers et al., "Gymnasium: A Standardized Interface for Reinforcement Learning Environments" (arXiv 2407.17032v4, 2 Nov 2025; accepted at NeurIPS Datasets and Benchmarks 2025)

```text
URL:         https://arxiv.org/abs/2407.17032  (HTML v4: https://arxiv.org/html/2407.17032v4)
Kind:        primary for the maintainers' own measurements of their vectorizers (Fig. 3) and their claim about
             CartPoleVectorEnv. Authors include Mark Towers (University of Southampton & Farama Foundation),
             Ariel Kwiatkowski (Meta AI, FAIR & Farama Foundation) and Jordan Terry (Farama Foundation).
             The arXiv listing title reads "A Standard Interface"; the v4 HTML reads "A Standardized
             Interface".
Establishes: (a) SyncVectorEnv iterates over sub-environments, AsyncVectorEnv runs each in a subprocess "at
             the cost of greater memory requirements", and which one is faster "depends on many factors,
             notably the complexity of the environment itself and the hardware used". (b) Figure 3 measures
             LunarLander (Box2D) steps per second for both vectorizers against the number of environments, on
             an M3 MacBook Pro with 128 GB RAM and on Google Colab, using 10,000 total environment steps.
             Async beats Sync on the MacBook. On Colab "the subprocess overhead remains significant and
             significantly degrades Async performance." (c) Native CartPole "increases the steps per second
             by an order of magnitude faster computation compared to both SyncVectorEnv or AsyncVectorEnv",
             with no hardware, N or numbers given, and "this requires the environment to be custom-written
             and isn't normally compatible with more complex environments." (d) Limitations: "environments
             can be slow to run compared to custom C, C++, or Cython-based environments (Suarez, 2024)."
Paraphrase:  The maintainers measured that the Sync/Async ordering flips with hardware for a Box2D
             environment, and they state without numbers that NumPy-batched CartPole is about 10× faster than
             either.
Locators:    Section 4.3 "Vectorization", paragraphs 2-3 and Figure 3 (a) and (b); Section 5, limitations
             paragraph.
Quote:       "This increases the steps per second by an order of magnitude faster computation compared to both SyncVectorEnv or AsyncVectorEnv and without the memory overhead of separate sub-environment instants or subprocesses, etc."
```

### S10. Weng et al., "EnvPool: A Highly Parallel Reinforcement Learning Environment Execution Engine" (NeurIPS 2022 Datasets and Benchmarks; arXiv 2206.10558v2, 12 Oct 2022)

```text
URL:         https://proceedings.neurips.cc/paper_files/paper/2022/hash/8caaf08e49ddbad6694fae067442ee21-Abstract-Datasets_and_Benchmarks.html
             (arXiv: https://arxiv.org/abs/2206.10558)
Kind:        primary for its own benchmark. The authors (Sea AI Lab, Drexel, Peking University, Snap, NVIDIA,
             NUS, CMU) built EnvPool, so they have a stake in it beating the baselines.
Establishes: Measured throughput, on one laptop, of a single-thread Python for-loop, Python subprocess
             vectorization (shared memory, multiple processes, citing OpenAI Gym), Sample Factory, and
             EnvPool's C++ thread pool (sync and async), on Atari Pong and MuJoCo Ant with random actions,
             each a mean over 50K iterations. Also N = 1 step rates for Python vs EnvPool, and a profile of
             CleanRL's PPO on Breakout with N = 8.
Paraphrase:  On the laptop (12 cores, Intel Core i7-8750H @ 2.20GHz), Table 1 gives the for-loop 4,893 Atari
             FPS and 12,861 MuJoCo FPS, and subprocess 15,863 and 36,586. EnvPool sync gives 37,396 and 66,622,
             and EnvPool async 49,439 and 105,126. "FPS" counts Atari frames with frameskip 4 and MuJoCo
             physics sub-steps with 5 sub-steps per step, so agent steps per second are FPS/4 and FPS/5. The
             paper calls subprocess scaling "extremely poor ... with an almost flat curve" as workers grow.
             Table 2 (N = 1, laptop): Python 4,891 / 12,325 / 6,235 FPS against EnvPool 7,887 / 15,641 / 11,636
             FPS for Pong / Ant / dm_control cheetah run, which is 1.61× / 1.27× / 1.87×. The paper's text
             says "even if we use a single environment in EnvPool, we can get a free ∼2× speedup". The
             workstation is a 32-core AMD Ryzen 9 5950X. The DGX-A100 runs are 256 CPU cores (AMD EPYC 7742,
             8 NUMA nodes); the GPU is not used in pure simulation. The headline figures (1M Atari FPS, 3M
             MuJoCo FPS) come from those 256 cores with NUMA and async.
Locators:    Abstract; Section 1 bullet list; Section 4.1 with Table 1 (p. 7) and Figure 3 (p. 6, panels a and
             d are the laptop); Appendix B (CPU models); Appendix C, Table 2 (p. 15); Section 4.2, Figure 4
             (p. 8).
Quote:       Section 4.1: "The most popular Subprocess implementation has extremely poor scalability with an almost flat curve."
```

Two caveats. The abstract says the laptop speedup is "2.8× that of the Python subprocess", but Table 1 gives 105,126 / 36,586 = 2.87× for MuJoCo and 49,439 / 15,863 = 3.12× for Atari, so 2.8 matches neither column exactly. The baselines are 2022 Gym-era Python vectorizers, not Gymnasium 1.4.0.

Mention-only flags. The DGX-A100 columns and the headline 1M/3M figures are 256-core measurements. The Figure 4 PPO profile includes GPU training and inference time on hardware the paper does not name in that section.

### S11. Joseph Suarez, "PufferLib 2.0: Reinforcement Learning at 1M steps/s" (Reinforcement Learning Journal, RLC 2025) — mention only

```text
URL:         https://rlj.cs.umass.edu/2025/papers/Paper151.html  (PDF: https://rlj.cs.umass.edu/2025/papers/RLJ_RLC_2025_151.pdf)
Kind:        primary for PufferLib's own design and its practical advice. The author builds PufferLib and
             promotes it over Gymnasium's vectorization.
Establishes: The author's advice on fast environments. Benchmarks are on a 24-core i9-14900K desktop with an
             RTX 4090 and a 6-core i7-10750H laptop with an RTX 3070. The training speeds (300k-1.2M steps/s)
             are GPU measurements.
Paraphrase:  Section 3.4 describes per-copy IPC avoided through large shared arrays and busy-waited shared
             flags, several environments per worker stacked into preallocated arrays, and four code paths,
             because "For fast environments, main process overhead has to be optimized to within a few
             microseconds. Even operations like manipulating process IDs in a list can result in noticeable
             performance drops." It calls Gymnasium's shared memory "slower", "requiring multiple small copy
             operations and additional Python logic." Its C environments (Ocean) run ">1M steps/second on a
             single CPU core."
Locators:    Contributions 2-4 on the cover page; Section 1 paragraph 1; Section 3.4 "Vectorization"
             (subsections "Shared memory for data communication", "Four separately optimized code paths").
Quote:       "For fast environments, main process overhead has to be optimized to within a few microseconds."
```

Under the commission this is a one-sentence pointer at most. Of the sources I read, it states the per-call overhead argument most directly, but it comes from a party selling the fix.

### S12. Python documentation, `time.perf_counter`, `time.process_time`, `timeit`

```text
URL:         https://docs.python.org/3/library/time.html#time.perf_counter
             https://docs.python.org/3/library/time.html#time.process_time
             https://docs.python.org/3/library/timeit.html
Kind:        primary. The CPython documentation (3.15.3 docs at time of reading) defines its own clocks.
Establishes: Which clock measures what, for the page's measurement method.
Paraphrase:  perf_counter is the highest-resolution clock for short durations, includes sleep, and is shared
             by all processes. process_time is "the sum of the system and user CPU time of the current
             process" and excludes sleep, so it does not count CPU time in AsyncVectorEnv's worker processes
             or time the main process spends blocked on a pipe. timeit's default timer is perf_counter. On
             repeat(), the docs advise using the minimum rather than mean and standard deviation, because
             higher values "are typically not caused by variability in Python's speed, but by other processes
             interfering with your timing accuracy."
Locators:    time module: perf_counter() and process_time() entries; timeit: repeat() Note, and "Command-Line
             Interface" note on default_timer.
Quote:       timeit repeat() note: "the lowest value gives a lower bound for how fast your machine can run the given code snippet"
```

### S13. Gymnasium 1.4.0 docs, "Speeding Up Training"

```text
URL:         https://gymnasium.farama.org/v1.4.0/introduction/speed_up_env/
Kind:        primary. Maintainers' user guide.
Establishes: Only that Gymnasium points users to SyncVectorEnv and AsyncVectorEnv and make_vec for speed. It
             describes vectorized environments as "multiple instances of the same environment run in parallel
             (on multiple CPUs)". That wording does not fit SyncVectorEnv (S2), which steps the copies
             sequentially in one process.
Paraphrase:  A three-paragraph overview with no numbers and no guidance on native vectorization.
Locators:    Section "Vectorized environments".
```

## Contradictions

1. **Gymnasium's two magnitude claims for native CartPole disagree, and neither has a measurement.** The paper (S9 §4.3) says "an order of magnitude" faster than Sync or Async. The v1.0.0 release notes (S7) say "thousands of times faster" than Sync. Neither states hardware, N or numbers. The researcher check on a 4-vCPU container (C1 below) found `CartPoleVectorEnv` ≈ 9× SyncVectorEnv at N = 64, ≈ 44-46× at N = 512, and ≈ 122-124× at its best N (≈ 26M steps/s against Sync's plateau of ≈ 0.21M). That supports the paper's lower bound and never approaches "thousands". The page should report its own ratio on its own CPU and should not repeat either Gymnasium figure as fact.

2. **The commission's general wording vs heavy simulators.** "An environment's step cost on a CPU is mostly per-call Python overhead" fails for Atari, MuJoCo and dm_control in EnvPool's N = 1 table (S10, Table 2). Moving the whole Python call path into C++ speeds those steps only 1.61×, 1.27× and 1.87× on the laptop. On my arithmetic (1 − 1/speedup), the Python call path is therefore at most about 38%, 21% and 47% of a step there, and the dynamics take the rest. Gymnasium's paper likewise says native vectorization "isn't normally compatible with more complex environments" (S9). The claim holds for light dynamics such as CartPole's (C1: about 0.035 µs of batched NumPy work per copy against a 4-7 µs scalar Python step). The page should state that scope.

3. **AsyncVectorEnv can beat SyncVectorEnv.** In S9 Figure 3 (LunarLander), Async peaks near 92,500 steps/s at N ≈ 100 against Sync's ≈ 49,500 on the M3 MacBook Pro. On Colab, Async peaks near 4,700 at N = 10 against Sync's ≈ 14,400 at N = 20. The commission says Async "pays inter-process communication instead", which is right (S3). The page must not say Async is always slower. Async wins when per-copy work is large and free cores exist, which is the earlier lesson's statement too. I found no source or check in which Async beats a batched NumPy environment. For CartPole, S9 says native is ~10× faster than both, and C1 gives Async a peak of 22-28k steps/s against `CartPoleVectorEnv`'s 25M.

4. **A batched NumPy environment has a larger fixed cost per call than a scalar Python step.** C1: `CartPoleVectorEnv` at N = 1 takes 32.5-33.3 µs per call, against 4.4-6.9 µs for `gym.make("CartPole-v1").step`. Each NumPy ufunc on a tiny array carries dispatch overhead, and step() runs a few dozen of them plus an `action_space.contains` assert. The cost model "fixed + per-copy" still fits (fixed ≈ 33 µs, per copy ≈ 0.033-0.037 µs). But the batched form is slower than SyncVectorEnv at N = 1 (30k vs 74-92k steps/s) and passes it somewhere between N = 1 and N = 8 (228-249k vs 165-167k at N = 8). The page should not say batching pays the old overhead once. It replaces many scalar Python steps with one larger fixed cost.

5. **Throughput falls at very large N.** C1: `CartPoleVectorEnv` peaks at ≈ 24.4-26.0M steps/s for N = 4096-32768 and drops to 17.6-20.8M at N = 262,144. Every NumPy op there allocates and streams multi-megabyte temporaries, so memory traffic, not arithmetic, sets the per-copy cost. A sweep that runs past the peak will show this, and the commission's "until the arithmetic dominates" should be read as "until per-copy work dominates".

6. **Gymnasium's own native CartPole is not trajectory-equivalent to SyncVectorEnv.** C2: with the same seed, `CartPoleVectorEnv.reset(seed=0)` and `SyncVectorEnv(...).reset(seed=0)` return different initial observations. Only element [0, 0] coincides, because the base `VectorEnv.reset` seeds one generator and draws a (4, N) array, while SyncVectorEnv seeds copy i with seed + i (S2 lines 211-214; S4; S6). After forcing identical start states and feeding identical actions, observations match bit-for-bit on every non-reset row and diverge at the first reset row (step 22, copy 0). The commission requires an equivalence check under the same seeds. The writer's batched environment therefore needs one generator per copy, seeded seed + i and drawn in the same order as the scalar environment, or the check will fail at the first reset. `CartPoleVectorEnv` should not be presented as a drop-in model of that property.

7. **"Linear speed-up" and "in parallel (on multiple CPUs)".** The VectorEnv docstring (S4) says vector environments "can provide a linear speed-up", and the Speeding Up Training page (S13) says the copies "run in parallel (on multiple CPUs)". In C1, SyncVectorEnv on CartPole rises from 74-92k steps/s at N = 1 to a plateau of ≈ 0.21M, about 2.3-2.8×. That plateau is no clear gain over a bare `gym.make("CartPole-v1")` loop (146-227k across the two runs), and it runs on one core. The docstring says "can", so it is not false. Neither statement describes SyncVectorEnv.

8. **process_time vs wall clock for AsyncVectorEnv.** S12 implies, and C3 confirms, that `time.process_time()` in the main process leaves out the workers. For 4 CartPole copies × 5,000 calls, Async took 0.964 s of wall time and 0.847 s of main-process CPU time. Rates from process time overstate Async throughput by 14% (23.6k vs 20.8k steps/s). SyncVectorEnv's two clocks agreed to within 0.1%. The gap here is modest, because the main process stays busy pickling. The page's method should use wall clock (perf_counter) for steps per second, and say why.

### SyncVectorEnv overhead: is it something other than Python call cost? (brief item 5)

I found no evidence that it is. Per S2, a SyncVectorEnv step does no IPC and no system calls. All of its work is Python-level: an action iterator, a wrapper chain per copy (S2 note, S5), `_add_info` per copy, a NumPy `concatenate` into a preallocated buffer, a `deepcopy` of the observation array (copy=True) and three `np.copy` calls. The no-op removal check (C1) puts the vector layer's own cost at ≈ 5.3 µs per call plus ≈ 0.58 µs per copy, with a bare no-op `step` at 0.05-0.07 µs. At N = 512, CartPole costs ≈ 4.77 µs per copy, so roughly 88% of each copy's cost is the copy's own Python step and wrappers, and 12% is SyncVectorEnv bookkeeping.

## Checks run for this record (throwaway, not for publication)

These were run to test the angle. The writer's own runs replace them on the page. Machine: cloud container, Intel Xeon Processor @ 2.30GHz, 4 vCPUs, Linux 6.18. Python 3.13.18, NumPy 2.5.5, Gymnasium 1.4.0 (uv inline metadata `gymnasium==1.4.0`, `numpy==2.5.5`). Timer: `time.perf_counter`, after 100-200 warm-up calls, random actions from `np.random.default_rng(0)`, `reset(seed=0)`. Each check was run twice, and ranges are given as run 1-run 2. The single-environment rate moved by 56% between runs, while the vector rates moved by 5% or less. That noise is a reason to repeat and take the minimum time, as S12 says.

**C1. Step rates, CartPole-v1** (steps/s = calls × N / elapsed; µs per `step` call)

| Form | N | steps/s | µs/call |
|---|---|---|---|
| `gym.make("CartPole-v1")` (wrapped), resets included | 1 | 146k-227k | 4.4-6.9 |
| same, `.unwrapped` | 1 | 161k-247k | 4.1-6.2 |
| SyncVectorEnv | 1 / 8 / 64 / 512 | 74-92k / 165-167k / 201-202k / 209-210k | 10.9-13.5 / 47.8-48.5 / 317-319 / 2442-2444 |
| AsyncVectorEnv | 1 / 2 / 4 / 8 / 64 | 9.0-9.9k / 16.6-18.7k / 22.3-22.6k / 22.6-26.5k / 24.5-28.5k | 101-111 / 107-121 / 177-180 / 302-354 / 2247-2617 |
| CartPoleVectorEnv | 1 / 8 / 64 / 512 | 30.0-30.8k / 228-249k / 1.82M / 9.15-9.59M | 32.5-33.3 / 32.2-35.1 / 35.2 / 53.4-55.9 |
| CartPoleVectorEnv | 4096 / 32768 / 262144 | 24.4-24.5M / 25.5-26.0M / 17.6-20.8M | 167-168 / 1260-1283 / 12576-14879 |
| No-op env, bare `step` | 1 | — | 0.053-0.073 |
| No-op env in SyncVectorEnv | 1 / 8 / 64 / 512 | — | 5.9 / 11.0-11.2 / 44-45 / 304 |
| No-op env in AsyncVectorEnv | 1 / 4 / 16 | — | 88-99 / 142-163 / 535-609 |

The no-op env has `Box(-1, 1, (4,), float32)` observations and `Discrete(2)` actions, and its `step` returns a preallocated zero observation, 0.0, False, False, {}. It is a removal test of the vector layer.

**C2. Equivalence of CartPoleVectorEnv and SyncVectorEnv** (script as run):

```python
import numpy as np, gymnasium as gym
from gymnasium.envs.classic_control.cartpole import CartPoleVectorEnv
from gymnasium.vector import SyncVectorEnv
N = 4
s = SyncVectorEnv([lambda: gym.make("CartPole-v1") for _ in range(N)])
v = CartPoleVectorEnv(num_envs=N)
s.reset(seed=0); v.reset(seed=0)            # initial obs differ except element [0, 0]
v.state = np.stack([e.unwrapped.state for e in s.envs]).T.astype(np.float64)  # force equal start
rng = np.random.default_rng(1); prev_done = np.zeros(N, bool); maxdiff = 0.0
for t in range(300):
    a = rng.integers(0, 2, size=N)
    o1, *_r1 = s.step(a); o2, *_r2 = v.step(a)
    live = ~prev_done
    maxdiff = max(maxdiff, np.abs(o1[live] - o2[live]).max() if live.any() else 0)
    if not np.allclose(o1, o2):
        print("step", t, "differing:", np.where(~np.isclose(o1, o2).all(1))[0],
              "reset rows:", np.where(prev_done)[0]); break
    prev_done = _r1[1] | _r1[2]
print("max diff on non-reset rows:", maxdiff)
# printed: step 22 differing: [0] reset rows: [0] / max diff on non-reset rows: 0.0
```

**C3. Clocks.** 4 CartPole copies, 5,000 timed calls each. SyncVectorEnv: wall 0.139 s, main-process CPU 0.139 s. AsyncVectorEnv: wall 0.964 s, main-process CPU 0.847 s.

## Numbers

```text
Figure: Gymnasium 1.4.0, released 2026-10-05; latest on PyPI on 2026-12-24
Owner:  S1 (PyPI)
Scope:  release metadata

Figure: default autoreset_mode = AutoresetMode.NEXT_STEP for SyncVectorEnv and AsyncVectorEnv; AsyncVectorEnv shared_memory=True, copy=True by default
Owner:  S2 line 84; S3 lines 127, 128, 138
Scope:  Gymnasium 1.4.0 constructors

Figure: Laptop (12-core i7-8750H) Atari Pong FPS (frameskip 4): for-loop 4,893; subprocess 15,863; Sample Factory 28,216; EnvPool sync 37,396; EnvPool async 49,439
Owner:  S10 Table 1
Scope:  random actions, mean of 50K iterations, best config per method; agent steps/s = FPS/4

Figure: Laptop MuJoCo Ant FPS (5 sub-steps): for-loop 12,861; subprocess 36,586; Sample Factory 62,510; EnvPool sync 66,622; EnvPool async 105,126
Owner:  S10 Table 1
Scope:  as above; agent steps/s = FPS/5

Figure: N = 1, laptop, Python vs EnvPool FPS: Pong 4,891 vs 7,887 (1.61×); Ant 12,325 vs 15,641 (1.27×); dm_control cheetah run 6,235 vs 11,636 (1.87×)
Owner:  S10 Appendix C, Table 2
Scope:  single environment; workstation and DGX rows give 1.32×-2.07×

Figure: DGX-A100 (256 CPU cores) EnvPool numa+async 1,069,922 Atari FPS; 3,134,287 MuJoCo FPS; subprocess 71,943 / 163,656
Owner:  S10 Table 1
Scope:  many-core; mention only

Figure: LunarLander steps/s, M3 MacBook Pro 128 GB (read from plot, ±~1k): Sync N=1 ≈36k, N=10 ≈47k, N=20-100 ≈49-50k, N=1000 ≈47k; Async N=1 ≈15.5k, N=10 ≈57k, N=20 ≈74k, N=50 ≈87k, N=100 ≈92.5k, N=150 ≈92k, N=200 ≈84k, N=350-1000 ≈70.5-71k
Owner:  S9 Figure 3(a)
Scope:  10,000 total environment steps per point; Gymnasium version not stated

Figure: LunarLander steps/s, Google Colab (read from plot, ±~200): Sync N=1 ≈7.3k, N=10 ≈13.3k, N=20 ≈14.4k, N=50 ≈14.0k, N=100 ≈13.6k; Async N=1 ≈2.4k, N=10 ≈4.7k, N=20 ≈4.2k, N=50 ≈3.8k, N=100 ≈3.8k
Owner:  S9 Figure 3(b)
Scope:  as above

Figure: native CartPole "an order of magnitude" faster than Sync or Async (no numbers)
Owner:  S9 §4.3
Scope:  unstated hardware and N

Figure: native CartPole "thousands of times faster" than Sync (no numbers)
Owner:  S7
Scope:  unstated hardware and N

Figure: "main process overhead has to be optimized to within a few microseconds" for fast environments
Owner:  S11 §3.4
Scope:  qualitative; PufferLib's design target; mention only
```

The researcher-check figures (C1-C3) are excluded from this list on purpose. They come from a container, not a laptop, and are not citable.

## Limits

- Gymnasium has no documentation page or tutorial on writing a natively vectorized `VectorEnv` subclass. I checked the 1.4.0 Vectorize API page, Create a Custom Environment, Speeding Up Training, the tutorials index and the release notes. The requirements (batched and single spaces via `batch_space`, arrays of shape (num_envs,), info dict of arrays with `_key` masks, `metadata["autoreset_mode"]`, `vector_entry_point` registration, `make_vec` passing `num_envs` and `max_episode_steps`) are assembled from S4, S5, S6, S7 and S8. The page can cite the docstring and `CartPoleVectorEnv` but not a guide.
- No published source decomposes step time into fixed per-call cost plus per-copy work for a NumPy-batched environment on a laptop CPU. S9 and S7 give unmeasured magnitudes, and S10 measures C++ engines against Python. The page's measured decomposition is the only evidence for the cost model.
- No source measures where SyncVectorEnv's time goes inside a step. The split in Contradictions comes from reading S2 and from check C1, not from a citable measurement.
- S9 Figure 3 has no data table, so the values above were read from the plot and are approximate. It does not give the Gymnasium version, the core count or the run count.
- S10's laptop is a 2018 CPU, its "Subprocess" baseline is the 2022 Gym-era vectorizer, and Table 1 does not state num_envs per cell.
- I could not open the github.com blob URLs for S2-S6 from this session (proxy 403). I read the same files at tag v1.4.0 via raw.githubusercontent.com and from the PyPI 1.4.0 wheel, and three vector files were byte-identical across the two. Line numbers refer to the 1.4.0 files.
- PufferLib's current docs on environment speed: the official docs site did not surface in search, only third-party mirrors, which I did not use. S11, the peer-reviewed 2025 paper, is the pointer.

## Go deeper (brief item 4)

1. EnvPool (S10), Section 4.1 with Table 1 and Appendix C Table 2. Read it for the closest published removal of the Python call path on real simulators (N = 1: 1.27-2.07×) and for one laptop's for-loop, subprocess and thread-pool numbers side by side. That is where the per-call-overhead argument stops applying.
2. Gymnasium paper (S9), Section 4.3 and Figure 3. Read it for the maintainers' own measurement of SyncVectorEnv against AsyncVectorEnv flipping between an M3 MacBook Pro and Colab, and their description of the NumPy CartPole as the custom-vectorization path.
   Alternative: Gymnasium 1.4.0 `cartpole.py`, `CartPoleVectorEnv` (lines 356-512 for spaces, step and reset), the shortest complete NumPy vector environment with next-step autoreset done by mask. Note that it uses one generator for all copies (Contradiction 6).

Mention-only pointers: PufferLib 2.0 (S11) §3.4 for practical advice. For JAX environments, Gymnasium's own `phys2d/CartPole-v0` with `FunctionalJaxVectorEnv` (S9 §4.1), or gymnax as already cited in vector-environments-and-autoreset.

## Source assets

```text
Asset: S9 Figure 3, panels (a) "executed on a MacBook Pro" and (b) "executed on Google Colab":
       https://arxiv.org/html/2407.17032v4/figures/macbook.png and .../figures/colab.png
Shows: Sync and Async steps per second against number of environments on two machines; the ordering flips.
Crop:  Keep both panels with their axes, legends and differing y-scales, and keep the caption's hardware
       and "10,000 total environment steps". Do not crop to one panel, which would show only one ordering.

Asset: S10 Table 1 (p. 7) and Appendix C Table 2 (p. 15)
Shows: For-loop vs subprocess vs C++ thread pool on one laptop; N = 1 Python vs C++ step rates.
Crop:  Retype the laptop columns rather than capturing the image. Keep the FPS definition (frameskip 4,
       5 sub-steps) with any number used. Leave the DGX-A100 columns out or mark them as 256-core.

Asset: S10 Figure 4 (p. 8), profile of CleanRL's PPO on Breakout, N = 8
Shows: Share of a PPO iteration spent in env.step under for-loop, subprocess and EnvPool.
Crop:  Includes GPU training time on unnamed hardware, so it is mention-only. Not recommended.

Asset: S2 SyncVectorEnv.step, lines 289-355, and S3 step_async/step_wait loops (lines 502-504, 544-552)
Shows: The Python loop over copies, and the per-copy pipe send/recv, in the library's own code.
Crop:  An excerpt must keep the loop header and the per-copy call. Cite tag v1.4.0 and the line numbers.

S1, S4-S8, S11-S13: None found.
```

## Discarded

```text
https://arxiv.org/abs/2406.12905 (PufferLib, arXiv v1, June 2024): superseded by the 2025 RLJ version (S11), which repeats the same Section 3.3/3.4 text; its Gymnasium comparison predates Gymnasium 1.x.
https://arxiv.org/html/2407.17032v3: older revision of S9; v4 (2 Nov 2025) is current.
https://gymnasium.farama.org/introduction/create_custom_env/ (1.4.0 source docs/introduction/create_custom_env.md): its only vector content is make_vec returning SyncVectorEnv for a registered GridWorld; nothing on native vectorization.
https://gymnasium.farama.org/tutorials/gymnasium_basics/vector_envs_tutorial/: 404 at this path; an A2C training tutorial, outside the commission.
```
