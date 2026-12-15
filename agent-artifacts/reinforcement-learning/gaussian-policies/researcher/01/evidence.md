# Evidence: reinforcement-learning/gaussian-policies (researcher 01)

**Decisions taken without the orchestrator (review these):**

1. I added one source the commission did not name: Fujita & Maeda (2018), "Clipped Action
   Policy Gradient". Chou, Maturana & Scherer (2017) exists, but it says the commission's
   recommended estimator is biased. Fujita & Maeda is the published reply on the same setup,
   and it calls that estimator unbiased. The page cannot treat Chou fairly without it.
2. I ran two short quadrature checks to settle the Chou disagreement on a one-step task. They
   are my computations, not sources. The scripts and their output are under Contradictions so
   the editor can rerun them.
3. Pinned versions are gymnasium 1.4.0 and stable-baselines3 2.9.2, the latest on PyPI on
   2026-12-15. The course's `action-discretization` lesson pins gymnasium 1.4.0 too.
4. From this sandbox, github.com blob pages return 403. I record the github.com addresses
   because that is where the files live. I read each file at the same tag through
   raw.githubusercontent.com, and every file was byte-identical to the one in the PyPI wheel.

The evidence supports the commission's derivation and its claim about clipping, as long as
"unbiased" means unbiased for the expected return of the policy as the clipping environment
executes it. Williams (1992) gives the Gaussian unit's score for μ and σ (eq. 12 and the
unnumbered line after it), and says how the σ update widens or narrows the search (§8.2). His
note 2 proposes ln σ as the parameter. Sutton & Barto §13.7 gives the score for the
log-linear σ, which is the log σ form. Gymnasium 1.4.0's Pendulum-v1 clips the torque to
[−2, 2] inside `step()` and computes both the reward and the dynamics from the clipped value,
and the course's dearer-torque wrapper also charges the clipped torque. SB3 2.9.2's A2C and
PPO pass the clipped action to the environment and store the unclipped action and its
log-probability. The evidence is thin, or works against the angle, in three places. Chou et
al. (2017) state in their abstract and §3.2 that the "env clips, gradient uses the uncapped
action" estimator is biased. That bias is measured against a reward defined beyond the bounds,
which a clipping environment does not have (see Contradictions), but the page has to say which
objective "unbiased" refers to. Unbiasedness also does not keep the mean inside the bounds:
at a fixed σ, the clipped objective itself can favour a mean beyond the bound. Finally, the
SB3 claim holds only for the on-policy rollout buffer. SB3's off-policy replay buffer stores
the executed action, scaled to [−1, 1].

## Sources

### 1. Williams (1992)

```text
URL:         https://link.springer.com/article/10.1007/BF00992696
Kind:        primary. Williams introduced REINFORCE and the Gaussian unit, and owns the
             derivation and the update rules.
Establishes: Firsthand: the Gaussian unit's characteristic eligibilities for μ and σ, the
             REINFORCE updates built from them, the unbiasedness theorem, how σ adapts during
             search, and the ln σ parameter.
Paraphrase:  Ronald J. Williams, College of Computer Science, Northeastern University.
             "Simple Statistical Gradient-Following Algorithms for Connectionist
             Reinforcement Learning", Machine Learning 8, 229–256 (1992).
             (a) §4, p. 234, Theorem 1: for any REINFORCE algorithm with a constant rate α,
             E{ΔW | W} = α ∇_W E{r | W}. Equivalently, (r − b_ij) ∂ln g_i/∂w_ij is an
             unbiased estimate of ∂E{r|W}/∂w_ij. The baseline b_ij must be conditionally
             independent of the output y_i, given W and x_i.
             (b) §6, p. 238: a Gaussian unit computes μ and σ deterministically, then draws
             its output y from N(μ, σ²). "Control over σ is tantamount to control over the
             unit's exploratory behavior." Williams treats μ and σ themselves as the
             adaptable parameters. Any further dependence on weights "simply requires
             application of the chain rule".
             (c) p. 238, eq. (12): ∂ln g/∂μ = (y − μ)/σ². The unnumbered line after it:
             ∂ln g/∂σ = ((y − μ)² − σ²)/σ³.
             (d) p. 239, eqs. (13)–(14): Δμ = α_μ (r − b_μ)(y − μ)/σ² and
             Δσ = α_σ (r − b_σ)((y − μ)² − σ²)/σ³. He suggests α_μ = α_σ = ασ², with b set
             by reinforcement comparison. Proposition 1, p. 239: the μ-eligibility
             (y − μ)/σ² holds for every exponential-family distribution with mean μ and
             variance σ².
             (e) §8.2, pp. 244–245 (nonassociative, one real variable): suppose a sample y
             scores better than recent reinforcement. Then μ moves toward y, and σ decreases
             if |y − μ| < σ but increases if |y − μ| > σ. A worse sample reverses both. So
             σ narrows when μ sits on a broad hill top. On a very flat top, σ shrinks until
             worse values are almost never sampled, and then stops changing. With r always
             nonnegative and no reinforcement comparison (b = 0), REINFORCE "may cause σ to
             converge to 0 before μ has moved to the top of any hill".
             (f) Notes, note 2, p. 248: no choice of α keeps σ from going negative unless
             the normal distribution's tails are truncated. "Another approach is to take
             λ = ln σ as the adaptable parameter rather than σ, which leads to an algorithm
             guaranteed to keep σ positive."
             (g) Appendix A, Fact 1, p. 249: E{r | W, x_i, y_i = ξ} does not depend on w_ij,
             because fixing the output y_i leaves w_ij no influence on r. This is the step
             that lets r depend on the output through any function, a clip included. The
             appendix takes output sets as discrete, "although it is not a critical
             assumption" (p. 248).
Locators:    Theorem 1 p. 234; §6 pp. 238–239, eqs. (12)–(14); §8.2 pp. 244–245; note 2
             p. 248; Appendix A, Facts 1–2, pp. 248–249. Page numbers are the journal's.
Quote:       "If the sampled point y gives rise to a higher function value than has been
             obtained in the recent past, then σ will decrease if |y − μ| < σ but increase
             if |y − μ| > σ." (p. 244). The wording is the source's own statement of what
             the σ gradient does to exploration.
```

