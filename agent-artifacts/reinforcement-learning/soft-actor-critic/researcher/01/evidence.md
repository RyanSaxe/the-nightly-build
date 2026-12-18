# Evidence: reinforcement-learning/soft-actor-critic (researcher 01)

The two Haarnoja papers support each step of the commission's derivation. The policy step is an
information projection, D_KL(π′(·|s) ‖ exp(Q(s,·)/α)/Z(s)). Z is dropped because it depends only on
the state. The reparameterized objective is E[α log π(f(ε;s)|s) − Q(s, f(ε;s))]. Appendix C of both
papers gives the tanh log-likelihood correction. Three findings conflict with the commission's framing,
and the page has to settle each one. First, the papers derive SAC from soft *policy* iteration. Their
critic evaluates the current policy, V(s) = E_π[Q − α log π], and they set this apart from soft
Q-learning, which estimates the optimal Q. The commission instead says SAC replaces soft *value*
iteration's Boltzmann policy. Second, the policy improvement lemma and the convergence theorem are proved
only for finite action spaces (|A| < ∞) and an exact projection, so they guarantee nothing for a Gaussian
policy on Pendulum. Third, the first arXiv version of SAC removed log Z with a baseline inside a
likelihood-ratio gradient, and it used one Q-function and a Gaussian-mixture policy. Reparameterization
and twin critics arrived in the ICML version and arXiv v2. The authors chose reparameterization for
lower variance; it is not what removes Z. Pendulum-v1 behaves the same from Gymnasium 1.0.0 through 1.4.0, the current release
(2026-10-05). The SB3 2.9.2 (2026-10-26) defaults are confirmed in the source, the docs and a smoke run.
SB3 computes the log-probability of the action rescaled to [−1, 1]. Its default target entropy of −1
therefore names a different torque distribution than a target of −1 nat on Pendulum's [−2, 2] scale. The
evidence is thin in two places. No source reports what SB3's defaults score on Pendulum, and no laptop
timing exists. The only timing is one container measurement.

## Sources

### S1. SAC, ICML version (arXiv v2)

```text
URL:         https://arxiv.org/abs/1801.01290v2
             (published version: https://proceedings.mlr.press/v80/haarnoja18b.html, ICML 2018, PMLR 80:1861–1870)
Kind:        primary. Tuomas Haarnoja, Aurick Zhou, Pieter Abbeel and Sergey Levine (Berkeley Artificial
             Intelligence Research, University of California, Berkeley) introduced the algorithm. The paper
             owns the derivation, the lemma and the equations.
Establishes: firsthand: the KL projection, the reason Z is dropped, the policy improvement lemma and its
             scope, the critic objectives (with a separate V network), the reparameterized objective,
             twin Q-functions, the tanh correction, and the hyperparameters.
Paraphrase:  The maximum entropy objective is J(π) = Σ_t E[r(s_t,a_t) + α H(π(·|s_t))] (Eq. 1). After
             Eq. 1 the paper drops α from every later equation, since α "can always be subsumed into the
             reward by scaling it by α^−1". Soft policy evaluation applies
             T^π Q(s,a) = r(s,a) + γ E_{s′}[V(s′)] (Eq. 2) with V(s) = E_{a∼π}[Q(s,a) − log π(a|s)] (Eq. 3).
             Lemma 1 says repeated application converges to the soft Q of π, assuming |A| < ∞. Policy
             improvement restricts π to a set Π (for example Gaussians) and projects with the KL, which the
             paper calls "the information projection":
             π_new = argmin_{π′∈Π} D_KL(π′(·|s) ‖ exp(Q^{π_old}(s,·)) / Z^{π_old}(s)) (Eq. 4).
             Lemma 2 says Q^{π_new} ≥ Q^{π_old} for all (s,a), with |A| < ∞. Theorem 1 says repeated
             evaluation and improvement converge to the best policy in Π, also with |A| < ∞, and the paper
             says the exact form runs "only in the tabular case".
             The practical algorithm has V_ψ, Q_θ (two copies) and π_φ. The value loss is
             J_V(ψ) = E_{s∼D}[½(V_ψ(s) − E_{a∼π_φ}[Q_θ(s,a) − log π_φ(a|s)])²] (Eq. 5). Its gradient (Eq. 6)
             samples actions from the current policy, not the buffer. The Q loss is
             J_Q(θ) = E_{(s,a)∼D}[½(Q_θ(s,a) − Q̂(s,a))²] (Eq. 7) with Q̂ = r + γ E_{s′}[V_ψ̄(s′)] (Eq. 8),
             where ψ̄ is a target V network kept as an exponentially moving average.
             The policy loss is J_π(φ) = E_{s∼D}[D_KL(π_φ(·|s) ‖ exp(Q_θ(s,·))/Z_θ(s))] (Eq. 10). With
             a = f_φ(ε; s) (Eq. 11) it becomes
             J_π(φ) = E_{s∼D, ε∼N}[log π_φ(f_φ(ε;s)|s) − Q_θ(s, f_φ(ε;s))] (Eq. 12), "noted that the
             partition function is independent of φ and can thus be omitted". Eq. 13 is the gradient
             estimator. Reparameterization is chosen over the likelihood-ratio estimator because Q is a
             differentiable network, "resulting in a lower variance estimator".
             The two Q-functions are trained independently. Their minimum is used in the value gradient
             (Eq. 6) and the policy gradient (Eq. 13), "as proposed by Fujimoto et al. (2018)". One
             Q-function can learn Humanoid, but two "significantly speed up training, especially on harder
             tasks".
             Evaluation uses the mean action. The paper calls reward scale "the only hyperparameter that
             requires tuning", read as the inverse of the temperature.
             Appendix C: a = tanh(u) has support (−1, 1), π(a|s) = µ(u|s)|det(da/du)|^−1 (Eq. 20), and
             log π(a|s) = log µ(u|s) − Σ_i log(1 − tanh²(u_i)) (Eq. 21).
             Appendix B.2 proof: J_{π_old}(π_new) ≤ J_{π_old}(π_old) "since we can always choose
             π_new = π_old ∈ Π" (Eq. 17). Because Z "depends only on the state", this reduces to
             E_{a∼π_new}[Q^{π_old}(s,a) − log π_new(a|s)] ≥ V^{π_old}(s) (Eq. 18). Expanding the soft
             Bellman equation repeatedly gives Q^{π_old} ≤ Q^{π_new} (Eq. 19).
Locators:    PDF pages of the v2 PDF, which prints no page numbers. Eq. 1 and the "subsumed" sentence:
             §3.2, p. 3. Eqs. 2–4, Lemma 1, Lemma 2, Theorem 1 and the Z sentence: §4.1, p. 4.
             Eqs. 5–13, Algorithm 1 and the twin-Q paragraph: §4.2, p. 5 (§4.2 starts p. 4).
             Mean-action evaluation: §5 intro, p. 6, and §5.2 "Policy evaluation", p. 7. Reward scale:
             §5.2, pp. 7–8. Appendix A: p. 11. Lemma 1 and 2 proofs (Eqs. 15–19): App. B.1–B.2, p. 11.
             Theorem 1 proof: B.3, p. 12. Tanh: App. C, Eqs. 20–21, p. 12. Hyperparameters: App. D,
             Tables 1–2, p. 13.
Quote:       §4.1, p. 4: "The partition function Z^πold(s_t) normalizes the distribution, and while it is
             intractable in general, it does not contribute to the gradient with respect to the new policy
             and can thus be ignored, as noted in the next section."
             §4.2, p. 5 (after Eq. 12): "we have noted that the partition function is independent of φ and
             can thus be omitted."
             §3.2, p. 3: "we will omit writing the temperature explicitly, as it can always be subsumed into
             the reward by scaling it by α^−1."
```

