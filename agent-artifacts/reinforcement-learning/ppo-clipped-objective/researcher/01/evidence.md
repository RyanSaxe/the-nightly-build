# Evidence: reinforcement-learning/ppo-clipped-objective (researcher 01)

The sources support the commission's central claim. Schulman et al. define L^CLIP as a per-sample minimum of r·Â and clip(r)·Â. They say it removes the incentive to move r outside [1 − ε, 1 + ε] and that it is a lower bound on the unclipped surrogate L^CPI (Section 3, p. 3). Two independent groups measured ratios leaving the band in real runs, and both explain why. The MIT/Two Sigma group is Ilyas et al.'s 2018 preprint and Engstrom et al. at ICLR 2020. Engstrom et al. plot maximum ratios of about 2 to 8.5 against a 1.2 limit on Humanoid-v2. The Nanjing group is Wang et al., "Truly PPO". They report 30% or more of ratios outside the band on three MuJoCo tasks and prove that a step can push an already-clipped ratio further out. Stable-Baselines3 2.9.2 is the current release, and every package pin installs today. The SB3 loss, defaults and diagnostics are located below at tag v2.9.2 to the line. The record is thin in four places. First, every ratio measurement comes from MuJoCo with Gaussian policies and OpenAI-baselines-derived code. No source measures ratio excursions on CartPole-v1, so the lesson's own run is the only evidence for that environment. Second, the sources disagree about whether the clip without the other implementation details keeps the mean KL small. The same authors reached opposite answers in 2018 and 2020. Third, the PPO paper's own introduction calls L^CLIP a lower bound "of the performance of the policy", which is the J-versus-L conflation the brief warned about. Fourth, SB3's logged clip_fraction and approx_kl do not measure the ratio distribution of the final updated policy, so the lesson's run needs its own measurement.

## Sources

### 1. Schulman et al. 2017, "Proximal Policy Optimization Algorithms"

```text
URL:         https://arxiv.org/abs/1707.06347 (v2, 28 Aug 2017; PDF https://arxiv.org/pdf/1707.06347v2)
Kind:        primary. The authors (John Schulman, Filip Wolski, Prafulla Dhariwal, Alec Radford, Oleg Klimov; affiliation printed as "OpenAI") define the objective and own every claim about it. arXiv only; the paper prints no venue.
Establishes: firsthand: the definition of r_t(θ), L^CPI (eq. 6), L^CLIP (eq. 7), the combined loss (eq. 9), truncated GAE (eqs. 11–12), Algorithm 1, Table 1's ablation, and the hyperparameter tables.
Paraphrase:  r_t(θ) = π_θ(a_t|s_t)/π_θold(a_t|s_t), so r(θ_old) = 1. Unconstrained maximization of L^CPI "would lead to an excessively large policy update". L^CLIP = Ê_t[min(r_t Â_t, clip(r_t, 1−ε, 1+ε) Â_t)], with ε "say, 0.2". The clipped term "removes the incentive for moving r_t outside of the interval [1 − ε, 1 + ε]". Taking the minimum makes the final objective "a lower bound (i.e., a pessimistic bound) on the unclipped objective". "We only ignore the change in probability ratio when it would make the objective improve, and we include it when it makes the objective worse." L^CLIP = L^CPI to first order around θ_old (r = 1) and they diverge as θ moves away. Section 2.1 says several optimization steps on L^PG with the same trajectory are "not well-justified" and lead to "destructively large policy updates". The algorithm alternates sampling N·T timesteps from N actors with K epochs of minibatch SGD (usually Adam) on that data, minibatch size M ≤ NT, then sets θ_old ← θ.
Locators:    eq. 6 and eq. 7, Section 3, p. 3; "lower bound ... on the unclipped objective", Section 3, paragraph after eq. 7, p. 3; Figure 1, p. 3; "L^CLIP is a lower bound on L^CPI", last paragraph of p. 3; Figure 2 and caption, p. 4; Section 4 (adaptive KL penalty, eq. 8, β halving/doubling at d_targ/1.5 and d_targ×1.5), p. 4; eq. 9 (L^CLIP − c1 L^VF + c2 S), Section 5, p. 5; eqs. 10–12 (truncated GAE), p. 5; Algorithm 1, p. 5; Section 6.1 setup and Table 1, pp. 5–6; Table 3 (MuJoCo), Table 4 (Roboschool), Table 5 (Atari), Appendix A, p. 10; Section 2.1 "destructively large policy updates", p. 2; Section 2.2 TRPO penalty bound, p. 2; introduction "lower bound of the performance of the policy", p. 1.
Quote:       "which removes the incentive for moving r_t outside of the interval [1 − ε, 1 + ε]. Finally, we take the minimum of the clipped and unclipped objective, so the final objective is a lower bound (i.e., a pessimistic bound) on the unclipped objective." (p. 3). The exact wording matters because it says "incentive" and "unclipped objective". It says nothing about bounding the policy or bounding J.
Quote:       "We propose a novel objective with clipped probability ratios, which forms a pessimistic estimate (i.e., lower bound) of the performance of the policy." (Introduction, p. 1). This is the paper's own overstatement. See Contradictions.
```

Figure 1 (p. 3) plots one term of L^CLIP against r. For A > 0 the term rises linearly and goes flat at r = 1 + ε. For A < 0 it is flat for r < 1 − ε and falls linearly for r > 1. A red dot marks r = 1, the starting point. Figure 2 (p. 4) interpolates linearly from θ_old (factor 0) to the parameters after one PPO iteration (factor 1) on Hopper-v1's first update. It plots Ê[KL], L^CPI, Ê[clip(r)A] and L^CLIP. L^CLIP lies below L^CPI, peaks at factor 1, where the caption puts the KL at "about 0.02", and falls after it. The clipped term alone plateaus there.

Section 6.1 setup (p. 6): seven MuJoCo "-v1" tasks (HalfCheetah, Hopper, InvertedDoublePendulum, InvertedPendulum, Reacher, Swimmer, Walker2d). One million timesteps each and three seeds per task, for 21 runs per setting. Scores are the mean total reward over the last 100 episodes, normalized so random = 0 and best = 1. The policy is an MLP with two hidden layers of 64 tanh units outputting a Gaussian mean. Policy and value parameters are not shared, so c1 is irrelevant, and there is no entropy bonus. The no-clipping score is negative "because for one environment (half cheetah) it leads to a very negative score". The authors "also tried clipping in log space, but found the performance to be no better" (p. 6).

### 2. Engstrom et al. 2020, "Implementation Matters in Deep Policy Gradients: A Case Study on PPO and TRPO"

```text
URL:         https://arxiv.org/abs/2005.12729 (v1, 25 May 2020; the PDF header reads "Published as a conference paper at ICLR 2020")
Kind:        primary for the authors' own measurements and ablations. They ran the agents. Authors: Logan Engstrom and Andrew Ilyas (equal contribution), Shibani Santurkar, Dimitris Tsipras, Firdaus Janoos, Larry Rudolph, Aleksander Madry; MIT and Two Sigma. Secondary where they restate PPO's design.
Establishes: firsthand: (a) the max ratio over a training step exceeds 1 + ε for PPO and for PPO-M on Humanoid-v2, Walker2d-v2 and Hopper-v2; (b) mean KL for PPO and PPO-M stays below TRPO's 0.07 bound on Humanoid-v2; (c) a no-clip PPO with tuned code-level optimizations and learning rates matches PPO's reward; (d) their list of nine code-level optimizations in OpenAI baselines' PPO.
Paraphrase:  The authors measure, every 25 iterations, the reward, the maximum ratio over the training step's state-action pairs, and the mean KL between successive policies. They find "all three algorithms fail to maintain a ratio-based trust region, despite PPO and PPO-M being trained directly with a ratio-clipping objective". For agents trained with tuned parameters, "all three algorithms are able to maintain a KL-based trust region". Their argument: the ratios all start at 1, so the first step is identical to a step on the unclipped surrogate. The trust region PPO enforces therefore depends on "the method with which the clipped PPO objective is optimized, rather than on the objective itself", and the step size is set by "the steepness of the surrogate landscape ... we can end up moving arbitrarily far from the trust region". PPO-M is PPO with only the core algorithm: standard value loss, no reward scaling, default initialization, constant Adam learning rate. PPO-NoClip uses no clipping and grid-searches the code-level optimizations.
Locators:    nine code-level optimizations, Section 3, p. 3; Figure 1 ablation, p. 4; Table 1 algorithm list, p. 4; Section 4 trust-region argument and per-sample gradient expression, p. 5; Figure 2 (Humanoid-v2, training step) and the paragraph after it, p. 6; Section 5, "widely believed (and claimed)" passage, p. 6; Table 2, p. 7; "PPO without clipping" and Table 3, pp. 7–8; Appendix A.1 hyperparameter Tables 4–6, pp. 10–11; Appendix A.3 Figures 3–4 (Walker2d, Hopper, held-out sets), pp. 13–14; acknowledgement of "a bug in our initial implementation of PPO and TPRO", p. 8.
Quote:       "In the middle plot, the PPO variants' maximum ratios consistently violate the ratio 'trust region.' In the right plot, both PPO and PPO-M constraint the KL well (compared to the TRPO bound of 0.07)." (Figure 2 caption, p. 6; "constraint" is the paper's typo). The exact wording is evidence for both halves of the angle: the ratio leaves the band, and the mean KL does not blow up.
```