Access: the published PDF downloaded from Springer without a login from this sandbox
(scanned, with an OCR layer). Whether readers meet a paywall is not established.

### 2. Sutton & Barto, 2nd ed., §13.7

```text
URL:         http://incompleteideas.net/book/RLbook2020.pdf
Kind:        primary for the textbook's parameterization and its stated eligibility vector.
             Secondary for the history: it credits continuous actions to Williams.
Establishes: Firsthand: the Gaussian policy with a state-dependent μ and σ, the linear μ and
             exponential-of-linear σ, and the two-part eligibility vector (posed as
             Exercise 13.4).
Paraphrase:  Richard S. Sutton and Andrew G. Barto, Reinforcement Learning: An Introduction,
             2nd ed. (the authors' 2020 PDF).
             Eq. 13.18, p. 335: the normal density. Eq. 13.19, p. 335:
             π(a|s,θ) = 1/(σ(s,θ)√(2π)) · exp(−(a − μ(s,θ))²/(2σ(s,θ)²)), with μ: S×R^d′ → R
             and σ: S×R^d′ → R⁺.
             Eq. 13.20, p. 336: θ = [θ_μ, θ_σ]ᵀ, μ(s,θ) = θ_μᵀ x_μ(s), and
             σ(s,θ) = exp(θ_σᵀ x_σ(s)). "The standard deviation must always be positive and
             is better approximated as the exponential of a linear function."
             Exercise 13.4, p. 336: ∇ln π(a|s,θ_μ) = (1/σ(s,θ)²)(a − μ(s,θ)) x_μ(s), and
             ∇ln π(a|s,θ_σ) = ((a − μ(s,θ))²/σ(s,θ)² − 1) x_σ(s).
             §13.7 says nothing about bounded actions or clipping. A search of chapter 13
             finds no "clip", "bounded" or "bounds".
             Bibliographical remark 13.7, p. 338: "The first to show how continuous actions
             could be handled this way appears to have been Williams (1987, 1992)." The
             figure on p. 335 is adapted from Wikipedia.
Locators:    §13.7, pp. 335–336 (PDF pages 357–358); eqs. 13.18–13.20; Exercise 13.4;
             chapter 13 remarks, p. 338.
Quote:       none needed.
```

Note for the writer: with σ = exp(θ_σᵀx_σ), the θ_σ eligibility is the log σ score times the
features. It equals Williams's σ-eligibility multiplied by σ: ∂/∂log σ = σ ∂/∂σ, and
σ·((y − μ)² − σ²)/σ³ = (y − μ)²/σ² − 1. The two sources agree.

### 3. Gymnasium 1.4.0, `gymnasium/envs/classic_control/pendulum.py`

```text
URL:         https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/envs/classic_control/pendulum.py
Kind:        primary. The Farama Foundation's own environment code owns its behaviour.
Establishes: Firsthand: the action bounds, that step() clips the torque, and that the reward
             and the dynamics both use the clipped torque.
Paraphrase:  class PendulumEnv.
             __init__ (lines 102–108): max_speed = 8, max_torque = 2.0, dt = 0.05,
             g = 10.0 by default, m = 1.0, l = 1.0.
             Lines 121–123: action_space = Box(low=−max_torque, high=max_torque, shape=(1,),
             dtype=float32).
             step(u), lines 126–147. Line 134 clips first:
             `u = np.clip(u, -self.max_torque, self.max_torque)[0]`. Line 135 stores
             last_u = u, the clipped value. Line 136 computes the cost from the clipped u:
             costs = angle_normalize(th)**2 + 0.1*thdot**2 + 0.001*(u**2). Line 138 drives
             the velocity update with the clipped u. Line 139 clips the angular velocity to
             ±8. Line 147 returns −costs, with terminated = truncated = False.
             reset(), lines 149–167: θ and θ̇ are uniform in ±(x_init, y_init), defaulting
             to (π, 1.0) (lines 12–13). Lines 154–155 warn that custom bounds can give
             out-of-bound observations.
             The docstring (lines 34–40) gives the action table, torque from −2.0 to 2.0.
             Lines 53–62 give the reward −(θ² + 0.1 θ̇² + 0.001 torque²), with minimum
             −16.2736044 and maximum 0. Lines 68–70 say the episode truncates at 200 steps.
             The docstring never says the action is clipped.
Locators:    lines as given, at tag v1.4.0. The file is identical to the one in
             gymnasium-1.4.0-py3-none-any.whl.
Quote:       line 134, `u = np.clip(u, -self.max_torque, self.max_torque)[0]`. The exact
             code is the evidence that the environment clips internally.
```

