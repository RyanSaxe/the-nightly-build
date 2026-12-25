# Evidence record: reinforcement-learning/prioritized-level-replay (researcher 01)

The PLR paper (arXiv 2010.03934v4, the ICML 2021 camera-ready) supports every definition the
lesson needs: the GAE-magnitude score (Eq. 2), rank prioritization with temperature β (Eq. 3), the
staleness distribution (Eq. 4), the mixture with coefficient ρ (Eq. 1), the replay decision P_D
(Section 3, Algorithm 2), the defaults (rank, β = 0.1, ρ = 0.1 on Procgen and ρ = 0.3 on
MiniGrid, Appendix A Table 3) and the Procgen headline (Table 2). The paper's own ablation also
supports the staleness argument: on Procgen, ρ = 0 (scores only) and ρ = 1 (staleness only) both
did worse than uniform sampling (Section 5.1, Appendix B.1, Figures 3 and 16). The record is thin
in three places. First, the paper never reports steps-to-threshold numbers, so the commission's
"reaches a given held-out return in fewer steps" has only the paper's significance stars and
learning curves behind it. Second, "levels at the edge of the agent's ability" is the paper's
Value Correction Hypothesis, supported by MiniGrid curriculum plots and not by a measurement of
ability. A 2024 analysis in a different environment found the L1 score only weakly related to
success rate. Third, the commission's removal test does not work as stated. With rank
prioritization, replacing the score by a constant does not give uniform sampling, because the
reference code breaks ties by index and so still ranks the levels 1 to N. A derivation from Eq. 3
shows why that matters: at β = 0.1 the top-ranked level holds 99.9% of P_S, so the paper's
defaults are close to greedy, and with ρ = 0.1 the top-scored level gets about 90% of replay
draws.
Stable-Baselines3 2.9.2 and Gymnasium 1.4.0 (latest as of December 2026) were installed and probed.
Their reset and rollout-buffer behavior is recorded below.

## Sources

### S1. The PLR paper

```text
URL:         https://arxiv.org/abs/2010.03934 (v4, 12 Jun 2021; PDF https://arxiv.org/pdf/2010.03934v4).
             Proceedings page: https://proceedings.mlr.press/v139/jiang21b.html
Kind:        primary. The authors define the method and report their own experiments.
Establishes: firsthand: all definitions, defaults, ablations and benchmark results below.
             It repeats nothing from elsewhere that the lesson uses.
Paraphrase:  see the itemized definitions below.
Locators:    PDF v4 pages given per item. Equation, algorithm, section and table numbers
             are the paper's own and match the arXiv LaTeX source (core/3_methods.tex,
             core/appendix.tex).
```

Authors and affiliations as the PDF states them (page 1 footnote): Minqi Jiang, Edward
Grefenstette and Tim Rocktäschel, each listed with Facebook AI Research, London, and University
College London. Venue: "Proceedings of the 38th International Conference on Machine Learning,
PMLR 139, 2021." Title: "Prioritized Level Replay." Submission history: v1 8 Oct 2020, v4 12 Jun 2021.

Definitions (all Section 3 unless stated):

- **Level, replay, direct level sampling** (Section 2, p. 2). A level is the environment
  instance a generator returns for an identifier such as a seed. "Replaying" level l means
  sampling a new trajectory from the latest policy on l. Training on Λ_train with
  P_train(l | Λ_train), usually uniform, is "direct level sampling".
- **Mixture, Eq. 1** (p. 3): P_replay = (1 − ρ)·P_S + ρ·P_C, with "the staleness coefficient
  ρ ∈ [0, 1]" a hyperparameter. P_replay is over the visited levels Λ_seen only.
- **Replay decision P_D** (Section 3 text and Algorithm 2, p. 3). At the start of every training
  episode PLR samples d ∼ P_D(d), "a Bernoulli (or similar) distribution". If d = 0 and unseen
  levels remain, it samples a new level from P_new, which is uniform over the remaining unseen
  levels when the training set is finite. Otherwise it samples from P_replay. A new level enters
  with S_i = 0 and C_i = 0. Quote (p. 3): "In our experiments based on a finite number of
  training levels, we opt to naturally anneal P_D(d = 1) as |Λ_seen|/|Λ_train|, so replay occurs
  more often as more training levels are visited."
- **Algorithm 2** (p. 3), per episode: c ← c + 1; draw d; pick a new or replay level; sample τ on
  it; then "Update score S_i ← score(τ, π) and timestamp C_i ← c". The score is replaced, not
  averaged with the old one. Algorithm 1 (p. 3) wraps this in a generic policy-gradient loop.
- **Score, Eq. 2** (p. 4): S_i = score(τ, π) = (1/T) Σ_{t=0}^{T} | Σ_{k=t}^{T} (γλ)^{k−t} δ_k |,
  with δ_t = r_t + γV(s_{t+1}) − V(s_t). This is the average absolute GAE over the latest episode
  on the level. The paper says the absolute value is used because "we assume the learning
  potential grows with the magnitude of the TD-error irrespective of its sign. This also avoids
  opposite signed errors canceling out." Under PPO with GAE value targets, |GAE_t| equals the L1
  value loss |V̂_t − V_t|, and "Unless otherwise indicated, PLR refers to the instantiation of our
  algorithm with L1 value loss as the scoring function" (p. 4). Appendix A.1 (p. 12): γ and λ in
  the score equal the values PPO's GAE uses. (Eq. 2 sums T + 1 terms and divides by T; the code
  takes a plain mean over the episode's steps.)