Their list of code-level optimizations in OpenAI baselines' PPO2 (Section 3, p. 3): value function clipping; reward scaling by the standard deviation of a rolling discounted return; orthogonal initialization with layer scaling; Adam learning-rate annealing; reward clipping (usually [−5, 5] or [−10, 10]); observation normalization; observation clipping (usually [−10, 10]); tanh activations; and global gradient clipping at an ℓ2 norm of 0.5. Only the first four were fully ablated (footnote 3, p. 3).

Figure 2 readings (p. 6, read from the plot at 300 dpi; approximate). The maximum ratio is roughly 2.2 to 3.2 for PPO-M (green), 2.5 to 4.2 for PPO (blue), with one PPO run jumping to about 8.5 near iteration 150, and 5 to 17 for TRPO (pink). The dashed line at 1 + ε ≈ 1.2 sits below every curve. Mean KL is about 0.02 to 0.045 for PPO and PPO-M. TRPO starts near 0.065 and settles near 0.03.

### 3. Ilyas et al. 2018 preprint, "Are Deep Policy Gradient Algorithms Truly Policy Gradient Algorithms?" (arXiv 1811.02553 v3)

```text
URL:         https://arxiv.org/abs/1811.02553v3 (v3, 2 Dec 2018)
Kind:        primary for its measurements, but superseded. The same MIT/Two Sigma group retitled the paper "A Closer Look at Deep Policy Gradients" for ICLR 2020 (v4, 25 May 2020) and removed the trust-region section. That material reappears, with changed conclusions, in Engstrom et al. 2020 (source 2).
Establishes: firsthand (as of 2018): maximum ratios exceed 1 + ε for PPO and PPO-M on Humanoid; PPO keeps mean KL low while PPO-M does not; the first-step argument; Theorem 5.1 on the optima of the clipped objective.
Paraphrase:  Section 5.4 says TRPO's mean-KL constraint leaves the maximum KL "several orders of magnitude larger" than the enforced bound. PPO-M "does not seem to enforce a mean-KL trust region". Because PPO does, "it must be one of the aforementioned additional optimizations ... and not the core clipping technique of PPO that maintains this trust region." Neither PPO nor TRPO bounds the maximum ratio. Under "Clipping vs. constrained optimization" the authors call the clip "an intuitively sound motivation (clipping in the PPO objective (13) aims to disincentive the policy from increasing a ratio past the given bound)". They conclude "the PPO objective is fundamentally unable to enforce a trust region". Theorem 5.1 says the problem has either a unique solution equal to the unclipped one or uncountably many optima, only one inside [(1−ε)π, (1+ε)π].
Locators:    Section 5.4 "Optimization over the trust region", pp. 11–13; Figure 9 (Humanoid, training step; max ratio and KL on log2 axes), p. 13; Theorem 5.1 and the gradient expression, p. 13; the trust-region bullet in the contributions list, p. 2.
Quote:       "We additionally see that while PPO constrains the mean KL well, PPO-M does not, suggesting that the core PPO algorithm is not sufficient to maintain a ratio 'trust region.'" (Figure 9 caption, p. 13). This directly contradicts source 2's caption on the same task. See Contradictions.
```

Figure 9 readings (p. 13, log2 axes; approximate). The maximum ratio is about 2^1 for PPO, about 2^1.5 for PPO-M, and up to 2^6 or more for TRPO. Mean KL is about 2^−7 to 2^−6 (≈0.008 to 0.016) for PPO, about 2^−5 (≈0.03) for TRPO, and rising from about 2^−5 to above 2^−4 (≈0.03 to ≈0.1) for PPO-M. Versions v1 and v2 (6 and 12 Nov 2018) carry the same section, and I read them only far enough to confirm it.

### 4. Ilyas et al. 2020, "A Closer Look at Deep Policy Gradients" (arXiv 1811.02553 v4, ICLR 2020)

```text
URL:         https://arxiv.org/abs/1811.02553 (v4, 25 May 2020; PDF header "Published as a conference paper at ICLR 2020")
Kind:        primary for its landscape measurements (same authors as source 3).
Establishes: firsthand: the surrogate objective that PPO and TRPO actually optimize is aligned with true reward early in training and misaligned later. For PPO, the step direction often lowers true reward even when it is estimated with many samples.
Paraphrase:  The surrogate is "a purported approximation of the true returns". Early in training the surrogate and true-reward landscapes are "approximately aligned". Later, "directions that increase the surrogate objective lead to a decrease of the true reward". For PPO the authors "consistently observe landscapes where the step direction leads to lower true reward, even in the high-sample regime". The plotted surrogate "corresponds to the actual function optimized by the algorithm at each step", which for PPO is the clipped objective.
Locators:    Section 2.3 "Exploring the optimization landscape", pp. 6–7; Figure 6 (TRPO, Humanoid-v2) caption, p. 7; Figure 7 (PPO, Humanoid-v2) caption, p. 8.
Quote:       none needed.
```

This is the published evidence that a bound on the surrogate says nothing about J. In these runs the surrogate rose while true reward fell.

### 5. Wang, He, Wen and Tan, "Truly Proximal Policy Optimization" (arXiv 1903.07940 v2, the expanded version)

```text
URL:         https://arxiv.org/abs/1903.07940 (v2, 14 Jan 2020)
Kind:        primary for its theorems and measurements. Authors: Yuhui Wang, Hao He, Chao Wen, Xiaoyang Tan (corresponding); College of Computer Science and Technology, Nanjing University of Aeronautics and Astronautics. The authors have a stake: they propose replacement objectives (PPO-RB, TR-PPO, Truly PPO) whose motivation depends on PPO failing to restrict the policy.
Establishes: firsthand: Theorem 2 (a ratio already past the band can be pushed further by one gradient step on the full objective); Theorem 3 (for |A| ≥ 3 or Gaussian policies, the per-state KL is unbounded even when the sampled action's ratio lies in the band); measured proportions of out-of-band ratios, maximum ratios and maximum KL on MuJoCo; evidence that removing the clip or widening it to ε = 0.6 makes ratios, KL and performance worse.
Paraphrase:  Per sample, L^CLIP_t is (1−ε)A_t when r_t ≤ 1−ε and A_t < 0, (1+ε)A_t when r_t ≥ 1+ε and A_t > 0, and r_t A_t otherwise (eq. 6). In the first two cases the gradient is zero, and the ratio is clipped "only if the objective value is improved" (eq. 7). Yet "PPO could generate an effect of preventing the likelihood ratio from exceeding the clipping range too much, but it could not strictly bound the likelihood ratio." The mechanism is Theorem 2: if ⟨∇L̂^CLIP(θ0), ∇r_t(θ0)⟩ A_t > 0, a small enough step makes |r_t(θ1) − 1| > |r_t(θ0) − 1| > ε. Other samples' gradients, or momentum, can drive a zero-gradient sample further out. The condition held for "25% to 45%" of 1 million samples. Theorem 3: KL can be infinite inside the ratio band, because the ratio constrains only the sampled action. Even so, "the clipping technique of PPO still exerts an important effect on restricting the policy": PPO-0.6 and the no-clip variant have "significantly larger" ratios and KL and "fail on all the tasks". Removing the min ("PPO-direct") also fails on all tasks.
Locators:    eqs. 4–7 and Figure 1, Section 2.2, pp. 4–5; Question 1 and Theorem 2 with proof, Section 3, pp. 6–7; the 25%–45% statistic, p. 7; Question 2 and Theorem 3 with proof and Figure 2, Section 3, pp. 7–9; setup, Section 6.1, pp. 17–18 (ε = 0.2; 10 seeds; 1M timesteps; ratio and KL measured "between the new policy and the old one at each epoch", where one "epoch" = sample a batch, then optimize); results, Section 6.2, p. 18; Figure 4 (proportion out of band), p. 18; Figure 5 (max ratio), p. 19; Figure 6 (max KL; PPO-0.6 "can reach 40"), p. 19; Section 6.5 (min operation), p. 23; Table 4 hyperparameters, p. 26.
Quote:       "Notably on Hopper, Reacher, and Walker2d, over 30% of the likelihood ratios exceed. Moreover, as can be seen in Figure 5, the maximum likelihood ratios of PPO achieve more than 4 on all tasks (the upper clipping range is 1.2)." (Section 6.2, p. 18). The "more than 4 on all tasks" clause is not fully supported by the figure. See Contradictions.
```