A behaviour check, mine and not a source: under gymnasium 1.4.0 through `gym.make("Pendulum-v1")`,
I reset with seed 0 and options {x_init: 0.3, y_init: 0.5}, then took one step with each of
the actions 2.0, 3.0 and 50.0. All three gave the same next state, [0.08874452, 0.13135013],
the same reward, −0.016053, and last_u = 2.0. The actions −2.0 and −7.5 gave the same next
state as each other. No action raised a warning.

### 4. Gymnasium 1.4.0, `gymnasium/envs/__init__.py`

```text
URL:         https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/envs/__init__.py
Kind:        primary. It is the registration that gym.make uses.
Establishes: Pendulum-v1 is registered with max_episode_steps=200, so gym.make adds a
             TimeLimit that truncates at 200 steps.
Paraphrase:  register(id="Pendulum-v1", entry_point="...pendulum:PendulumEnv",
             max_episode_steps=200).
Locators:    lines 48–52.
Quote:       none.
```

### 5. Gymnasium 1.4.0, `gymnasium/utils/passive_env_checker.py`

```text
URL:         https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/utils/passive_env_checker.py
Kind:        primary. It is the checker that gym.make wraps around every environment by
             default.
Establishes: Firsthand: the checker deliberately does not check actions against the action
             space, so an out-of-bound torque reaches Pendulum's step() silently.
Paraphrase:  env_step_passive_checker(env, action) calls env.step(action) without inspecting
             the action. It then checks only the returned tuple, the observation and the
             reward types.
Locators:    function env_step_passive_checker, lines 293–298 (the comment is line 297).
Quote:       "We don't check the action as for some environments then out-of-bounds values
             can be given" (line 297).
```

### 6. Gymnasium 1.4.0, `gymnasium/wrappers/transform_action.py`, class ClipAction

```text
URL:         https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/wrappers/transform_action.py
Kind:        primary.
Establishes: Gymnasium ships a wrapper that clips actions to the wrapped env's Box. Since
             v1.0.0 the wrapper exposes an infinite Box as its own action space.
Paraphrase:  ClipAction applies np.clip(action, low, high) and reports
             Box(−inf, inf, shape, dtype) as its action_space. Change log: "v1.0.0 - Action
             space is updated to infinite bounds as is technically correct".
Locators:    class ClipAction, lines 79–127; change log lines 98–100.
Quote:       none.
```

Use on the page: optional. It shows where a reader's own loop could clip if an environment did
not clip for itself. Pendulum-v1 does not need it.

### 7. Gymnasium documentation, Pendulum page (v1.4.0)

```text
URL:         https://gymnasium.farama.org/v1.4.0/environments/classic_control/pendulum/
Kind:        primary. The Farama Foundation's own documentation, generated from the
             docstring.
Establishes: The documented action space Box(-2.0, 2.0, (1,), float32), the reward, the start
             state and the 200-step truncation. The page has no statement that actions are
             clipped.
Paraphrase:  The summary table gives Action Space Box(-2.0, 2.0, (1,), float32). The sections
             Action Space, Rewards, Starting State and Episode Truncation match the
             docstring. A case-insensitive search of the page's HTML finds no "clip".
Locators:    the summary table; the "Action Space", "Rewards" and "Episode Truncation"
             sections.
Quote:       none.
```

So a reader has to go to the source to learn that Pendulum clips. The documentation alone
does not say so.

### 8. PyPI release records

```text
URL:         https://pypi.org/project/gymnasium/1.4.0/ and https://pypi.org/project/stable-baselines3/2.9.2/
Kind:        primary. PyPI's release records state the versions and upload times.
Establishes: The latest releases a reader installs today, and their constraints.
Paraphrase:  gymnasium 1.4.0 is the latest, uploaded 2026-10-05 (previous: 1.3.0 on
             2026-04-22), and needs Python ≥3.10. stable-baselines3 2.9.2 is the latest,
             uploaded 2026-10-26, and needs Python ≥3.10, gymnasium>=0.29.1,<2.0 and
             torch>=2.8,<3.0. A fresh `pip install stable-baselines3` therefore resolves
             gymnasium 1.4.0.
Locators:    the PyPI JSON API (pypi.org/pypi/<name>/json) and each wheel's METADATA.
Quote:       none.
```

### 9. Stable-Baselines3 2.9.2, `stable_baselines3/common/on_policy_algorithm.py`, `OnPolicyAlgorithm.collect_rollouts`

```text
URL:         https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/common/on_policy_algorithm.py
Kind:        primary. It is the library's own code for A2C and PPO data collection.
Establishes: Firsthand: SB3 clips a sampled Box action before env.step, and stores the
             unclipped action with the log-probability of the unclipped action.
Paraphrase:  Lines 199–203: under no_grad, `actions, values, log_probs = self.policy(obs_tensor)`.
             Lines 206–216: clipped_actions = actions. If the action space is a Box and
             squash_output is False, `np.clip(actions, self.action_space.low,
             self.action_space.high)`, with the comment "clip the actions to avoid out of
             bound error as we are sampling from an unbounded Gaussian distribution". If
             squash_output is True, it calls unscale_action instead.
             Line 218: env.step(clipped_actions).
             Lines 247–254: rollout_buffer.add(self._last_obs, actions, rewards,
             self._last_episode_starts, values, log_probs). Here actions is the unclipped
             array.
Locators:    collect_rollouts, lines 162–268; the cited lines at tag v2.9.2.
Quote:       lines 216 and 249, `clipped_actions = np.clip(actions, ...)` then
             `rollout_buffer.add(self._last_obs, actions, ...)`. The variable names are the
             evidence of what goes where.
```

### 10. Stable-Baselines3 2.9.2, `stable_baselines3/common/policies.py`

