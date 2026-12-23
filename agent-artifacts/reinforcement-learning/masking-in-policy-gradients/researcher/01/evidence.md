# Evidence: reinforcement-learning/masking-in-policy-gradients (researcher 01)

The sources support the commission's one idea. Huang and Ontañón state, as their
Proposition 1, that the gradient a masked implementation takes is "the policy gradient of
policy π′θ", the masked softmax over the same logits. They work a four-action example by
hand in which the illegal logit's gradient is 0, and they define and run the naive variant
the commission names: sample from the masked distribution, differentiate the unmasked one.
The evidence is thin in four places. First, their proof argues only that the masked policy
is differentiable in θ. It never writes out the score function, never says "unbiased", and
never says what the naive gradient estimates, so the lesson's derivation is new work. (My
own algebra for the naive case is under Contradictions, checked numerically.) Second, in
their experiments naive masking did not do worse on return. It scored highest on the 4×4
map, and the "KL explodes" result compares unmasked with masked log-probabilities. Third,
sb3-contrib 2.9.2, the current release, stores each rollout mask and reapplies it at
update, as the course said. But its illegal logits get a float32 rounding residual of
about 1e-8, not an exact zero, because it masks log-probabilities already normalized over
every action. A raw-logit `torch.where`, as in the paper's code, gives exactly 0.0.
Fourth, CleanRL's main repository has had no masking variant since 2021-09-11.
CleanRL-style masked PPO files survive in two other repositories.

## Sources

```text
URL:         https://journals.flvc.org/FLAIRS/article/view/130584
             (DOI https://doi.org/10.32473/flairs.v35i.130584; same text as
             https://arxiv.org/abs/2006.14171v3, which https://arxiv.org/abs/2006.14171 serves by default)
Kind:        primary. The authors own the proposition, the worked example and the µRTS results.
Establishes: firsthand: Proposition 1 and its proof; the hand-worked masked and unmasked
             gradients; the definition of "naive invalid action masking"; Table 2 and Fig. 2.
Paraphrase:  Shengyi Huang and Santiago Ontañón, College of Computing & Informatics, Drexel
             University (the footnote marks Ontañón "Currently at Google"). Published in The
             International FLAIRS Conference Proceedings, vol. 35 (2022), dated 2022/05/04; 6 pages.
             The worked example (pp. 2–3) is a one-step MDP with actions a0–a3, reward always +1, a
             policy whose logits are θ = [1, 1, 1, 1], so π = [0.25, 0.25, 0.25, 0.25] (Eq. 1). With
             a0 sampled, the gradient is [0.75, −0.25, −0.25, −0.25]. They make a2 invalid and replace
             its logit with M (e.g. M = −1×10^8), so π′ = [0.33, 0.33, ε, 0.33] (Eqs. 2–4). The
             gradient is then [0.67, −0.33, 0.0000, −0.33] (Eqs. 5–6), which they call the "invalid
             action policy gradient". Subsection "Masking Still Produces a Valid Policy Gradient"
             (p. 3) holds Proposition 1. The proof writes π′θ(·|s) = softmax(mask(l(s))), with
             mask(l(s))_i = l_i if a_i is valid in s and M otherwise. Each element of mask is an
             identity or a constant, so π′θ is differentiable in θ, "which satisfies the assumption
             of policy gradient theorem (Sutton et al. 2000)". The mask depends on the state, so
             they call it "a state-dependent differentiable function". Experiments (pp. 4–6): PPO on
             µRTS resource harvesting, +1 for a harvest and +1 for returning it to base, games capped
             at 200 steps, maps 4×4, 10×10, 16×16 and 24×24, 4 random seeds. Four strategies are
             compared (p. 4): invalid action penalty with r_invalid ∈ {0, −0.01, −0.1, −1}; invalid
             action masking; naive invalid action masking; and masking removed (trained with the
             mask, evaluated without it). The mask covers only the Source Unit and Attack Target Unit
             components, so invalid actions "still could be sampled" through other parameters
             (p. 4). The paper never uses the word "unbiased".
Locators:    Abstract and Introduction p. 1; Background p. 2; "Invalid Action Masking" pp. 2–3
             (worked example Eqs. 1–4 on p. 2, Eqs. 5–6 and Proposition 1 with proof on p. 3);
             "Strategies to Handle Invalid Actions" p. 4 (naive = strategy 3); Fig. 2 p. 4; Table 2
             and "Evaluation Metrics" p. 5; "Evaluation Results" pp. 5–6 ("KL divergence explodes
             for naive invalid action masking" p. 6). arXiv v3 adds appendices: Fig. 3 (all four
             maps, return and KL) on p. 9, and Table 4 hyperparameters on p. 10 (500,000 steps,
             γ 0.99, GAE λ 0.97, clip ε 0.2, entropy coefficient 0.01, gradient-norm threshold 0.5,
             10 update iterations, learning rates 0.0003).
Quote:       "Proposition 1. g_invalid action policy is the policy gradient of policy π′θ." (p. 3)
             "it in fact makes the gradient corresponding to the logits of the invalid action to
             zero." (p. 3)
             "The action shall still be sampled according to the re-normalized probability
             calculated in Equation 4, which ensures no invalid actions could be sampled, but the
             gradient is updated according to the probability calculated in Equation 1." (p. 4)
             "invalid action masking can be seen as applying a state-dependent differentiable
             function during the calculation of the action probability distribution, to produce a
             behavior policy." (p. 1)
```