Figure 4 readings (p. 18; approximate end-of-training values, means over 10 seeds). The proportion of samples with |r − 1| ≥ ε is about 0.37 on Hopper, 0.18 on Swimmer, 0.38 on Reacher and 0.55 on Walker2d. Every curve starts between 0.1 and 0.3. Figure 5 (p. 19): the maximum ratio of PPO ends at about 3.9 on Hopper, 4.5 on Reacher and 5.5 on Walker2d. On Swimmer it ends at about 2.5 to 3.0, with one spike near 3.7. Every curve starts above 1.3. The arXiv v2 figures show four tasks. The text speaks of "all tasks".

### 6. Wang et al., "Truly Proximal Policy Optimization", UAI 2019 (preliminary version)

```text
URL:         https://proceedings.mlr.press/v115/wang20b.html (Proceedings of The 35th Uncertainty in Artificial Intelligence Conference, PMLR 115:113–122, 2020)
Kind:        primary (same authors as source 5). This is the peer-reviewed version.
Establishes: the same claims as source 5, with different summary statistics.
Paraphrase:  The ratios "on some tasks could even reach a value of 40". "Especially on Humanoid-v2, HalfCheetah-v2, and Walker2d-v2, even half of the probability ratios exceed." "The maximum probability ratio of PPO can achieve more than 3 on all tasks (the upper clipping range is 1.2)."
Locators:    Section 3, Question 1, p. 3 (PDF https://proceedings.mlr.press/v115/wang20b/wang20b.pdf); Section 6, Question 1, with Figures 3–5.
Quote:       none needed.
```

Cite one version and its own numbers. The two versions report different task sets and thresholds.

### 7. Stable-Baselines3 v2.9.2 source: `stable_baselines3/ppo/ppo.py`

```text
URL:         https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/ppo/ppo.py (tag v2.9.2 = commit 0cdcd200deef06b9ad0af72f6ddfb07c06c6df39, from git ls-remote)
Kind:        primary. The DLR-RM maintainers' code is what SB3 computes. Where the docs disagree, the code owns the behaviour.
Establishes: the exact defaults, loss, diagnostics and update loop of the reference implementation.
Paraphrase:  Defaults (L80–107): learning_rate 3e-4 (constant unless a schedule is passed), n_steps 2048 per env, batch_size 64, n_epochs 10, gamma 0.99, gae_lambda 0.95, clip_range 0.2, clip_range_vf None (no value clipping), normalize_advantage True, ent_coef 0.0, vf_coef 0.5, max_grad_norm 0.5, target_kl None.
             train() (L184–300): for each of n_epochs, iterate over shuffled minibatches of the rollout buffer (L204–207). Normalize advantages per minibatch, (A − mean)/(std + 1e-8), only when the minibatch has more than one element (L215–219). ratio = exp(log_prob − old_log_prob) (L222). policy_loss = −mean(min(A·ratio, A·clamp(ratio, 1−ε, 1+ε))) (L225–227). clip_fraction = mean(|ratio − 1| > ε) (L231). value_loss = F.mse_loss(returns, values_pred), where returns are the TD(λ) targets (L243–244). entropy_loss = −mean(entropy) (L247–252). loss = policy_loss + ent_coef·entropy_loss + vf_coef·value_loss (L256). approx_kl = mean((ratio − 1) − log ratio), computed under no_grad before the optimizer step (L258–265). Optional early stop if approx_kl > 1.5·target_kl, checked before the step (L267–271). Then zero_grad, backward, clip_grad_norm_(all policy parameters, max_grad_norm), and step (L273–278). _n_updates increases by 1 per epoch (L280).
             Logging (L286–300): train/approx_kl = mean of approx_kl_divs, a list reset at the start of every epoch (L205), so it covers only the last epoch's minibatches. train/clip_fraction = mean over every minibatch of every epoch. Both are measured before each minibatch's step, so neither measures the policy after the final step. train/clip_range, train/explained_variance and train/entropy_loss are also logged.
             The docstring for target_kl (L58–61): "Limit the KL divergence between updates, because the clipping is not enough to prevent large update see issue #213 ... By default, there is no limit on the kl div."
Locators:    defaults L84–100; docstring L58–61; minibatch loop L204–207; advantage normalization L215–219; ratio L221–222; clipped loss L224–227; clip_fraction L231; value loss L234–245; entropy L247–254; total loss L256; approx_kl L258–265; early stop L267–271; optimizer step and gradient clipping L273–278; n_updates L280; logs L286–300. The raw file at the tag is byte-identical to the file in the installed 2.9.2 wheel (diff run in this session).
Quote:       "because the clipping is not enough to prevent large update" (docstring, L59–60). This is the library's own statement that the clip does not bound the update.
```

A one-iteration run (PPO("MlpPolicy", make_vec_env("CartPole-v1", n_envs=1)), 2,048 steps, CPU) completed under the four pins. It logged train/approx_kl and train/clip_fraction, and train/n_updates read 10 after one iteration of 10 epochs × 32 minibatches. That confirms n_updates counts epochs. This was a smoke test, and its values are not evidence for the lesson.

Arithmetic from the defaults: with n_envs = 1, one iteration holds 2,048 samples. That gives 2,048 / 64 = 32 minibatches per epoch and 32 × 10 = 320 gradient steps on each batch.

### 8. Stable-Baselines3 v2.9.2 source: the policy, rollout, buffer and vector-env files

```text
URL:         https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/common/policies.py ; .../common/on_policy_algorithm.py ; .../common/buffers.py ; .../common/vec_env/dummy_vec_env.py (all at tag v2.9.2)
Kind:        primary (same as source 7). Each file was byte-identical to the installed wheel.
Establishes: what else a run "matched" to SB3's PPO defaults has to reproduce.
Paraphrase:  policies.py: ActorCriticPolicy defaults to activation_fn nn.Tanh and ortho_init True (L454–455). The default Adam eps is 1e-5, "to avoid NaN in Adam optimizer" (L468–472). The default net_arch is dict(pi=[64, 64], vf=[64, 64]), separate actor and critic MLPs (L496–500). Orthogonal init uses gain √2 for the feature extractor and MLP, 0.01 for action_net, 1 for value_net, and zero biases (init_weights L309–316; gains L612–631). One optimizer covers all parameters (L634). The run in source 7 printed the module tree: two 4→64→64 tanh MLPs, action_net 64→2, value_net 64→1, optimizer eps 1e-05.
             on_policy_algorithm.py: when a sub-environment is done and info["TimeLimit.truncated"] is True, the rollout adds γ·V(terminal_observation) to that step's reward ("Handle timeout by bootstrapping with value function", L234–246). GAE is then computed once per rollout (L262).
             buffers.py: compute_returns_and_advantage (L403–438) is the backward GAE recursion, using next_non_terminal = 1 − episode_starts[step+1], with returns = advantages + values ("TD(lambda) estimator"). get() draws one np.random.permutation of all samples and yields contiguous slices of batch_size (L481–505).
             dummy_vec_env.py: step_wait (L56–73) sets done = terminated or truncated and info["TimeLimit.truncated"] = truncated and not terminated. On done it stores the last observation in info["terminal_observation"] and resets in the same step. This is same-step autoreset, unlike Gymnasium's default (source 17).
Locators:    as given in the paraphrase.
Quote:       none needed.
```

