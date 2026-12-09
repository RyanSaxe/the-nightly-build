# Evidence: reinforcement-learning/generalized-advantage-estimation (researcher 01)

The sources support the lesson's mechanics. Schulman et al. define GAE(γ, λ) as the
(1 − λ)λ^(k−1)-weighted average of k-step advantage estimates and show it telescopes
to Σ (γλ)^l δ_{t+l} (arXiv 1506.02438v6, eqs 11–16). They state that λ = 1 is γ-just
whatever the critic and that λ < 1 adds bias only when the critic is wrong (p. 5).
Sutton and Barto give the λ-return (eqs 12.2, 12.3), its truncated form at a data horizon
(eq 12.9), its form as a sum of TD errors (eq 12.10), and its recursive form with
termination built in (eq 12.18). Together these anchor A_t = δ_t + γλ A_{t+1} and both
episode ends. Neither the paper nor the book prints that backward recursion as an
equation. It appears only as code (OpenAI baselines `ppo2/runner.py` L56–65, CleanRL
`ppo.py` L222–230, SB3 `buffers.py` L426–435). CleanRL treats truncation as
termination. Its authors chose this on purpose and say so. SB3 v2.9.2 bootstraps
truncated episodes correctly, provided its VecEnv sets `TimeLimit.truncated`. Practice
uses λ = 0.95 by default, and the one large empirical study recommends 0.9.

Three findings bear on the commission. The first matters most. (1) The sentence "a
critic error k steps ahead enters with weight (γλ)^k" is wrong. That weight belongs to
the TD error δ_{t+k}. The critic's value k ≥ 1 steps ahead enters with
γ^k λ^(k−1)(1 − λ). (2) In the commission's own case, a critic 50 too high in every cell
at γ = 1, raising λ from 0 does not shrink the bias. It spreads the bias from cell 9 to
every cell, and the summed bias grows from 15.0 at λ = 0 to 72.0 at λ = 0.95, then drops
to 0 at λ = 1 (exact computation below). Critic errors that differ between cells do
shrink steadily with λ. (3) The hallway's λ = 1 end was measured in
`one-step-actor-critic` (check_bias.py's REINFORCE column), not in
`baselines-for-reinforce`, which ran on the switched corridor. The evidence is thin
on λ choice in discrete or small environments. Every primary λ study I found uses
MuJoCo-style continuous control or cart-pole.

## Sources

### Schulman, Moritz, Levine, Jordan, Abbeel, GAE paper

```text
URL:         https://arxiv.org/abs/1506.02438 (v6, 20 Oct 2018; PDF https://arxiv.org/pdf/1506.02438v6, 14 pp.; "Published as a conference paper at ICLR 2016"). Read from the PDF and the arXiv LaTeX source.
Kind:        primary. The authors define GAE and state its bias properties. They own those claims.
Establishes: firsthand: the definition, the telescoping algebra, the γ-just definition and the bias statements for λ = 0, 1 and 0 < λ < 1, the reward-shaping reading of λ, and their own λ results on cart-pole and 3D robots. The paper does not derive or print the backward recursion. It does not discuss truncated episodes or segment ends.
Locators:    §2 Preliminaries pp. 2–3, eqs 1–8, Definition 1 (eq 7), Proposition 1 (proof in App. B). §3 Advantage function estimation pp. 4–5, eqs 9–19. §4 Interpretation as reward shaping pp. 5–6, eqs 20–27. §6.1 algorithm box p. 8. §6.2.2 p. 9. §6.3.1–6.3.3 pp. 9–10, Figs 2–4. §7 Discussion p. 11.
```

Paraphrase, in order of use:

- **Undiscounted problem, γ as a knob** (§2, p. 2). The objective is the undiscounted
  total reward. γ "will appear below as an algorithm parameter that adjusts a
  bias-variance tradeoff." The policy-gradient sum (eq 1, eq 6) has no γ^t factor on step
  t. That matches CleanRL and SB3, which also omit it. The course's one-step actor-critic
  kept I = γ^t, which makes no difference at the hallway's γ = 1.
- **γ-just** (Definition 1, eq 7, p. 3). Â_t is γ-just if
  E[Â_t ∇θ log πθ(a_t | s_t)] = E[A^{π,γ}(s_t, a_t) ∇θ log πθ(a_t | s_t)].
  Proposition 1 (p. 3): Â_t is γ-just if it equals Q_t − b_t, where Q_t is unbiased for
  Q^{π,γ}(s_t, a_t) and b_t depends only on states and actions before a_t.
- **TD residual** (p. 4, eq 10): δ^V_t = r_t + γV(s_{t+1}) − V(s_t). With V = V^{π,γ} its
  expectation is A^{π,γ}(s_t, a_t). Quote: "However, this estimator is only γ-just for
  V = V^{π,γ}, otherwise it will yield biased policy gradient estimates."
- **k-step estimators and telescoping** (eqs 11–14, p. 4):
  Â^(k)_t := Σ_{l=0}^{k−1} γ^l δ^V_{t+l} = −V(s_t) + r_t + γr_{t+1} + … + γ^(k−1) r_{t+k−1} + γ^k V(s_{t+k}).
  Quote: "These equations result from a telescoping sum, and we see that Â^(k)_t involves a
  k-step estimate of the returns, minus a baseline term −V(s_t)." On bias (p. 4): "the bias
  generally becomes smaller as k → ∞, since the term γ^k V(s_{t+k}) becomes more heavily
  discounted, and the term −V(s_t) does not affect the bias." The word is "generally".
  Eq 15 (p. 4) gives k → ∞: −V(s_t) + Σ γ^l r_{t+l}, "simply the empirical returns minus
  the value function baseline."
- **Definition of GAE** (eq 16, p. 5). Quote: "The generalized advantage estimator
  GAE(γ, λ) is defined as the exponentially-weighted average of these k-step estimators".
  Â^{GAE(γ,λ)}_t := (1 − λ)(Â^(1)_t + λÂ^(2)_t + λ²Â^(3)_t + …). The paper then regroups by
  δ, sums each geometric series (1 + λ + λ² + … = 1/(1 − λ), λ + λ² + … = λ/(1 − λ), …),
  and reaches = Σ_{l=0}^∞ (γλ)^l δ^V_{t+l}. All five lines of the derivation are printed
  in eq 16.
- **Relation to TD(λ)** (p. 5). Quote: "The construction we used above is closely
  analogous to the one used to define TD(λ) (Sutton & Barto, 1998), however TD(λ) is an
  estimator of the value function, whereas here we are estimating the advantage function."
- **Special cases** (eqs 17–18, p. 5): GAE(γ, 0) is δ_t = r_t + γV(s_{t+1}) − V(s_t).
  GAE(γ, 1) is Σ γ^l δ_{t+l} = Σ γ^l r_{t+l} − V(s_t).
- **What λ trades** (p. 5). Quote, the bias statement: "GAE(γ, 1) is γ-just regardless of
  the accuracy of V, but it has high variance due to the sum of terms. GAE(γ, 0) is γ-just
  for V = V^{π,γ} and otherwise induces bias, but it typically has much lower variance. The
  generalized advantage estimator for 0 < λ < 1 makes a compromise between bias and
  variance, controlled by parameter λ." Next paragraph, quote: "Taking γ < 1 introduces
  bias into the policy gradient estimate, regardless of the value function's accuracy. On
  the other hand, λ < 1 introduces bias only when the value function is inaccurate.
  Empirically, we find that the best value of λ is much lower than the best value of γ,
  likely because λ introduces far less bias than γ for a reasonably accurate value
  function." Eq 19 (p. 5) gives the resulting gradient estimate, "where equality holds when
  λ = 1." The paper calls this an "intuitive but informal analysis" (§7, p. 11). It never
  claims the bias falls monotonically in λ.
- **λ as a steeper discount after shaping** (§4, eq 25 and last paragraph, p. 6).
  Σ (γλ)^l r̃(s_{t+l}, a_t, s_{t+l+1}) = Σ (γλ)^l δ^V_{t+l} with Φ = V. Quote: "reshape
  the rewards using V to shrink the temporal extent of the response function, and then
  introduce a “steeper” discount γλ to cut off the noise arising from long delays, i.e.,
  ignore terms ∇θ log πθ(a_t | s_t) δ^V_{t+l} where l ≫ 1/(1 − γλ)." The response function
  is χ(l; s_t, a_t) = E[r_{t+l} | s_t, a_t] − E[r_{t+l} | s_t] (eq 26).
- **Bias is the worse error** (§1, p. 1). Quote: "bias is more pernicious—even with an
  unlimited number of samples, bias can cause the algorithm to fail to converge, or to
  converge to a poor solution that is not even a local optimum."
- **Prior art** (§1 contributions, p. 2). Quote: "While the formula has been proposed in
  prior work (Kimura & Kobayashi, 1998; Wawrzyński, 2009), our analysis is novel". Write
  that Schulman et al. named and analysed GAE, not that they invented the formula.
- **Algorithm** (§6.1 box, p. 8). "Compute Â_t = Σ_{l=0}^∞ (γλ)^l δ^V_{t+l} at all
  timesteps", with no rule for where a batch ends. The policy update uses V_{φi} before the
  value function is refitted. Quote: "Additional bias would have been introduced if we
  updated the value function first."
- **Their λ results.** Cart-pole (§6.3.1, p. 9): "the best results are obtained at
  intermediate values of the parameters: γ ∈ [0.96, 0.99] and λ ∈ [0.92, 0.99]" (21
  seeds). 3D biped (§6.3.2, p. 10): "γ ∈ [0.99, 0.995], λ ∈ [0.96, 0.99]" (9 seeds).
  Discussion (§7, p. 11), quote: "choosing an appropriate intermediate value of λ in the
  range [0.9, 0.99] usually results in the best performance." Also §7: "we found
  empirically that the one-step return (λ = 0) leads to excessive bias and poor
  performance".