```text
URL:         https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/common/policies.py
Kind:        primary.
Establishes: Where the stored log-probability comes from, the defaults for σ, and that
             predict() also clips.
Paraphrase:  ActorCriticPolicy.forward, lines 636–658: actions = distribution.get_actions(),
             then log_prob = distribution.log_prob(actions) on the unclipped sample (line 656).
             evaluate_actions, lines 719–741: recomputes log_prob of the actions it is given,
             which PPO and A2C take from the buffer.
             BasePolicy.predict, lines 372–379: clips to the Box when squash_output is False,
             the evaluation path.
             __init__ defaults: log_std_init = 0.0 (line 457), so σ = 1 at initialisation,
             and squash_output = False (line 460). Line 519 asserts that squash_output=True
             is only available with gSDE (use_sde=True).
             PPO's "MlpPolicy" alias is ActorCriticPolicy (ppo.py line 75).
Locators:    lines as given.
Quote:       none.
```

### 11. Stable-Baselines3 2.9.2, `stable_baselines3/common/distributions.py`, `DiagGaussianDistribution`

```text
URL:         https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/common/distributions.py
Kind:        primary.
Establishes: SB3's default Gaussian policy learns log σ as one free parameter per action
             dimension, independent of the state, and the mean comes from a linear layer.
Paraphrase:  proba_distribution_net, lines 140–153: mean_actions = nn.Linear(latent_dim,
             action_dim), and log_std = nn.Parameter(ones(action_dim) * log_std_init). The
             comment "TODO: allow action dependent std" is at line 151.
             proba_distribution, lines 165–166: std = ones_like(mean) * log_std.exp(), then
             Normal(mean, std).
             log_prob, lines 169–178: Normal.log_prob, summed over action dimensions.
Locators:    class DiagGaussianDistribution, lines 127–206.
Quote:       none.
```

This matches Sutton & Barto's eq. 13.20 with a constant feature x_σ(s) = 1, and Williams's
λ = ln σ.

### 12. Stable-Baselines3 2.9.2, `common/buffers.py` (`RolloutBuffer.add`), `ppo/ppo.py`, `a2c/a2c.py`

```text
URL:         https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/common/buffers.py
             https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/ppo/ppo.py
             https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/a2c/a2c.py
Kind:        primary.
Establishes: The buffer stores the action it is given and its log-probability. The updates
             then score the stored unclipped actions.
Paraphrase:  RolloutBuffer.add (buffers.py lines 440–477) writes self.actions[pos] = action
             and self.log_probs[pos] = log_prob, with no clipping.
             PPO.train (ppo.py lines 208–222): actions = rollout_data.actions, then
             evaluate_actions(observations, actions), then ratio =
             exp(log_prob − rollout_data.old_log_prob).
             A2C.train (a2c.py lines 145–150): the same stored actions go to
             evaluate_actions.
Locators:    lines as given.
Quote:       none.
```

### 13. Stable-Baselines3 2.9.2, `common/off_policy_algorithm.py`, `_sample_action` (contrast)

```text
URL:         https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/common/off_policy_algorithm.py
Kind:        primary.
Establishes: The off-policy algorithms (SAC, TD3, DDPG) store the executed action, scaled to
             [−1, 1], in the replay buffer. They do not store an unclipped Gaussian sample.
Paraphrase:  Lines 412–422: scaled_action = scale_action(unscaled_action). If action noise
             is used, the noisy action is clipped to [−1, 1]. buffer_action = scaled_action,
             and the executed action = unscale_action(scaled_action). The docstring (lines
             396–398) says the buffer stores the "scaled action".
Locators:    _sample_action, lines 379–427.
Quote:       none.
```

This limits the commission's wording "stores the unclipped action" to A2C and PPO.

### 14. Stable-Baselines3 documentation, "Reinforcement Learning Tips and Tricks" (v2.9.2)

```text
URL:         https://stable-baselines3.readthedocs.io/en/v2.9.2/guide/rl_tips.html
Kind:        primary for the maintainers' own stated practice. It is a judgment, not a
             derivation.
Establishes: The SB3 maintainers call clipping a stopgap and recommend squashing or a Beta
             distribution.
Paraphrase:  "Most reinforcement learning algorithms rely on a Gaussian distribution
             (initially centered at 0 with std 1) for continuous actions." The page tells
             custom-environment authors to rescale actions to [−1, 1]. It says the Gaussian
             is unbounded and clipping is "a bandage", and that squashing (as in SAC) or a
             Beta distribution would be better. A note says this does not apply to DDPG and
             TD3.
Locators:    section "Tips and Tricks when creating a custom environment", subsection "Why
             should I normalize the action space?".
Quote:       "That's why clipping is usually used as a bandage to stay in a valid interval.
             A better solution would be to use a squashing function (cf SAC) or a Beta
             distribution (cf issue #112)." The wording is the maintainers' stated position.
```

### 15. Chou, Maturana & Scherer (2017)