### 9. Stable-Baselines3 v2.9.2 documentation: PPO page

```text
URL:         https://stable-baselines3.readthedocs.io/en/v2.9.2/modules/ppo.html
Kind:        primary for what the SB3 maintainers say about their PPO.
Establishes: the maintainers' description, which is looser than their own code comment.
Paraphrase:  PPO "combines ideas from A2C (having multiple workers) and TRPO (it uses a trust region to improve the actor)". In that parenthesis "it" can be read as TRPO. "The main idea is that after an update, the new policy should be not too far from the old policy. For that, ppo uses clipping to avoid too large update." A note says "PPO contains several modifications from the original algorithm not documented by OpenAI: advantages are normalized and value function can be also clipped." The example says it "is only to demonstrate the use of the library ... Optimized hyperparameters can be found in RL Zoo repository". The page links the 37-details blog post under Notes.
Locators:    page intro and Note, section "PPO" (#ppo) and "Notes" (#notes); "Example" (#example).
Quote:       "For that, ppo uses clipping to avoid too large update." This is a claim the code's own docstring qualifies. See Contradictions.
```

### 10. Stable-Baselines3 v2.9.2 documentation: logger output

```text
URL:         https://stable-baselines3.readthedocs.io/en/v2.9.2/common/logger.html#train
Kind:        primary for the maintainers' definitions of the logged keys.
Establishes: how SB3 describes approx_kl and clip_fraction.
Paraphrase:  approx_kl: "approximate mean KL divergence between old and new policy (for PPO), it is an estimation of how much changes happened in the update". clip_fraction: "mean fraction of surrogate loss that was clipped (above clip_range threshold) for PPO". n_updates: "Number of gradient updates applied so far". explained_variance: fraction of return variance explained by the value function.
Locators:    "Explanation of logger output", subsection "train/".
Quote:       "mean fraction of surrogate loss that was clipped (above clip_range threshold)". The code counts something different. See Contradictions.
```

### 11. RL Baselines3 Zoo v2.9.2: tuned PPO hyperparameters for CartPole-v1

```text
URL:         https://github.com/DLR-RM/rl-baselines3-zoo/blob/v2.9.2/hyperparams/ppo.yml (tag v2.9.2 = commit 61956d90d9f8ac126043ed4024efa12a462d97e1)
Kind:        primary for the zoo's settings (DLR-RM, the same maintainers as SB3).
Establishes: a tuned CartPole-v1 PPO configuration exists, and what it is.
Paraphrase:  Under "# Tuned": CartPole-v1: n_envs 8, n_timesteps 1e5, policy MlpPolicy, n_steps 32, batch_size 256, gae_lambda 0.8, gamma 0.98, n_epochs 20, ent_coef 0.0, learning_rate lin_0.001, clip_range lin_0.2. The zoo's "lin_X" becomes SimpleLinearSchedule(X) (rl_zoo3/exp_manager.py L401–414), which returns progress_remaining × X, a linear decay from X to 0 over training (rl_zoo3/utils.py L296–322). The zoo's benchmark table lists ppo CartPole-v1 at 500.000 ± 0.000 mean reward over 300 evaluation episodes (150,000 evaluation timesteps, deterministic policy) after 100k training timesteps. The table's own note says it "corresponds to only one run" and is "not a quantitative benchmark".
Locators:    hyperparams/ppo.yml L36–48; rl_zoo3/utils.py L296–322; rl_zoo3/exp_manager.py L401–414; benchmark.md L96 and the note at L13–16 (https://github.com/DLR-RM/rl-baselines3-zoo/blob/v2.9.2/benchmark.md).
Quote:       none needed.
```

Arithmetic: 8 envs × 32 steps gives a 256-sample buffer. With batch_size 256 that is one minibatch per epoch, so 20 gradient steps per iteration. The clip range shrinks linearly to 0 under these settings, so a fixed ε = 0.2 band is not what this configuration trains with.

### 12. Huang, Dossa, Raffin, Kanervisto and Wang, "The 37 Implementation Details of Proximal Policy Optimization" (ICLR Blog Track, 25 Mar 2022)

```text
URL:         https://iclr-blog-track.github.io/2022/03/25/ppo-implementation-details/
Kind:        primary for the authors' reproduction of openai/baselines' PPO and for their description of that code, with each detail linked to a baselines permalink at commit ea25b9e8. Secondary where it summarizes Engstrom et al. and Andrychowicz et al. Stake: the post's code lives in the vwxyzjn/ppo-implementation-details repository, the same account that hosts CleanRL (source 13), and CleanRL's docs cite the post as "Huang et al., 2022". Co-author Antonin Raffin's notes appear in SB3's source ("Note(antonin)", policies.py L624).
Establishes: the list of 13 "core" details, which baselines file holds each, and practical diagnostics.
Paraphrase:  The 13 core details: (1) vectorized architecture learning from fixed-length segments; (2) orthogonal initialization of weights (√2 hidden, 0.01 policy output, 1 value output) with zero biases; (3) Adam epsilon 1e-5; (4) Adam learning-rate annealing (linearly to 0); (5) GAE with value bootstrap and TD(λ) returns = advantages + values; (6) minibatch updates over a shuffled permutation; (7) advantage normalization at the minibatch level; (8) clipped surrogate objective; (9) value function loss clipping; (10) overall loss with entropy bonus, one optimizer for policy and value; (11) global gradient clipping at 0.5; (12) debug variables (policy_loss, value_loss, entropy, clipfrac, approxkl); (13) shared or separate MLP networks. On truncation: "While the PPO implementation does not estimate value of the terminal state in the truncated environments, we (intuitively) should. Nonetheless, for high-fidelity reproduction, we did not implement the correct handling." The CartPole-v1 time limit is noted as 500. Early stopping on target KL "can be considered as an additional mechanism to explicitly enforce the trust-region constraint". It is not in baselines (it comes from modular_rl and Spinning Up) and is off by default in their code. Under Recommendations: "Check if ratio=1 ... during the first epoch and first mini-batch update"; and "We have generally found the approx_kl stays below 0.02, and if approx_kl becomes too high it usually means the policy is changing too quickly and there is a bug." In simpler environments, separate networks "clearly" outperformed the shared architecture in their classic-control runs.
Locators:    section "13 core implementation details" (#13-core-implementation-details), items 1–13 in order; truncation note under item 5; section "4 Auxiliary implementation details" (#4-auxiliary-implementation-details), early-stopping item; section "Recommendations" (#recommendations), "Check if ratio=1" and "Check Kullback-Leibler (KL) divergence".
Quote:       "We have generally found the approx_kl stays below 0.02". This is a practitioner's rule of thumb from the reproduction authors and is not a measurement of a stated run.
```

### 13. CleanRL `cleanrl/ppo.py` (pinned commit) and its documentation

```text
URL:         https://github.com/vwxyzjn/cleanrl/blob/fe8d8a03c41a7ef5b523e2e354bd01c363e786bb/cleanrl/ppo.py (master HEAD, committed 2026-04-20 per a shallow clone); docs https://docs.cleanrl.dev/rl-algorithms/ppo/#ppopy
Kind:        primary for the code. The docs page is CleanRL's own description.
Establishes: a single-file PPO for CartPole-v1 implementing the 13 core details, with line locators. Its dependency pins differ from the course's.
Paraphrase:  The defaults target CartPole-v1 (L37–70): total_timesteps 500,000; learning_rate 2.5e-4 with anneal_lr True; num_envs 4; num_steps 128; gamma 0.99; gae_lambda 0.95; num_minibatches 4; update_epochs 4; norm_adv True; clip_coef 0.2; clip_vloss True; ent_coef 0.01; vf_coef 0.5; max_grad_norm 0.5; target_kl None. That gives a 512-sample batch, 128-sample minibatches, and 16 gradient steps per iteration. The docs page reports CartPole-v1 average episodic return 490.04 ± 6.12 for ppo.py against 497.54 ± 4.02 for openai/baselines' PPO, from a 3-seed benchmark script. The project's pyproject.toml at this commit pins gymnasium==0.29.1 and torch==2.4.1, and requirements.txt pins numpy==1.24.4.
Locators:    see the detail table below; pins at pyproject.toml L18–19 (same commit).
Quote:       none needed.
```