- **Value Correction Hypothesis** (p. 4), stated for sparse-reward settings. Quote: "on threshold
  levels (i.e. those at the limit of the agent's current abilities) the agent will see
  non-stationary returns (or value targets)—and therefore incur relatively high value
  errors—until it learns to solve them consistently. In contrast, levels beyond the agent's
  current abilities tend to result in stationary value targets signaling failure and therefore
  low value errors". The paper calls this a hypothesis and tests it in Section 5.2.
- **Requirement on any score** (p. 4): "candidate scoring functions should asymptotically
  decrease with frequency of level visitation to avoid mode collapse of P_replay to a limited set
  of levels and possible overfitting."
- **Score-prioritized distribution, Eq. 3** (p. 4): P_S(l_i | Λ_seen, S) = h(S_i)^{1/β} /
  Σ_j h(S_j)^{1/β}, with temperature β. Rank prioritization: h(S_i) = 1/rank(S_i), "where
  rank(S_i) is the rank of level score S_i among all scores sorted in descending order." The
  paper does not say how ties are ranked. The authors also tried proportional (h(S_i) = S_i) and
  greedy prioritization (probability 1 on the top score), "both of which tend to perform worse."
- **Staleness, Eq. 4** (Section 3.2, p. 4): P_C(l_i | Λ_seen, C, c) = (c − C_i) / Σ_{C_j ∈ C}
  (c − C_j), where c is the count of episodes sampled so far and C_i is the episode count when
  l_i was last sampled. Motivation, quote: "As the scores used to parameterize P_S are a function
  of the state of the policy at the time the associated level was last played, they come to
  reflect a gradually more off-policy measure the longer they remain without an update through
  replay." Closing line of Section 3.2: "a level has a greater chance of being sampled when its
  score is high or it has not been sampled for a long time."
- **Alternative scores, Table 1** (p. 5): policy entropy, policy min-margin, policy
  least-confidence, 1-step TD error, signed GAE, and GAE magnitude (L1 value loss). Section 5.1
  (p. 6): the alternatives "perform inconsistently across games" (BigFish improves, Ninja does
  not; Figure 3 top).
- **T-step rollouts** (Appendix C, Algorithms 3 and 4, pp. 25–26). With fixed-length rollouts,
  episodes cross rollout boundaries. The algorithms store partial-episode scores with their step
  counts in a buffer S̃ and stitch them into full-episode scores.
- **Unbounded level sets** (Appendix B.3, p. 15). PLR keeps a buffer of the top M levels and
  replaces l_min = argmin_l P_replay(l) when a new level scores higher.

Experimental setup and results:

- **Setup** (Section 4, p. 5; Appendix A.1, p. 12; Appendix A.2, p. 13). Procgen easy: 16 games, 200 training levels,
  25M steps, PPO with GAE, ResNet policy from Cobbe et al., 10 runs per method, final policy
  evaluated on 100 unseen test levels. Significance: Welch t-test at p = 0.05. MiniGrid: 3-layer
  CNN, 4,000 / 3,000 / 6,000 training levels for MultiRoom-N4-Random /
  ObstructedMazeGamut-Easy / -Medium (about 1,000 per difficulty setting), full grid observed.
- **Hyperparameter search** (Appendix A.1, p. 12): coarse grid over β ∈ {0.1, 0.5, 1.0, 1.4, 2.0}
  and ρ ∈ {0.1, 0.3, 1.0}, 4 trials across all 16 games, chosen by mean unnormalized test return.
  Quote: "We found PLR offered the most pronounced gains at β = 0.1 and ρ = 0.1 on Procgen, but
  these benefits also held for higher values (β = 0.5 and ρ = 0.3), though to a lesser degree."
  MiniGrid (Appendix A.2, p. 13): rank, β = 0.1, ρ = 0.3, chosen on MultiRoom and used for all
  MiniGrid runs.
- **Defaults, Table 3** (Appendix A, p. 13). PLR: prioritization rank / rank, β 0.1 / 0.1,
  ρ 0.1 / 0.3 (Procgen / MiniGrid). PPO: γ 0.999, λ_GAE 0.95, rollout length 256, 64 workers,
  clip 0.2, epochs 3 / 4, 8 minibatches, Adam lr 5e-4 / 7e-4, entropy 0.01, value coefficient 0.5,
  return normalization yes.
- **Headline, Table 2** (p. 7) and abstract. Normalized test return, where each run's per-game
  test return is divided by the uniform baseline's mean test return on that game: uniform
  100.0 ± 4.5%, PLR 128.3 ± 5.8%, UCB-DrAC 129.8 ± 8.2%, UCB-DrAC + PLR 176.4 ± 6.1%. Abstract
  wording: PLR improves "sample efficiency and generalization on Procgen Benchmark—matching the
  previous state-of-the-art in test return", and combined with UCB-DrAC it "raises the
  state-of-the-art to over 76% improvement in test return relative to standard RL baselines."
  Section 5.1 (p. 5): rank PLR gives "statistically significant gains in test return on 10 of 16
  environments", proportional on 11 of 16. The star criterion in the Figure 2 caption (p. 6) and
  the Figure 16 caption (p. 22) is "final test performance or sample complexity along the
  curve", so the 10-of-16 count mixes final return and sample efficiency.
- **Staleness ablation** (Section 5.1, p. 5; Appendix B.1, p. 14; Figure 3 bottom, p. 6;
  Figures 16 and 17, pp. 22–23). Section 5.1 quote: "gains only occur when P_replay considers
  both level scores and staleness (0 < ρ < 1), highlighting the importance of staleness-based
  sampling in keeping scores from drifting off-policy." Appendix B.1 quote: "using only staleness
  (ρ = 1) or only L1 value loss scores (ρ = 0) is considerably worse than direct level sampling."
- **Procgen hard** (Section 5.1, p. 5; Appendix B.1 Table 4, p. 16): 500 levels, 200M steps,
  5 runs, easy-setting hyperparameters. PLR 135.0 ± 6.1%, UCB-DrAC + PLR 182.9 ± 8.2%.
- **Curriculum, MiniGrid** (Section 5.2, p. 6; Figure 4, p. 8; Figure 8, Appendix B.2). Binning
  levels by their known difficulty (which PLR never sees), "levels become sampled according to an
  implicit curriculum over the training levels that prioritizes progressively harder levels." On
  ObstructedMazeGamut-Medium PLR "seems to struggle to discover a useful curriculum for around the
  first 4,000 updates". Final test returns, Table 2: MultiRoom-N4-Random 0.80 ± 0.04 uniform vs
  0.81 ± 0.01 PLR; OMG-Easy 0.53 ± 0.04 vs 0.85 ± 0.04; OMG-Medium 0.65 ± 0.01 vs 0.73 ± 0.07;
  normalized 100.0 ± 2.5% vs 124.3 ± 4.7% (3 runs each).
- **Where PLR does not help** (Appendix B.1, p. 14). Quote: "our method reduces training sample
  efficiency on two games on which our method does not improve generalization performance."

### S2. The paper's code release, facebookresearch/level-replay

```text
URL:         https://github.com/facebookresearch/level-replay
             files: https://github.com/facebookresearch/level-replay/blob/main/level_replay/level_sampler.py
                    https://github.com/facebookresearch/level-replay/blob/main/level_replay/arguments.py
                    https://github.com/facebookresearch/level-replay/blob/main/train.py
                    https://github.com/facebookresearch/level-replay/blob/main/README.md
Kind:        primary. The authors' own implementation, linked from the paper (p. 2, footnote 1).
Establishes: firsthand: what the released code computes and its default flags. Where it differs
             from the paper, both are the authors' and neither is wrong by authority.
Paraphrase:  see the agreement and difference lists below.
Locators:    line numbers in the single commit ccecf452ee3342217ece964aaf10c2831625f9b3
             ("first commit", 9 Oct 2020). The repository has no other commit, so the code
             predates paper v2 to v4. License: CC-BY-NC 4.0 (README line 83).
```

The code agrees with the paper on these points:

- Score `value_l1` = mean over the episode's steps of |returns − value_preds|, where returns are
  GAE λ-returns (level_sampler.py lines 120–126; storage.py `compute_returns`). This is Eq. 2.
- Rank transform: `temp = np.flip(scores.argsort())`, ranks 1..N, `weights = 1/ranks ** (1./temperature)`
  (level_sampler.py lines 295–299). This is Eq. 3 with h = 1/rank.
- Staleness: each time any level is sampled, every level's counter goes up by 1 and the sampled
  level's counter resets to 0 (lines 202–205). The default `staleness_transform='power'` at
  temperature 1 gives weights proportional to the counter (lines 270–276, 300–302). This is
  Eq. 4.
- Mixture: `(1 - staleness_coef)*weights + staleness_coef*staleness_weights`, unseen levels
  zeroed (lines 262–280). This is Eq. 1.
- The README example for "value-based level replay with rank prioritization on BigFish" passes
  `--level_replay_strategy='value_l1' --level_replay_score_transform='rank'
  --level_replay_temperature=0.1 --staleness_coef=0.1` (README lines 47–55). These match Table 3.
- PPO flags (arguments.py): γ 0.999, gae_lambda 0.95, num_steps 256, num_processes 64, ppo_epoch 3,
  num_mini_batch 8, clip 0.2, lr 5e-4, entropy 0.01, value coefficient 0.5. These match Table 3's
  Procgen column.

The code differs from the paper on these points:

- **Argparse defaults are not PLR.** arguments.py lines 168–225 default to
  `level_replay_strategy='random'` (uniform), `score_transform='softmax'`, temperature 1.0,
  `staleness_coef=0.0`. PLR needs the README flags above.
- **Name clash.** The code's `rho` (`--level_replay_rho`, default 1.0) is "Minimum size of replay
  set relative to total number of levels before sampling replays" (arguments.py lines 195–199).
  It is not the paper's ρ. The paper's ρ is the code's `staleness_coef`. The paper's β is
  `level_replay_temperature`.
- **Replay decision.** The default schedule `'proportionate'` (arguments.py line 193) replays only
  when `proportion_seen >= rho` and `rand < proportion_seen` (level_sampler.py lines 256–260).
  With the default `rho=1.0`, the code samples unseen levels until every training level has been
  seen once and then always replays. That is a warm start, not the gradual annealing of
  P_D(d = 1) = |Λ_seen|/|Λ_train| that Section 3 describes. The annealing corresponds to
  `--level_replay_rho=0`. Researcher check: running the copied `sample()` logic on 10 levels gave
  `NNNNNNNNNNRRRR…` (10 new levels, then only replays) with rho = 1.0, and
  `NNNNNRNNRNRRRR…` (mixed, replay share rising) with rho = 0.0. The paper's LaTeX source
  (core/3_methods.tex) still contains a commented-out sentence describing this warm start.
- **Ties under rank.** `argsort` gives tied scores distinct ranks in index order, so equal scores
  do not get equal probability. See Contradictions C3.
- **When scores update.** Scores update once per PPO iteration, from the whole rollout
  (`update_with_rollouts`, train.py line 183). Staleness updates at every sample, so within one
  rollout P_S stays fixed while P_C moves. The paper says P_replay updates "after each terminated
  episode" (Section 3).
- **Partial episodes.** After each PPO update, `after_update` commits any partial-episode score as
  the level's score and clears the partial buffers (level_sampler.py lines 193–200, comment:
  "Reset partial updates, since weights have changed, and thus logits are now stale"). An episode
  that spans two rollouts therefore ends with the score of its final segment only. Appendix C's
  Algorithm 4 instead stitches partial scores into a full-episode score.