```text
URL:         https://proceedings.mlr.press/v70/chou17a.html
Kind:        primary. It is the authors' own analysis and experiments on boundary bias.
Establishes: Firsthand: their bias expressions for two clipping practices, their claim that
             the Gaussian is biased under bounds and the Beta is bias-free, and their
             experiments.
Paraphrase:  Po-Wei Chou, Daniel Maturana, Sebastian Scherer, Robotics Institute, Carnegie
             Mellon University. "Improving Stochastic Policy Gradients in Continuous Control
             with Deep Reinforcement Learning using the Beta Distribution", ICML 2017, PMLR
             70:834–843.
             Abstract, p. 834: bounded actions introduce "a bias when the standard Gaussian
             distribution is used as the stochastic policy". The Beta policy is "bias-free".
             §3.1, p. 837: ∇_μ log π = (a − μ)/σ² and ∇_σ log π = (a − μ)²/σ³ − 1/σ. These
             agree with Williams.
             §3.2, p. 837, names two practices. Approach 1: send the uncapped action, let the
             environment cap it, and use the uncapped action in the gradient. Approach 2:
             cap the action, send it, and use the capped action in the gradient.
             For approach 1, with estimator g′_q = ∇_θ log π_θ(a|s) Q^π(s, a′) and a′ the
             truncated action, the bias is
             E_s[∫_{−∞}^{−h} π∇log π [Q^π(s,−h) − Q^π(s,a)] da
                 + ∫_h^{∞} π∇log π [Q^π(s,h) − Q^π(s,a)] da].
             The paper says this vanishes only when the policy's support lies inside
             [−h, h], "otherwise, there is a bias due to the boundary effect". Figure 2 and
             its text: padding the reward outside the bounds gives "artificially higher
             rewards outside the bounds", which biases the policy toward the boundary.
             p. 838: "as σ grows, bias also increases".
             For approach 2, p. 838, with g″_q = ∇_θ log π_θ(a′|s) Q^π(s, a′), the estimator
             is "even more biased". E_a[∇_θ log π_θ(a′|s) V^π(s)] "no longer integrates to 0",
             so subtracting a baseline adds a second bias.
             Experiments, p. 839: the Gaussian's σ² comes from a softplus, not log σ. There
             is an entropy bonus of 0.001 and γ = 0.995. On Gym's Pendulum-v0 and
             MountainCarContinuous-v0 they use a linear actor on 400 random RBF features and
             a 1-step TD critic. "Beta policies consistently provide faster convergence than
             Gaussian policies". p. 840: for ACER, σ is limited to [10⁻⁴, h].
Locators:    abstract p. 834; §3.1–3.2 pp. 837–838; Figure 2 p. 837; §4.1 and Table 1
             p. 839; Figure 5 p. 840.
Quote:       "Send the action to the environment without capping (truncating) it first, let
             the environment cap it for us, and use the uncapped action to compute the policy
             gradient." (p. 837). This is word for word the practice the commission endorses
             and SB3 implements, and Chou et al. call it biased.
```

### 16. Fujita & Maeda (2018)

```text
URL:         https://proceedings.mlr.press/v80/fujita18a.html
Kind:        primary. It is the authors' own theorems on policy gradients under clipping.
Establishes: Firsthand: when the environment clips (transition and reward depend only on the
             clipped action), the conventional estimator that ignores the bounds is unbiased.
             It also gives a lower-variance unbiased alternative (CAPG).
Paraphrase:  Yasuhiro Fujita and Shin-ichi Maeda, Preferred Networks, Inc. "Clipped Action
             Policy Gradient", ICML 2018, PMLR 80:1597–1606.
             §1, p. 1597: policy gradients for clipped Gaussian policies "are estimated as if
             actions were not clipped (Chou et al., 2017)".
             §2, eq. (1), p. 1598: the sample estimator (1/N) Σ Q(s,u)∇log π(u|s) "is
             unbiased".
             §3, eqs. (4)–(6), p. 1598: the paper assumes P(s′|s,u) = P(s′|s,clip(u)) and
             r(s,u) = r(s,clip(u)), so Q(s,u) = Q(s,clip(u)), which is constant beyond each
             bound.
             Lemma 3.1 and eqs. (9)–(10), pp. 1598–1599: replacing ∇log π(u|s) by
             ∇log Π(α|s) for u ≤ α and by ∇log(1 − Π(β|s)) for u ≥ β leaves the expectation
             unchanged and lowers the variance (Lemmas 3.2–3.3). The paper names this CAPG.
             §3.4, p. 1600: if the reward also penalises out-of-bound actions, eq. (6) fails.
             CAPG then applies only to the next-state term.
             §3.5, p. 1600: CAPG is the policy gradient of the "clipped distribution", a
             truncated density plus point masses at the bounds.
             §4.1 and Figure 1, p. 1601: a continuum-armed bandit on [−1, 1] with r(u) = −|u|
             and batches of 5. The PG and CAPG gradient means "almost overlap". CAPG has the
             lower standard deviation, and the gain fades at σ² = 0.1.
             §5, p. 1604: "a clipped Gaussian policy can easily learn to choose end-values of
             the action bounds with a high probability by moving its mean toward the
             corresponding end".
Locators:    pages and equations as given.
Quote:       "While this estimation is unbiased, its variance is typically high" (§2,
             p. 1598). The wording is the published statement that the conventional
             estimator is unbiased.
```

### 17. The course's own dearer-torque wrapper (`action-discretization`, `pendulum.py` listing)

```text
URL:         /home/user/the-nightly-build/.nb-work/library/library/reinforcement-learning/action-discretization.html
             (the published lesson the commission names; HTML lines 311–320)
Kind:        primary for what the course's own code does.
Establishes: The dearer torque charges the clipped torque, so it keeps Pendulum-v1's
             property that the reward depends only on clip(u).
Paraphrase:  TorqueCost.step calls the env, then u = float(np.clip(action, -2.0, 2.0)[0]) and
             reward -= (cost − 0.001)·u². Defaults: COST = 1.0; NEAR = {"x_init": 0.3,
             "y_init": 0.5}. The listing pins gymnasium==1.4.0.
Locators:    HTML lines 305–320 (constants and class TorqueCost); the prose at lines 119–123.
Quote:       none.
```