### S2. SAC, first arXiv version (v1)

```text
URL:         https://arxiv.org/abs/1801.01290v1
Kind:        primary. The same authors' first version (4 Jan 2018). I read it to see how the KL step and Z
             were first handled.
Establishes: firsthand: v1 had no reparameterized objective, no twin Q-functions and no citation of
             Fujimoto et al. It removed log Z through a baseline in a likelihood-ratio gradient.
Paraphrase:  Eq. 4 writes the projection as D_KL(π′(·|s) ‖ exp(Q^{π_old}(s,·) − log Z^{π_old}(s))). Z
             "normalizes the second KL argument" and does not contribute to the gradient. The paper says the
             reparameterization trick suits simple Gaussians, but mixture policies have discrete latent
             variables, so it proposes a likelihood-ratio estimator instead (Eq. 10). Choosing the baseline
             b(s) = V_ψ(s) − log Z_θ(s) − 1 cancels the log-partition function and gives
             ∇̂_φ J_π = ∇_φ log π_φ(a|s)(log π_φ(a|s) − Q_θ(s,a) + V_ψ(s)) (Eq. 11). The policy is a
             mixture of K Gaussians (Eq. 12, §4.3), squashed as in Appendix C. Algorithm 1 updates a single
             Q (θ). In v1, Lemma 2 does not yet carry the |A| < ∞ condition.
Locators:    §4.1 Eq. 4, p. 4. Z sentence: p. 5. §4.2 Eqs. 9–11: pp. 5–6. Mixture: §4.3 Eq. 12, p. 6.
             Tanh: App. C, p. 13. PDF pages.
Quote:       §4.2, p. 6: "We can approximately center the learning signal and eliminate the intractable
             log-partition function by choosing b(s_t) = V_ψ(s_t) − log Z_θ(s_t) − 1"
```

### S3. Soft Actor-Critic Algorithms and Applications (arXiv v2)