Where each core detail sits in CleanRL's ppo.py and in SB3's defaults (SB3 locators refer to sources 7 and 8):

| Detail (blog numbering) | CleanRL ppo.py @ fe8d8a0 | SB3 v2.9.2 default |
|---|---|---|
| 1 Vectorized env, fixed-length segments | SyncVectorEnv L162–164; rollout L185–215 | DummyVecEnv, collect_rollouts; same-step autoreset (dummy_vec_env.py L56–73) |
| 2 Orthogonal init √2 / 0.01 / 1, zero bias | layer_init L94–97; used L103–116 | on (policies.py L309–316, L612–631) |
| 3 Adam eps 1e-5 | L168 | on (policies.py L468–472) |
| 4 Learning-rate annealing | on, L186–190 (anneal_lr L47) | off (constant 3e-4) |
| 5 GAE + TD(λ) returns | L217–231 | buffers.py L403–438 |
| — Truncation handling | treated as termination: next_done = terminations OR truncations, L206 | bootstrapped: reward += γ·V(terminal_obs), on_policy_algorithm.py L234–246 |
| 6 Shuffled minibatches | L242–248 | buffers.py L481–505 |
| 7 Per-minibatch advantage normalization | L260–262 | on (ppo.py L215–219) |
| 8 Clipped surrogate | L251–252, L264–267 | ppo.py L221–227 |
| 9 Value-loss clipping | on (clip_vloss L61; L269–282) | off (clip_range_vf None; ppo.py L234–244) |
| 10 Total loss, entropy bonus | 0.5·MSE·vf_coef (with or without value clipping), ent_coef 0.01, L269–285 | MSE·vf_coef (no 0.5 factor), ent_coef 0.0, ppo.py L244, L256 |
| 11 Global gradient-norm clipping 0.5 | L289 | on (ppo.py L277) |
| 12 Debug variables | approx_kl, old_approx_kl, clipfrac L254–258; logged L304–306 (approx_kl is the last minibatch's value) | approx_kl (last epoch's mean), clip_fraction (all epochs' mean), ppo.py L231, L258–265, L290–291 |
| 13 Separate actor and critic MLPs, 64-64 tanh | L100–116 | on (policies.py L454, L496–500) |
| — KL early stopping | off; per epoch, approx_kl > target_kl, L292–293 | off; per minibatch, approx_kl > 1.5·target_kl, before the step, ppo.py L267–271 |

Against SB3's defaults, a run matched on the update needs per-minibatch advantage normalization, orthogonal initialization with those gains, gradient-norm clipping at 0.5, Adam eps 1e-5, separate 64-64 tanh networks, a value loss weighted vf_coef × MSE, truncation bootstrapping and the same autoreset handling. It needs no learning-rate annealing, no value clipping and no entropy bonus, because SB3's defaults switch those off. Three of the details the commission assigns to the next lesson are on in SB3's defaults: advantage normalization, orthogonal initialization and gradient-norm clipping. This comparison is my reading of the two code bases, not a claim from either source.

Running CleanRL's ppo.py unchanged under the course's gymnasium 1.4.0 differs from running it under its own pins. In this session, a Gymnasium 1.4.0 SyncVectorEnv on CartPole-v1 returned reward 0.0 with terminated and truncated both False on the step after a termination. Its infos held only "episode"/"_episode" and no "final_info" key. CleanRL's loop would therefore store that reset step as a training sample, and its "final_info" logging branch (L210–215) would never fire. I did not run CleanRL itself.

### 14. OpenAI Spinning Up, "Proximal Policy Optimization"

```text
URL:         https://spinningup.openai.com/en/latest/algorithms/ppo.html
Kind:        secondary for PPO's design (OpenAI educational documentation restating the paper). Primary for its own implementation's choice of early stopping.
Establishes: a widely read statement of the incentive reading of the clip, with an explicit caveat that it does not prevent large updates.
Paraphrase:  PPO-Clip "doesn't have a KL-divergence term in the objective and doesn't have a constraint at all", and "relies on specialized clipping in the objective function to remove incentives for the new policy to get far from the old policy". Working through A > 0 and A < 0, the page concludes that "the new policy does not benefit by going far away from the old policy". Clipping "serves as a regularizer by removing incentives for the policy to change dramatically". ε "roughly says how far away the new policy is allowed to go from the old". The "You Should Know" box adds that it remains possible to end up too far away, and Spinning Up's implementation stops taking gradient steps when the mean KL exceeds a threshold.
Locators:    "Background"; "Key Equations", case analysis and the "You Should Know" box that follows.
Quote:       "While this kind of clipping goes a long way towards ensuring reasonable policy updates, it is still possible to end up with a new policy which is too far from the old policy". This wording concedes the commission's point from inside OpenAI's own documentation.
```

### 15. John Schulman, "Approximating KL Divergence" (blog, 7 Mar 2020)

```text
URL:         http://joschu.net/blog/kl-approx.html
Kind:        primary for the estimators SB3 and CleanRL cite in their code comments.
Establishes: with samples x ~ q and r = p(x)/q(x), k1 = −log r is unbiased for KL[q, p] but high-variance; k3 = (r − 1) − log r is unbiased for KL[q, p] and always non-negative.
Paraphrase:  The estimator measures "the vertical distance between log(x) and its tangent". In PPO the samples come from π_old, so q = π_old, r is the PPO ratio, and SB3's approx_kl estimates KL[π_old, π_new]. That direction is my mapping of the blog's notation onto the code.
Locators:    definitions of k1 and k3 and the summary list at the end of the k3 derivation.
Quote:       none needed.
```

### 16. PyPI release pages, plus an install check run in this session

```text
URL:         https://pypi.org/project/stable-baselines3/2.9.2/ ; https://pypi.org/project/gymnasium/1.4.0/ ; https://pypi.org/project/numpy/2.5.5/ ; https://pypi.org/project/torch/2.15.0/
Kind:        primary for release versions, dates and requirements.
Establishes: all four course pins are the latest stable releases on 2026-12-12, and they resolve and install together.
Paraphrase:  From the PyPI JSON API on 2026-12-12: stable-baselines3 latest 2.9.2 (uploaded 2026-10-26), requires Python ≥3.10, gymnasium <2.0,≥0.29.1, numpy <3.0,≥1.20, torch <3.0,≥2.8. gymnasium latest 1.4.0 (2026-10-05), Python ≥3.10. numpy latest stable 2.5.5 (2026-11-15), Python ≥3.12; a 2.6.0rc1 pre-release appeared 2026-12-08. torch latest 2.15.0 (2026-10-28), Python ≥3.11. On Linux it depends on cuda-toolkit 13.2.2, nvidia-cudnn-cu13 and triton ~3.9. The Linux x86_64 wheel is 539 MB, and the macOS arm64 wheel 139 MB. rl-zoo3 and sb3-contrib latest are also 2.9.2.
             Install check: `uv pip compile` (uv 0.11.32) resolved gymnasium==1.4.0, numpy==2.5.5, torch==2.15.0 and stable-baselines3==2.9.2 together for Python 3.12 on x86_64 Linux, pulling the CUDA 13 packages from PyPI. An actual install into a Python 3.13 venv succeeded using torch 2.15.0+cpu from the PyTorch CPU index and the other three from PyPI. Imports reported 2.15.0+cpu, 2.5.5, 1.4.0 and 2.9.2. A one-iteration SB3 PPO CartPole-v1 run completed (source 7).
Locators:    each project's release page; requires_dist in the PyPI JSON for each pinned version.
Quote:       none needed.
```

Because numpy 2.5.5 requires Python 3.12 or later, inline script metadata for the lesson needs `requires-python = ">=3.12"`.

### 17. Gymnasium 1.4.0: CartPole-v1 documentation, registration and source, plus the vector API page

```text
URL:         https://gymnasium.farama.org/v1.4.0/environments/classic_control/cart_pole/ ; https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/envs/__init__.py#L26-L32 ; https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/envs/classic_control/cartpole.py ; https://gymnasium.farama.org/v1.4.0/api/vector/
Kind:        primary (Farama Foundation docs and code at tag v1.4.0, commit 8ba8c3a6). The installed 1.4.0 wheel matched the tag for both files.
Establishes: CartPole-v1's reward, episode cap, termination conditions and threshold, and the default vector autoreset mode.
Paraphrase:  Actions are Discrete(2): 0 pushes the cart left, 1 pushes right. The observation is a 4-vector: cart position, cart velocity, pole angle, pole angular velocity. "By default, a reward of +1 is given for every step taken, including the termination step" (code: reward = 1.0 on non-terminal and on the terminating step, cartpole.py L207–212). Termination: pole angle beyond ±12° (±0.2095 rad) or cart position beyond ±2.4. Truncation: episode length greater than 500 for v1 (200 for v0). The registry gives CartPole-v1 max_episode_steps=500 and reward_threshold=475.0 (envs/__init__.py L26–32); gym.spec("CartPole-v1") returned 500 and 475.0 in this session. The starting state is uniform in (−0.05, 0.05). The vector API page: "By default, Gymnasium's implementation uses next-step autoreset". gym.make_vec("CartPole-v1", vectorization_mode="sync") reported AutoresetMode.NEXT_STEP in this session.
Locators:    docs sections "Rewards" (#rewards), "Episode End" (#episode-end), "Version History" (#version-history); envs/__init__.py L26–32; cartpole.py L199–227; vector API page, opening section on autoreset.
Quote:       "The default reward threshold is 500 for v1 and 200 for v0 due to the time limit on the environment." (docs "Rewards" and cartpole.py docstring L61). This conflicts with the registry's 475.0. See Contradictions.
```

## Contradictions

**1. Lower bound on what. The PPO paper disagrees with itself.** Section 3 (p. 3) says L^CLIP is "a lower bound (i.e., a pessimistic bound) on the unclipped objective", and the paragraph above Figure 2 says "L^CLIP is a lower bound on L^CPI". The introduction (p. 1) says the objective "forms a pessimistic estimate (i.e., lower bound) of the performance of the policy". Only the first is supported. Per sample, min(r·Â, clip(r)·Â) ≤ r·Â holds for every r and every sign of Â, so L^CLIP ≤ L^CPI. Nothing in the paper bounds J by L^CLIP. In the paper, a bound on true performance exists only for TRPO's penalized surrogate that uses the maximum KL over states (Section 2.2, p. 2; restated as Truly PPO Theorem 1, η(π) ≥ L^PG(π) − C·max_s KL, p. 3). Ilyas et al. (v4, Section 2.3, Figure 7) show the clipped surrogate rising while true reward falls later in training on Humanoid-v2. Truly PPO repeats only the correct version: "a lower bound on the unclipped objective (Schulman et al., 2017)" (p. 4). For the corridor: L^CLIP ≤ L always. Whether L ≤ J depends on how J curves relative to its tangent at p = 0.5. If J is convex there, the tangent and everything below it sits under J. If J is concave anywhere, L can exceed J. I did not check the corridor's J (see Limits).

**2. Does the clip bound the ratio? The descriptions disagree with the measurements and with SB3's own code.** SB3's docs say that "after an update, the new policy should be not too far from the old policy. For that, ppo uses clipping to avoid too large update" (source 9). Spinning Up says ε "roughly says how far away the new policy is allowed to go from the old" (source 14). Ilyas v3 says the clip "aims to directly bound the ratio πθ(a|s)/π0(a|s) for all state-action pairs (s, a), which should be sufficient to bound the maximum KL" (p. 11). Against these: SB3's own docstring says "the clipping is not enough to prevent large update" (source 7, L59–60). Spinning Up's caveat box concedes the same (source 14). Engstrom Figure 2, Ilyas v3 Figure 9 and Truly PPO Figures 4–5 all measure maximum ratios above 1 + ε. Ilyas v3's "for all state-action pairs" premise also conflicts with how the objective works. L^CLIP touches only the sampled (s, a) pairs, and Truly PPO Theorem 3 shows that an in-band ratio for the sampled action leaves the per-state KL unbounded when |A| ≥ 3 (pp. 7–9). The mechanism every measuring source gives is the same. The ratios start at 1, so the first step is the unclipped step (Engstrom p. 5; Ilyas v3 p. 13). Afterwards, other samples' gradients and momentum keep moving the shared parameters, including for samples whose own gradient is zero (Truly PPO Theorem 2, p. 6; the condition held for 25%–45% of samples, p. 7).

**3. Does the clip alone keep the KL small? The same authors reached opposite answers.** Ilyas v3 (Dec 2018), Figure 9 on Humanoid: "while PPO constrains the mean KL well, PPO-M does not". The authors attribute the trust region to the code-level optimizations, "not the core clipping technique of PPO" (p. 11). Engstrom et al. (ICLR 2020), Figure 2 on Humanoid-v2: "both PPO and PPO-M constraint the KL well (compared to the TRPO bound of 0.07)". The text says "for agents trained with optimal parameters, all three algorithms are able to maintain a KL-based trust region" (p. 6). Engstrom et al. thank Chloe Hsu "for identifying a bug in our initial implementation of PPO and TPRO" (p. 8). The paper does not say whether the bug explains the reversal. Even the 2020 paper does not credit the clip: it says the trust region "is heavily dependent on the method with which the clipped PPO objective is optimized, rather than on the objective itself" (p. 5). Truly PPO reports that PPO's maximum KL "grows as timestep increases" (Figure 6, p. 19). Huang et al.'s rule of thumb, "approx_kl stays below 0.02", describes the full baselines configuration, not the clip alone (source 12). No source isolates the clip and shows it keeps the KL small. The closest is Engstrom's PPO-M, and only with grid-searched learning rates.

**4. Is the clip what lets several epochs reuse one batch?** Supporting the commission: PPO Table 1 scores no clipping or penalty at −0.39 against 0.82 for ε = 0.2, under otherwise identical hyperparameters (p. 6). Section 2.1 says multiple steps on L^PG were "similar or worse than the 'no clipping or penalty' setting" (p. 2). Truly PPO's no-clip variant and PPO-0.6 "fail on all the tasks" (p. 18). Against it: Engstrom's PPO-NoClip, with ten policy epochs per batch and no clipping, "often matches the performance of standard PPO" (Table 3, p. 8: Walker2d 2867 vs 3292, Hopper 2371 vs 2513, Humanoid 831 vs 806). It did so with much smaller grid-searched policy learning rates than PPO used (7.25e-5 vs 4e-4 on Walker2d, 2e-5 vs 1.5e-4 on Humanoid, 6e-5 vs 3e-4 on Hopper) and with gradient clipping (Tables 4–6, pp. 10–11). Truly PPO explicitly disputes the Ilyas/Engstrom reading (p. 19). Truly PPO's quotation of Ilyas et al., "PPO's performance depends heavily on optimization tricks but not the core clipping mechanism" (p. 19), does not match v3's wording. The nearest v3 sentence is "We find that PPO's performance depends heavily on optimizations not part of the core algorithm." The commission's sentence ("That lets several epochs of minibatch steps reuse one batch without solving for a KL limit") holds for a fixed step size. The sources show that a small enough step size plus gradient clipping can also make multi-epoch reuse work without the clip.

**5. The per-sample gradient condition is printed inverted in two papers.** Engstrom (p. 5) and Ilyas v3 (p. 13) give ∇L^PPO = ∇L_θ when the ratio is in [1 − ε, 1 + ε] "or L^C_θ < L_θ", and 0 otherwise. Per sample, when clip(r)·A < r·A the minimum selects the clipped term, which is constant in θ, so the gradient is zero. The gradient is nonzero when the unclipped term is the smaller one. The PPO paper (p. 3, "we only ignore the change in probability ratio when it would make the objective improve") and Truly PPO eqs. 6–7 (pp. 4–5: constant when |r − 1| ≥ ε and r·A ≥ r(θ_old)·A) agree with that reading. The two papers' first-step conclusion does not depend on the slip. Ilyas v3's Theorem 5.1 also states PPO's problem as min E[clip(r)·Â] (p. 13). That drops the minimum with the unclipped term and minimizes instead of maximizing, so it does not describe eq. 7.

**6. Truly PPO's two versions report different statistics, and the arXiv text overstates its own figure.** arXiv v2 (p. 18) says "over 30%" of ratios fall outside the band on Hopper, Reacher and Walker2d, and the maximum ratio exceeds 4 "on all tasks". Figure 5's Swimmer panel ends near 2.5 to 3.0 and peaks near 3.7, and Hopper ends near 3.9. The UAI version says "even half" on Humanoid, HalfCheetah and Walker2d, "more than 3 on all tasks", and ratios that "could even reach a value of 40". Within arXiv v2, the TR-PPO coefficient is δ = 0.35 in Section 6.1 (p. 17) but 0.035 in Table 4 (p. 26).

**7. SB3's documentation disagrees with its code on two diagnostics.** The logger docs define clip_fraction as the "fraction of surrogate loss that was clipped". The code computes mean(|ratio − 1| > ε) regardless of the advantage's sign (ppo.py L231). That count includes samples whose minimum selects the unclipped term and whose gradient is not zero, such as A < 0 with r > 1 + ε. CleanRL's docs and the 37-details post describe clipfrac as "the fraction of the training data that triggered the clipped objective", while CleanRL's code makes the same advantage-blind count (L258). The docs define n_updates as the "number of gradient updates". The code increments it once per epoch (L280), and the session's run read 10 after 320 gradient steps.

**8. CartPole-v1's threshold.** The Gymnasium 1.4.0 docs and docstring say "The default reward threshold is 500 for v1". The registry the library ships sets reward_threshold=475.0 (envs/__init__.py L31), and gym.spec returns 475.0. The 500 is the episode cap, not the registered threshold.

**9. Truncation and autoreset differ between the two reference code bases.** SB3 bootstraps a truncated episode with γ·V(terminal_obs) (source 8). openai/baselines and CleanRL treat truncation as termination; the 37-details authors say they kept that "for high-fidelity reproduction" (source 12; CleanRL L206). SB3's DummyVecEnv resets in the same step. Gymnasium 1.4.0's vector envs default to next-step autoreset (source 17), and CleanRL's ppo.py was written against gymnasium 0.29.1 (source 13). On CartPole-v1, a policy that reaches the 500-step cap is truncated on every such episode, so the two choices produce different value targets on exactly the episodes a good policy produces.

I searched for sources that contradict the commission's core derivation: that L^CLIP ≤ L, and that the gradient is zero for a sample past the band on its advantage's favoured side. None does. Every source that writes the per-sample cases (PPO p. 3, Truly PPO eqs. 6–7, Spinning Up's case analysis) agrees.

## Numbers

```text
Figure: ε = 0.2 suggested ("say, ε = 0.2")
Owner:  Schulman et al. 2017, Section 3, p. 3
Scope:  the paper's default clip parameter; also SB3's default clip_range (ppo.py L90)

Figure: Table 1 average normalized score: no clipping or penalty −0.39; clipping ε = 0.1: 0.76; ε = 0.2: 0.82; ε = 0.3: 0.70; adaptive KL d_targ = 0.003: 0.68; 0.01: 0.74; 0.03: 0.71; fixed KL β = 0.3: 0.62; β = 1: 0.71; β = 3: 0.72; β = 10: 0.69
Owner:  Schulman et al. 2017, Table 1, p. 6
Scope:  21 runs per setting (7 MuJoCo -v1 tasks × 3 seeds), 1M timesteps each, scores normalized so random = 0 and best = 1; β initialized at 1

Figure: KL ≈ 0.02 at the maximum of L^CLIP along the update direction
Owner:  Schulman et al. 2017, Figure 2 caption, p. 4
Scope:  first policy update on Hopper-v1 with the Section 6.1 hyperparameters; one update

Figure: MuJoCo hyperparameters: horizon T = 2048; Adam stepsize 3 × 10^−4; 10 epochs; minibatch 64; γ = 0.99; λ = 0.95
Owner:  Schulman et al. 2017, Table 3, p. 10
Scope:  1M-timestep MuJoCo benchmark; identical to SB3's defaults for n_steps, learning_rate, n_epochs, batch_size, gamma, gae_lambda (ppo.py L84–89)

Figure: Atari hyperparameters: T = 128; Adam 2.5 × 10^−4 × α; 3 epochs; minibatch 32 × 8; γ = 0.99; λ = 0.95; 8 actors; clip 0.1 × α; c1 = 1; c2 = 0.01; α linearly annealed 1 → 0
Owner:  Schulman et al. 2017, Table 5, p. 10
Scope:  Atari experiments, 40M frames (10M timesteps)

Figure: maximum ratio over a training step ≈ 2.2–3.2 (PPO-M), ≈ 2.5–4.2 (PPO, one run ≈ 8.5), ≈ 5–17 (TRPO), against 1 + ε = 1.2; read from the plot, approximate
Owner:  Engstrom et al. 2020, Figure 2 (middle), p. 6
Scope:  Humanoid-v2, measured every 25 iterations over the plotted ~450 iterations, several agents per method

Figure: mean KL between successive policies ≈ 0.02–0.045 for PPO and PPO-M; TRPO bound 0.07; read from the plot, approximate
Owner:  Engstrom et al. 2020, Figure 2 (right) and caption, p. 6
Scope:  Humanoid-v2, same runs

Figure: mean reward [95% bootstrap CI]: Walker2d-v2 PPO 3292 [3157, 3426], PPO-M 2735 [2602, 2866], PPO-NoClip 2867 [2701, 3024], TRPO 2791 [2709, 2873], TRPO+ 3050 [2976, 3126]; Hopper-v2 PPO 2513 [2391, 2632], PPO-M 2142 [2008, 2279], PPO-NoClip 2371 [2316, 2424], TRPO 2043 [1948, 2136], TRPO+ 2466 [2381, 2549]; Humanoid-v2 PPO 806 [785, 827], PPO-M 674 [656, 695], PPO-NoClip 831 [798, 869], TRPO 586 [576, 596], TRPO+ 1030 [979, 1083]
Owner:  Engstrom et al. 2020, Tables 2–3, pp. 7–8
Scope:  at least 80 agents per estimate; 1000-sample bootstrap

Figure: proportion of samples with |r − 1| ≥ ε "over 30%" on Hopper, Reacher, Walker2d; read from the plot at end of training ≈ 0.37 Hopper, 0.18 Swimmer, 0.38 Reacher, 0.55 Walker2d
Owner:  Wang et al. (arXiv v2), Section 6.2 and Figure 4, p. 18
Scope:  PPO with ε = 0.2; measured after each update over that update's sampled state-actions; 10 seeds; 1M timesteps; 1,024 timesteps per update (Table 4)

Figure: maximum ratio "more than 4 on all tasks" (text); read from Figure 5 at end of training ≈ 3.9 Hopper, ≈ 2.5–3.0 Swimmer, ≈ 4.5 Reacher, ≈ 5.5 Walker2d
Owner:  Wang et al. (arXiv v2), Section 6.2, p. 18, and Figure 5, p. 19
Scope:  same runs

Figure: Theorem 2's condition held for 25% to 45% of samples
Owner:  Wang et al. (arXiv v2), Section 3, p. 7
Scope:  1 million samples across the Section 6 benchmark tasks

Figure: PPO-0.6 maximum KL "can reach 40"
Owner:  Wang et al. (arXiv v2), Figure 6 caption, p. 19
Scope:  ε = 0.6 variant, MuJoCo

Figure: SB3 PPO defaults: learning_rate 3e-4; n_steps 2048; batch_size 64; n_epochs 10; gamma 0.99; gae_lambda 0.95; clip_range 0.2; clip_range_vf None; normalize_advantage True; ent_coef 0.0; vf_coef 0.5; max_grad_norm 0.5; target_kl None; Adam eps 1e-5; net_arch pi [64, 64], vf [64, 64]; Tanh; ortho_init True (gains √2, 0.01, 1)
Owner:  SB3 v2.9.2 ppo.py L84–100; policies.py L454–455, L468–472, L496–500, L612–631
Scope:  current release 2.9.2; confirmed by inspect.signature on the installed wheel

Figure: 320 gradient steps per iteration (32 minibatches × 10 epochs) with SB3 defaults and one env
Owner:  arithmetic from SB3 v2.9.2 defaults
Scope:  n_envs = 1; scales with n_envs (n_steps × n_envs / 64 minibatches per epoch)

Figure: zoo CartPole-v1: n_envs 8; n_timesteps 1e5; n_steps 32; batch_size 256; gae_lambda 0.8; gamma 0.98; n_epochs 20; ent_coef 0.0; learning_rate linear 0.001 → 0; clip_range linear 0.2 → 0
Owner:  rl-baselines3-zoo v2.9.2 hyperparams/ppo.yml L37–48
Scope:  the zoo's tuned configuration; 20 gradient steps per iteration

Figure: zoo PPO CartPole-v1 benchmark 500.000 ± 0.000
Owner:  rl-baselines3-zoo v2.9.2 benchmark.md L96
Scope:  one trained agent, 100k training steps, 300 evaluation episodes, deterministic policy

Figure: CleanRL ppo.py CartPole-v1 490.04 ± 6.12; openai/baselines PPO 497.54 ± 4.02
Owner:  CleanRL docs, ppo.py "Experiment results"
Scope:  average episodic return over training, 3 seeds, 500k timesteps, CleanRL's own pins (gymnasium 0.29.1, torch 2.4.1)

Figure: approx_kl "stays below 0.02" in their experience
Owner:  Huang et al. 2022, Recommendations
Scope:  practitioner rule of thumb for the full baselines configuration; not a stated measurement

Figure: CartPole-v1 reward +1 per step including the terminating step; truncation after 500 steps; termination at |angle| > 12° (0.2095 rad) or |x| > 2.4; registered reward_threshold 475.0
Owner:  Gymnasium 1.4.0 docs and envs/__init__.py L26–32; cartpole.py L207–212
Scope:  default sutton_barto_reward=False; v1 (v0: cap 200, threshold 195.0)

Figure: stable-baselines3 2.9.2 (2026-10-26); gymnasium 1.4.0 (2026-10-05); numpy 2.5.5 (2026-11-15; requires Python ≥3.12); torch 2.15.0 (2026-10-28; requires Python ≥3.11; Linux x86_64 wheel 539 MB)
Owner:  PyPI JSON API, read 2026-12-12
Scope:  latest stable release of each; numpy 2.6.0rc1 is a pre-release
```

## Limits

- No source measures ratio excursions, clip fraction or KL for PPO on CartPole-v1 or any discrete-action task. The published measurements are MuJoCo with Gaussian policies (Engstrom, Ilyas, Wang) using OpenAI-baselines-derived implementations. Whether ratios leave the band in the lesson's run is for the lesson's own run to show.
- SB3's logged diagnostics cannot show the post-update ratio distribution. clip_fraction is averaged over every minibatch of every epoch and measured before each step. approx_kl covers only the last epoch, also before each step. Showing ratios after the full update needs an extra forward pass on the batch after the last step. This is a reading of ppo.py L205, L231, L258–265 and L290–291.
- The previous lesson's corridor, J(p) and L(p′), was not checked, because the brief excludes the archive. Whether L^CLIP ≤ J holds in the corridor depends on J's curvature relative to the tangent at p = 0.5. The writer should compute this rather than assume it.
- No source isolates the clip and shows it keeps the KL small. The two closest results (Ilyas v3 and Engstrom 2020, both on PPO-M) disagree, and neither attributes the KL behaviour to the clip itself.
- The figure readings for Engstrom Figure 2, Ilyas v3 Figure 9 and Truly PPO Figures 4–5 are my approximate readings of plots, not values the papers print. The printed claims are quoted separately.
- Truly PPO Theorem 3 assumes |A| ≥ 3 or a Gaussian policy. CartPole has two actions, where the sampled action's ratio fixes the other action's probability. My own arithmetic, not from a source: with ε = 0.2, an in-band sampled ratio bounds the per-state KL unless the sampled action's old probability is at least 1/(1 + ε) ≈ 0.833. At that point p_new can reach 1 and KL(π_old‖π_new) is infinite. This is not needed for the lesson's main idea.
- CleanRL's ppo.py is not a drop-in reference under the course pins (Contradiction 9 and source 13). Its published CartPole numbers come from its own pins. I did not run it.
- The torch install was verified with the CPU wheel from the PyTorch index. The default PyPI Linux wheel (539 MB plus CUDA 13 packages) resolved but was not downloaded.
- The zoo's CartPole benchmark is one run. The zoo's settings anneal both the learning rate and ε to 0, so they are not a fixed-ε reference.
- I could not obtain commit dates for the SB3 and zoo tags because GitHub's API is blocked in this session. Tag SHAs come from git ls-remote, and the release dates come from PyPI.
- Everything else the brief asked for was established: eq. 7, the lower-bound passage, Figures 1–2, Algorithm 1, Table 1, Tables 3 and 5, the SB3 version, loss, defaults and diagnostics, the zoo hyperparameters, the 37 details with CleanRL locators, the pins, and CartPole's reward, cap and threshold.

## Source assets

```text
Asset: Figure 1, Schulman et al. 2017, p. 3: one term of L^CLIP against r, panels A > 0 and A < 0, red dot at r = 1, dashed lines at 1 + ε and 1 − ε
Shows: the flat region beyond the band on the advantage-favoured side (zero gradient) and the unclipped slope on the other side
Crop:  keep both panels, the axis labels, the 1 − ε / 1 / 1 + ε ticks and the red dots; drop the surrounding body text; the caption's meaning ("the red circle ... starting point for the optimization, i.e., r = 1") must travel with it
```

```text
Asset: Figure 2, Schulman et al. 2017, p. 4: Ê[KL], L^CPI, Ê[clip(r)A] and L^CLIP along the linear interpolation from θ_old (0) to the updated parameters (1), Hopper-v1 first update
Shows: L^CLIP below L^CPI everywhere, maximal at the updated policy where KL ≈ 0.02, then falling; the clipped term alone plateaus
Crop:  keep the legend, both axes and the dotted verticals at 0 and 1; the Hopper-v1 / first-update context from the caption must be stated
```

```text
Asset: Table 1, Schulman et al. 2017, p. 6: average normalized score for no clipping, three ε values, three adaptive-KL targets and four fixed-KL β values
Shows: no clipping at −0.39 against 0.82 for ε = 0.2 under the same hyperparameters
Crop:  keep every row and the caption's "over 21 runs ... on 7 environments"; a table in the page's own markup reproduces it more legibly than an image
```

```text
Asset: Figure 2, Engstrom et al. 2020, p. 6: middle panel (max ratio per iteration, dashed 1 + ε line) and right panel (mean KL), Humanoid-v2
Shows: max ratios of PPO and PPO-M above 1.2 throughout training, alongside a mean KL that stays below 0.07
Crop:  keep the middle and right panels together with the legend and the dashed line; cropping the ratio panel alone would imply the KL also blew up, which this figure does not show; omit the reward panel unless needed
```

```text
Asset: Figure 9, Ilyas et al. 2018 (arXiv v3), p. 13: max ratio and mean KL on log2 axes for TRPO, PPO and PPO-M on Humanoid
Shows: the 2018 finding that PPO-M's mean KL rises above TRPO's while PPO's stays low
Crop:  keep the log2 tick labels and the legend; must be labelled as the superseded 2018 preprint whose conclusion Engstrom et al. 2020 reversed
```

```text
Asset: Figure 4 (p. 18) and Figure 5 (p. 19), Wang et al. arXiv v2: proportion of ratios outside the band, and max ratio per update, for PPO and PPO-RB on Hopper, Swimmer, Reacher, Walker2d
Shows: the out-of-band share rising over training (to ≈ 0.55 on Walker2d) and max ratios well above 1.2
Crop:  keep all four panels and the legend; the PPO-RB curve is the authors' own method and can be cropped out only if the caption says so; keep the y-axis labels, because the panels use different scales
```

- SB3 ppo.py, rl-baselines3-zoo, CleanRL ppo.py and the 37-details post: None found. The evidence is code lines, best shown as a listing, not an image.
- Gymnasium CartPole docs: None found that carries an argument. The page's cart-pole animation is decorative.
- Spinning Up, Schulman's KL blog and the PyPI pages: None found.

## Discarded

```text
https://openreview.net/forum?id=r1etN1rtPB and https://openreview.net/forum?id=ryxdEkHtPS: OpenReview served a browser-verification page; the arXiv versions carry the ICLR 2020 camera-ready header, so I cite those instead
https://arxiv.org/abs/1811.02553v1 and https://arxiv.org/abs/1811.02553v2: same trust-region section as v3, read only far enough to confirm; v3 is the last version carrying it
https://github.com/hill-a/stable-baselines/issues/213: a user thread (2019) that motivated SB3's target_kl; I read it only through a fetch summary, and SB3's own docstring already states the claim, so it adds nothing citable
https://stable-baselines3.readthedocs.io/en/v2.9.2/misc/changelog.html: HTML extraction lost the entries; nothing in the brief depends on the changelog, since the v2.9.2 source was read directly
```