## Contradictions

**1. Chou et al. say the commission's estimator is biased (abstract; §3.2, p. 837).** Their
approach 1 is exactly the commission's recipe and SB3's. Their bias expression is nonzero
only if Q^π(s, a) for |a| > h differs from Q^π(s, ±h). In a clipping environment those values
are equal by construction. Pendulum-v1 computes both the next state and the cost from the
clipped torque (pendulum.py lines 134–138). The course's TorqueCost charges the clipped torque
too (source 17). Fujita & Maeda write exactly this condition as eqs. (4)–(6) and call the
conventional estimator unbiased (§2, eq. 1). Chou's Figure 2 shows what their bias is measured
against. It draws a "reward" curve that continues past ±h, and calls the flat padding an "over
estimated reward". Their reference gradient is therefore the gradient for a system whose
reward would keep changing beyond the bounds, not the gradient of the return the bounded
system actually delivers. The page should state Chou's view in its own terms: bounded actions
plus a Gaussian bias the gradient "due to boundary effect", and a Beta policy is "bias-free".
Then it should say which objective the lesson's "unbiased" refers to. The choice of target is
a judgment. The math on each side is internally consistent.

**2. Chou et al. agree with the commission about approach 2 (p. 838).** Taking the
log-probability of the clipped action biases the estimator, and the baseline term
E[∇log π(a′|s)]·V no longer integrates to zero. My quadrature check below shows both
effects.

**3. The objective, not the estimator, can push the mean past a bound.** Chou's "biased
toward boundary" (Figure 2) has a real counterpart: the expected clipped reward at a fixed σ
can be maximised by a mean outside the bounds. Fujita & Maeda §5 (p. 1604) state it from the
other side: a clipped Gaussian chooses end values "by moving its mean toward the
corresponding end". The writer should not imply that unbiasedness keeps μ inside [−2, 2]. My
table below gives one case.

**4. Pendulum's documentation never mentions clipping, and the checker ignores actions.** The
docs (source 7) give Box(-2.0, 2.0, (1,), float32) and nothing more. The internal clip appears
only in the code (line 134). The passive checker deliberately skips action checks (source 5,
line 297), so no warning appears.

**5. "SB3 stores the unclipped action" holds for A2C and PPO only.** It holds for the on-policy
RolloutBuffer with the default squash_output=False (sources 9–12). squash_output=True exists
only with gSDE and uses unscale instead of clip (policies.py line 519; on_policy_algorithm.py
lines 209–212). SB3's off-policy replay buffer stores the executed action scaled to [−1, 1]
(source 13).

**6. SB3's maintainers call clipping "a bandage" (source 14).** That is a practical judgment
about learning performance, not a claim about bias. It recommends squashing or a Beta
distribution, both of which the commission keeps off this page. One sentence and a pointer
covers it.

**7. Notation differs across the sources but the content agrees.** Williams differentiates
with respect to σ. Sutton & Barto, through σ = exp(θ_σᵀx), and SB3 effectively work with
log σ. Chou's experiments use a softplus on σ². Williams's note 2 proposes ln σ himself.

**8. Small internal inconsistencies, for anyone reusing figures.** Sutton & Barto's p. 335 text
says the curves differ in "means and standard deviations", but the legend reads σ² = 0.2, 1.0,
5.0, 0.5, which are variances. Fujita & Maeda's Figure 1 legend says "log std", while §4.1
says θ_Σ is the diagonal of the covariance matrix.

**9. Williams's warning about σ collapsing assumes r ≥ 0 with b = 0 (p. 245).** Pendulum's
reward is ≤ 0. No source here states what happens in that mirror case. Any claim about it
needs the writer's own run.

### Researcher's checks (not sources; rerunnable)

Check A. The setup is a one-step task. Draw a ∼ N(μ, σ²), execute clip(a, −2, 2), and receive
the reward −(clip(a) − 1.8)². All expectations are exact by quadrature, with no sampling.
"sampled" means E[score(a)·r], "clipped" means E[score(clip a)·r], and E[sc(clip)] is the
baseline term, which must be 0 for a baseline to add no bias.

```text
  mu sigma |  exact dmu    sampled    clipped E[sc(clip)] | exact dlogs    sampled    clipped E[sc(clip)]
 0.0   0.5 |    3.59977    3.59977    3.59957     0.00000 |    -0.49943   -0.49943   -0.49856    -0.00012
 1.5   1.0 |    1.11712    1.11712    1.12419    -0.19774 |    -1.23500   -1.23500   -1.21239    -0.40787
 2.5   1.0 |    0.27215    0.27215    0.30005    -0.69780 |    -0.47612   -0.47612   -0.46232    -0.34257
 1.5   2.0 |    1.53675    1.53675    1.42570    -0.13509 |    -2.84843   -2.84843   -1.84235    -0.54124
```

The sampled-action score matches the exact gradient to all five printed decimals in every row.
The clipped-action score misses it whenever samples leave the bounds, and its baseline term is
nonzero. In the last row the log σ gradient is −1.842 against the exact −2.848.

Check B. Same task: the expected clipped reward J at a fixed σ, for three means.