```text
URL:         https://arxiv.org/abs/1812.05905v2
Kind:        primary. Tuomas Haarnoja, Aurick Zhou, Kristian Hartikainen, George Tucker, Sehoon Ha, Jie Tan,
             Vikash Kumar, Henry Zhu, Abhishek Gupta, Pieter Abbeel and Sergey Levine (UC Berkeley and
             Google Brain). The same lab's extended account. It owns automatic temperature adjustment and
             the twin-critic, no-V-network form of SAC that libraries implement.
Establishes: firsthand: the KL with α written explicitly, the α-scaled policy objective, the critic
             without a V network, twin critics, the constrained formulation, the α loss and the target
             entropy value.
Paraphrase:  §4 holds the temperature constant. V(s) = E_{a∼π}[Q(s,a) − α log π(a|s)] (Eq. 3). The
             projection is π_new = argmin_{π′∈Π} D_KL(π′(·|s) ‖ exp((1/α) Q^{π_old}(s,·)) / Z^{π_old}(s))
             (Eq. 4; the TeX source confirms the 1/α and the D_KL(first ‖ second) macro). The Z sentence is
             repeated. Lemma 2 and Theorem 1 keep |A| < ∞.
             The critic has no V network. Footnote 1: "In (Haarnoja et al., 2018c) we introduced an
             additional function approximator for the value function, but later found it to be
             unnecessary." The Q loss is J_Q(θ) = E_{(s,a)∼D}[½(Q_θ(s,a) − (r + γ E_{s′}[V_θ̄(s′)]))²]
             (Eq. 5), with V given by Eq. 3. Its gradient (Eq. 6) uses the target
             r + γ(Q_θ̄(s′,a′) − α log π_φ(a′|s′)). θ̄ is an exponentially moving average of θ.
             The policy loss is "the expected KL-divergence in Equation 4 (multiplied by α and ignoring the
             constant log-partition function ...)":
             J_π(φ) = E_{s∼D}[E_{a∼π_φ}[α log π_φ(a|s) − Q_θ(s,a)]] (Eq. 7). Reparameterized:
             J_π(φ) = E_{s∼D, ε∼N}[α log π_φ(f_φ(ε;s)|s) − Q_θ(s, f_φ(ε;s))] (Eq. 9). Eq. 10 is the
             gradient.
             §5 sets up a constrained problem: max E[Σ_t r] s.t. E[−log π_t(a_t|s_t)] ≥ H for all t
             (Eq. 11), where H is "a desired minimum expected entropy". The derivation is done for a finite
             horizon and then approximated for stationary policies. Eq. 17 gives
             α*_t = argmin_{α_t} E[−α_t log π*_t(a_t|s_t; α_t) − α_t H̄].
             §6: two soft Q-functions are trained independently. Their minimum enters the Q gradient (Eq. 6)
             and the policy gradient (Eq. 10), "as proposed by Fujimoto et al. (2018)". α is learned with
             J(α) = E_{a_t∼π_t}[−α log π_t(a_t|s_t) − α H̄] (Eq. 18) by truncated dual gradient descent.
             Algorithm 1 orders the updates as Q, policy, α, then targets θ̄_i ← τθ_i + (1 − τ)θ̄_i.
             Appendix C repeats the tanh correction (Eqs. 25–26). Table 1 lists the entropy target as
             −dim(A), "e.g., −6 for HalfCheetah-v1". The paper gives no derivation of that value.
Locators:    Printed page numbers equal PDF pages. "treat the temperature as a constant": §4 intro, p. 4.
             Eq. 3, Lemma 1, Eq. 4, the Z sentence, Lemma 2, Theorem 1: §4.1, p. 5. Eqs. 5–10 and footnote 1:
             §4.2, p. 6. §5 starts p. 6. Eqs. 11–17: p. 7. Algorithm 1, §6 and Eq. 18: p. 8. Mean-action
             evaluation: §7.1, p. 9. "automatic temperature tuning scheme works well across all the
             environments": §7.1, p. 10. App. B.2: pp. 15–16. App. C Eqs. 25–26: p. 16. App. D Table 1:
             p. 17.
Quote:       §6, p. 8, on α: "While such assumptions do not apply to the case of nonlinear function
             approximators such as neural networks, we found this approach to still work in practice."
             §5, p. 7: "for fully observed MDPs, the policy that optimizes the expected return is
             deterministic, so we expect this constraint to usually be tight and do not need to impose an
             upper bound on the entropy."
```

### S4. TD3 (Fujimoto, van Hoof, Meger), arXiv v3

```text
URL:         https://arxiv.org/abs/1802.09477v3
             (published version: https://proceedings.mlr.press/v80/fujimoto18a.html, ICML 2018, PMLR 80:1587–1596)
Kind:        primary. Scott Fujimoto (McGill University), Herke van Hoof (University of Amsterdam) and David
             Meger (McGill University) introduced Clipped Double Q-learning.
Establishes: firsthand: the clipped double-Q target, which both SAC papers credit to it.
Paraphrase:  Clipped Double Q-learning upper-bounds the less biased estimate by the biased one, so the
             target takes the minimum of two critics: y₁ = r + γ min_{i=1,2} Q_{θ′_i}(s′, π_{φ₁}(s′))
             (Eq. 10). The minimum can underestimate. The authors prefer that because underestimated values
             are not propagated through the policy update. The full TD3 target (Eq. 15) adds clipped noise
             to the target policy's action. TD3's actor uses Q_{θ₁} alone.
             Credit in the SAC papers: S1 §4.2, p. 5; S3 §6, p. 8. Both describe TD3 as "proposed
             concurrently to our method, that first applied the double Q-learning trick to continuous
             control" (S1 §5, p. 6; S3 §7.1, p. 9).
Locators:    §4.2, Eq. 10, p. 4 (PDF page). Eq. 15 and Algorithm 1: §5.3–§6, p. 6.
Quote:       §4.2, p. 4: "With Clipped Double Q-learning, the value target cannot introduce any additional
             overestimation over using the standard Q-learning target."
```

### S5. Gymnasium Pendulum-v1 documentation

```text
URL:         https://gymnasium.farama.org/environments/classic_control/pendulum/
Kind:        primary. The Farama Foundation maintains Gymnasium and documents its own environment.
Establishes: firsthand: action bounds, observation, reward, start state, episode length and version
             history, as of 2026-12-18.
Paraphrase:  The action is a torque in N·m, Box(−2.0, 2.0, (1,), float32), positive counter-clockwise. The
             observation is (cos θ, sin θ, θ̇) with bounds [−1, 1], [−1, 1], [−8, 8]. The reward is
             r = −(θ² + 0.1·θ̇² + 0.001·torque²), with θ normalized to [−π, π] and 0 upright. The minimum
             reward is −(π² + 0.1·8² + 0.001·2²) = −16.2736044 and the maximum is 0. The start is θ uniform
             on [−π, π] and θ̇ uniform on [−1, 1]. "The episode truncates at 200 time steps." g defaults to
             10.0. Version history: "v1: Simplify the math equations, no difference in behavior."
             The live page reproduces the v1.4.0 docstring word for word, including its empty "g: ." line,
             which the main branch has since reworded. So the page describes the current release.
Locators:    sections "Action Space", "Observation Space", "Rewards", "Starting State", "Episode
             Truncation", "Arguments", "Version History".
Quote:       none needed; the figures are listed under Numbers.
```