- **Time limit in their tasks** (§6.2.2, p. 9): "Each episode was terminated after 2000
  timesteps if the robot had not reached a terminal state beforehand." The paper does not
  say whether these cut episodes were bootstrapped.
- **Notation to translate.** The paper indexes rewards as r_t, the reward after a_t. The
  course and Sutton and Barto write R_{t+1}. The paper's delay index is l, and it writes
  V for the approximate value function.

### Sutton and Barto, Reinforcement Learning: An Introduction, 2nd ed., Chapter 12 (and §13.5)

```text
URL:         http://incompleteideas.net/book/RLbook2020.pdf (copyright page: "© 2018, 2020", second edition, MIT Press; licensed CC BY-NC-ND 2.0). The book page http://incompleteideas.net/book/the-book-2nd.html returned 503 during this run, and the PDF returned 200 application/pdf. HTTPS to the same host failed TLS from here, so cite the http URL.
Kind:        primary. The authors define the λ-return and own their own equations and exercises.
Establishes: firsthand: the λ-return definition and weights, the episodic form, the truncated λ-return at a horizon, the λ-return as a sum of TD errors, the recursive λ-return with termination, TD(λ)'s backward view, and the sentence extending actor-critic to λ-returns. The book poses the plain-λ recursion as Exercise 12.1 and does not print its answer. The general recursion with γ_t, λ_t is printed as eq 12.18.
Locators:    printed page numbers below. In the PDF, printed page p is PDF page p + 22.
```

Paraphrase:

- **n-step return, function-approximation form** (§12.1, eq 12.1, p. 288):
  G_{t:t+n} ≐ R_{t+1} + γR_{t+2} + ⋯ + γ^(n−1) R_{t+n} + γ^n v̂(S_{t+n}, w_{t+n−1}), for 0 ≤ t ≤ T − n.
- **λ-return** (§12.1, eq 12.2, p. 289): G^λ_t ≐ (1 − λ) Σ_{n=1}^∞ λ^(n−1) G_{t:t+n}. Quote
  (p. 289): "This average contains all the n-step updates, each weighted proportionally to
  λ^(n−1) (where λ ∈ [0, 1)), and is normalized by a factor of 1 − λ to ensure that the
  weights sum to 1". Quote (pp. 289–290): "The one-step return is given the largest weight,
  1 − λ; the two-step return is given the next largest weight, (1 − λ)λ; the three-step
  return is given the weight (1 − λ)λ²; and so on. The weight fades by λ with each
  additional step. After a terminal state has been reached, all subsequent n-step returns
  are equal to the conventional return, G_t."
- **Episodic form** (eq 12.3, p. 290):
  G^λ_t = (1 − λ) Σ_{n=1}^{T−t−1} λ^(n−1) G_{t:t+n} + λ^(T−t−1) G_t. Quote (p. 290): "Thus,
  for λ = 1, updating according to the λ-return is a Monte Carlo algorithm. On the other
  hand, if λ = 0, then the λ-return reduces to G_{t:t+1}, the one-step return."