```text
URL:         https://arxiv.org/abs/2006.14171v1 (25 Jun 2020; v2 26 Jun 2020: https://arxiv.org/abs/2006.14171v2)
Kind:        primary. The 2020 preprint the brief names, by the same authors.
Establishes: section numbers and pages for a 2020 citation; one typo the later versions fix;
             the authors' own statement of what they had not yet established.
Paraphrase:  The argument and the experiments match the FLAIRS version, and Table 2's numbers
             are identical. v1 numbers the sections. §3 "Invalid Action Masking" starts on p. 2,
             with the worked example on p. 3 (unmasked softmax is Eq. 2 there). §3.1 "Invalid
             Action Masking Produces a Valid Policy Gradient" holds Proposition 1 (p. 3), and the
             proof ends on p. 4. §3.2 "Invalid Action Masking as a State-Dependent Differentiable
             Function" is on p. 4. Naive masking is defined in §4.3 (p. 6), Fig. 2 is on p. 6,
             Table 2 on p. 7, and "KL Explosion of naive invalid action masking" on p. 8. In v1 the
             proof defines inv_s(l(s))_i = l_i if valid and "0 otherwise", which v2 corrects to M.
             v2's Conclusions add a future-work line: "we plan to study whether the use of action
             masking has any consequences on the convergence guarantees of the learning
             algorithms". v1 is a NeurIPS-template preprint ("Preprint. Under review.").
Locators:    v1 pp. 2–4 (§3, §3.1, §3.2), p. 6 (§4.3, Fig. 2), p. 7 (Table 2), p. 8 (§4.5);
             v2 Conclusions p. 8.
Quote:       none needed.
```

```text
URL:         https://github.com/vwxyzjn/invalid-action-masking (files invalid_action_masking/ppo_4x4.py and
             invalid_action_masking/ppo_no_adj_4x4.py; checked at commit 6daedd2, 2023-05-09)
Kind:        primary. The paper's own code (footnote 1, p. 2), by the first author.
Establishes: what "naive" means in code, and which log-probabilities each variant's KL curve uses.
Paraphrase:  Both scripts mask with CategoricalMasked: logits = torch.where(masks, logits,
             torch.tensor(-1e+8)), applied to the raw logits (ppo_4x4.py l. 201–216). The masked
             script stores each step's mask in invalid_action_masks (l. 385, 396). It samples and
             takes log-probs under it (l. 399), and passes the stored masks to the update's
             get_action (l. 463–466), so the ratio (l. 467) and approx_kl (l. 486) use masked
             log-probs. The naive script (ppo_no_adj_4x4.py) samples under the mask (l. 347), then
             recomputes the log-prob of that action with the unmasked Categorical (l. 349–353,
             comment "CORE LOGIC: use the action generated by CategoricalMasked, but don't adjust
             the logprobability accordingly"). Its update also calls get_action without masks
             (l. 417–419). Its ratio (l. 420) and approx_kl (l. 439) are therefore computed from
             unmasked log-probabilities. The README maps the files to the experiments (ppo_*,
             ppo_no_adj_*, ppo_no_mask_*).
Locators:    line numbers above, at commit 6daedd29e4b48271c274c4593dcbc9a76be30ce4.
Quote:       none needed.
```

```text
URL:         https://costa.sh/blog-a-closer-look-at-invalid-action-masking-in-policy-gradient-algorithms.html
Kind:        primary for its own code demo. The post is by an author of the paper ("I am happy to
             share the preprint of our paper"); for Proposition 1 it is a restatement.
Establishes: a PyTorch autograd run of the paper's worked example, published 2020-07-01.
Paraphrase:  With logits [1., 1., 1., 1.], action 0 and advantage 1, autograd prints
             [0.7500, −0.2500, −0.2500, −0.2500] unmasked. Masking index 2 with torch.where(…, −1e+8)
             prints probs [0.3333, 0.3333, 0.0000, 0.3333], log_prob −1.0986 and gradient
             [0.6667, −0.3333, 0.0000, −0.3333]. The code comment says "suppose action 1 is invalid"
             but masks index 2.
Locators:    sections "regular" and "invalid action masking" (code and printed output).
Quote:       none needed.
```

```text
URL:         https://github.com/Stable-Baselines-Team/stable-baselines3-contrib/blob/v2.9.2/sb3_contrib/ppo_mask/ppo_mask.py
Kind:        primary. Stable-Baselines Team's own implementation.
Establishes: where MaskablePPO fetches, stores and reapplies masks in the current release.
Paraphrase:  collect_rollouts (l. 181–284). It raises ValueError if use_masking and the env lacks
             action_masks (l. 216–217). Before each step it calls get_action_masks(env) (l. 227–228,
             comment "This is the only change related to invalid action masking"), samples with
             self.policy(obs_tensor, action_masks=action_masks) (l. 230), and stores the mask with
             the step, rollout_buffer.add(..., action_masks=action_masks) (l. 262–270). train
             (l. 309–426) calls self.policy.evaluate_actions(rollout_data.observations, actions,
             action_masks=rollout_data.action_masks) (l. 339–343), so the update reapplies the stored
             rollout mask. The ratio is th.exp(log_prob - rollout_data.old_log_prob) (l. 352).
             approx_kl_div uses the same two log-probs (l. 392–394).
Locators:    line numbers above at tag v2.9.2 (commit a8af636, 2026-10-26, which is also master's head).
Quote:       none needed.
```