### S6. Gymnasium source: pendulum.py and the registration, tag v1.4.0

```text
URL:         https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/envs/classic_control/pendulum.py
             https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/envs/__init__.py
             (This session's proxy refuses github.com pages with a 403. I read the identical public files
             through raw.githubusercontent.com at the same tag. The github.com addresses are where the
             files live.)
Kind:        primary. The maintainers' implementation, which decides behavior.
Establishes: firsthand: the environment's dynamics, the clip, the reward, truncation without termination,
             and that behavior has not changed across releases.
Paraphrase:  The constants are max_speed 8, max_torque 2.0, dt 0.05, g 10.0, m 1.0, l 1.0. step() clips the
             action to [−2, 2] (`u = np.clip(u, -self.max_torque, self.max_torque)[0]`). It computes the cost
             from the pre-step θ and θ̇ and the clipped u. It always returns terminated=False and
             truncated=False; the 200-step limit comes from TimeLimit, registered with
             max_episode_steps=200. reset() draws (θ, θ̇) uniformly from [−π, π] × [−1, 1].
             angle_normalize(x) = ((x + π) mod 2π) − π. I diffed pendulum.py at v1.0.0, v1.2.3 and v1.3.0
             against v1.4.0. Only the reset-options docstring example, type hints and the pygame init call
             changed; step(), reset() and the reward are identical. The main branch differs from v1.4.0 only
             in docstring wording ("The episode is truncated at 200 time steps. There is no termination
             condition."). v1.0.0 registers the same max_episode_steps=200.
Locators:    pendulum.py v1.4.0: constructor lines 102–124; clip line 134; cost line 136; dynamics lines
             138–140; return line 147; reset lines 149–167; angle_normalize lines 281–282.
             __init__.py v1.4.0: lines 48–52.
Quote:       pendulum.py line 146: "# truncation=False as the time limit is handled by the `TimeLimit`
             wrapper added during `make`"
```

### S7. Gymnasium release record (PyPI)

```text
URL:         https://pypi.org/project/gymnasium/1.4.0/
Kind:        primary. The maintainers' release record.
Establishes: firsthand: 1.4.0 is the current release on 2026-12-18. It was uploaded 2026-10-05; 1.3.0 was
             uploaded 2026-04-22.
Paraphrase:  as above, from the PyPI JSON release list.
Locators:    release history.
Quote:       none.
```

### S8. Stable-Baselines3 source, tag v2.9.2

```text
URL:         https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/sac/sac.py
             https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/sac/policies.py
             https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/common/distributions.py
             https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/common/off_policy_algorithm.py
             https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/common/buffers.py
             https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/common/vec_env/dummy_vec_env.py
             (read through raw.githubusercontent.com at the same tag, for the reason given in S6)
Kind:        primary. The maintainers' implementation owns its defaults and its exact losses.
Establishes: firsthand: the current SAC defaults and how SB3's losses differ from the papers.
Paraphrase:  Defaults: learning_rate 3e-4, buffer_size 1_000_000, learning_starts 100, batch_size 256,
             tau 0.005, gamma 0.99, train_freq 1, gradient_steps 1, n_steps 1, ent_coef "auto",
             target_update_interval 1, target_entropy "auto".
             "auto" target entropy is −prod(action_space.shape), which is −1.0 for Pendulum.
             ent_coef "auto" starts at 1.0. SB3 optimizes log α with its own Adam at the network learning
             rate, with the comment "we optimize the log of the entropy coeff which is slightly different
             from the paper". The loss is −(log_ent_coef · (log_prob + target_entropy).detach()).mean().
             α is updated at the start of each gradient step, and the critic and actor in that step use the
             α from before that update.
             Critic target: the minimum over the two target critics at (s′, a′ ∼ π), minus α·log π(a′|s′),
             then r + (1 − done)·γ·(...). The critic loss is 0.5·Σ MSE over both critics. The actor loss is
             (α·log π − min over the two current critics at a ∼ π).mean(). After each gradient step the
             targets get a Polyak update with τ.
             The docstring says "we use double q target and not value target". It calls ent_coef "Equivalent
             to inverse of reward scale in the original SAC paper".
             Policy: net_arch [256, 256], ReLU, n_critics 2, log σ clamped to [−20, 2]. The policy is a
             SquashedDiagGaussianDistribution whose log_prob subtracts Σ log(1 − a² + 1e-6), where a is the
             tanh output in [−1, 1]. The deterministic action is tanh(µ).
             Before learning_starts, actions are uniform over the action space. The buffer stores actions
             rescaled to [−1, 1], and predict() maps the policy's [−1, 1] output back to [low, high], here
             [−2, 2]. log_prob never includes that rescaling.
             Timeouts: ReplayBuffer has handle_timeout_termination=True by default and multiplies dones by
             (1 − timeouts). DummyVecEnv sets info["TimeLimit.truncated"] = truncated and not terminated.
             So on Pendulum, where every episode ends by truncation, every target bootstraps.
Locators:    sac.py: docstring lines 30–31 and 60–62; defaults lines 94–123; target entropy lines 172–174;
             log α setup lines 183–193; α loss line 240; critic target lines 254–263; critic loss line 270;
             actor loss lines 282–284; Polyak lines 293–294. policies.py: LOG_STD lines 21–22; clamp line
             164; n_critics line 230; net_arch default lines 244–245. distributions.py: class line 209;
             epsilon line 217; correction line 241; mode lines 254–257. off_policy_algorithm.py: lines
             400–422. buffers.py: line 193 and lines 320–322. dummy_vec_env.py: line 66.
Quote:       sac.py line 240: `ent_coef_loss = -(self.log_ent_coef * (log_prob + self.target_entropy).detach()).mean()`
             distributions.py line 241: `log_prob -= th.sum(th.log(1 - actions**2 + self.epsilon), dim=1)`
```