```text
sigma  J(mu=1.8)  J(mu=2.5)    J(mu=4) J(mu->inf)
 0.10    -0.0096    -0.0400    -0.0400    -0.0400
 0.25    -0.0432    -0.0395    -0.0400    -0.0400
 0.50    -0.1408    -0.0422    -0.0400    -0.0400
 1.00    -0.5177    -0.1705    -0.0424    -0.0400
```

For σ ≥ 0.25, a mean of 2.5 or beyond scores better than the reward's own peak at 1.8. So an
unbiased gradient will drive μ past the bound until σ shrinks. Check A's row μ = 2.5 shows the
exact dJ/dμ still positive there, 0.272.

Script for check A (uv run file.py). Check B reuses its J with a loop over μ ∈ {1.8, 2.5, 4.0}.

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
import numpy as np
from scipy import integrate, stats

H, C = 2.0, 1.8

def r(u):
    return -(np.clip(u, -H, H) - C) ** 2

def score(x, mu, s):  # d log N(x; mu, s) / d mu, d / d log s
    return (x - mu) / s**2, (x - mu) ** 2 / s**2 - 1.0

def E(f, mu, s):
    pdf = lambda a: stats.norm.pdf(a, mu, s)
    return integrate.quad(lambda a: pdf(a) * f(a), mu - 12 * s, mu + 12 * s, points=[-H, H], limit=400)[0]

def J(mu, logs):
    return E(r, mu, np.exp(logs))

print(f"{'mu':>4} {'sigma':>5} | {'exact dmu':>10} {'sampled':>10} {'clipped':>10} {'E[sc(clip)]':>11} | {'exact dlogs':>11} {'sampled':>10} {'clipped':>10} {'E[sc(clip)]':>11}")
for mu, s in [(0.0, 0.5), (1.5, 1.0), (2.5, 1.0), (1.5, 2.0)]:
    eps = 1e-5
    ex_mu = (J(mu + eps, np.log(s)) - J(mu - eps, np.log(s))) / (2 * eps)
    ex_ls = (J(mu, np.log(s) + eps) - J(mu, np.log(s) - eps)) / (2 * eps)
    out = []
    for k in (0, 1):
        samp = E(lambda a: score(a, mu, s)[k] * r(a), mu, s)
        clip = E(lambda a: score(np.clip(a, -H, H), mu, s)[k] * r(a), mu, s)
        base = E(lambda a: score(np.clip(a, -H, H), mu, s)[k], mu, s)
        out.append((samp, clip, base))
    print(f"{mu:4.1f} {s:5.1f} | {ex_mu:10.5f} {out[0][0]:10.5f} {out[0][1]:10.5f} {out[0][2]:11.5f} | {ex_ls:11.5f} {out[1][0]:10.5f} {out[1][1]:10.5f} {out[1][2]:11.5f}")
```

## Numbers

```text
Figure: torque bounds −2.0 to 2.0 (N·m; docstring says "torque in N m"), Box shape (1,), float32
Owner:  Gymnasium 1.4.0 pendulum.py, lines 32, 34–40, 104, 121–123
Scope:  per step, Pendulum-v1

Figure: torque cost coefficient 0.001 per unit torque squared, applied to the clipped torque
Owner:  Gymnasium 1.4.0 pendulum.py, line 136
Scope:  per step

Figure: dearer torque cost 1.0 per unit torque squared, applied to the clipped torque
Owner:  course lesson action-discretization, pendulum.py listing (HTML lines 305, 316–319)
Scope:  per step, the course's TorqueCost wrapper

Figure: max_speed 8 rad/s (velocity clipped to ±8), dt 0.05 s, g 10.0, m 1.0, l 1.0
Owner:  Gymnasium 1.4.0 pendulum.py, lines 103–108, 139
Scope:  dynamics constants

Figure: episode truncates at 200 steps
Owner:  Gymnasium 1.4.0 envs/__init__.py, line 51; pendulum.py docstring lines 68–70
Scope:  gym.make("Pendulum-v1")

Figure: per-step reward from −16.2736044 to 0
Owner:  Gymnasium 1.4.0 pendulum.py docstring, lines 60–62
Scope:  original 0.001 torque cost (not the dearer torque)

Figure: default start θ uniform in [−π, π], θ̇ uniform in [−1, 1]; the course's near-upright start uses x_init 0.3, y_init 0.5
Owner:  pendulum.py lines 12–13, 149–162; course lesson NEAR constant (HTML line 306)
Scope:  reset

Figure: gymnasium 1.4.0, uploaded 2026-10-05; stable-baselines3 2.9.2, uploaded 2026-10-26; both need Python ≥3.10
Owner:  PyPI release records
Scope:  latest releases as of 2026-12-15

Figure: SB3 initial log σ = 0.0, so σ = 1.0 at initialisation; one state-independent log σ per action dimension
Owner:  SB3 2.9.2 policies.py line 457; distributions.py lines 150–152
Scope:  A2C/PPO MlpPolicy with Box actions

Figure: P(|a| > 2) = 0.0455 for a ∼ N(0, 1)
Owner:  arithmetic from the standard normal CDF (my computation, not a source figure)
Scope:  fraction of SB3-initialised samples that Pendulum would clip, with μ = 0

Figure: P(|y − μ| < σ) = 0.683, so a sample is 2.15 times as likely to fall inside one σ as outside
Owner:  arithmetic from the normal CDF; Williams p. 244 says "roughly twice as likely"
Scope:  any Gaussian; this decides the sign of the log σ score (y − μ)²/σ² − 1