```text
URL:         https://github.com/Stable-Baselines-Team/stable-baselines3-contrib/blob/v2.9.2/sb3_contrib/common/maskable/buffers.py
Kind:        primary.
Establishes: the buffer keeps one mask row per step and returns it with each minibatch.
Paraphrase:  MaskableRolloutBuffer.reset allocates action_masks as ones of shape (buffer_size,
             n_envs, mask_dims) (l. 75). add writes the mask when one is passed (l. 83–84), and
             otherwise the row stays all ones, which is what use_masking=False leaves. get flattens
             "action_masks" with the other arrays (l. 100), and _get_samples returns it in
             MaskableRolloutBufferSamples (l. 114–124).
Locators:    l. 60–124.
Quote:       none needed.
```

```text
URL:         https://github.com/Stable-Baselines-Team/stable-baselines3-contrib/blob/v2.9.2/sb3_contrib/common/maskable/distributions.py
Kind:        primary.
Establishes: how the mask is applied, and why the illegal logits' gradient is zero only to rounding.
Paraphrase:  MaskableCategorical.__init__ calls Categorical.__init__, then keeps
             self._original_logits = self.logits (l. 42–43). apply_masking sets
             HUGE_NEG = th.tensor(-1e8, dtype=self.logits.dtype) and
             logits = th.where(self.masks, self._original_logits, HUGE_NEG), then reinitializes the
             Categorical (l. 56–70). torch's Categorical stores self.logits already normalized,
             logits − logsumexp(logits) over every action (next entry). So what sb3-contrib masks is
             each action's unmasked log-probability, not the raw logit. A legal entry still depends
             on the illegal logits through that first logsumexp, and the dependence cancels only up
             to float rounding (see Numbers). The masked entropy zeroes illegal terms (l. 72–82).
             git blame dates the masking lines to 2021-09-23 (commit ab24f80).
Locators:    l. 18–82; MaskableCategoricalDistribution.apply_masking l. 161–162.
Quote:       none needed.
```

```text
URL:         https://github.com/pytorch/pytorch/blob/v2.14.1/torch/distributions/categorical.py
Kind:        primary. PyTorch's own source.
Establishes: Categorical normalizes logits at construction.
Paraphrase:  With logits given, self.logits = logits - logits.logsumexp(dim=-1, keepdim=True)
             (l. 78). The same line was in the torch 2.14.1 wheel used for the checks.
Locators:    l. 76–78.
Quote:       none needed.
```

```text
URL:         https://github.com/Stable-Baselines-Team/stable-baselines3-contrib/blob/v2.9.2/sb3_contrib/common/maskable/policies.py
             (with sb3_contrib/common/maskable/utils.py at the same tag)
Kind:        primary.
Establishes: forward, evaluate_actions and predict apply a mask only when one is passed.
Paraphrase:  forward applies distribution.apply_masking(action_masks) when action_masks is not
             None, then samples and takes the log-prob (l. 113–143). evaluate_actions does the same
             before log_prob and entropy (l. 325–353). get_distribution likewise (l. 355–368).
             utils.py: EXPECTED_METHOD_NAME = "action_masks" (l. 5). get_action_masks calls
             env_method on a VecEnv, otherwise get_wrapper_attr (l. 8–19).
Locators:    line numbers above.
Quote:       none needed.
```

```text
URL:         https://github.com/Stable-Baselines-Team/stable-baselines3-contrib/blob/v2.9.2/sb3_contrib/common/envs/invalid_actions_env.py
Kind:        primary.
Establishes: in the library's own test environment, the mask is not a function of the observation.
Paraphrase:  InvalidActionEnvDiscrete (an IdentityEnv) draws a new state each step and picks
             n_invalid_actions invalid actions at random among the others, with np.random.choice
             (l. 27–33). action_masks reports them (l. 35–36). The observation is the state, so
             the update cannot recompute the mask from the stored observation, and only the stored
             mask records it.
Locators:    l. 6–36.
Quote:       none needed.
```

```text
URL:         https://sb3-contrib.readthedocs.io/en/v2.9.2/modules/ppo_mask.html
Kind:        primary. The maintainers' documentation of their own algorithm.
Establishes: what the library claims MaskablePPO is.
Paraphrase:  "Implementation of invalid action masking for the Proximal Policy Optimization (PPO)
             algorithm", linking arXiv 2006.14171. It says that other than adding support for
             action masking the behavior is the same as SB3's core PPO. The example notes that
             mask use is "manual and optional outside of learning". The page warns that
             MaskableEvalCallback and sb3-contrib's evaluate_policy must replace the SB3 ones.
Locators:    page top; "Notes"; warnings; "Example".
Quote:       "Other than adding support for action masking, the behavior is the same as in SB3's
             core PPO algorithm."
```

```text
URL:         https://pypi.org/project/sb3-contrib/2.9.2/
Kind:        primary. The package index's release record.
Establishes: 2.9.2 is the current release as of 2026-12-23.
Paraphrase:  The JSON API lists 2.9.2 as the latest, uploaded 2026-10-26T09:51:48 (earlier: 2.9.0
             on 2026-06-15). It requires stable_baselines3>=2.9.2,<3.0. stable-baselines3 2.9.2
             (uploaded 2026-10-26) requires torch>=2.8,<3.0 and gymnasium>=0.29.1,<2.0. The
             current torch on PyPI is 2.16.0, gymnasium 1.4.0 and numpy 2.5.5.
Locators:    https://pypi.org/pypi/sb3-contrib/json, info.version and releases.
Quote:       none needed.
```