### S9. Stable-Baselines3 SAC documentation, v2.9.2

```text
URL:         https://stable-baselines3.readthedocs.io/en/v2.9.2/modules/sac.html
Kind:        primary. The maintainers' documentation for the release.
Establishes: firsthand: the documented signature matches the source defaults in S8, plus the maintainers'
             own notes.
Paraphrase:  The page title is "Stable Baselines3 2.9.2 documentation". The class signature lists the same
             defaults as S8. The notes say SAC "incorporates the double Q-learning trick from TD3". They
             say the entropy coefficient "is the equivalent to the inverse of reward scale in the original
             SAC paper". They say SB3 optimizes log α, "consistent with the original implementation", and
             uses ReLU "to match the original paper". The usage example trains on Pendulum-v1 for
             total_timesteps=10000 and warns that "the trained agents may not solve the environments".
Locators:    sections "Notes", "Example", "Parameters".
Quote:       "When automatically adjusting the temperature (alpha/entropy coefficient), we optimize the
             logarithm of the entropy coefficient instead of the entropy coefficient itself."
```

### S10. Stable-Baselines3 changelog and release record

```text
URL:         https://stable-baselines3.readthedocs.io/en/v2.9.2/misc/changelog.html
             https://pypi.org/project/stable-baselines3/2.9.2/
Kind:        primary. The maintainers' release notes.
Establishes: firsthand: 2.9.2 (2026-10-26) is the current release. No SAC behavior changed from 2.8.0
             onward. The supported Gymnasium range covers 1.4.0.
Paraphrase:  2.9.2 is dated 2026-10-26, 2.9.0 2026-06-15 and 2.8.0 2026-04-01. 2.9.0 relaxed Gymnasium to
             ">=0.29.1,<2.0", listed "gymnasium 1.3.0 support" and raised torch to >=2.8. The 2.8.0–2.9.2
             entries change no SAC defaults or losses. 2.9.2 is "the last one supporting Python 3.10".
Locators:    "Release 2.9.2", "Release 2.9.0", "Release 2.8.0".
Quote:       none.
```

### S11. RL Baselines3 Zoo, tuned SAC settings for Pendulum-v1

```text
URL:         https://github.com/DLR-RM/rl-baselines3-zoo/blob/v2.9.2/hyperparams/sac.yml
Kind:        primary. The SB3 maintainers' own tuned hyperparameters. The SB3 docs point to them.
Establishes: firsthand: the Zoo's Pendulum-v1 SAC settings. These are not the library defaults.
Paraphrase:  Pendulum-v1 uses n_timesteps 20000, MlpPolicy and learning_rate 1e-3; everything else stays
             at the defaults. The entry is identical on master and at tag v2.9.2 (rl_zoo3 2.9.2, PyPI,
             2026-10-26).
Locators:    hyperparams/sac.yml, lines 23–28.
Quote:       none.
```

## Contradictions

1. **Where α sits in the KL target.** The commission writes exp(Q/α)/Z. S3 Eq. 4 (p. 5) writes exactly
   that, and S3 Eq. 7 multiplies the KL by α to get E_π[α log π − Q]. S1 Eqs. 4, 10 and 12 have no α,
   because S1 folds the temperature into the reward scale (§3.2, p. 3). A citation of S1 for
   "exp(Q/α)/Z" would point at an equation without α. S3 is also internally inconsistent here: its
   Appendix B.2 proof (Eqs. 21–23, p. 16) is copied from S1 without α.

2. **Which way the KL points.** The commission says "the KL divergence from π to exp(Q/α)/Z". Both papers
   minimize D_KL(π′ ‖ exp(Q/α)/Z), an expectation under π′ that they call the information projection (S1
   §4.1, p. 4; S3 §4.1, p. 5; the S3 TeX macro expands to D_KL(first ‖ second)). Under the common reading,
   "the KL from P to Q" means D_KL(Q ‖ P), which is the opposite direction. The page should write the
   direction in symbols. My reasoning: only D_KL(π ‖ ·) is an expectation over the policy's own samples,
   which turns log Z into an additive constant.

3. **Soft value iteration versus soft policy iteration.** The commission says SAC "replaces soft value
   iteration's exact Boltzmann policy". The papers derive SAC from soft policy iteration. They set it
   apart from methods that estimate the optimal Q. S1 §2, p. 3, on soft Q-learning: "it is not a true
   actor-critic algorithm: the Q-function is estimating the optimal Q-function, and the actor does not
   directly affect the Q-function except through the data distribution." S1 §3.2, p. 3: "Prior methods
   have proposed directly solving for the optimal Q-function ... we instead evaluate the Q-function of the
   current policy." In SAC's critic target, V(s′) is E_{a′∼π}[Q(s′,a′) − α log π(a′|s′)] (S3 Eqs. 3 and
   6), not α log ∫ exp(Q(s′,a′)/α) da′.
   My algebra, not a source claim, checked numerically under Checks:
   E_π[Q − α log π] = α log Z − α·D_KL(π ‖ exp(Q/α)/Z).
   So SAC's critic target equals yesterday's log-sum-exp backup only when π is the Boltzmann policy, and
   the KL is exactly the shortfall. This fits the commission's "the critic is soft policy evaluation from
   samples". It does not fit presenting the critic as an approximation of the soft-optimal backup.

