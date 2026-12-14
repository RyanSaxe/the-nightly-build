# Evidence: reinforcement-learning/policy-learning-diagnostics (researcher 01)

The sources fully support the derivation half of the commission. Schulman's note
defines k1, k2 and k3, shows k3 is unbiased because E_q[r] = 1, and shows it is
non-negative because log x ≤ x − 1. Both libraries compute the three diagnostics
in code that can be cited to the line. In both, the explained-variance target
minus the prediction is exactly the GAE advantage, so the logged number equals
1 − Var[Â]/Var[R̂] on the critic as it stood before the update. The sources are
thinner on two things the commission assumes. First, neither library logs "how
far one update moved". SB3 logs the mean k3 over the minibatches of the last
epoch only. CleanRL logs one minibatch's k3, taken before the final gradient
step. Second, no primary gives a numeric healthy range for explained variance or
entropy. For KL the attributed figures are a target of 0.01 (Spinning Up, the PPO
paper's best adaptive setting, CleanRL's suggested flag value), "0.01 or 0.05"
(Spinning Up's docstring), about 0.02 after one update (PPO paper Figure 2) and
"generally below 0.02" (the 37-details authors). Andy Jones's post argues the
opposite of the commission's last clause in one respect. It says most numerical
bugs make every metric go wrong together, so whether a planted bug moves only
"its" diagnostic has to be tested on the page. It cannot be assumed. One case the
commission suggests breaks a diagnostic outright: in a one-state, one-step,
two-action probe, a perfect critic scores explained variance 0, and the score is
NaN if both actions pay the same (see Contradictions).

## Versions checked on 2026-12-14

```text
Stable-Baselines3   2.9.2 (PyPI latest, uploaded 2026-10-26); git tag v2.9.2 = 0cdcd200deef06b9ad0af72f6ddfb07c06c6df39.
                    Installed wheel's ppo.py, common/utils.py, common/buffers.py are byte-identical to the tag.
                    Ran PPO("MlpPolicy", "CartPole-v1") for 3 x 2048 steps: train/approx_kl, train/entropy_loss,
                    train/explained_variance all logged under those names. Works as described below.
CleanRL             No versioned release of the scripts. master HEAD = fe8d8a03c41a7ef5b523e2e354bd01c363e786bb
                    (2026-04-20). cleanrl/ppo.py and cleanrl/ppo_continuous_action.py exist with the lines cited.
                    NOT run: executing the downloaded script was refused by this session's permission
                    classifier. Behaviour below is from reading the source.
Gymnasium           1.4.0. CartPole-v1 registered, max_episode_steps 500, reward_threshold 475.0.
PyTorch / NumPy     2.15.0 / 2.5.5 in the check environment.
Spinning Up         master HEAD 038665d62d569055401d91856abb287263096178.
OpenAI Baselines    master HEAD ea25b9e8b234e6ee1bca43083f8f3cf974143998, the same commit the 37-details post links.
scikit-learn docs   stable = 1.10.0.
```

## Sources

```text
URL:         http://joschu.net/blog/kl-approx.html
Kind:        primary. John Schulman wrote the note and ran the experiment in it; the https address does not
             connect, so the http address is where the page lives.
Establishes: firsthand: the definitions of k1, k2, k3; why k2 has low bias; the control-variate argument
             for k3; the Gaussian bias/stdev tables and the code that produced them.
Paraphrase:  For samples x ~ q and r = p(x)/q(x), k1 = −log r is unbiased for KL[q, p] but has high
             variance because it is negative for about half the samples. k2 = ½(log r)² has lower variance
             and low bias, because its expectation is an f-divergence with f''(1) = 1, which matches KL to
             second order when p ≈ q. Adding λ(r − 1), which has expectation zero, keeps k1 unbiased; λ = 1
             makes every sample non-negative because log x ≤ x − 1, giving k3 = (r − 1) − log r, the gap
             between log and its tangent at 1 (a Bregman divergence). The same construction gives
             r log r − (r − 1) for KL[p, q]. In the tables, k3 is unbiased with stdev equal to or below k2's,
             and Schulman says it "appears to be a strictly better estimator".
Locators:    Posted 2020/03/07. k1 and k2: paragraphs 4–5. f-divergence argument: paragraphs 6–7. Control
             variate and k3: paragraphs 8–9. Summary of both estimators: the list after "In summary".
             Tables: the two tables after "Now let's compare the bias and variance". Code: final block.
Quote:       "it's negative for half of the samples, whereas KL is always positive" (on k1; exact wording
             matters because it is the motivation the libraries cite).
Quote:       "This is a reasonable choice if KL is just being used as a diagnostic, as is often the case in
             reinforcement learning." (why log-probs alone are stored)
Note:        The prose says q = N(0,1), p = N(0.1,1); the code assigns p = N(0,1), q = N(0.1,1). For
             equal-variance Gaussians KL is symmetric, so the table is unaffected. I reproduced both tables
             with NumPy (see Numbers).
```

```text
URL:         https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/ppo/ppo.py
Kind:        primary. The SB3 project's own source for the version current today.
Establishes: exactly what SB3 2.9.2 computes and logs for the three diagnostics, and when.
Paraphrase:  Per minibatch, ratio = exp(log_prob − old_log_prob). entropy_loss = −mean(entropy), or
             −mean(−log_prob) when the distribution has no analytic entropy. approx_kl_div =
             mean((exp(log_ratio) − 1) − log_ratio), i.e. k3 with r = π_new/π_old and samples from π_old, so
             it estimates KL[π_old ‖ π_new]. It is computed under no_grad BEFORE that minibatch's optimizer
             step. The early-stop test (approx_kl_div > 1.5·target_kl) also runs before the step, and breaks
             out of the epoch. approx_kl_divs is re-created at the top of every epoch, while entropy_losses
             is created once, so the logged train/approx_kl is the mean over the last epoch's minibatches
             only (or the partial epoch where early stopping fired, including the value that tripped it),
             and train/entropy_loss is the mean over every minibatch of every epoch. explained_variance is
             computed after all epochs, from rollout_buffer.values (the critic's predictions made during
             the rollout, i.e. before this update) against rollout_buffer.returns.
Locators:    v2.9.2: L58–61 target_kl docstring ("By default, there is no limit on the kl div.");
             L100 target_kl default None; L198 entropy_losses = [] (outside the epoch loop);
             L204 epoch loop; L205 approx_kl_divs = [] (inside it); L207 minibatch loop;
             L222 ratio; L248–252 entropy_loss (L250 no-entropy branch, L252 analytic branch); L254 append;
             L256 total loss; L258–261 comment citing issue #417, PR #419 and the Schulman blog;
             L262–265 log_ratio and approx_kl_div (k3); L267–271 early stop at 1.5 × target_kl;
             L273–278 gradient step; L284 explained_var; L287 record train/entropy_loss;
             L290 record train/approx_kl (np.mean of approx_kl_divs); L293 record train/explained_variance.
Quote:       L258: "# Calculate approximate form of reverse KL Divergence for early stopping" (SB3 calls this
             direction "reverse"; the estimator's own direction is KL[old ‖ new]).
```

```text
URL:         https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/common/utils.py#L49-L65
Kind:        primary. SB3's definition of the metric it logs.
Establishes: the explained-variance formula, its NaN rule, and SB3's stated interpretation.
Paraphrase:  explained_variance(y_pred, y_true) asserts 1-D inputs and returns 1 − Var[y_true − y_pred] /
             Var[y_true], or NaN when Var[y_true] == 0. Docstring: ev = 0 means "might as well have predicted
             zero", ev = 1 is perfect prediction, ev < 0 is "worse than just predicting zero". The docstring
             and code are copied from OpenAI Baselines' math_util.py (below).
Locators:    L49 signature; L50–62 docstring; L64–65 computation.
```

```text
URL:         https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/common/buffers.py#L403-L438
Kind:        primary.
Establishes: what the explained-variance target is.
Paraphrase:  compute_returns_and_advantage runs GAE backwards (delta at L433, recursion at L434) and then
             sets returns = advantages + values (L438), a TD(λ) return built from the same values the critic
             predicted. So target − prediction in explained_variance is exactly the GAE advantage, and the
             logged figure equals 1 − Var[Â]/Var[R̂]. I confirmed the identity numerically on three SB3
             CartPole rollouts (Numbers).
Locators:    L403 def; L425–435 GAE loop; L438 returns.
```

```text
URL:         https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/common/on_policy_algorithm.py#L320-L340
Kind:        primary.
Establishes: when the train/ block is printed relative to the update it describes.
Paraphrase:  learn() calls collect_rollouts (L324), then dump_logs(iteration) (L335), then train() (L337).
             compute_returns_and_advantage runs at the end of collect_rollouts (L262). So the train/ values
             printed in the table labelled "iterations N" come from the train() call that followed rollout
             N − 1; the first table has no train/ block. In my run, the table labelled iteration 2 showed
             explained_variance −0.00215, which matched rollout 1's buffer exactly.
Locators:    L262, L324, L335, L337.
```

```text
URL:         https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/common/distributions.py
Kind:        primary.
Establishes: which entropy SB3 uses for each action distribution.
Paraphrase:  Categorical returns torch's analytic entropy (nats). DiagGaussian sums per-dimension analytic
             entropies. SquashedDiagGaussian (and gSDE with squashing) returns None, which sends ppo.py to the
             −mean(−log_prob) branch, a one-sample estimate.
Locators:    L298–299 Categorical; L180–181 DiagGaussian; L244–247 SquashedDiagGaussian returns None;
             L580–585 StateDependentNoise.
```

```text
URL:         https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/common/policies.py#L615-L625
Kind:        primary.
Establishes: why an untrained discrete SB3 policy starts at maximum entropy.
Paraphrase:  With ortho_init (default True, L455) the action head is initialised with gain 0.01 (L620) and
             the value head with gain 1 (L621). Logits start near zero, so a two-action policy starts at
             entropy ≈ ln 2. Measured: 0.693147 nats on 256 CartPole observations at seed 0.
             log_std_init defaults to 0.0 (L457), so a Gaussian policy starts at σ = 1.
Locators:    L455, L457, L620–621.
```

```text
URL:         https://stable-baselines3.readthedocs.io/en/v2.9.2/common/logger.html
Kind:        primary. SB3's own description of its log keys (docs source docs/common/logger.md in the tag).
Establishes: what SB3 says the keys mean; it repeats the code's sign convention.
Paraphrase:  approx_kl is "approximate mean KL divergence between old and new policy (for PPO), it is an
             estimation of how much changes happened in the update". entropy_loss is the "Mean value of the
             entropy loss (negative of the average policy entropy)". explained_variance is the "Fraction of
             the return variance explained by the value function", linked to scikit-learn's metric. The
             example table on the page (approx_kl 0.0378, entropy_loss −1.06, explained_variance 0.999,
             std 0.205, ep_len 200) is a continuous-action run: it logs train/std. Its entropy is not a
             discrete-action benchmark.
Locators:    "Explanation of logger output" > "train/" bullets (logger.md L89, L95, L96–97); example table
             logger.md L36–60.
```

```text
URL:         https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/docs/misc/changelog.md
Kind:        primary.
Establishes: when SB3 moved from k1 to k3 and moved the KL check.
Paraphrase:  Release 1.1.0 (2021-07-01): "Updated the KL Divergence estimator in the PPO algorithm to be
             positive definite and have lower variance" and "Updated the KL Divergence check in the PPO
             algorithm to be before the gradient update step rather than after end of epoch". Release 2.8.0
             (2026-04-01) fixed n_updates counting in MaskablePPO/RecurrentPPO when target_kl exits early.
Locators:    changelog.md L1260 (1.1.0 header), L1280–1281; L92 (2.8.0 header), L115.
```

```text
URL:         https://github.com/DLR-RM/stable-baselines3/issues/417
Kind:        primary. The SB3 maintainers' own discussion of the change.
Establishes: SB3's stated reason for adopting k3: the old estimator could go negative.
Paraphrase:  Opened 2021-05-03 by 0xprofessooor, "[Feature Request] Better KL Divergence Approximation",
             citing Schulman's note. araffin asked whether KL can be negative; Miffyli answered that only the
             naive approximation then in use could give negative values. Closed by PR #419.
Locators:    Opening post and the 2021-05-04 comments.
Caution:     Read through a summarising fetch tool, not raw HTML (direct fetches of github.com pages were
             refused by the session proxy). Recheck the wording on the page before quoting it.
```

```text
URL:         https://github.com/DLR-RM/stable-baselines3/pull/419
Kind:        primary.
Establishes: the PR description for the change.
Paraphrase:  "Add the Schulman KL Divergence estimator and moved the KL check before the gradient update."
             Opened 2021-05-05, merged 2021-05-10 by Miffyli. A reviewer noted the change brought "a major
             change in value scale" of the logged KL.
Locators:    PR description; review comments.
Caution:     Same summarising-fetch caveat as #417. The changelog above corroborates the substance.
```

```text
URL:         https://github.com/hill-a/stable-baselines/issues/213
Kind:        primary. The issue SB3's target_kl docstring cites.
Establishes: why target_kl exists in the SB lineage: clipping alone did not prevent large updates.
Paraphrase:  Opened 2019-02-24 by ernestum, quoting Spinning Up's early-stopping passage. araffin
             (2019-03-01) said neither PPO1 nor PPO2 did this and that the KL was only logged; a user reported
             catastrophic failures "often accompanied by a large KL divergence". Closed 2021-07-20 pointing
             to SB3 PR #419. No KL values are given.
Locators:    Opening post; comments of 2019-03-01 and 2019-03-26.
Caution:     Summarising-fetch caveat as above.
```

```text
URL:         https://github.com/vwxyzjn/cleanrl/blob/fe8d8a03c41a7ef5b523e2e354bd01c363e786bb/cleanrl/ppo.py
Kind:        primary. CleanRL's own single-file PPO for CartPole-v1, at today's master.
Establishes: exactly what CleanRL computes and logs.
Paraphrase:  Per minibatch, logratio = newlogprob − b_logprobs, ratio = exp(logratio); under no_grad,
             old_approx_kl = mean(−logratio) (k1) and approx_kl = mean((ratio − 1) − logratio) (k3), both
             before the gradient step. entropy_loss = entropy.mean(), a POSITIVE mean entropy, subtracted in
             the loss with ent_coef. After each epoch, training breaks if the last minibatch's approx_kl >
             target_kl (no 1.5 factor). Logged values of losses/entropy, losses/old_approx_kl and
             losses/approx_kl are whatever the variables hold after the loop: the last minibatch of the last
             epoch run, a single 128-sample minibatch at defaults. Only losses/clipfrac is averaged over all
             minibatches. explained_var uses y_pred = b_values (rollout-time values) and y_true = b_returns,
             where returns = advantages + values, so it too equals 1 − Var[Â]/Var[R̂] on the pre-update
             critic, NaN when Var[y_true] = 0.
Locators:    L37 env_id "CartPole-v1"; L39 total_timesteps 500000; L43–61 num_envs 4, num_steps 128,
             gae_lambda 0.95, num_minibatches 4, update_epochs 4, clip_coef 0.2, clip_vloss True;
             L63 ent_coef 0.01; L69 target_kl None; L108 critic head std 1.0; L115 actor head std 0.01;
             L131–132 batch_size and minibatch_size; L231 returns = advantages + values; L238–239 b_returns,
             b_values; L244 epoch loop; L251–252 logratio, ratio; L255–257 old_approx_kl (k1) and approx_kl
             (k3); L284 entropy_loss; L285 loss; L288–290 gradient step; L292 early stop;
             L295–297 explained_var; L303 losses/entropy; L304 losses/old_approx_kl; L305 losses/approx_kl;
             L306 losses/clipfrac; L307 losses/explained_variance.
Same lines in cleanrl/ppo_continuous_action.py: L246 returns; L271–272 k1, k3; L299 entropy_loss;
             L307 early stop; L312 explained_var; L318–322 logging.
```

```text
URL:         https://docs.cleanrl.dev/rl-algorithms/ppo/#explanation-of-the-logged-metrics
Kind:        primary. CleanRL's own documentation.
Establishes: CleanRL's description of its keys, which differs from its code in one respect.
Paraphrase:  losses/old_approx_kl is "(-logratio).mean(), which corresponds to the k1 estimator";
             losses/approx_kl is a "better alternative" corresponding to k3 (the page misspells
             old_approx_kl as "olad_approx_kl"). losses/entropy is "the mean entropy value across all data
             points"; losses/explained_variance is "the explained variance for the value function".
Locators:    Section "Explanation of the logged metrics" under ppo.py.
```

```text
URL:         https://arxiv.org/abs/1707.06347
Kind:        primary. Schulman, Wolski, Dhariwal, Radford, Klimov (OpenAI), "Proximal Policy Optimization
             Algorithms", v2, 28 Aug 2017.
Establishes: the KL direction PPO uses, the origin of the 1.5 factor, tested KL targets, and one measured
             per-update KL.
Paraphrase:  Section 4 (adaptive KL penalty) computes d = Ê_t[KL[π_old(·|s_t), π_θ(·|s_t)]] after each
             update and halves β if d < d_targ/1.5, doubles it if d > d_targ × 1.5; "The parameters 1.5 and
             2 above are chosen heuristically". Table 1 tests d_targ = 0.003, 0.01, 0.03. Figure 2: after
             the first PPO update on Hopper-v1 the new policy has KL "about 0.02" from the old, the point
             where L^CLIP is maximal. Equation 9 adds an entropy bonus c2·S[π_θ]; Table 5 (Atari) uses
             c2 = 0.01; the MuJoCo experiments use no entropy bonus (Section 6.1).
Locators:    Section 4, Eq. 8 and the bullets after it; Figure 2 caption (p. 4); Section 5, Eq. 9;
             Section 6.1 and Table 1 (p. 6); Table 5 (appendix).
```

```text
URL:         https://spinningup.openai.com/en/latest/algorithms/ppo.html
Kind:        primary. OpenAI's Spinning Up documentation of its own PPO.
Establishes: Spinning Up's target_kl guidance and its early-stopping rationale.
Paraphrase:  Default target_kl = 0.01, documented as "Roughly what KL divergence we think is appropriate
             between new and old policies after an update. This will get used for early stopping. (Usually
             small, 0.01 or 0.05.)" The "You Should Know" box says clipping can still leave the new policy
             too far from the old, so the implementation stops taking gradient steps once mean KL passes a
             threshold. "Exploration vs. Exploitation": the policy "typically becomes progressively less
             random" over training and may get trapped in local optima.
Locators:    "Key Equations" > "You Should Know"; "Exploration vs. Exploitation"; "Documentation: PyTorch
             Version" > target_kl parameter.
```

```text
URL:         https://github.com/openai/spinningup/blob/038665d62d569055401d91856abb287263096178/spinup/algos/pytorch/ppo/ppo.py
Kind:        primary.
Establishes: Spinning Up's estimator and threshold.
Paraphrase:  approx_kl = (logp_old − logp).mean() (k1) and ent = pi.entropy().mean(). Before each of up to
             80 full-batch policy steps, training stops if the MPI-averaged kl > 1.5 × target_kl. This is
             where SB3's 1.5 factor comes from (SB3's docstring credits Spinning Up as a code source).
Locators:    L91 target_kl=0.01; L184–186 docstring; L237 approx_kl; L238 ent; L265–271 loop and early stop.
```

```text
URL:         https://github.com/openai/baselines/blob/ea25b9e8b234e6ee1bca43083f8f3cf974143998/baselines/ppo2/model.py#L87
Kind:        primary.
Establishes: Baselines PPO2 logs k2, not k1.
Paraphrase:  approxkl = .5 * tf.reduce_mean(tf.square(neglogpac − OLDNEGLOGPAC)), i.e. mean ½(log r)².
             entropy = mean of the policy's entropy (L61). The stats are named policy_loss, value_loss,
             policy_entropy, approxkl, clipfrac (L115–116) and averaged over all minibatches
             (ppo2.py L183). explained_variance(values, returns) is logged as misc/explained_variance
             (ppo2.py L195, L200).
Locators:    model.py L61, L87, L115–116; ppo2.py L183, L195, L200 (same commit).
```

```text
URL:         https://github.com/openai/baselines/blob/ea25b9e8b234e6ee1bca43083f8f3cf974143998/baselines/common/math_util.py#L25-L38
Kind:        primary.
Establishes: origin of the explained_variance function SB3 and CleanRL copy.
Paraphrase:  Same formula, same NaN rule, same three-line interpretation docstring as SB3's utils.py.
Locators:    L25–38.
```

```text
URL:         https://iclr-blog-track.github.io/2022/03/25/ppo-implementation-details/
Kind:        mixed. Huang, Dossa, Raffin, Kanervisto, Wang, "The 37 Implementation Details of Proximal Policy
             Optimization", ICLR Blog Track, 2022-03-25. Primary for the authors' own debugging experience and
             CleanRL's design (Huang wrote CleanRL); secondary, and wrong, when describing Baselines' code.
Establishes: firsthand: "We have generally found the approx_kl stays below 0.02"; CleanRL includes
             --target-kl 0.01 but leaves it off by default; check that the ratio is exactly 1 on the first
             minibatch of the first epoch. Repeats (incorrectly) that Baselines' approxkl is k1.
Paraphrase:  "Debug variables" describes PPO2's approxkl as (−logratio).mean(), "the k1 estimator", and
             recommends k3 as "unbiased and has less variance". "Recommendations" > "Check
             Kullback-Leibler (KL) divergence": approx_kl usually stays below 0.02; if it becomes too high
             "it usually means the policy is changing too quickly and there is a bug". "Check if ratio=1":
             if the first-minibatch ratios are not all 1, the code has not reconstructed the rollout
             distribution. "Early Stopping of the policy optimizations": --target-kl 0.01, off by default;
             Spinning Up stops only policy updates, CleanRL stops both policy and value updates.
Locators:    Section of 13 core details, item "Debug variables (ppo2/model.py#L115-L116)"; "Early Stopping of
             the policy optimizations (ppo/ppo.py#L269-L271)"; "Recommendations" bullets 2 and 3.
```

```text
URL:         https://andyljones.com/posts/rl-debugging.html
Kind:        primary for the author's own practitioner advice ("andy jones", dated 2021/01/01 on the page;
             no affiliation stated). It is guidance from experience, not a measured study.
Establishes: qualitative healthy trajectories for relative entropy, KL and residual variance; the claim that
             return/loss curves do not localise bugs; the counter-claim that errors are not local.
Paraphrase:  Relative policy entropy (entropy / maximum entropy) "will usually start near 1, then rapidly
             fall for a while, then flatten out"; near 1 throughout means no policy is being learned; near 0
             means collapse. KL between the collecting policy and the learner's policy on the same batch
             "should be small but positive"; very large in PPO means stale experience; very low means the
             learning rate could go up; negative "shouldn't happen" and means the KL is computed wrongly.
             Residual variance, Var(target − value)/Var(target) = 1 − explained variance, "should start close
             to 1, fall very rapidly early on, and then decrease more gradually"; staying near 1 means the
             value net is not learning; dropping to 0 usually means the policy collapsed. Wild oscillation
             in entropy or residual variance usually means the learning rate is too high. "Loss curves are a
             red herring": the curve "doesn't localise errors". But "Errors aren't local": a numerical error
             "gets smeared throughout the system", so most bugs show as "all your metrics going weird at the
             same time".
Locators:    "Theory" > "Why is debugging RL so hard?" > "Feedback is poor", first bullet "Errors aren't
             local" (the author calls it "the single biggest issue with debugging RL systems"); "Practical Advice" > "Loss curves are a red herring"; "Log excessively." >
             "Relative policy entropy", "Kullback-Leibler divergence", "Residual variance".
```

```text
URL:         https://scikit-learn.org/stable/modules/model_evaluation.html#explained-variance-score
Kind:        primary for scikit-learn's metric, the page SB3's logger docs link (scikit-learn 1.10.0).
Establishes: the definition and the property that explained variance ignores a constant offset.
Paraphrase:  explained_variance(y, ŷ) = 1 − Var{y − ŷ}/Var{y}; best score 1.0. Unlike R², it "does not
             account for systematic offset in the prediction", so R² "should be preferred in general". With a
             constant target the score is NaN or −Inf, which scikit-learn replaces with 1.0 or 0.0 by
             default (force_finite); SB3 and CleanRL return NaN instead.
Locators:    Section 3.4.6.8 "Explained variance score".
```

```text
URL:         https://arxiv.org/abs/2504.10637
Kind:        primary. Amini, Vieira, Cotterell, "Better Estimation of the Kullback–Leibler Divergence Between
             Language Models", v3 revised 25 Oct 2025.
Establishes: a published caveat to Schulman's "strictly better": λ = 1 does not guarantee lower variance.
Paraphrase:  Writing k3 as a control-variate estimator with coefficient α, α = 1 is the only value that
             guarantees non-negativity, but it increases variance when the optimal α* < ½. In their
             language-model experiments the α = 1 estimator showed high variance and many outliers for some
             prompts, and Var[g] "can be unbounded" for certain prompts. Their notation samples from p and
             estimates KL(p‖q); this is Schulman's KL[q, p] with the letters swapped.
Locators:    Section 1 (introduction, paragraph on Schulman); Section 2.3 "KL Estimation with a Control
             Variate", Remarks and footnotes 10–11; Section 5.1 and Figure 1.
```

## Contradictions

- **"How far one update moved" is not what either library logs.** SB3's
  train/approx_kl is the mean of k3 over the last epoch's minibatches, each
  measured before that minibatch's gradient step (ppo.py L205, L262–265, L290).
  It describes the policy partway through the last epoch, not the policy after
  the final step. CleanRL's losses/approx_kl is a single 128-sample minibatch's
  k3, also taken before the final step (ppo.py L255–257, L305). Neither equals
  the KL between the old policy and the finished update on the whole batch. SB3's
  docs call it "an estimation of how much changes happened in the update"
  (logger.md L89), which is looser than the code.
- **The libraries disagree on the sign and aggregation of entropy.** SB3 logs
  train/entropy_loss = −(mean entropy), averaged over all minibatches of all
  epochs (ppo.py L198, L252, L287). CleanRL logs losses/entropy = +(mean
  entropy) for the last minibatch only (ppo.py L284, L303), although its docs
  say "across all data points". A healthy two-action start reads −0.693 in SB3
  and +0.693 in CleanRL.
- **The four reference implementations log three different KL estimators.**
  Spinning Up logs k1 (ppo.py L237). Baselines PPO2 logs k2 (model.py L87). SB3
  logs k3 (since 1.1.0), and CleanRL logs both k1 and k3. The 37-details post
  says Baselines' approxkl is k1. The Baselines code at the commit that post
  links computes k2.
- **Early-stopping thresholds differ.** Spinning Up and SB3 stop when KL exceeds
  1.5 × target_kl, checked before every gradient step (Spinning Up L269; SB3
  L267). CleanRL stops when KL exceeds 1 × target_kl, checked once per epoch on
  the last minibatch (L292). The PPO paper's 1.5 is a dead band for adapting β,
  "chosen heuristically" (Section 4). It is not a stopping rule.
- **k3's lower variance is conditional.** Schulman shows k3 at or below k2's
  stdev in two Gaussian cases and calls it "strictly better". Amini et al. show
  λ = 1 raises variance when α* < ½ and observed very high variance on some
  language-model prompts. My own Gaussian check (Numbers) finds k3's stdev
  exceeds k1's once the true KL is somewhere between 0.5 and 1.1 nats. Near
  p = q a first-order expansion gives α* → 1, so at PPO's per-update KL of about
  0.01–0.02 k3 sits in its favourable regime. That last step is my derivation;
  no source states it.
- **Andy Jones's "negative KL means a bug" holds for k3 only.** A batch mean of
  k1 can be negative with correct code. In my two-action check, about 19% of
  64-sample minibatches give a negative k1 mean at a true KL of 0.020. SB3
  maintainers adopted k3 for this reason (issue #417). k3 is non-negative for
  every sample, so a negative k3 does indicate a bug.
- **Errors not being local cuts against the commission's last clause.** The
  commission expects a planted bug to move "the diagnostic it should". Andy
  Jones says most numerical bugs make "all your metrics" go wrong together,
  because information flows in a loop. The actor and critic are coupled through
  the advantage, so a critic bug changes Â, which changes the policy update and
  can move KL and entropy too. The writer's run has to show which diagnostics
  move. The page cannot assert it.
- **Explained variance in the commission's suggested probe.** I derived this
  from the definition (utils.py L64–65, buffers.py L438); no source states it.
  In a one-step episode there is no bootstrap, so R̂ = r and Â = r − V(s). With
  a single start state, the best possible critic predicts V = E[r], and
  explained variance is exactly 0. If both actions pay the same, Var[R̂] = 0 and
  both libraries log NaN. With several observable start states, a perfect
  critic's explained variance is Var(E[r|s]) / Var(r), the share of return
  variance the state explains, which can be worked out by hand. Even a perfect
  critic scores below 1 whenever the policy or the environment is stochastic.
- **Explained variance cannot see a constant offset in V.** scikit-learn states
  this for its metric (Section 3.4.6.8), and the formula is the same in both
  libraries. Inside PPO the targets are built from V, so an offset also shifts
  every TD error by about −(1 − γ)c, and by −c on steps that end in a
  termination (buffers.py L433). The derivation is mine. The consequence is that
  a bug that only adds a constant to V moves explained variance mainly through
  terminal steps, so it is a poor choice of planted bug for this diagnostic.
- **What the logged explained variance describes.** In both libraries it scores
  the critic as it stood during the rollout, before this iteration's update
  (SB3 L284 on rollout_buffer.values; CleanRL L295 on b_values). SB3 then prints
  it one iteration later in its table (on_policy_algorithm.py L335 before L337).
- **The entropy floor applies only to discrete actions.** For Gaussian policies
  SB3 and CleanRL log differential entropy, 0.5·ln(2πeσ²) per dimension, which
  is 1.419 at their default σ = 1 and goes negative below σ ≈ 0.242. Zero is not
  "deterministic" there. This is a standard fact, not drawn from these sources.
  The commission's "how far from deterministic" reading holds for CartPole's
  categorical policy.

## Numbers

```text
Figure: Schulman Table 1 (true KL 0.005, q=N(0,1), p=N(0.1,1)): bias/true k1 0, k2 0.002, k3 0; stdev/true k1 20, k2 1.42, k3 1.42
Owner:  Schulman, "Approximating KL Divergence", first table
Scope:  10,000,000 samples from q; ratios to the true KL

Figure: Schulman Table 2 (true KL 0.5, p=N(1,1)): bias/true k1 0, k2 0.25, k3 0; stdev/true k1 2, k2 1.73, k3 1.7
Owner:  Schulman, second table
Scope:  same

Figure: reproduction (NumPy, seed 0, 1e7 samples): KL 0.005 → k1 (0.006, 19.99), k2 (0.002, 1.42), k3 (−0.001, 1.42); KL 0.5 → k1 (−0.001, 2.00), k2 (0.25, 1.73), k3 (0.000, 1.70)  [(bias/true, stdev/true)]
Owner:  researcher check, script /tmp/claude-0/-home-user-the-nightly-build/aa4c5d67-102a-5bea-9f4f-e20d96453eaf/scratchpad/checks/kl_check.py (scratch, may be cleared)
Scope:  confirms the published tables

Figure: k3 vs k1 stdev/true as KL grows (q=N(0,1), p=N(μ,1), 1e7 samples, seed 1): KL 0.125: k1 4.00, k3 1.48; KL 0.5: k1 2.00, k3 1.70; KL 1.125: k1 1.33, k3 2.24; KL 2.0: k1 1.00, k3 3.71
Owner:  researcher check, checks/kl_check2.py in the same scratch folder
Scope:  Gaussian family only; crossover between KL 0.5 and 1.125 nats

Figure: two-action example, π_old = (0.5, 0.5), π_new = (0.6, 0.4): KL[old‖new] = 0.02041 nats, KL[new‖old] = 0.02014, H(old) = ln 2 = 0.69315, H(new) = 0.67301
Owner:  researcher arithmetic (closed form)
Scope:  one state; per-action k1 = (−0.1823, +0.2231), per-action k3 = (0.01768, 0.02314); both have mean 0.02041 under π_old

Figure: P(mean of k1 over 64 samples < 0) = 0.190 in the example above; minimum k3 mean over 100,000 minibatches = 0.0189 (> 0)
Owner:  researcher check, kl_check.py
Scope:  100,000 minibatches of 64 actions drawn from π_old

Figure: PPO adaptive-KL scores: d_targ 0.003 → 0.68, 0.01 → 0.74, 0.03 → 0.71 (clipping ε = 0.2 → 0.82, best overall)
Owner:  PPO paper, Table 1
Scope:  average normalised score, 7 MuJoCo tasks × 3 seeds = 21 runs, 1M steps each

Figure: KL ≈ 0.02 between the old policy and the policy after one PPO update
Owner:  PPO paper, Figure 2 caption
Scope:  first update on Hopper-v1, Section 6.1 hyperparameters

Figure: β adaptation dead band d_targ/1.5 to d_targ × 1.5; factor 2
Owner:  PPO paper, Section 4
Scope:  per policy update

Figure: Spinning Up target_kl default 0.01; documented typical "0.01 or 0.05"; stop at 1.5 × target_kl
Owner:  Spinning Up docs (target_kl parameter) and ppo.py L91, L269
Scope:  per gradient step, full batch, up to 80 steps

Figure: "approx_kl stays below 0.02" (generally)
Owner:  Huang et al., 37 Implementation Details, Recommendations
Scope:  the authors' reproductions of Baselines PPO (Atari, MuJoCo, classic control); no denominator given

Figure: CleanRL suggested --target-kl 0.01, default None
Owner:  37 Implementation Details, "Early Stopping"; cleanrl/ppo.py L69
Scope:  per epoch

Figure: SB3 PPO defaults: target_kl None, n_steps 2048, batch_size 64, n_epochs 10, ent_coef 0.0, gamma 0.99, gae_lambda 0.95
Owner:  SB3 v2.9.2 (read back from a constructed PPO object)
Scope:  single env → 32 minibatches per epoch; logged approx_kl averages the last epoch's 32

Figure: CleanRL ppo.py defaults: num_envs 4, num_steps 128 (batch 512), num_minibatches 4 (minibatch 128), update_epochs 4, ent_coef 0.01, clip_coef 0.2, clip_vloss True, target_kl None, total_timesteps 500000
Owner:  cleanrl/ppo.py at fe8d8a0, L37–69, L131–132
Scope:  per iteration

Figure: initial entropy of SB3's two-action CartPole policy = 0.693147 nats (ln 2 = 0.693147)
Owner:  researcher check, checks/sb3_check.py, seed 0, 256 observations
Scope:  before any update

Figure: SB3 CartPole seed 0, first two logged updates: approx_kl 0.00794, 0.00835; entropy_loss −0.686, −0.670; explained_variance −0.00215, 0.0287 (third rollout's EV 0.240, not yet printed)
Owner:  researcher check, sb3_check.py
Scope:  2048-step rollouts; EV by definition equalled 1 − Var[Â]/Var[R̂] to float32 precision on all three rollouts
         (a smoke test that the keys exist and behave as described, not a result for the page)

Figure: CartPole-v1 episode cap 500 steps, reward threshold 475.0
Owner:  Gymnasium 1.4.0 registry
Scope:  per episode
```

## Limits

- No primary gives a numeric healthy range for explained variance. Andy Jones
  gives only a trajectory (residual variance starts near 1 and falls). SB3's
  docstring gives only the meaning of 0, 1 and negative values.
- No primary gives a numeric healthy range for entropy beyond its maximum, ln|A|
  for a uniform discrete policy (ln 2 = 0.693 for CartPole). Andy Jones's
  trajectory is qualitative.
- The KL figures are guidance and anecdote. Nobody has published a measured
  distribution of per-update KL across tasks. "Below 0.02" is the 37-details
  authors' experience, and 0.02 in the PPO paper is one update on Hopper-v1.
- CleanRL was not executed. Its logging behaviour (last minibatch, positive
  entropy, per-epoch early stop) comes from reading the source at fe8d8a0. The
  session's permission classifier refused running the downloaded script.
- I did not read the course's own ppo.py (from ppo-clipped-objective and
  ppo-implementation-details), because the brief said not to tour the archive.
  I have not checked which KL estimator it uses, which sign it gives entropy, or
  when it computes explained variance. The writer must check that the lesson's
  derivations match that file.
- SB3 issue #417, PR #419 and hill-a/stable-baselines #213 were read through a
  summarising fetch tool. Exact comment wording should be rechecked on the pages
  before it is quoted.
- I found no source that measures which diagnostic a specific planted PPO bug
  moves. That has to come from the writer's runs.

## Source assets

```text
Asset: Schulman note, the two bias/stdev tables (HTML tables, not images) under "Now let's compare the bias and variance"
Shows: k1's stdev is 20× the true KL at KL = 0.005 while k3's is 1.42×, and k2's bias grows from 0.2% to 25% as KL rises
Crop:  keep both tables with their "true KL" lines; better rebuilt as an inline table than captured
```

```text
Asset: PPO paper Figure 2 (p. 4), the surrogate objectives and E_t[KL_t] along the line from θ_old to the updated θ
Shows: one update's KL rising to about 0.02 exactly where L^CLIP peaks
Crop:  keep the KL curve, the L^CLIP curve, the axis and the legend; omit the page header
```

```text
Asset: SB3 logger docs, the example "train/" table (logger.md L36–60, rendered on the v2.9.2 docs page)
Shows: how the three keys print, with entropy_loss negative
Crop:  keep the train/ block; label it as a continuous-action example (it logs std), not a discrete benchmark
```

```text
Asset: Amini et al. Figure 1, box plot of estimator standard deviations on a log scale
Shows: the α = 1 (Schulman k3) estimator's outliers on language-model prompts
Crop:  keep the MC, CV (α = 1) and CV (optimal α) boxes and the log axis; only if the page addresses k3's variance caveat
```

- Source code, the 37-details post, Spinning Up docs, Andy Jones's post and the
  scikit-learn page: None found. The evidence there is text or code, and it is
  better shown as a code listing than as a capture.

## Discarded

```text
https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/docs/guide/rl_tips.md: searched for KL, entropy and explained-variance guidance; none present
https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/docs/modules/ppo.md: no diagnostic guidance beyond the docstring already cited
https://stable-baselines3.readthedocs.io/en/master/common/logger.html: same text as the v2.9.2 page; recorded the version-pinned address instead
```