```text
URL:         https://github.com/vwxyzjn/cleanrl (master at fe8d8a0, 2026-04-20)
Kind:        primary. The repository's own tree and history.
Establishes: CleanRL has no invalid-action-masking script today.
Paraphrase:  No file under cleanrl/ applies an action mask. git grep finds CategoricalMasked
             nowhere, and "invalid action" appears only in commented-out plot labels
             (cleanrl_utils/plot.py l. 57–62) and a citation of the FLAIRS paper
             (docs/cleanrl-supported-papers-projects.md l. 17). The masked µRTS script
             cleanrl/experiments/ppo_microrts.py (CategoricalMasked with torch.where(-1e+8) on
             raw logits, masks stored per step and reapplied at update) was present by commit
             ce18f39 (2020-07-31) and deleted in 94a1905 (2021-09-11, "deprecate stuff"), along
             with the rest of cleanrl/experiments/.
Locators:    commits named above; file paths and lines above.
Quote:       none needed.
```

```text
URL:         https://github.com/vwxyzjn/ppo-implementation-details/blob/main/ppo_multidiscrete_mask.py
Kind:        primary for its own code; the repository accompanies the ICLR 2022 blog-track post below.
Establishes: a self-contained CleanRL-style masked PPO exists, last changed 2022-07-01.
Paraphrase:  363 lines. CategoricalMasked uses torch.where(self.masks, logits, torch.tensor(-1e8))
             on raw logits (l. 111–126). Masks are stored per step in action_masks (l. 209, 229),
             flattened as b_action_masks (l. 285) and passed to get_action_and_value at update
             (l. 296–298). logratio = newlogprob - b_logprobs (l. 301).
Locators:    line numbers above (repository head fbef824, 2022-07-01).
Quote:       none needed.
```

```text
URL:         https://github.com/Farama-Foundation/MicroRTS-Py/blob/master/experiments/ppo_gridnet.py
Kind:        primary for its own code. Built with CleanRL, according to the repository README.
Establishes: a maintained CleanRL-style masked PPO; the repository's last commit is 2025-08-11.
Paraphrase:  CategoricalMasked does torch.where(masks.bool(), logits, mask_value) with mask_value
             registered as torch.tensor(-1e8) (l. 149–152, 197). Masks are stored per step
             (l. 376, 425) and passed again at update (l. 485, 499–500). It has not been run here.
Locators:    line numbers above (head 91ae6f5).
Quote:       none needed.
```

```text
URL:         https://iclr-blog-track.github.io/2022/03/25/ppo-implementation-details/
Kind:        secondary for the gradient claim, which it repeats from the paper; it is by
             overlapping authors (Huang, Dossa, Raffin, Kanervisto, Wang).
Establishes: only that the post describes masking and links ppo_multidiscrete_mask.py.
Paraphrase:  In "4 Auxiliary implementation details", "Invalid Action Masking" says masking
             replaces invalid logits "with negative infinity" before the softmax. That differs
             from the −1e8 its linked code uses. It repeats that the paper shows the invalid
             actions' gradients become zero. It reports ~30 changed lines, giving the 363-line
             ppo_multidiscrete_mask.py.
Locators:    section "4 Auxiliary implementation details", item "Invalid Action Masking".
Quote:       none needed.
```

Course record, from `nb history --show` (primary for what the course has taught; not
evidence for any outside fact):

```text
URL:         reinforcement-learning/action-masking-in-maskable-ppo (2026-11-18)
Kind:        primary for the course's own prior teaching.
Establishes: what this lesson must not reteach, the promise it delivers, and reusable code and numbers.
Paraphrase:  Taught π_mask(a|s) = m_a(s) π(a|s) / Σ_b m_b(s) π(b|s), "the network's distribution
             conditioned on a legal move". It showed that setting illegal logits to −10^8 gives
             the same probabilities (maskable.py checks to 1e-9). It taught that MaskablePPO stores
             each mask and reapplies it at update, that "no gradient reaches the logit from that
             state", and that the network "never learns which moves are illegal". It promised, in
             these words: "A later lesson on masking in policy gradients shows why a gradient taken
             through the masked distribution is still a policy gradient." Problem 1's answer already
             shows that resampling an unmasked policy until a legal move comes up follows π_mask,
             with q/(1 − q) no-ops on average (about 2.4 at the start). Code: maskable.py (MASK,
             GAMMA = 0.9, LIMIT = 100, STEPS = 50_000, the Illegal wrapper, train(cls, seed),
             move_probs(model, masks), episode(model, start, masked); torch.set_num_threads(1)) and
             compare.py. Pins: gymnasium==1.4.0, sb3-contrib==2.9.2, stable-baselines3==2.9.2,
             torch==2.14.1 from the PyTorch CPU index. It cites the paper as FLAIRS-35, 2022, and its
             Go deeper points to "Strategies to Handle Invalid Actions" (p. 4) and Table 2 (p. 5).
Locators:    sections "Seed 0's trained network rates an illegal first move most probable",
             "MaskablePPO's training depends only on legal moves' logits", Problems, Go deeper.
Quote:       "At a state where a move is illegal, the update sees that move's logit only after it
             has become −10^8, so no gradient reaches the logit from that state."
```