4. **The policy improvement lemma does not cover Pendulum.** In S1 v2 and S3, Lemma 2 and Theorem 1 assume
   |A| < ∞. B.1 says the assumption keeps the entropy-augmented reward bounded. The lemma also assumes the
   exact minimizer over Π, while SAC takes stochastic gradient steps on a continuous action. The page can
   motivate the KL step with the lemma, but cannot claim it guarantees improvement on Pendulum. My reading
   of the B.2 proof, which the authors do not state: the proof uses only J_{π_old}(π_new) ≤ J_{π_old}(π_old)
   (Eq. 17), so in the finite case any policy with lower KL than π_old improves on it, not only the
   minimizer.

5. **What makes Z drop out.** S1 v2 says Z is "independent of φ" (p. 5). Its proof says Z "depends only
   on the state" (p. 11). The commission says Z "does not depend on the action". All three state the same
   fact. But S2 (v1) removed log Z with a baseline inside a likelihood-ratio gradient (pp. 5–6), with no
   reparameterization. S1 v2 chooses reparameterization only because it gives "a lower variance estimator"
   when Q is differentiable (p. 5). The page should keep the two facts separate: Z goes because it is
   constant in a, and reparameterization is how the gradient reaches Q through the sampled action.

6. **Where the twin-critic minimum enters.** S1 v2 uses the minimum in the V-network gradient (Eq. 6) and
   the policy gradient (Eq. 13); its Q target uses V_ψ̄ instead. S3 uses it in the Q target (Eq. 6) and the
   policy gradient (Eq. 10). TD3 uses it only in the target, and its actor follows Q_{θ₁} (S4 p. 4 and
   p. 6). SB3 follows S3 (S8, sac.py lines 257–259 and 282–284). S2 (arXiv v1, Jan 2018) has one
   Q-function. Twin critics appear in the ICML version (PMLR PDF, July 2018; I checked it has the twin-Q
   paragraph and the reparameterized objective) and in arXiv v2 (Aug 2018). TD3's arXiv v1 is dated
   Feb 2018.

7. **The α loss in the paper versus SB3.** S3 Eq. 18 takes the gradient of E[−α log π − αH̄] with respect
   to α. SB3 minimizes −log α·(log π + H̄) with the bracket detached, a gradient step on log α. SB3's code
   comment calls this "slightly different from the paper", and its docs call it "consistent with the
   original implementation". Both statements hold. My algebra: ∂/∂α of Eq. 18 and ∂/∂(log α) of SB3's loss
   both equal E[−log π] − H̄. So in both, α falls when the estimated entropy is above the target and rises
   when it is below. The update order also differs. S3's Algorithm 1 updates Q, then the policy, then α.
   SB3 updates α first, and that step's critic and actor use the α from before the update.

8. **The entropy target and the action scale.** S3 Table 1 gives −dim(A) without derivation. Appendix C
   puts the squashed action on (−1, 1), and Pendulum's torque runs over [−2, 2]. SB3's log_prob is the
   density of the [−1, 1] action; the rescaling to torque happens outside it (S8). My algebra: if
   torque = 2·tanh(u), then log π_torque = log π_unit − log 2, so entropy on the torque scale is entropy on
   the unit scale plus log 2 ≈ 0.693 nats per dimension. SB3's target of −1 on the unit scale is −0.307
   nats on the torque scale. A from-scratch agent that takes log-probabilities of the torque and sets the
   target to −1 aims at a distribution half as wide as SB3's. For scale, a Gaussian with entropy −1 nat
   has σ ≈ 0.089. A reference run against SB3 needs both agents to measure entropy on the same scale.

9. **Benchmarks.** The commission names "SAC's Atari/MuJoCo benchmark claims". Neither SAC paper reports
   Atari. Both report MuJoCo (Gym v1 and v2, and rllab Humanoid). S3 adds the Minitaur and D'Claw robots.
   S3's claim that automatic tuning "works well across all the environments" (p. 10) is a MuJoCo claim the
   lesson does not test.

10. **Printed errors not to copy.** S1 Eq. 9 and S3 Eq. 6 write ∇_θ Q_θ(a_t, s_t), with the arguments
    swapped. S3 Eq. 7 writes Q_θ(s_t, s_t), and the TeX source has the same typo. S3 §5 writes H in
    Eqs. 11–16 and H̄ in Eqs. 17–18 for the same target. S1 p. 7 says "Larger reward magnitudes correspond
    to lower entries", meaning entropies.

11. **Terminology and evaluation.** The papers call the target update an "exponentially moving average"
    (S3 p. 6 and Algorithm 1); SB3 calls it a "Polyak update". The papers evaluate with "the mean action".
    With tanh, SB3's deterministic action is tanh(µ), which is not the mean of the squashed distribution.

12. **The clip that tanh replaces.** No contradiction. Pendulum's step() still clips the torque (S6, line
    134). With torque = 2·tanh(u), |torque| < 2, so the clip never binds and the reward's torque term sees
    the policy's action unchanged. Pendulum also has no termination, so a from-scratch critic must not
    zero the bootstrap at the 200-step cut.

## Numbers