Figure: Chou et al. experimental settings: entropy multiplier 0.001, γ 0.995, σ² by softplus, 400 RBF features on classic control
Owner:  Chou, Maturana & Scherer (2017), p. 839
Scope:  their experiments only; context, not for reuse
```

Check A and check B values are under Contradictions, with their script.

## Limits

- No named source states the commission's one-sentence claim in those words. It follows from
  Williams's Theorem 1 and Appendix A, Fact 1 (p. 249), and Fujita & Maeda state it outright
  for the clipping case (§2, eq. 1; §3, eqs. 4–6). Sutton & Barto §13.7 says nothing about
  bounds.
- No source refutes Chou et al.'s bias claim. The disagreement is over which objective "the
  true gradient" refers to. The writer must state the objective, and the editor should judge
  the framing, not look for a citation that settles it.
- Williams's proof treats outputs as discrete, saying "it is not a critical assumption"
  (p. 248). The continuous case rests on that remark and on Fujita & Maeda.
- Williams's account of σ during search (§8.2) is for nonassociative tasks, a function of one
  real variable. It fits a bandit warm-up directly. For Pendulum it is an extrapolation that
  the writer's run has to show.
- No source covers the mirror of Williams's warning: all-negative rewards, as on Pendulum,
  with b = 0.
- The Gaussian entropy formula, ½ log(2πe σ²), is not sourced here. It is a standard result
  that depends only on σ.
- I could not open the github.com blob pages from this sandbox (403). Each file was confirmed
  at the same tag through raw.githubusercontent.com and matched the PyPI wheel byte for byte.
  The line numbers are from those files.
- I could not establish whether readers reach the Springer PDF of Williams (1992) without a
  paywall.
- The Gym version behind Chou et al.'s Pendulum-v0 runs is not stated in the paper, so I
  cannot say whether their environment clipped internally.

## Source assets

```text
Asset: Sutton & Barto p. 335, the plot of four normal densities beside eq. 13.18
Shows: how σ changes the width and the peak height of the density; the density can exceed 1
Crop:  keep the legend and both axes; the legend labels are variances (σ²), not the standard deviations the text names
```

```text
Asset: Sutton & Barto p. 336, eq. 13.20 and Exercise 13.4 (typeset equations)
Shows: the log-linear σ and the two eligibility vectors
Crop:  better retyped as an annotated equation than cropped; no figure needed
```

```text
Asset: Williams (1992), pp. 238–239, eq. (12), the σ-eligibility line, eqs. (13)–(14)
Shows: the original Gaussian-unit scores and updates
Crop:  a 1992 scan; retype rather than crop. No figures in the paper bear on this lesson.
```

```text
Asset: Chou, Maturana & Scherer (2017), Figure 2, p. 837
Shows: the reference their "bias" is measured against: a reward curve drawn beyond ±h, the flat "over estimated reward" padding, and the policy shifted toward the boundary
Crop:  keep the legend (reward, over estimated reward, policy distribution, biased policy distribution) and the −h, 0, h ticks; without the ticks the padding cannot be read
```

```text
Asset: Chou, Maturana & Scherer (2017), Figure 5(d), p. 840 (Pendulum-v0, Beta vs Gaussian)
Shows: by eye, the Beta curve ends near −200 and the Gaussian near −250 to −300; no table of numbers
Crop:  keep the legend and axes; context only, since their Gaussian uses a softplus on σ² and a different setup
```

```text
Asset: Fujita & Maeda (2018), Figure 1, p. 1601
Shows: mean and standard deviation of PG vs CAPG gradient estimates for the mean and the σ-parameter, as the policy mean and variance vary; the means overlap (both unbiased) while PG's spread is larger
Crop:  keep all four panels' axes and legends; note that the legend says "log std" while the text says covariance diagonal
```

```text
Asset: Gymnasium Pendulum docs, coordinate diagram (/_static/diagrams/pendulum.png), https://gymnasium.farama.org/v1.4.0/environments/classic_control/pendulum/
Shows: θ, x–y axes and positive torque direction
Crop:  whole diagram; probably unneeded since action-discretization already introduces the environment
```

```text
Asset: Gymnasium 1.4.0 pendulum.py lines 134–139 and SB3 2.9.2 on_policy_algorithm.py lines 206–218 and 247–254
Shows: the clip before the cost and the dynamics; SB3 clipping for env.step and storing the unclipped action and log-probability
Crop:  a short code excerpt, not an image; keep the variable names actions, clipped_actions and log_probs
```

## Discarded

```text
https://people.cs.umass.edu/~barto/courses/cs687/williams92simple.pdf: course-hosted copy of Williams (1992); its text layer is garbled, so I used the published Springer PDF
https://stable-baselines3.readthedocs.io/en/master/guide/rl_tips.html: same paragraph as the v2.9.2 page; recorded the versioned page instead
https://gymnasium.farama.org/environments/classic_control/pendulum/: unversioned docs page, same content as the v1.4.0 page; recorded the versioned page
https://proceedings.mlr.press/v70/chou17a/chou17a-supp.pdf: Chou supplement; only the Fisher information of the Normal and Beta (diag(1/σ², 2/σ²) for the Normal); natural gradients are mention-only in this course
https://raw.githubusercontent.com/openai/gym/v0.9.5/gym/envs/classic_control/pendulum.py: old Gym Pendulum also clips in _step (line 37) and costs the clipped torque (line 39), but the tag dates from 2018-01-24, after Chou et al., so it cannot show what they ran
https://proceedings.mlr.press/v80/fujita18a.html §4.2 (MuJoCo PPO/TRPO results): beyond this lesson; only §2–3, §4.1 and §5 are used
```