```text
URL:         reinforcement-learning/action-masking-in-q-learning (2026-11-17)
Kind:        primary for the course's own prior teaching.
Establishes: the rules and code of the four-disk Tower of Hanoi (the lesson to link if Hanoi is reused).
Paraphrase:  hanoi.py: N = 3^4 = 81 states, where digit k in base 3 is disk k's peg; GOAL = 80;
             six MOVES (from, to); legal(s) is an int8 mask; action_masks() returns it as bool.
             Episodes start in a random non-goal state, or in options["start"]. Each move pays −1,
             and the move that completes the tower pays +10. An illegal move is a no-op paying −1.
             The observation is Discrete(81), the state index, so the mask is a deterministic
             function of the observation. 240 of 486 state-move pairs are legal. From legal() as
             printed: 78 states have 3 legal moves and 3 states (every disk on one peg) have 2. At
             the start only 0 → 1 and 0 → 2 are legal.
Locators:    hanoi.py listing.
Quote:       none needed.
```

```text
URL:         reinforcement-learning/reinforce-and-the-policy-gradient (2026-12-06);
             reinforcement-learning/baselines-for-reinforce (2026-12-07)
Kind:        primary for the course's own prior teaching.
Establishes: the score function and the identities this lesson builds on.
Paraphrase:  Taught the softmax policy with preferences θᵀx(s, a) and the score
             ∇ ln π(a|s, θ) = x(s, a) − Σ_b π(b|s, θ) x(s, b) (Sutton and Barto eq. 13.9; one-hot
             features give e_a − π). It derived ∇J = E[Σ_t G_t ∇ ln π(A_t|S_t, θ)] from
             Pr(τ|θ), where the dynamics drop out, and the identity Σ_a π(a|s) ∇ ln π(a|s) = ∇1 = 0
             ("the probabilities of the actions in s always sum to 1"). The baselines lesson proves
             that any b_t fixed before A_t leaves the estimate unbiased by that identity. Reusable:
             corridor.py (ShortCorridor, make, start_value), reinforce.py (policy, episode,
             estimate(theta, actions, rewards, log=True), where log=False is a removal flag), and
             check_gradient.py, which averages 200,000 one-episode estimates against a central
             difference of start_value. Pins: gymnasium==1.4.0, numpy==2.5.5, Python ≥ 3.12.
Locators:    sections "Softmax over two preferences", "Where the corridor's rules drop out",
             "Does the average match the exact gradient?"; baselines lesson "Anything fixed
             before the action averages out".
Quote:       none needed.
```

```text
URL:         reinforcement-learning/gaussian-policies (2026-12-15)
Kind:        primary for the course's own prior teaching.
Establishes: the course has already taught one "score the wrong action" failure with the same mechanism.
Paraphrase:  Scoring Pendulum-v1's clipped torque instead of the drawn one breaks the identity
             above ("its average over draws is not zero, so the baseline identity fails as
             well"). Over a million episodes, its λ component was −9,190 against −322 for the
             drawn-torque estimate, which matched a finite difference. Naive masking fails the
             same way (Contradictions, item 3), so the new lesson can link this one and not
             re-derive the general point.
Locators:    section starting "No factor in Pr(τ | θ) is a density at the clipped torque";
             The takeaway.
Quote:       none needed.
```

```text
URL:         reinforcement-learning/ppo-clipped-objective (2026-12-12); reinforcement-learning/the-surrogate-objective (2026-12-11)
Kind:        primary for the course's own prior teaching.
Establishes: the course's own PPO, which a masked-ratio experiment could modify.
Paraphrase:  ppo.py (CartPole-v1, SB3 2.9.2 defaults, update lands within 1.5e-7 of SB3's
             weights). rollout stores each row's full log_softmax, and update gathers the taken
             action's log-prob and forms ratio = exp(log_prob − logp_old). clipped_objective(ratio,
             adv, eps) = min(rA, clip(r, 1 − ε, 1 + ε)A), with ε = 0.2. measure reports the share of
             ratios outside the band and KL(old‖new). It pins torch==2.15.0, one minor version
             later than the MaskablePPO lesson's 2.14.1. The surrogate lesson defines
             r_t(θ) = πθ(A_t|S_t)/πold(A_t|S_t).
Locators:    ppo.py listing; surrogate lesson, the L(θ) equation.
Quote:       none needed.
```

## Contradictions

1. **"Exactly zero gradient" holds for a raw-logit mask, not for sb3-contrib as shipped.**
   The commission says illegal logits receive exactly zero gradient. The MaskablePPO lesson
   says "no gradient reaches the logit from that state". In exact arithmetic both are true.
   In code, `torch.where(mask, logits, -1e8)` on raw logits gives 0.0 exactly: the paper's
   scripts, the removed CleanRL file, ppo_multidiscrete_mask.py and ppo_gridnet.py all do
   this. sb3-contrib 2.9.2 applies `th.where` to `Categorical.logits`, which torch has
   already normalized over all actions. An illegal logit therefore enters every legal entry
   through that logsumexp, and the two paths cancel only to float rounding. On the paper's
   own example, sb3-contrib's gradient on the illegal logit is −1.4901161193847656e-08
   (−2⁻²⁶) in float32. Over 10,000 random 6-action cases the largest was 4.7e-07 in float32
   and 1.0e-15 in float64. The result is the same under torch 2.14.1, 2.15.0 and 2.16.0.
   The earlier lesson also says MaskablePPO "replaces the logit of every illegal move with
   −10^8". Strictly, it replaces the illegal moves' normalized log-probabilities. The
   distribution is the same, and this is where the residual comes from. Whether the residual
   ever matters in training was not measured.