```text
Figure: action space Box(−2.0, 2.0, (1,), float32); torque in N·m, positive counter-clockwise
Owner:  S5 (docs), S6 (pendulum.py lines 104, 121–123)
Scope:  Pendulum-v1, Gymnasium 1.0.0–1.4.0
```
```text
Figure: reward r = −(θ² + 0.1·θ̇² + 0.001·u²); θ normalized to [−π, π]; computed from the pre-step state and the clipped u
Owner:  S5; S6 line 136
Scope:  per step
```
```text
Figure: minimum per-step reward −16.2736044; maximum 0
Owner:  S5
Scope:  per step. Derived by me: 200 × −16.2736044 = −3254.72, the lowest possible episode return.
```
```text
Figure: episode truncates at 200 steps (TimeLimit, max_episode_steps=200); no termination
Owner:  S5; S6 (__init__.py lines 48–52; pendulum.py line 147)
Scope:  per episode; dt = 0.05 s, so 10 s of simulated time
```
```text
Figure: start state θ ∼ U[−π, π], θ̇ ∼ U[−1, 1]; observation bounds [−1,1], [−1,1], [−8,8]; max speed 8 rad/s; g 10.0, m 1.0, l 1.0
Owner:  S5; S6 lines 102–124 and 149–162
Scope:  defaults of gym.make("Pendulum-v1")
```
```text
Figure: Gymnasium 1.4.0, uploaded 2026-10-05 (current on 2026-12-18)
Owner:  S7
Scope:  PyPI release history
```
```text
Figure: SB3 2.9.2, released 2026-10-26 (current on 2026-12-18); rl_zoo3 2.9.2, same date
Owner:  S10; PyPI
Scope:  release history
```
```text
Figure: SB3 SAC defaults: lr 3e-4; buffer 1,000,000; learning_starts 100; batch 256; tau 0.005; gamma 0.99; train_freq 1; gradient_steps 1; ent_coef "auto" (initial α 1.0, Adam on log α); target_entropy "auto" = −1.0 on Pendulum; net_arch [256, 256] ReLU; 2 critics; log σ ∈ [−20, 2]; squash epsilon 1e-6
Owner:  S8 (sac.py lines 94–123, 172–193; policies.py; distributions.py), S9
Scope:  SAC("MlpPolicy", env) with no overrides, SB3 2.9.2
```
```text
Figure: RL Zoo Pendulum-v1 SAC: n_timesteps 20000, learning_rate 1e-3, other settings default
Owner:  S11
Scope:  tuned settings, rl-baselines3-zoo v2.9.2
```
```text
Figure: SAC paper hyperparameters: Adam, lr 3·10^−4, γ 0.99, buffer 10^6, 2 hidden layers × 256 units, batch 256, ReLU, τ 0.005, target update interval 1, 1 gradient step; entropy target −dim(A)
Owner:  S3 App. D Table 1, p. 17 (S1 App. D Table 1, p. 13 has the same shared values, without the entropy target)
Scope:  the papers' MuJoCo runs
```
```text
Figure: reward scale (inverse temperature) 5 for Hopper, Walker2d, HalfCheetah and Ant; 20 for Humanoid-v1; 10 for Humanoid (rllab)
Owner:  S1 App. D Table 2, p. 13
Scope:  fixed-α SAC, MuJoCo. Implied α = 1/scale (S8, S9 call ent_coef the inverse of reward scale), so 0.2 on four tasks. That implied value is my derivation.
```
```text
Figure: 2,000 SB3 SAC steps (100 warm-up, then one gradient step per environment step) took 18.4 s
Owner:  researcher's smoke run (Checks, item 2)
Scope:  one run, seed 0, 4-vCPU Intel Xeon @ 2.10 GHz container, torch 2.16.0+cpu, Python 3.13. Not a laptop.
        By linear extrapolation, 20,000 steps take about 3 minutes on this machine.
```
```text
Figure: log 2 = 0.693 nats (entropy gap between the [−1, 1] and [−2, 2] action scales, per dimension); σ = 0.089 for a Gaussian with entropy −1 nat
Owner:  researcher's algebra (Contradictions 8)
Scope:  one action dimension
```

## Checks

1. **The KL identity behind Contradiction 3.** I integrated numerically on a grid (a ∈ [−6, 6], 200,001
   points) with Q(a) = −4(a − 0.5)² + cos 3a, α = 0.3 and π = N(0.3, 0.4²). E_π[Q − α log π] = −0.346636.
   α log Z − α·KL = −0.346636, with α log Z = 0.179759 and KL = 1.754649. The two sides agree to 1e-15.
2. **SB3 2.9.2 runs on Gymnasium 1.4.0 with the defaults claimed.** Script (`uv run check_sb3.py`):
   ```python
   # /// script
   # requires-python = ">=3.11"
   # dependencies = ["stable-baselines3==2.9.2", "gymnasium==1.4.0", "torch>=2.8"]
   # [tool.uv.sources]
   # torch = { index = "pytorch-cpu" }
   # [[tool.uv.index]]
   # name = "pytorch-cpu"
   # url = "https://download.pytorch.org/whl/cpu"
   # explicit = true
   # ///
   import time
   import gymnasium as gym
   import stable_baselines3 as sb3
   from stable_baselines3 import SAC
   env = gym.make("Pendulum-v1")
   print("sb3", sb3.__version__, "gymnasium", gym.__version__)
   print("action_space", env.action_space, "max_episode_steps", env.spec.max_episode_steps)
   m = SAC("MlpPolicy", env, seed=0, verbose=0)
   print("target_entropy", m.target_entropy, "init ent_coef", float(m.log_ent_coef.exp()))
   print("learning_starts", m.learning_starts, "tau", m.tau, "gamma", m.gamma, "batch", m.batch_size, "lr", m.learning_rate, "buffer", m.buffer_size)
   print("net_arch", m.policy.net_arch, "n_critics", m.policy.critic_kwargs.get("n_critics"))
   print("handle_timeout_termination", m.replay_buffer.handle_timeout_termination)
   t = time.time(); m.learn(2000); print("2000 steps secs", round(time.time() - t, 1))
   ```
   Output:
   ```text
   sb3 2.9.2 gymnasium 1.4.0
   action_space Box(-2.0, 2.0, (1,), float32) max_episode_steps 200
   target_entropy -1.0 init ent_coef 1.0
   learning_starts 100 tau 0.005 gamma 0.99 batch 256 lr 0.0003 buffer 1000000
   net_arch [256, 256] n_critics 2
   handle_timeout_termination True
   2000 steps secs 18.4
   ```