- **Exercises.** Exercise 12.1 (p. 290) asks for the recursive form of the λ-return from
  eqs 12.2 and 12.1. Exercise 12.2 (p. 290) asks for the half-life τ_λ of the weights.
  Exercise 12.3 (p. 295) asks to show that the off-line λ-return error G^λ_t − v̂(S_t) is a
  sum of TD errors (12.6) for fixed w. None of the answers is printed. The algebra gives
  G^λ_t = R_{t+1} + γ[(1 − λ)v̂(S_{t+1}) + λG^λ_{t+1}] and τ_λ = ln(1/2)/ln λ, about 6.6
  steps at λ = 0.9 and 13.5 at λ = 0.95. That arithmetic is mine, not the book's.
- **TD(λ) backward view** (mention only; §12.2, eqs 12.5–12.7, pp. 292–293):
  z_{−1} ≐ 0, z_t ≐ γλz_{t−1} + ∇v̂(S_t, w_t). δ_t ≐ R_{t+1} + γv̂(S_{t+1}, w_t) − v̂(S_t, w_t).
  w_{t+1} ≐ w_t + αδ_t z_t. The boxed algorithm requires v̂(terminal, ·) = 0.
- **Truncated λ-return** (§12.3, eq 12.9, p. 296):
  G^λ_{t:h} ≐ (1 − λ) Σ_{n=1}^{h−t−1} λ^(n−1) G_{t:t+n} + λ^(h−t−1) G_{t:h}, 0 ≤ t < h ≤ T.
  Quote: "it is clear that the horizon h is playing the same role as was previously played
  by T, the time of termination. Whereas in the λ-return there is a residual weight given
  to the conventional return G_t, here it is given to the longest available n-step return,
  G_{t:h}". G_{t:h} bootstraps from v̂(S_h). So a time limit or a rollout boundary is
  handled by giving the leftover weight to the bootstrapped return. This is exactly what
  GAE code computes at a cut. Also p. 296: the dependence on later rewards falls "by γλ for
  each step of delay."
- **λ-return as a sum of TD errors** (eq 12.10, p. 297):
  G^λ_{t:t+k} = v̂(S_t, w_{t−1}) + Σ_{i=t}^{t+k−1} (γλ)^(i−t) δ′_i, with
  δ′_t ≐ R_{t+1} + γv̂(S_{t+1}, w_t) − v̂(S_t, w_{t−1}). Exercise 12.5 (p. 297), quote:
  "Several times in this book (often in exercises) we have established that returns can be
  written as sums of TD errors if the value function is held constant." With w held fixed,
  12.10 is GAE's eq 16 written for the λ-return: G^λ_{t:h} − v̂(S_t) = Σ (γλ)^(i−t) δ_i.
- **Recursive λ-return with termination** (§12.8, eqs 12.17–12.18, p. 308):
  G_t ≐ R_{t+1} + γ_{t+1} G_{t+1} (12.17), and
  G^{λs}_t ≐ R_{t+1} + γ_{t+1}((1 − λ_{t+1}) v̂(S_{t+1}, w_t) + λ_{t+1} G^{λs}_{t+1}) (12.18).
  The text says γ_{t+1} "is zero if the next state is terminal" and "An erstwhile terminal
  state becomes a state at which γ(s) = 0". With constant λ, subtract v̂(S_t) from 12.18
  and you get A_t = δ_t + γλA_{t+1}. A zero γ_{t+1} removes both the bootstrap and the
  continuation, which is what `nextnonterminal` does in the code. Exercise 12.7 (p. 309)
  asks for the truncated versions, and no answer is printed.
- **λ-returns for the actor** (§13.5, pp. 331–332). The one-step actor-critic update is
  eqs 13.12–13.14 (p. 331). Quote (p. 332): "The generalizations to the forward view of
  n-step methods and then to a λ-return algorithm are straightforward. The one-step return
  in (13.12) is merely replaced by G_{t:t+n} or G^λ_t respectively. The backward view of
  the λ-return algorithm is also straightforward, using separate eligibility traces for the
  actor and critic". Also p. 331: "the actor would be biased even if the critic was learned
  by a Monte Carlo method" (already quoted in `one-step-actor-critic`).
- **Figures.** Figure 12.1 (p. 289) is the TD(λ) backup diagram with weights 1 − λ,
  (1 − λ)λ, (1 − λ)λ², … and λ^(T−t−1) on the full return. Figure 12.2 (p. 290) shows the
  weights fading by λ, "total area = 1", with the residual λ^(T−t−1) at T. Figure 12.3
  (p. 291) is the off-line λ-return on the 19-state random walk. `n-step-returns` already
  points to it.

### CleanRL `cleanrl/ppo.py` (reference code, pinned)

```text
URL:         https://github.com/vwxyzjn/cleanrl/blob/fe8d8a03c41a7ef5b523e2e354bd01c363e786bb/cleanrl/ppo.py
Kind:        primary. The file is the artifact under examination.
Establishes: how CleanRL computes GAE and what it does at termination and truncation, at commit fe8d8a03 (master HEAD, committed 2026-04-20). ppo.py was last changed in e421c2e5 (2023-11-27). The repo pins gymnasium==0.29.1 (pyproject.toml L18). CleanRL's last PyPI release, 1.2.0 (2023-05-22), predates this file's current form, so pin it by commit, not by release.
Locators:    Args.gamma L49 (0.99), Args.gae_lambda L51 (0.95), "the lambda for the general advantage estimation". Rollout loop L192–215: dones[step] = next_done L195, env step L205, next_done = np.logical_or(terminations, truncations) L206. GAE block L217–231 ("# bootstrap value if not done" L217, backward loop L222–230, returns = advantages + values L231).
```

Paraphrase. After `num_steps` moves per env, the code computes `next_value` for the
observation after the segment (L219). Then it walks backward (L222). At the last step
it uses `nextnonterminal = 1.0 - next_done` and `nextvalues = next_value` (L223–225).
Elsewhere it uses `1.0 - dones[t + 1]` and `values[t + 1]` (L227–228). Then
`delta = rewards[t] + gamma * nextvalues * nextnonterminal - values[t]` (L229) and
`advantages[t] = lastgaelam = delta + gamma * gae_lambda * nextnonterminal * lastgaelam`
(L230). `dones[t+1]` means "the observation at t+1 starts a new episode". One flag
therefore zeroes the bootstrap value and cuts the λ-trace. At a segment boundary without
a done, the code bootstraps from V(next_obs). That is S&B's truncated λ-return at
horizon h, and it is correct.