- **Score smoothing.** `level_replay_alpha` (default 1.0) blends old and new scores; at 1.0 the
  new score replaces the old one, as in the paper (level_sampler.py line 78).
- **Reward scale.** Rewards pass through `VecNormalize(..., ret=True)` (envs.py `make_lr_venv`),
  so scores are in normalized-return units. Table 3 lists "return normalization: yes".
- **1-step TD score bug (not the lesson's score).** `_one_step_td_error` computes
  `rewards[:-1] + value_preds[:max_t-1] - value_preds[1:max_t]`, which is r_t + V(s_t) − V(s_{t+1})
  with no γ (lines 128–135), not Table 1's δ_t.
- **Does not run on current NumPy.** level_sampler.py uses `np.float` (lines 36–39, 211), which
  NumPy removed in 1.24. Constructing `LevelSampler` under NumPy 2.5.5 raised
  `AttributeError: module 'numpy' has no attribute 'float'`. requirements.txt pins
  tensorflow==2.2.1 and scipy==1.4.1, and Procgen and MiniGrid come from the author's forks
  (README lines 18–33). The lesson should not depend on running this code.

### S3. Stable-Baselines3 2.9.2

```text
URL:         https://pypi.org/project/stable-baselines3/2.9.2/
             source at tag v2.9.2 (commit 0cdcd200deef06b9ad0af72f6ddfb07c06c6df39), e.g.
             https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/common/vec_env/dummy_vec_env.py
             docs: https://stable-baselines3.readthedocs.io/en/master/guide/callbacks.html
Kind:        primary. The maintainers' released code is the authority on its own behavior.
Establishes: firsthand: version, reset semantics, when GAE advantages are available.
Paraphrase:  see the list below.
Locators:    file and line in the 2.9.2 wheel (paths under stable_baselines3/).
```

Researcher check: SB3 2.9.2, Gymnasium 1.4.0, torch 2.16.0 and NumPy 2.5.5 were installed in a
scratch venv. A probe trained PPO for 32 steps on a 2-env DummyVecEnv whose `reset()` drew a
level from a shared Python sampler.

- Latest release 2.9.2, uploaded 2026-10-26. It requires Python ≥ 3.10, `gymnasium<2.0,>=0.29.1`
  and `torch<3.0,>=2.8` (PyPI metadata). sb3-contrib is also 2.9.2.
- **Autoreset passes no seed or options.** DummyVecEnv `step_wait` stores
  `info["terminal_observation"]` and then calls `self.envs[env_idx].reset()` with no arguments
  (common/vec_env/dummy_vec_env.py lines 68–71). SubprocVecEnv's worker does the same
  (subproc_vec_env.py lines 39–42). `VecEnv.seed()` and `set_options()` reach only the next
  explicit `reset()` and are then cleared ("WARNING: Those options will only be passed to the
  environment at the next reset", base_vec_env.py lines 292–325; dummy_vec_env.py lines 75–83).
  Probe: the initial resets received seeds 0 and 1 (from `PPO(seed=0)`), and every later
  autoreset received `seed=None, options=None`. A level sampler used with SB3 therefore has to be
  consulted inside the environment's own `reset()` or a wrapper. With SubprocVecEnv that sampler
  lives in a separate process per env, and DummyVecEnv keeps it a shared Python object.
- **GAE advantages are ready at rollout end.** `collect_rollouts` calls
  `rollout_buffer.compute_returns_and_advantage(...)` (on_policy_algorithm.py line 262) before
  `callback.on_rollout_end()` (line 266). The buffer computes GAE per env column and sets
  `returns = advantages + values` (buffers.py lines 403–438), so |advantages| is the L1 value
  loss of Eq. 2. Probe: in `_on_rollout_end`, `advantages.shape == (n_steps, n_envs)` and
  `returns == advantages + values` held. `episode_starts[:, j]` marks the first step of each
  episode in env column j (probe column 0: `[1,0,0,0,0,0,0,1,0,0,0,1]`).
- **Read them before training.** PPO normalizes advantages on minibatch copies (ppo.py lines
  214–218, `normalize_advantage=True` by default), so the buffer keeps raw GAE. `RolloutBuffer.get()`
  then flattens `advantages` in place (buffers.py lines 481–497), so the callback must read them
  in `_on_rollout_end`.
- **Truncation.** On a time-limit truncation SB3 adds γ·V(terminal_obs) to the last reward
  (on_policy_algorithm.py lines 234–245), so a truncated episode's score includes a bootstrapped
  final value.
- **Which level a step came from.** `callback.on_step()` runs before `rollout_buffer.add`, and
  DummyVecEnv returns the step's own `info` (pre-reset) in `infos`. A `level` key that the env
  writes into its step info therefore labels the transition stored at that buffer position.
- PPO defaults (ppo.py lines 84–95): learning_rate 3e-4, n_steps 2048, batch_size 64, n_epochs
  10, gamma 0.99, gae_lambda 0.95, clip_range 0.2, ent_coef 0.0, vf_coef 0.5, max_grad_norm 0.5.
  The paper used γ = 0.999.

### S4. Gymnasium 1.4.0

```text
URL:         https://pypi.org/project/gymnasium/1.4.0/
             source at tag v1.4.0 (commit 8ba8c3a63bb4e000b7f33923f43d292acac07be1), e.g.
             https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/vector/sync_vector_env.py
             https://gymnasium.farama.org/api/env/   https://farama.org/Vector-Autoreset-Mode
Kind:        primary. The maintainers' released code and documentation.
Establishes: firsthand: reset seeding semantics and vector autoreset modes.
Paraphrase:  see the list below.
Locators:    file and line in the 1.4.0 wheel (paths under gymnasium/).
```

- Latest release 1.4.0, uploaded 2026-10-05, requiring Python ≥ 3.10. The previous releases were
  1.3.0 (2026-04-22) and 1.2.3 (2025-12-18).
- `Env.reset(*, seed=None, options=None)` docstring (core.py lines 124–164): "If you pass an
  integer, the PRNG will be reset even if it already exists." It also says reset "should (in the
  typical use case) be called with a seed right after initialization and then never again", and
  describes `options` as "Additional information to specify how the environment is reset".
- `SyncVectorEnv` defaults to `autoreset_mode=AutoresetMode.NEXT_STEP` (vector/sync_vector_env.py
  line 84). In NEXT_STEP a finished sub-env is reset on the following `step()` call with
  `self.envs[i].reset()` and no arguments (lines 292–298). SAME_STEP also calls `reset()` with no
  arguments and puts the final observation in `info["final_obs"]` (lines 318–334). Farama's page
  confirms next-step is the default with `make_vec`.
- In DISABLED mode the caller resets chosen sub-envs with
  `reset(seed=[...], options={"reset_mask": mask})`. Each masked sub-env receives its own seed
  from the list (lines 193–252), so a hand-written loop can pass each sub-env the next level's
  seed.

### S5. Robust PLR (Dual Curriculum Design). Optional, for a one-sentence pointer

```text
URL:         https://arxiv.org/abs/2110.02439 ("Replay-Guided Adversarial Environment Design",
             NeurIPS 2021 per the arXiv comments; v2 13 Jan 2022)
Kind:        primary for its own method and theory. Its summary of the original PLR is the
             same authors restating their earlier paper.
Establishes: firsthand: PLR⊥ (robust PLR), its regret-based scores and its hyperparameters.
Paraphrase:  Section 4 ("Robustifying PLR"), Algorithm "Robust PLR (PLR⊥)": when the replay
             decision draws a new level, the agent collects a trajectory "with a stop-gradient"
             and only scores the level; policy updates use replayed levels only. Corollary 1
             (Section 4.1) bounds how far a Nash equilibrium of the game with a random second
             teacher is from minimax regret, by 2(B⁺ − B⁻)(1 − p). Setting p = 0, i.e. no
             gradient updates on uncurated levels, removes the gap. Section 4.2 swaps L1 value
             loss for regret estimates: positive value loss, (1/T) Σ max(GAE_t, 0), and MaxMC,
             (1/T) Σ (R_max − V(s_t)).
Locators:    abstract; Section 2.3; Section 4, Algorithm "Robust PLR (PLR⊥)"; Section 4.1,
             Corollary 1; Section 4.2; appendix table "Hyperparameters used for training each
             method in the maze and car racing environments".
Quote:       abstract: "by stopping the agent from updating its policy on uncurated levels
             (training on less data), we can improve the convergence to Nash equilibria."
```

Authors as listed: Minqi Jiang, Michael Dennis, Jack Parker-Holder, Jakob Foerster, Edward
Grefenstette, Tim Rocktäschel. Hyperparameters in that paper differ from the 2021 defaults.
MiniGrid: rank, β 0.3, ρ 0.3, replay rate p 0.5, buffer 4,000, MaxMC. CarRacing: proportional,
β 1.0, ρ 0.7, p 0.5, buffer 8,000, positive value loss.

### S6. "No Regrets" (Rutherford et al., 2024). Contradictory evidence, outside the commission's list

```text
URL:         https://arxiv.org/abs/2408.15099 (v3, 29 Oct 2024; NeurIPS 2024 per search
             results and the NeurIPS proceedings listing)
Kind:        primary for its own measurements. Secondary to PLR: it is not by PLR's authors.
Establishes: firsthand: in its JaxNav environment, how PLR-family scores relate to success rate.
Paraphrase:  Section 4.2: from rollouts of a trained PLR-MaxMC agent, 2,500 single-agent JaxNav
             levels were binned evenly by success rate, then each level's mean MaxMC, PVL and
             learnability p(1 − p) score was measured. Quote: "no correlation between MaxMC and
             learnability, and MaxMC instead shows a slight correlation with success rate. While
             PVL has a weak correlation with learnability, the high variance causes
             already-solved maps to be prioritised alongside those with high learnability."
             The appendix "Extended analysis of UED Score Functions" repeats the analysis for
             PLR's original L1 score (defined there exactly as Eq. 2). Figure "Analysis of L1 Loss
             score function" reports a Pearson correlation of r = 0.07 (p = 0.0002) between L1
             score and success rate. The prose gives no verdict on L1. Researcher's reading of
             the rendered panel: the fitted curve bends slightly upward at intermediate success
             rates, the highest L1 scores sit between success rates of about 0.2 and 0.9, and most
             levels at every success rate score below about 0.5. The experiments ran PLR with PVL
             and MaxMC (Section 5, baselines), not with L1. Section 7.1 reports single-agent
             JaxNav results with "all methods performing similarly with α = 100% (which amounts
             to expected success rate over the entire distribution)". Domain randomization is
             among those methods. The authors' method leads on the worst-case levels and on a
             hand-designed test set.
Locators:    abstract; Section 4.1 (learnability definition); Section 4.2 and its figure
             "Our analysis of UED score functions shows that they are not predictive of
             'learnability'"; appendix "Extended analysis of UED Score Functions", figure
             "Analysis of L1 Loss score function" (r printed on the panel); Section 5
             (baselines); Section 7.1 (all methods similar at α = 100%).
Quote:       abstract: "a significant portion of an agent's experience comes from environments it
             has already mastered".
```

Authors as listed: Alexander Rutherford, Michael Beukman, Timon Willi, Bruno Lacerda, Nick Hawes,
Jakob Foerster.

### S7–S9. Mention-only papers (abstract pages read, for one-sentence pointers)

```text
URL:         https://arxiv.org/abs/2012.02096
Kind:        primary (authors describing their own method).
Establishes: PAIRED and the term Unsupervised Environment Design. Dennis, Jaques, Vinitsky,
             Bayen, Russell, Critch, Levine. An adversary generates environments to maximize
             regret, "defined as the difference between the protagonist and antagonist agent's
             return".
Locators:    abstract only.
```

```text
URL:         https://arxiv.org/abs/2203.01302
Kind:        primary.
Establishes: ACCEL ("Adversarially Compounding Complexity by Editing Levels"), Parker-Holder,
             Jiang et al.: evolves levels by editing, using regret-based curation, "resulting in
             curricula that start simple but become increasingly complex."
Locators:    abstract only.
```

```text
URL:         https://arxiv.org/abs/1912.01588
Kind:        primary.
Establishes: Procgen Benchmark (Cobbe, Hesse, Hilton, Schulman): "a suite of 16 procedurally
             generated game-like environments designed to benchmark both sample efficiency and
             generalization". Per-game details the lesson might use (seeded levels, 15 actions,
             64×64×3 RGB) are in PLR Appendix A.1 (p. 12).
Locators:    abstract only.
```

## Contradictions

**C1. "Fewer steps to a given held-out return" is not a number the paper reports.** The paper's
headline metric is final normalized test return (Table 2). Its sample-efficiency evidence is the
star criterion, "gains in final test performance or sample complexity along the curve" (Figure 2
caption, p. 6), and the learning curves. In MiniGrid MultiRoom-N4-Random the final returns are
equal within error (0.80 ± 0.04 vs 0.81 ± 0.01, Table 2), so any gain there is in the curve
(Figure 4 top), not at the end. The writer's own run can measure steps-to-threshold, but the page
cannot attribute such a number to the paper.

**C2. "Levels at the edge of the agent's ability" is a hypothesis.** The paper states it as the
Value Correction Hypothesis for sparse-reward settings (p. 4). Its support is the MiniGrid
difficulty-mass plots (Figure 4 bottom, Figure 8), which show sampled difficulty rising over
training, plus the Procgen gains. S6 measured the L1 score against success rate in JaxNav and
found r = 0.07. Its panel shows a weak bump at intermediate success with most levels scoring low
throughout. S6's stronger negative findings concern PVL and MaxMC, not L1. Researcher's inference
from Eq. 2, not stated by any source: |GAE| is large wherever V mispredicts the return, including
a level the agent cannot solve whose value is overestimated because the value network generalizes
from similar solvable levels. The hypothesis's "stationary value targets signaling failure" holds
only once V has learned to predict failure on that level. If LevelGrid's "cannot yet solve"
levels are impossible rather than hard, the score may prioritize them early in training.

**C3. The commission's removal test does not recover uniform sampling under rank
prioritization.** The commission says to set "the staleness weight set to zero and the score
replaced by a constant (which recovers uniform sampling)". Eq. 3 with h = 1/rank leaves ties
undefined. The reference code ranks ties by `argsort` order (S2), so every level gets a distinct
rank. Researcher check, using the code's exact transform: with N = 200 constant scores and
β = 0.1, P_S puts 0.99901 on a single level (index 199), against 0.005 for uniform. At β = 1.0
the largest weight is 0.170 and the smallest 0.00085. Proportional prioritization with constant
scores is exactly uniform. Uniform is also recovered if tied scores share one rank, or by
sampling uniformly directly (the code's `strategy='random'`). Setting ρ = 0 alone is a valid
removal of staleness. In the paper's Procgen ablation that setting was "considerably worse than
direct level sampling" (Appendix B.1).

**C4. At the paper's defaults the sampler is close to greedy.** This follows from Eq. 3 and was
computed with the code's transform; the paper does not say it. With h = 1/rank and β = 0.1,
h^{1/β} = rank^{−10}, and Σ rank^{−10} ≈ ζ(10) ≈ 1.000995. The top-ranked level therefore gets
P_S ≈ 0.99901, the second 0.00098 and the third 0.000017, for any N ≥ 3. With ρ = 0.1,
P_replay gives the top-scored level about 0.90. The other levels share the remaining 0.10, almost
all of it through staleness. For N = 200 with random scores: β = 0.3 puts 0.872 on the top level,
β = 0.5 puts 0.610 and needs 6 levels for 90% of P_S, and β = 1.0 needs 111 levels for 90%.
Researcher check with the reference sampler, 200 levels, scores frozen, 20,000 draws:

| staleness_coef | share to top-scored level | levels never replayed | lowest-scored level: replays, longest gap |
|---|---|---|---|
| 0.0 | 0.999 | 198 | 0, never replayed |
| 0.1 | 0.901 | 0 | 7, 4,282 draws |
| 0.3 | 0.700 | 0 | 28, 1,408 draws |

The ρ = 0 row shows the starvation the commission asks the writer to derive: with frozen stale
scores, 198 of 200 levels are never replayed, so their scores never update. In real training the
top level's score falls after it is replayed (the paper's requirement that scores "asymptotically
decrease with frequency of level visitation", p. 4), so the top rank moves. That decrease is what
keeps rank-β = 0.1 sampling from collapsing. A lesson using a small pool and few parallel
environments should expect β = 0.1 to concentrate episodes on very few levels. The paper's search
found its gains "also held" at β = 0.5, ρ = 0.3, "though to a lesser degree" (Appendix A.1).

Check code (NumPy, matches level_sampler.py lines 295–299):

```python
temp = np.flip(scores.argsort()); ranks = np.empty_like(temp)
ranks[temp] = np.arange(len(temp)) + 1
w = 1 / ranks ** (1.0 / beta); w /= w.sum()
```

**C5. Staleness targets levels not replayed recently, not unvisited levels.** The commission's
one-idea sentence says "a staleness term so unvisited levels get rescored". In the paper an
unvisited level has no score. It enters through the replay decision P_D and P_new (Section 3,
Algorithm 2) with S_i = 0 and C_i = 0. Staleness (Eq. 4) raises the probability of visited levels
whose scores are old. The lesson's main-idea sentence should say "levels not replayed recently".

**C6. Paper text and released code disagree on the replay decision and on partial episodes.**
See S2: the code's default warm start versus the paper's annealed P_D, and the code's
last-segment scores versus Appendix C's stitched full-episode scores. Neither difference is
explained in either source.

**C7. Scope of the Procgen gains.** "10 of 16" counts final return or sample efficiency
(C1). Appendix B.1 reports that PLR reduced training sample efficiency on two games where it did
not improve generalization. Table 2 has no game where PLR's mean test return is below uniform's;
on Maze they are equal at 5.5.

## Numbers

```text
Figure: P_replay = (1 − ρ)·P_S + ρ·P_C; P_S = h(S_i)^{1/β}/Σ_j h(S_j)^{1/β}, h = 1/rank;
        P_C = (c − C_i)/Σ_j (c − C_j)
Owner:  S1, Eqs. 1, 3, 4 (pp. 3–4)
Scope:  over visited levels Λ_seen; c counts sampled episodes
```

```text
Figure: score S_i = (1/T) Σ_{t=0}^{T} |Σ_{k=t}^{T} (γλ)^{k−t} δ_k|
Owner:  S1, Eq. 2 (p. 4)
Scope:  latest episode on level i; γ, λ equal to PPO's GAE settings (Appendix A.1)
```

```text
Figure: P_D(d = 1) = |Λ_seen|/|Λ_train| (paper text); code default: replay only once all levels seen
Owner:  S1, Section 3 (p. 3); S2, arguments.py lines 191–199, level_sampler.py lines 256–260
Scope:  finite training sets
```

```text
Figure: β = 0.1, ρ = 0.1 (Procgen); β = 0.1, ρ = 0.3 (MiniGrid); rank prioritization
Owner:  S1, Table 3 (p. 13); Sections 5.1, 5.2
Scope:  chosen by grid β ∈ {0.1, 0.5, 1.0, 1.4, 2.0}, ρ ∈ {0.1, 0.3, 1.0}, 4 trials over 16 games
```

```text
Figure: PPO γ 0.999, λ_GAE 0.95, rollout 256, 64 workers, clip 0.2, lr 5e-4 (Procgen) / 7e-4 (MiniGrid)
Owner:  S1, Table 3 (p. 13); matches S2 arguments.py
Scope:  all Procgen and MiniGrid runs
```

```text
Figure: normalized test return 128.3 ± 5.8% (PLR) vs 100.0 ± 4.5% (uniform); UCB-DrAC 129.8 ± 8.2%;
        UCB-DrAC + PLR 176.4 ± 6.1%
Owner:  S1, Table 2 (p. 7)
Scope:  Procgen easy, 16 games, 200 training levels, 25M steps, 10 runs, 100 test episodes;
        normalized per game by the uniform baseline's mean test return, then averaged
```

```text
Figure: significant gains on 10 of 16 games (rank), 11 of 16 (proportional)
Owner:  S1, Section 5.1 (p. 5); Figures 16–17 captions (pp. 22–23)
Scope:  Welch t-test p < 0.05; final test return or sample efficiency along the curve
```

```text
Figure: Procgen hard: PLR 135.0 ± 6.1%, UCB-DrAC + PLR 182.9 ± 8.2% of uniform
Owner:  S1, Table 4 (p. 16)
Scope:  500 levels, 200M steps, 5 runs, easy-setting hyperparameters
```

```text
Figure: MiniGrid final test return, uniform vs PLR: MultiRoom-N4-Random 0.80 ± 0.04 vs 0.81 ± 0.01;
        OMG-Easy 0.53 ± 0.04 vs 0.85 ± 0.04; OMG-Medium 0.65 ± 0.01 vs 0.73 ± 0.07;
        normalized 100.0 ± 2.5% vs 124.3 ± 4.7%
Owner:  S1, Table 2 (p. 7)
Scope:  3 runs; 4,000 / 3,000 / 6,000 training levels
```

```text
Figure: rank P_S at β = 0.1: top 0.99901, second 0.00098, third 0.000017
Owner:  researcher computation from S1 Eq. 3 (C4); not a figure any source prints
Scope:  any N ≥ 3 (sum ≈ ζ(10)); with ρ = 0.1, top-scored level ≈ 0.90 of P_replay
```

```text
Figure: L1 score vs success rate, Pearson r = 0.07 (p = 0.0002)
Owner:  S6, appendix figure "Analysis of L1 Loss score function"
Scope:  2,500 single-agent JaxNav levels, one trained PLR-MaxMC agent's rollouts
```

```text
Figure: SB3 2.9.2 (2026-10-26); Gymnasium 1.4.0 (2026-10-05); SB3 PPO defaults gamma 0.99,
        gae_lambda 0.95, n_steps 2048, n_epochs 10, batch_size 64
Owner:  S3 and S4 (PyPI metadata; ppo.py lines 84–95)
Scope:  latest releases as of 2026-12-25
```

Series worth charting, all in S1 Table 2 (p. 7): the 16 per-game test returns for Uniform and
PLR. Uniform → PLR: BigFish 3.7 → 10.9, BossFight 7.7 → 8.9, CaveFlyer 5.4 → 6.3,
Chaser 5.2 → 6.9, Climber 5.9 → 6.3, CoinRun 8.6 → 8.8, Dodgeball 1.7 → 1.8,
FruitBot 27.3 → 28.0, Heist 2.8 → 2.9, Jumper 5.7 → 5.8, Leaper 4.2 → 6.8, Maze 5.5 → 5.5,
Miner 8.7 → 9.6, Ninja 6.0 → 7.2, Plunder 5.1 → 8.7, StarPilot 26.8 → 27.9. The lesson
probably needs none of these beyond one context sentence.

## Limits

- No source gives steps-to-threshold for PLR against uniform. The paper reports final returns,
  significance stars and curves (C1).
- No source measures "edge of ability" directly for the L1 score in the paper's own
  environments. The MiniGrid difficulty plots come from one randomly selected run per
  environment (Figure 4 caption), plus two more runs in Figure 8.
- The paper does not define rank ties, and it does not say which `--level_replay_rho` (warm start
  or annealing) its reported runs used. The README example leaves it at the warm-start default.
- I could not attribute exact numbers to the ρ = 0 and ρ = 1 Procgen curves. The text says
  "considerably worse than direct level sampling". By eye, the averaged panel (Figure 3 bottom
  left) ends near 5.5 for ρ = 0 against about 8 for uniform. Treat that as a plot reading only.
- I did not read the earlier course lessons (per the brief), so I could not check SB3 and
  Gymnasium against the versions or APIs those lessons pinned. The behaviors in S3–S4 are those
  of the current releases.
- Venues for PAIRED (S7) and ACCEL (S8) were not confirmed from their own pages. Cite them by
  arXiv.

## Source assets

```text
Asset: S1 Figure 1 (p. 2), "Overview of Prioritized Level Replay": the two sampling paths (new
       level from P_new, replay from P_replay) and the update of S and C after each trajectory.
Shows: the loop structure in one picture.
Crop:  keep both paths and the caption's notation (Λ_seen, S, C); a drawn SVG in the lesson's own
       notation would follow the theme better.
```

```text
Asset: S1 Figure 3 bottom row (p. 6): mean test return and generalization gap averaged over
       16 Procgen games for uniform, PLR rank ρ = 0.1, PLR proportional ρ = 0.1, PLR ρ = 1.0 and
       PLR ρ = 0.0.
Shows: removing staleness (ρ = 0) falls far below uniform, and staleness alone (ρ = 1) sits near
       or below uniform. This is the paper's own evidence for the mixture.
Crop:  keep the left panel, its legend and the x-axis in steps; drop the BigFish/Ninja row above.
```

```text
Asset: S1 Figure 4 bottom row (p. 8): probability mass P_replay assigns to each difficulty bin
       over PPO updates, one run each on MultiRoom-N4-Random, ObstructedMazeGamut-Easy and -Medium.
Shows: mass moving from easy to hard bins, the emergent curriculum.
Crop:  keep the colour bar of difficulty bins and the x-axis; the caption must say each panel
       is a single randomly selected run.
```

```text
Asset: S1 Table 2 (p. 7): per-game test returns and the normalized-return row.
Shows: the headline in context.
Crop:  if used, keep the normalized row with its ± values and the column headers; note the
       normalization is relative to uniform, not min–max.
```

```text
Asset: S6 appendix figure "Analysis of L1 Loss score function", left panel (L1 score against
       mean success rate, r = 0.07).
Shows: how loosely the L1 score tracks success rate in one environment.
Crop:  keep the r value and both axes; for the editor's testing rather than the page, since the
       lesson is not about the critique.
```

S2–S5, S7–S9: None found that would carry an argument better than prose.

## Discarded

```text
https://intelligent-earth.ox.ac.uk/node/4390371: search-result listing of S6; I used the arXiv record.
https://neurips.cc/virtual/2024/poster/94019: poster page for S6; adds nothing over the paper.
https://github.com/facebookresearch/level-replay/blob/main/level_replay/storage.py: read for how GAE returns are built; it adds nothing beyond S2's note.
```