3. **Pendulum is unchanged.** I diffed pendulum.py at v1.0.0, v1.2.3 and v1.3.0 against v1.4.0, and
   v1.4.0 against main (S6). Only docstrings, type hints and the pygame init line changed.

## Limits

- No source and no run of mine shows what SB3's defaults score on Pendulum-v1, or how many steps they
  need. The SB3 docs warn their 10,000-step example "may not solve" it. The writer's reference run has to
  establish this.
- The only timing is 18.4 s for 2,000 steps on a 4-vCPU container. It is not a laptop measurement.
- SB3's changelog lists "gymnasium 1.3.0 support". Compatibility with 1.4.0 rests on my single 2,000-step
  smoke run, not on a maintainer statement.
- Neither paper says how to scale the tanh output to bounds other than (−1, 1). The log 2 term for
  Pendulum's [−2, 2] torque and its effect on the target entropy are my derivation from S8's code and the
  change-of-variables formula.
- Neither paper justifies the entropy target −dim(A). S3 only lists it in a hyperparameter table.
- No source establishes a policy improvement guarantee for continuous actions or for one gradient step.
  The lemma is proved for |A| < ∞ and an exact projection only.
- The automatic α method has no convergence guarantee with neural networks; S3 says the dual-descent
  assumptions "do not apply" there.
- I could not open github.com pages through this session's proxy (403). I read the same public files at
  the same tags through raw.githubusercontent.com. Line numbers refer to those tagged files.
- Per the brief, I did not read the course's earlier lessons. The commission's statements about
  `maximum-entropy-rl` and `gaussian-policies` are taken as given.

## Source assets

```text
Asset: S1 Algorithm 1 "Soft Actor-Critic" (§4.2, p. 5) and S3 Algorithm 1 (p. 8)
Shows: the full loop in one box. S3's version is the form the lesson's code follows: two Q updates, the
       policy update, the α update, then Polyak targets. S1's version shows the extra V network.
Crop:  keep the whole algorithm box with its caption line. Omit the surrounding columns. If one is used,
       take S3's, since the code has no V network.
```
```text
Asset: S3 Eq. 4 with the Z sentence below it (§4.1, p. 5)
Shows: the KL projection with exp((1/α)Q)/Z and the authors' statement that Z can be ignored, in their
       typesetting
Crop:  keep Eq. 4 and the full sentence "The partition function ... can thus be ignored." Omit Lemma 2
       unless the page also shows its |A| < ∞ condition.
```
```text
Asset: S1 Appendix C, Eqs. 20–21 (p. 12), the same as S3 Appendix C, Eqs. 25–26 (p. 16)
Shows: the change of variables for a = tanh(u) and the per-dimension log(1 − tanh² u_i) correction
Crop:  keep both equations and the sentence giving support (−1, 1). Retaining that sentence makes the
       [−2, 2] rescaling visibly the writer's addition.
```
```text
Asset: S1 Figure 3(b), "Reward Scale" on Ant-v1 (p. 8)
Shows: the same algorithm with reward scale (inverse α) 1, 3, 10, 30 and 100: small scales learn little,
       large scales learn fast then stall
Crop:  keep panel (b), its axes and legend, and the caption sentence for (b). It is a MuJoCo result, so the
       caption must attribute it to the paper and not present it as checked. Optional; use it only if the
       page motivates automatic α.
```
```text
Asset: S4 Eq. 10 (§4.2, p. 4)
Shows: the clipped double-Q target
Crop:  None needed. A one-sentence credit with the typeset target is enough; no capture.
```
```text
Asset: Gymnasium Pendulum coordinate diagram (S5 page, "Description"; file /_static/diagrams/pendulum.png)
Shows: θ = 0 upright and torque positive counter-clockwise
Crop:  whole diagram. Likely redundant if `gaussian-policies` already drew the pendulum.
```
SB3 (S8–S11): None found.

## Discarded

```text
https://stable-baselines3.readthedocs.io/en/master/modules/sac.html: development docs labelled 2.10.0a0, not the current release; the v2.9.2 page (S9) has the same signature and notes
https://stable-baselines3.readthedocs.io/en/stable/modules/sac.html: returns 404; v2.9.2 page used instead
https://github.com/Farama-Foundation/Gymnasium/blob/main/gymnasium/envs/classic_control/pendulum.py: unreleased docstring rewording only; v1.4.0 (S6) is the release
https://arxiv.org/abs/1802.09477v3 §5.2–§5.3 (delayed policy updates, target policy smoothing): read and excluded; the brief allows only the clipped double-Q credit and the commission bars teaching TD3
https://arxiv.org/abs/1812.05905v2 §7.2–§7.3 (Minitaur, D'Claw): read; real-robot results the lesson cannot check and does not need
https://github.com/DLR-RM/rl-baselines3-zoo/blob/master/hyperparams/sac.yml: same Pendulum-v1 entry as the v2.9.2 tag (S11); the tag is the stable citation
```