2. **In the paper, naive masking did not lose on return.** Table 2 (p. 5) gives naive
   masking the highest r_episode on 4×4 (59.61, against 40.00 for masking). The text says
   that agent "even learns to travel to the other side of the map to harvest additional
   resources" (p. 6). It reaches 40.00 on 10×10 and 16×16 and 38.50 on 24×24. The paper's
   case against it is KL and t_solve. The KL is "significantly higher" (Fig. 2c–d, p. 4).
   Its t_solve grows with map size: 11.74%, 13.97%, 30.59%, 49.14%, against 8.67%, 11.13%,
   11.47%, 18.38% for masking. The KL comparison is not like for like. In the paper's code,
   naive's approx_kl and ratio use unmasked log-probabilities and masking's use masked ones
   (ppo_no_adj_4x4.py l. 417–439 against ppo_4x4.py l. 463–486). My inference, not tested:
   naive's update also moves the illegal logits, so the unmasked distribution can shift more
   than the masked policy the agent actually samples from. The lesson cannot point to the
   paper for a clear naive-masking failure. Its own runs have to show one.

3. **What naive masking estimates (researcher's derivation, not from any source; the writer
   must derive and run it).** In one state, write π for the unmasked softmax and π′ for the
   masked one. For a legal action a, the naive score is e_a − π and the masked score is
   e_a − π′. The difference, π′ − π, is the same for every action. Averaged over a ∼ π′, the
   naive score is π′ − π, not 0. This is the identity from the REINFORCE and baselines
   lessons failing, as it did for the clipped torque. So step t of a naive estimate carries
   an extra term (π′ − π)(·|S_t) · Ψ_t, where Ψ_t is the weight (G_t, or an advantage). Its
   conditional mean is (π′ − π) · E[Ψ_t | S_t]. That is nonzero with raw returns
   (E[G_t | S_t] = v(S_t)) and zero when Ψ_t has conditional mean 0, as an exact advantage
   does. On legal coordinates π′_j − π_j = π_j(1 − Z)/Z, where Z is the legal mass, and on
   illegal ones it is −π_i. With all-negative returns, as in Hanoi (−1 per move), the bias
   pushes illegal logits up and flattens the legal ones. With positive returns, as in µRTS,
   it sharpens the legal ones. On the paper's example the difference is
   [0.083, 0.083, −0.25, 0.083], which is [0.75, −0.25, −0.25, −0.25] minus
   [0.67, −0.33, 0, −0.33]. Checked to 2.9e-16 over 1,000 random cases (checks/naive_check.py).
   This bears on experiment design. REINFORCE with raw returns should expose the naive bias.
   PPO with GAE and per-minibatch advantage normalization may hide much of it, which fits
   the paper's naive agents still learning.

4. **A rollout/update mask mismatch only fails where the update cannot rebuild the mask.**
   In Hanoi the mask is legal(s) and the observation is s. A PPO that recomputes the mask
   from the stored observation gets the same mask, so dropping the mask from the buffer
   does nothing there. The failure needs one of three things: an update that passes no
   mask, an update that applies a different state's mask, or a mask that the observation
   does not determine, as in sb3-contrib's own InvalidActionEnvDiscrete. A run on that
   environment (checks/buffer_check.py, untrained policy, 256 steps, 4 of 10 actions legal
   per step) gave two results. With the stored masks, evaluate_actions reproduced the
   rollout log-probs exactly (max difference 0.0). With no mask at update, every first-epoch
   ratio equaled that step's legal mass Z(s), within 1.2e-07, with mean 0.4000. With PPO's
   ε = 0.2, such a ratio starts below 1 − ε wherever Z < 0.8. By my derivation, not run in
   PPO: if the update's mask makes the stored action illegal, its log-prob is about −1e8
   (checked: MaskableCategorical gives log_prob −100000000.0 for a masked action), so the
   ratio is exactly 0. Both branches of min(rA, clip(r)A) then pass no gradient, and the
   (r − 1) − log r KL estimate is about 1e8.

5. **Version and citation.** The brief names "Huang and Ontañón (2020), arXiv 2006.14171".
   The published version is FLAIRS-35 (2022), and the MaskablePPO lesson cites it with
   FLAIRS page numbers. arxiv.org/abs/2006.14171 now serves v3, which matches FLAIRS pp. 1–6.
   The 2020 v1 has different pages and section numbers (see Sources), a typo in the proof's
   mask definition (0 for M), and NeurIPS formatting.

6. **Small inconsistencies inside the sources.** The text says masking's t_solve is
   "roughly 12%" and "≈ 12% in all maps" (pp. 5–6), but Table 2 gives 18.38% on 24×24.
   arXiv v3's results text cites "the second row of Figure 3" and "Figures 3d", where FLAIRS
   cites Figure 2. The proof calls mask "not a piece-wise linear function", though it is an
   identity or a constant in each element. The ICLR post says "negative infinity" while its
   code uses −1e8. The author's blog comment names action 1 but masks index 2. None of these
   touches the argument.