**Truncation: mishandled, by design.** L206 sets `next_done` true when the episode was
truncated as well as when it terminated. At a time-limit step the code computes
δ_t = r_t − V(s_t) instead of r_t + γV(s_final) − V(s_t). It also cuts the trace there.
Every earlier step in that episode therefore inherits the missing γV(s_final) with
weight (γλ)^k through L230. The final observation is not available in any case. Gymnasium
0.29's vector env resets in the same step, so `next_obs` is already the new episode's first
observation. ppo.py never reads `infos["final_observation"]`. In the hallway, where values
are negative, this would make the move that hits the time limit look better than it is,
by |V(s_final)|.

Contrast inside the same repo: `cleanrl/dqn.py` at the same commit (L183–188) swaps in
`infos["final_observation"]` for truncated envs before storing the transition. Its
comment reads "handle `final_observation`". The repo knows the distinction and leaves
PPO as it is.

### Huang, Dossa, Raffin, Kanervisto, Wang, "The 37 Implementation Details of Proximal Policy Optimization"

```text
URL:         https://iclr-blog-track.github.io/2022/03/25/ppo-implementation-details/ (ICLR Blog Track, 2022-03-25). Read from the raw HTML.
Kind:        primary for the authors' own design choice in CleanRL's ppo.py (Huang is CleanRL's author). Secondary as a description of OpenAI baselines.
Establishes: that treating truncation as termination in CleanRL's PPO is deliberate, made to reproduce openai/baselines' ppo2. Also that returns = advantages + values is the TD(λ) target.
Locators:    "13 core implementation details", item "Generalized Advantage Estimation (ppo2/runner.py#L56-L65)", sub-items "Value bootstrap" and "A note on truncation", and "TD(λ) return estimation".
Quote:       "While the PPO implementation does not estimate value of the terminal state in the truncated environments, we (intuitively) should. Nonetheless, for high-fidelity reproduction, we did not implement the correct handling for truncated environments."
```

Also, quote: "PPO implements the return target as returns = advantages + values, which
corresponds to TD(λ) for value estimation (where Monte Carlo estimation is a special case
when λ=1)." The post also attributes to Andrychowicz et al. (2021) the finding that GAE
beats N-step returns ("decision C6, figure 44 and 40"). Those figure numbers match the
arXiv v1 numbering I read.

### Stable-Baselines3 v2.9.2 (reference code, pinned)

```text
URL:         https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/common/buffers.py
             https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/common/on_policy_algorithm.py
             https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/common/vec_env/dummy_vec_env.py
             https://github.com/DLR-RM/stable-baselines3/pull/658
Kind:        primary. The code is the artifact under examination. PR #658 is the maintainers' own change record.
Establishes: SB3's GAE recursion and its truncation bootstrap. v2.9.2 is the tag on commit 0cdcd200 (2026-10-26) and the latest PyPI release at the time of reading. buffers.py, on_policy_algorithm.py and ppo.py are unchanged on master through 95a40163 (2026-11-28). setup.py L82 requires gymnasium>=0.29.1,<2.0.
Locators:    buffers.py: class RolloutBuffer L343, gae_lambda constructor default 1 (L381), compute_returns_and_advantage L403–438 (docstring L404–421, backward loop L425–435, returns = advantages + values L438).
             on_policy_algorithm.py: OnPolicyAlgorithm.collect_rollouts L162–268, env.step L218, timeout block L234–245, rollout_buffer.add L247–254, _last_episode_starts = dones L256, last values L260, compute call L262.
             dummy_vec_env.py: DummyVecEnv.step_wait L56–73 (dones = terminated or truncated L63, "TimeLimit.truncated" = truncated and not terminated L66, "terminal_observation" saved L70). subproc_vec_env.py L38 and L41 do the same. vec_normalize.py L203–204 normalizes terminal_observation.
             ppo.py L88–89: gamma 0.99, gae_lambda 0.95. a2c.py L72–73: gamma 0.99, gae_lambda 1.0.
```