7. **The paper's experiments mask only part of the action.** The mask covers Source Unit
   and Attack Target Unit only (p. 4), so its µRTS agents could still sample invalid
   parameters. None of its runs tests the gradient claim directly, by comparing an
   estimate's average with an exact gradient.

## Numbers

```text
Figure: unmasked π = [0.25, 0.25, 0.25, 0.25]; gradient after sampling a0 with G0 = +1: [0.75, −0.25, −0.25, −0.25]
Owner:  Huang and Ontañón, FLAIRS-35 / arXiv v3, Eq. 1 and the gradient display, p. 2
Scope:  one-step MDP, logits θ = [1.0, 1.0, 1.0, 1.0], reward always +1
```

```text
Figure: masked π′ = [0.33, 0.33, ε, 0.33] with M = −1×10^8; gradient [0.67, −0.33, 0.0000, −0.33]
Owner:  same paper, Eqs. 2–6, pp. 2–3 (autograd prints [0.6667, −0.3333, 0.0000, −0.3333] in the author's 2020-07-01 blog)
Scope:  same example, a2 invalid
```

```text
Figure: probability of selecting a valid Source Unit at random: 2/16 = 0.125 (4×4), 2/576 = 0.0034 (24×24)
Owner:  same paper, p. 4
Scope:  usually two selectable units (base and worker)
```

```text
Figure: Table 2, invalid action masking: r_episode 40.00 on all four maps; t_solve 8.67%, 11.13%, 11.47%, 18.38%; t_first 0.07%, 0.05%, 0.08%, 0.07%
Owner:  same paper, Table 2, p. 5 (v1 p. 7)
Scope:  maps 4×4, 10×10, 16×16, 24×24; 4 seeds; r_episode = mean return of the last 10 episodes;
        t_solve = % of training steps until the 10-episode moving average exceeds 40; t_first = % until first positive reward
```

```text
Figure: Table 2, naive invalid action masking: r_episode 59.61, 40.00, 40.00, 38.50; t_solve 11.74%, 13.97%, 30.59%, 49.14%; t_first 0.07%, 0.05%, 0.10%, 0.07%
Owner:  same paper, Table 2, p. 5
Scope:  as above
```

```text
Figure: Table 2, masking removed: r_episode 33.53, 25.93, 17.32, 17.37; a_null 63.57, 128.76, 165.12, 150.06; t_solve 76.42%, 94.15%, –, –
Owner:  same paper, Table 2, p. 5
Scope:  as above (the earlier lesson already used this regime's idea; listed for completeness)
```

```text
Figure: Table 2, invalid action penalty, 10×10: r_episode 0.00 / 0.00 / 0.50 / 0.25 at r_invalid −1 / −0.1 / −0.01 / 0; best 4×4 penalty (−0.01) 40.00
Owner:  same paper, Table 2, p. 5
Scope:  as above (already used by the MaskablePPO lesson; mention-only here)
```

```text
Figure: PPO settings: 500,000 steps; γ 0.99; λ 0.97; ε 0.2; entropy 0.01; grad-norm 0.5; 10 epochs; lr 0.0003 (policy and value)
Owner:  same paper, arXiv v3 Table 4, p. 10
Scope:  all µRTS runs
```

```text
Figure: masked-logit constant HUGE_NEG = −1e8 (dtype of the logits)
Owner:  sb3-contrib 2.9.2 distributions.py l. 59; the paper's code uses torch.tensor(-1e+8) (ppo_4x4.py l. 208)
Scope:  every masked distribution; exp(−1e8) underflows, so the masked probability is exactly 0.0 (checked)
```

```text
Figure: sb3-contrib MaskableCategorical gradient on the illegal logit, paper's example: −1.4901161193847656e-08 (float32); raw-logit torch.where: 0.0
Owner:  researcher check checks/grad_check.py (sb3-contrib 2.9.2, torch 2.14.1; same under 2.15.0 and 2.16.0).
        The code is the primary; a lesson must print this from its own listing before using it
Scope:  logits [1, 1, 1, 1], a2 masked, a0 sampled, advantage 1
```

```text
Figure: largest |gradient| on an illegal logit through MaskableCategorical: 4.7e-07 (float32), 1.0e-15 (float64); torch.where on raw logits: 0.0 in both
Owner:  researcher check checks/grad_check.py
Scope:  10,000 random cases, 6 actions, logits N(0, 9), each action masked with prob 0.5 (at least one legal), seed 0;
        sb3-contrib's gradient matched e_a − π′ to 4.8e-07 (float32)
```

```text
Figure: naive score − masked score = π′ − π, and E_{a∼π′}[naive score] = π′ − π, to 2.9e-16
Owner:  researcher check checks/naive_check.py (derivation in Contradictions, item 3)
Scope:  1,000 random 6-action cases, float64
```

```text
Figure: stored masks reproduce rollout log-probs: max |difference| 0.0; with no mask at update, ratio = legal mass to 1.2e-07, mean 0.4000
Owner:  researcher check checks/buffer_check.py (MaskablePPO 2.9.2 on InvalidActionEnvDiscrete(dim=10, n_invalid_actions=6), seed 0)
Scope:  one 256-step rollout from the untrained policy; 4 of 10 actions legal at every step
```

```text
Figure: sb3-contrib 2.9.2 released 2026-10-26 (PyPI upload 09:51:48 UTC); latest as of 2026-12-23
Owner:  PyPI JSON for sb3-contrib
Scope:  release history; master head = v2.9.2 release commit a8af636
```

```text
Figure: Hanoi (four disks): 81 states, 6 moves, 240 of 486 state-move pairs legal; 78 states with 3 legal moves, 3 with 2
Owner:  hanoi.py as printed in action-masking-in-q-learning (240/486 is printed there; the 78/3 split is recomputed from its legal())
Scope:  all states including the goal
```

```text
Figure: seed 0 MaskablePPO network at the start, no mask: 0.296, 0.002, 0.657, 0.020, 0.002, 0.024 (moves 0→1, 0→2, 1→0, 1→2, 2→0, 2→1); with mask: 0.994, 0.006, 0, 0, 0, 0; legal total 0.298
Owner:  action-masking-in-maskable-ppo, output of maskable.py
Scope:  after 51,200 training steps (25 batches of 2,048), γ 0.9, other settings SB3 defaults
```

```text
Figure: per seed 0–4 after 51,200 steps: PPO illegal share of training moves 0.28, 0.31, 0.31, 0.30, 0.32; PPO moves/episode 11.0, 10.0, 9.9, 10.0, 12.9;
        MaskablePPO moves/episode with mask 9.9, 10.0, 9.9, 9.9, 9.9, with no mask 40.4, 45.5, 62.9, 34.2, 35.9;
        probability the network alone gives illegal moves, PPO 0.02, 0.03, 0.02, 0.03, 0.03, MaskablePPO 0.30, 0.35, 0.30, 0.33, 0.31
Owner:  action-masking-in-maskable-ppo, output of compare.py
Scope:  100 greedy evaluation episodes, separate environment seeded 1000, 100-move limit; random legal 87.5, scripted 9.9
```

## Limits

- No source checks numerically that the masked estimator's average equals the masked
  policy's exact gradient. The paper argues it from differentiability, and its experiments
  compare training outcomes only. The lesson's own run has to supply the check, as
  check_gradient.py did for REINFORCE.
- No source analyzes what the naive gradient estimates or how big its bias is. Contradictions
  item 3 is my derivation, verified numerically but not cited.
- No source found on PPO with different masks at rollout and update. A web search turned up
  only the paper and papers that apply it. Item 4 rests on sb3-contrib's code, one short
  check run and derivation.
- I ran no training. There are no numbers for either failure case on Hanoi or on any other
  environment.
- Not measured: whether sb3-contrib's ~1e-8 illegal-logit residual changes any training run.
- The paper reports only 4 seeds and smoothed curves. It gives no spread for Table 2's
  entries, so its naive-versus-masked differences cannot be judged for noise.
- CleanRL: the main repository has no masking variant to confirm. ppo_multidiscrete_mask.py
  and MicroRTS-Py's ppo_gridnet.py were read, not run.
- From this session, github.com web pages return 403 at the proxy. Every GitHub file above
  was read from a git clone at the stated commit or tag, and the raw.githubusercontent.com
  copies returned 200. The FLAIRS PDF download refused a plain request with 403 and served
  the PDF to a browser-style request.

## Source assets

```text
Asset: worked example, Eqs. 1–6 with the two gradient vectors, FLAIRS / arXiv v3 pp. 2–3
Shows: the unmasked and masked gradients side by side, with the 0.0000 on the invalid logit
Crop:  must keep both gradient vectors and the line defining a2 as invalid; a lesson would normally
       reproduce these numbers from its own run, so a crop is optional
```

```text
Asset: Table 2, FLAIRS / arXiv v3 p. 5, rows "Invalid action masking" and "Naive invalid action masking"
Shows: naive masking matching or beating masking on return while its t_solve grows with map size
Crop:  must keep the column headers (r_episode, t_solve, t_first) and both blocks of four map sizes; may omit penalty rows
```

```text
Asset: Fig. 2(c)–(d), FLAIRS / arXiv v3 p. 4 (all four maps: arXiv v3 Fig. 3(e)–(h), p. 9)
Shows: the KL curves behind "KL divergence explodes for naive invalid action masking"
Crop:  must keep the legend and the caption's 4-seed, 0.9-smoothing note; a caption must say that
       naive's KL is computed from unmasked log-probabilities (code, Contradictions item 2)
```

```text
Asset: sb3-contrib source files, PyTorch categorical.py, CleanRL-style scripts, docs and PyPI pages
Shows: None found (code and text only)
Crop:  —
```

```text
Asset: course lessons
Shows: None to reuse as images; the MaskablePPO lesson's Fig. 1 (seed 0's start probabilities with and
       without the mask) is an inline SVG whose numbers are listed under Numbers and can be redrawn
Crop:  —
```

## Discarded

```text
https://arxiv.org/abs/2603.09090: Zabounidis et al. (2026), "Overcoming Valid Action Suppression in Unmasked Policy Gradient Algorithms". Abstract only. It studies unmasked training suppressing valid actions at unvisited states through shared parameters, which is outside this lesson's one idea. Its framing, that "existing theory only shows that masking preserves the policy gradient theorem", agrees with the paper. Mention-only at most, after a full read.
```