Paraphrase. `compute_returns_and_advantage` (L425–435) runs the same backward loop as
CleanRL. It uses `next_non_terminal = 1.0 - dones` and `last_values` at the last step,
and `1.0 - self.episode_starts[step + 1]` and `self.values[step + 1]` elsewhere. Then
`last_gae_lam = delta + gamma * gae_lambda * next_non_terminal * last_gae_lam`. The
docstring (L409–411) says gae_lambda = 1.0 gives "Monte-Carlo advantage estimate
(A(s) = R - V(S)) where R is the sum of discounted reward with value bootstrap (because we
don't always have full episode)". L414–415: "TD(1) is Monte-Carlo estimate" and "TD(0) is
one-step estimate with bootstrapping".

**Truncation: handled.** In `collect_rollouts` (L234–245, comment "Handle timeout by
bootstrapping with value function / see GitHub issue #633") the code checks each env that
is done. If its info has a `terminal_observation` and `TimeLimit.truncated` is true, the
code computes V(terminal_observation) and does `rewards[idx] += self.gamma *
terminal_value` before storing the step. The GAE loop then zeroes the next value and cuts
the trace at that step, as for a termination. The net δ_t is r_t + γV(s_final) − V(s_t),
and A_t = δ_t. That is S&B's truncated λ-return with the horizon at the cut, which is
correct. The buffer's stored reward includes the bootstrap. If both flags are true,
`TimeLimit.truncated` is false (L66), so the step is treated as a termination, which is
also correct. One caveat: a custom VecEnv that never sets `TimeLimit.truncated` or
`terminal_observation` falls back silently to treating truncation as termination. PR #658,
"Add timeout handling for on-policy algorithms", was merged by araffin on 2021-11-16 and
closes #633.

### OpenAI baselines `ppo2` (PPO's reference implementation; mention only)

```text
URL:         https://github.com/openai/baselines/blob/ea25b9e8b234e6ee1bca43083f8f3cf974143998/baselines/ppo2/runner.py
             https://github.com/openai/baselines/blob/ea25b9e8b234e6ee1bca43083f8f3cf974143998/baselines/ppo2/ppo2.py
Kind:        primary. This is the reference code that the PPO paper's results came from, per the blog above. ea25b9e8 (2020-01-31) is the repo's HEAD.
Establishes: the original backward GAE loop and the default λ.
Locators:    runner.py L50 (last_values), L56–65 (the backward loop, identical in shape to CleanRL's), L65 mb_returns = mb_advs + mb_values. ppo2.py L22: learn(..., gamma=0.99, lam=0.95, ...).
```

### Schulman, Wolski, Dhariwal, Radford, Klimov, "Proximal Policy Optimization Algorithms"

```text
URL:         https://arxiv.org/abs/1707.06347 (v2, 28 Aug 2017; 12 pp.)
Kind:        primary for PPO's published hyperparameters and its finite-segment GAE.
Establishes: λ = 0.95 in all three published settings, and the truncated GAE used on fixed-length segments.
Locators:    §5 p. 5, eqs 10–12. App. A p. 10, Table 3 (MuJoCo: λ 0.95, γ 0.99, horizon 2048), Table 4 (Roboschool: λ 0.95), Table 5 (Atari: λ 0.95, horizon 128).
Quote:       "Generalizing this choice, we can use a truncated version of generalized advantage estimation, which reduces to Equation (10) when λ = 1"
```

Eq 11 prints Â_t = δ_t + (γλ)δ_{t+1} + ⋯ + (γλ)^(T−t+1) δ_{T−1}. Eq 10 prints
γ^(T−t+1) r_{T−1}. Both exponents should be T − t − 1, since the last term in a sum
starting at δ_t with ratio γλ that ends at δ_{T−1} carries (γλ)^(T−1−t). Do not copy eq 11
as printed. I checked this against the rendered page 5, not only the text extraction.

### Andrychowicz et al., "What Matters In On-Policy Reinforcement Learning? A Large-Scale Empirical Study"

```text
URL:         https://arxiv.org/abs/2006.05990 (v1, 10 Jun 2020, 48 pp.; the only arXiv version). Authors: Marcin Andrychowicz, Anton Raichuk, Piotr Stańczyk, Manu Orsini, Sertan Girgin, Raphael Marinier, Léonard Hussenot, Matthieu Geist, Olivier Pietquin, Marcin Michalski, Sylvain Gelly, Olivier Bachem (Google Research, Brain Team). Published at ICLR 2021 (https://openreview.net/forum?id=nIAxjsniDzg). That page and its PDF were gated by a browser check and not read, so section and figure numbers below are from arXiv v1.
Kind:        primary. The authors ran the study and own its findings.
Establishes: the empirical recommendation λ = 0.9 for GAE in PPO-style training on five MuJoCo tasks, and that GAE beat N-step returns.
Locators:    §3.4 "Advantage Estimation", p. 6. App. C Table 2, p. 17 (default GAE λ (C8) = 0.95). App. G.1, p. 31 (design). Figs 40 and 44 (GAE vs N-step vs V-trace). Fig. 45, p. 33 (GAE λ, C8).
Quote:       "Recommendation. Use GAE with λ = 0.9 but neither Huber loss nor PPO-style value loss clipping."
```

Paraphrase. §3.4 (p. 6) says GAE and V-trace "appear to perform better than N-step
returns", and that "λ = 0.9 (C8, C9) performed well regardless of whether GAE (Fig. 45)
or V-trace (Fig. 49) was used on all tasks but tuning this value per environment may lead
to modest performance gains." Design (App. G.1, p. 31): for each of 5 environments
(Ant-v1, HalfCheetah-v1, Hopper-v1, Humanoid-v1, Walker2d-v1) the authors sampled 4,000
configurations, with GAE λ drawn from {0.8, 0.9, 0.95, 0.99}, and trained 3 seeds each.
λ = 1 was not among GAE's options. N-step N ∈ {1, 3, 10, 1,000,000} covers the Monte Carlo
end. My reading of Fig. 45 (p. 33): λ = 0.9 has the largest share of top-5% configurations
pooled over all tasks, about 0.35. Humanoid-v1 and Ant-v1 favour 0.8, the smallest value
tried. Walker2d-v1 and HalfCheetah-v1 favour 0.9, and Hopper-v1 is level between 0.9 and
0.95. These are bar heights read by eye, so cite the direction and not the values.

### Earlier lessons (via `nb history --show`, for symbols and numbers only)

```text
URL:         library records reinforcement-learning/one-step-actor-critic (2026-12-08), baselines-for-reinforce, n-step-returns (2026-11-10), termination-and-truncation, learning-values-from-samples, semi-gradient-td, reinforce-and-the-policy-gradient
Kind:        primary for what the course has printed. These are the paper's own lessons and their printed output.
Establishes: the hallway's definition and numbers, the course's notation, and what is already derived.
```

- **one-step-actor-critic** printed `hallway.py` complete, with inline metadata
  `gymnasium==1.4.0`, `numpy==2.5.5`. The hallway has N = 10 cells, start cell 0, slip
  0.2, a wall at cell 0, and a door right of cell 9. Every move pays −1, γ = 1, and
  `make(cap=1000)` wraps it in a TimeLimit. Exports: N, START, SLIP, LEFT, RIGHT, OUT,
  outcomes, Hallway, make, policy, lookahead, solve, best_values. Notation: δ_t =
  R_{t+1} + γv̂(S_{t+1}) − v̂(S_t), e(s) = v̂(s) − v_π(s), ē(s, a), η(s), q̂. Its bias
  term is γ Σ_s η(s) Σ_a ∇π(a | s) ē(s, a), and per cell
  η(s)π(R | s)π(L | s)[q̂(s, R) − q̂(s, L)]. Printed numbers are in Numbers below.
- **baselines-for-reinforce** used the switched corridor (3 cells, p = 0.5, v0 = −12),
  not the hallway. Its headline numbers are SD 27.1 → 16.7 with b = −12.
- **n-step-returns** already derived G_{t:t+n} − V(S_t) = Σ_{k=t}^{t+n−1} γ^(k−t) δ_k with
  fixed estimates, and the recursion G_{t:t+n} = R_{t+1} + γG_{t+1:t+n} with
  G_{t+n:t+n} = V(S_{t+n}). It cites S&B §7.1 and points to §12.1 pp. 288–291 and
  Fig. 12.3. The telescoping in this lesson can start from that result.
- **termination-and-truncation** teaches the Gymnasium 1.4.0 flags, partial-episode
  bootstrapping (Pardo et al. 2018, eqs 5–6), `TimeLimit(env, max_episode_steps=…)`, and
  that terminated wins when both flags are true. Its code uses
  `stop = terminated or (cut_is_terminal and truncated)`.
- **learning-values-from-samples** has the section "The TD errors add up to Monte Carlo's
  correction". **reinforce-and-the-policy-gradient** discusses dropping γ^t
  (Nota and Thomas).

## Contradictions

1. **Commission vs the algebra: the weight on a critic error k steps ahead.** The
   commission says "A critic error k steps ahead enters with weight (γλ)^k." By GAE eq 14,
   V(s_{t+k}) appears only in Â^(k)_t, with coefficient γ^k, and eq 16 weights Â^(k)_t by
   (1 − λ)λ^(k−1). S&B eqs 12.1–12.2 give the same. So with v̂ = v_π + e and e = 0 past
   termination, the error part of A_t is
   −e(S_t) + Σ_{k≥1} γ^k λ^(k−1)(1 − λ) e(S_{t+k}).
   At λ = 0 this reduces to the course's γē (only k = 1). At λ = 1 only −e(S_t) remains,
   which acts as a baseline. (γλ)^k is the weight on the TD error δ_{t+k}, and each TD error
   contains two critic values. The weights on future critic values sum to
   γ(1 − λ)/(1 − γλ) over an unending episode. That sum falls with λ when γ < 1. At γ = 1
   it equals 1 for every λ < 1, so raising λ spreads the weight further ahead without
   shrinking it. What then removes bias is that the two actions' futures become alike, the
   paper's response-function argument (§4, p. 6), plus termination, where e = 0.

2. **Commission vs the hallway: does a larger λ shrink the +50 critic's bias?** It does
   not, until λ reaches 1. I computed the exact average GAE actor update per cell at the
   uniform policy (script below). I confirmed λ = 0.9 by Monte Carlo: 20,000 episodes,
   seed 0, all ten cells within about 1.5 standard errors of the exact values.
   Average update for θ[cell, right] at θ = 0, γ = 1, with critic and policy held fixed:

   ```text
   cell              0      1      2      3      4      5      6      7      8      9   sum|bias|
   gradient       6.00  16.20  24.00  29.40  32.40  33.00  31.20  27.00  20.40  11.40
   +50, λ=0       6.00  16.20  24.00  29.40  32.40  33.00  31.20  27.00  20.40  -3.60    15.00
   +50, λ=0.5     6.00  16.20  23.99  29.36  32.28  32.64  30.13  24.00  12.94  -2.52    25.98
   +50, λ=0.8     5.89  15.85  23.32  28.18  30.29  29.49  25.58  18.56   9.15   0.15    44.54
   +50, λ=0.9     5.49  14.73  21.50  25.68  27.19  26.01  22.25  16.28   8.99   2.29    60.58
   +50, λ=0.95    4.92  13.20  19.24  22.96  24.36  23.49  20.54  15.88  10.12   4.28    72.01
   +50, λ=0.99    4.70  12.66  18.69  22.76  24.89  25.10  23.43  19.98  14.82   8.11    55.87
   +50, λ=1       6.00  16.20  24.00  29.40  32.40  33.00  31.20  27.00  20.40  11.40     0.00
   ```

   Mechanism, which I checked to 1e−13 against the table: with γ = 1 and error c in every
   non-terminal cell, the error part of A_t is −c·λ^(T−t−1), where T is the termination
   time. The bias in cell s is therefore −c·η(s)π(R|s)π(L|s)·(E[λ^(T−t−1) | s, R] −
   E[λ^(T−t−1) | s, L]). At λ = 0 the factor is nonzero only where the next move can end
   the episode, which is cell 9 and matches the earlier lesson. At 0 < λ < 1 the factor is
   nonzero wherever the two moves differ in how soon they end the episode, which is every
   cell. At λ = 1 it is constant and drops out. Cell 9's own bias does shrink with λ
   (−15.00, −13.92, −9.11 and −7.12 at λ = 0, 0.5, 0.9, 0.95). So "a larger λ shrinks the
   bias" holds for cell 9 alone, and it holds in total for errors that differ between cells:

   ```text
   sum|bias| by λ          0       0.5     0.8     0.9     0.95    0.99    1
   cell 8 only, 10 low     12.00   9.14    6.63    4.75    2.95    0.55    0
   N(0,10²) errors, seed 0 124.72  64.36   27.59   14.62   7.96    1.96    0
   zero critic             231.00  230.48  227.44  220.10  203.63  120.38  0
   ```

   (Seeds 1 and 2 of the random-error critic fall the same way.) The zero critic's actor
   gets almost nothing until λ nears 1. At λ = 0.95 its largest component is 4.23,
   against a gradient of 27.0 in cell 7. Every TD error is −1, so only λ^(steps to the
   door) differs between the actions. The writer can keep the +50 case if the lesson shows
   what it does, but it cannot illustrate "larger λ, less bias" without contradicting its
   own output.

3. **Commission vs the record: where the λ = 1 end was measured.** The commission says
   "`baselines-for-reinforce` measured the λ = 1 end". That lesson ran on the switched
   corridor. On the hallway, both ends were measured in `one-step-actor-critic`'s
   check_bias.py, over 100,000 episodes, three critics, REINFORCE and actor-critic columns.
   With γ = 1 and episodes run to the door, its REINFORCE column is GAE(1, 1) and its
   actor-critic column is GAE(1, 0). Link `one-step-actor-critic` for both ends, and
   `baselines-for-reinforce` only for the idea of a baseline.

4. **Variance is not strictly monotone in λ in the hallway.** This is a Monte Carlo
   check, 10,000 episodes each on seeds 1 and 2, using check_bias.py's measure (the square
   root of the ten components' summed variances). Exact critic: 82, 79, 87, 106, 141, 272
   and 461–467 at λ = 0, 0.5, 0.8, 0.9, 0.95, 0.99, 1. +50 critic: 82, 78–79, 81, 92, 116,
   255, 541–544. Zero critic: 5, 10, 26, 49–50, 92–93, 298–299, 689–690. The λ = 0 and
   λ = 1 values reproduce check_bias.py's 82, 461, 542 and 690. The dip from 82 to 79 at
   λ = 0.5 repeats on both seeds. "A larger λ admits more noise" holds from about λ = 0.5
   up.

5. **GAE paper, internal: the cart-pole λ range.** The §6.3.1 text (p. 9) gives
   λ ∈ [0.92, 0.99]. The Figure 2 caption (p. 10) gives "intermediate values of λ in the
   range [0.92, 0.98]". §7 (p. 11) says [0.9, 0.99] "usually" works best.

6. **GAE paper, internal: the quadruped and standing conditions.** §6.3.3 (p. 10) says
   "fixing γ = 0.995 but varying λ = {0, 0.96}". The Figure 3 (right) and Figure 4 legends
   show λ = 1 and λ = 0.96 plus "No value fn". The same paragraph then compares "λ = 0.96
   and λ = 1". The text's "0" is likely a typo for 1. Do not cite a λ = 0 condition on
   those tasks.

7. **PPO paper eqs 10–11 exponents.** See the PPO source entry. The exponent T − t + 1
   should be T − t − 1.

8. **λ = 1 is γ-just only for full episodes.** The paper's statement assumes the sum runs
   to the end of the episode (eq 18). Code that bootstraps at a segment or time-limit cut
   gives, at λ = 1, the n-step return to the cut (SB3 docstring L409–411, "with value
   bootstrap (because we don't always have full episode)"). That still depends on the
   critic at the cut. The hallway's cap of 1,000 almost never cuts the uniform policy:
   P(more than 1,000 moves) = 1.7e−5 by matrix power. With a cap of 200 it is 0.134, and
   with a cap of 110 it is 0.368. To show truncation, the writer needs a smaller cap than
   `make()`'s default.

### Check script (throwaway; numpy only; reproduces the first table above)

```python
import numpy as np
N, SLIP = 10, 0.2
pi = np.full((N, 2), 0.5)                      # uniform policy; 0 = left, 1 = right
Pa = np.zeros((N, 2, N)); ra = -np.ones((N, 2))  # every move pays -1
for c in range(N):
    for a, step in ((0, -1), (1, 1)):
        for p, mv in ((1 - SLIP, step), (SLIP, -step)):
            nxt = max(c + mv, 0)
            if nxt < N:                        # nxt == N is through the door
                Pa[c, a, nxt] += p
P = (pi[:, :, None] * Pa).sum(1)
v = np.linalg.solve(np.eye(N) - P, (pi * ra).sum(1))         # v_pi
eta = np.linalg.solve((np.eye(N) - P).T, np.eye(N)[0])        # visits from cell 0
def update(vhat, lam):
    """eta(s) pi(R|s) pi(L|s) (E[A|s,R] - E[A|s,L]) with A = sum_k lam^k delta_{t+k}."""
    dsa = ra + Pa @ vhat - vhat[:, None]                      # E[delta_t | s, a]
    tail = np.linalg.solve(np.eye(N) - lam * P, (pi * dsa).sum(1))
    A = dsa + lam * Pa @ tail                                 # E[A_t | s, a]
    return eta * pi[:, 1] * pi[:, 0] * (A[:, 1] - A[:, 0])
grad = update(v, 0.0)
for lam in (0.0, 0.5, 0.8, 0.9, 0.95, 0.99, 1.0):
    u = update(v + 50, lam)
    print(lam, np.round(u, 2), round(np.abs(u - grad).sum(), 2))
```

With the exact critic, `update(v, λ)` equals the gradient at every λ (max deviation
1e−14), as γ-justness predicts.

## Numbers

```text
Figure: GAE(γ, λ) = Σ_{l≥0} (γλ)^l δ_{t+l}; weight on k-step estimator (1 − λ)λ^(k−1)
Owner:  Schulman et al., arXiv 1506.02438v6, eq 16, p. 5
Scope:  definition; infinite or terminating horizon
```

```text
Figure: λ-return weights 1 − λ, (1 − λ)λ, (1 − λ)λ², …; residual λ^(T−t−1) on G_t
Owner:  Sutton and Barto 2nd ed., eqs 12.2–12.3, pp. 289–290; Fig. 12.2
Scope:  episodic, termination at T
```

```text
Figure: coefficient on the critic's value k ≥ 1 steps ahead in A_t: γ^k λ^(k−1)(1 − λ); on the current state: −1
Owner:  derived from GAE eqs 14 and 16 (and S&B 12.1–12.2); not printed in either source
Scope:  any k before termination; e = 0 at and after termination
```

```text
Figure: λ (GAE parameter) = 0.95, γ = 0.99, in PPO's published MuJoCo, Roboschool and Atari settings
Owner:  Schulman et al. 2017, arXiv 1707.06347v2, Tables 3–5, p. 10
Scope:  all three benchmark settings in that paper
```

```text
Figure: default gae_lambda = 0.95 (CleanRL ppo.py L51; SB3 PPO ppo.py L89; baselines ppo2 lam=0.95 ppo2.py L22); SB3 A2C default gae_lambda = 1.0 (a2c.py L73); SB3 RolloutBuffer constructor default 1 (buffers.py L381)
Owner:  each repository at the pinned commit or tag above
Scope:  library defaults, not tuned per task
```

```text
Figure: recommended λ = 0.9; grid {0.8, 0.9, 0.95, 0.99}; default 0.95; 4,000 configurations × 3 seeds per environment, 5 MuJoCo tasks
Owner:  Andrychowicz et al., arXiv 2006.05990v1, §3.4 p. 6, App. G.1 p. 31, Table 2 p. 17, Fig. 45 p. 33
Scope:  PPO-style on-policy training, continuous control, 1M-step-scale runs as in that study
```

```text
Figure: best λ ∈ [0.92, 0.99] (text) or [0.92, 0.98] (Fig. 2 caption) on cart-pole at γ ∈ [0.96, 0.99]; λ ∈ [0.96, 0.99] at γ ∈ [0.99, 0.995] on 3D biped; "[0.9, 0.99] usually" overall
Owner:  Schulman et al., arXiv 1506.02438v6, §6.3.1 p. 9, Fig. 2 p. 10, §6.3.2 p. 10, §7 p. 11
Scope:  21 seeds (cart-pole), 9 seeds (biped), TRPO policy updates
```

```text
Figure: hallway, uniform policy: v_π = −110.0, −108.0, −104.0, −98.0, −90.0, −80.0, −68.0, −54.0, −38.0, −20.0 (cells 0–9); visits η = 20, 18, 16, 14, 12, 10, 8, 6, 4, 2; 110.0 moves per episode; best policy J = −16.11
Owner:  one-step-actor-critic, output of uv run hallway.py
Scope:  γ = 1, start cell 0, slip 0.2
```

```text
Figure: hallway gradient components for θ[cell, right] at θ = 0: 6.00, 16.20, 24.00, 29.40, 32.40, 33.00, 31.20, 27.00, 20.40, 11.40
Owner:  one-step-actor-critic, check_bias.py output ("gradient" column)
Scope:  uniform policy, exact
```

```text
Figure: critic v_π + 50: actor-critic (λ = 0) cell 9 average −3.59 (s.e. 0.05), predicted −3.60; cells 0–8 equal the gradient; REINFORCE (λ = 1) stays on the gradient
Owner:  one-step-actor-critic, check_bias.py output, 100,000 episodes, seed 0
Scope:  uniform policy, θ and w fixed
```

```text
Figure: spread of one episode's estimate: actor-critic 82 / REINFORCE 461 (exact critic); 82 / 542 (v_π + 50); 5 / 690 (zero critic)
Owner:  one-step-actor-critic, check_bias.py output
Scope:  square root of the ten components' summed variances, 100,000 episodes
```

```text
Figure: summed |bias| for the v_π + 50 critic: 15.00 (λ 0), 25.98 (0.5), 44.54 (0.8), 60.58 (0.9), 72.01 (0.95), 55.87 (0.99), 0 (1)
Owner:  researcher's exact computation (script above); not a published source; the writer must rerun before printing
Scope:  hallway, uniform policy, γ = 1, sum over 10 cells of |average update − gradient|
```

```text
Figure: P(uniform-policy episode from cell 0 lasts more than cap moves): 1.7e−5 (cap 1000), 0.134 (200), 0.368 (110), 0.720 (50)
Owner:  researcher's computation (row sum of P^cap); not a published source
Scope:  hallway, uniform policy
```

```text
Figure: half-life of the λ weights τ_λ = ln(1/2)/ln λ: 1 step at λ = 0.5, 6.6 at 0.9, 13.5 at 0.95
Owner:  arithmetic answering S&B Exercise 12.2 (p. 290); the book prints no answer
Scope:  geometric weights
```

## Limits

- Neither the GAE paper nor Sutton and Barto prints A_t = δ_t + γλA_{t+1} as an equation.
  The sources for it are S&B eq 12.18 (recursive λ-return, from which it follows in one
  line) and the code. The lesson's own derivation will be its evidence.
- No primary source states how GAE should treat a time-limit truncation in words.
  Correctness rests on S&B eq 12.9 (truncated λ-return at a horizon), on the course's
  `termination-and-truncation` lesson (Pardo et al.), and on SB3's implementation and PR.
  The GAE paper is silent on it, although its own tasks had a 2,000-step limit.
- I found no primary study of λ in discrete or tabular environments. The λ evidence is
  MuJoCo (Andrychowicz et al.; GAE paper) and cart-pole (GAE paper).
- The ICLR 2021 version of Andrychowicz et al. on OpenReview was gated and not read. Cite
  arXiv v1 by section and figure, or verify the numbering before citing the ICLR version.
- I did not open Kimura and Kobayashi (ICML 1998) or Wawrzyński (2009), the prior work the
  GAE paper credits for the formula. I can't say how close their estimators are to GAE.
- The non-monotone bias for the +50 critic and the variance dip at λ = 0.5 come from my
  computations, not from a published source. The writer's own run decides what is
  printed.

## Source assets

GAE paper (arXiv licence: non-exclusive distribution, http://arxiv.org/licenses/nonexclusive-distrib/1.0/; reuse rights not granted).

```text
Asset: Figure 2, p. 10: left, cart-pole learning curves for λ = 0, 0.36, 0.68, 0.84, 0.92, 0.96, 0.98, 0.99, 1.0 and "No VF" at γ = 0.99; right, a γ × λ grid of performance after 20 iterations
Shows: λ = 0 learns slowest by far and intermediate λ learns fastest; the best region of the γ × λ grid
Crop:  keep the legend, the "cost" axis label (lower is better) and the λ and γ tick labels; the caption's range [0.92, 0.98] differs from the text's [0.92, 0.99]
```

```text
Asset: eq 16, p. 5, the five-line regrouping from the average of k-step estimators to Σ (γλ)^l δ
Shows: the telescoping-and-geometric-series derivation the commission asks the lesson to derive
Crop:  better re-typeset in the course's notation (R_{t+1}, v̂) than captured
```

Sutton and Barto (licence CC BY-NC-ND 2.0, per the copyright page; check that it fits the paper's use before any capture).

```text
Asset: Figure 12.2, p. 290: weights on the n-step returns fading by λ from 1 − λ, with the residual λ^(T−t−1) lumped at termination T, "total area = 1"
Shows: the λ-return as a geometric average, and where the leftover weight goes when the episode ends
Crop:  keep the "decay by λ" label, the T marker and the residual-weight label; the lesson can redraw it as inline SVG on the hallway
```

```text
Asset: Figure 12.1, p. 289: TD(λ) backup diagram with weights 1 − λ, (1 − λ)λ, (1 − λ)λ², …, λ^(T−t−1)
Shows: each n-step return as one branch, weighted
Crop:  keep the weights under each branch and the Σ = 1 label
```

Andrychowicz et al. (arXiv non-exclusive licence).

```text
Asset: Figure 45, p. 33, left panels: 95th-percentile performance by GAE λ ∈ {0.8, 0.9, 0.95, 0.99} for each of five MuJoCo tasks
Shows: the best λ differs by task (0.8 on Humanoid and Ant, 0.9 on Walker2d and HalfCheetah)
Crop:  keep task titles and λ tick labels; a sentence probably serves the lesson better than the figure
```

CleanRL, SB3, baselines and the PPO paper: None found. The evidence there is code lines
and table cells, which belong in a listing or a sentence.

## Discarded

```text
https://openreview.net/pdf?id=nIAxjsniDzg: browser-verification page, paper not reachable; arXiv v1 used instead
https://openreview.net/forum?id=nIAxjsniDzg: same gate; cited only as the venue record
http://incompleteideas.net/book/the-book-2nd.html: 503 during this run; the PDF itself was read
WebFetch summary of the ICLR blog post: replaced by quotes taken from the post's raw HTML
Web search results for Kimura & Kobayashi 1998 (researchr, mlanthology, J-STAGE records): bibliographic only, not needed for what the page uses
https://pypi.org/pypi/cleanrl/json: shows release 1.2.0 (2023-05-22), older than ppo.py's current form; used only to decide to pin CleanRL by commit
```
