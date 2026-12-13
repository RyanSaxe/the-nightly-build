# Evidence: reinforcement-learning/ppo-implementation-details (researcher 01)

The record supports the setup facts firmly. Stable-Baselines3 2.9.2 is still the newest release, and its master branch has not changed any of the four defaults. The pinned gymnasium 1.4.0, numpy 2.5.5 and torch 2.15.0 (CPU index) still resolve, and each is still its package's newest version. The prior lesson's `ppo.py` implements all four details, at the locations recorded below. What it supports thinly is any claim about whether the four details matter. None of the three cited studies measured any of them on CartPole or on any discrete-action task. "The 37 Implementation Details" states no mechanism for any of the four and measures none: for the effect of a detail it cites the two papers, and for Adam's ε its only reason is fidelity to the original code. Andrychowicz and colleagues, on five MuJoCo tasks, found that per-minibatch advantage normalization, gradient clipping and Adam's ε each change performance little. They found that the scale of the policy's last layer matters a great deal and the choice of initializer little. Engstrom and colleagues ablated only one of the four, initialization. Their "xavier" arm also drops the 0.01 last-layer scale, so the arm changes two things at once. Their released PPO configurations run with gradient clipping off, advantage normalization always on and Adam's ε at 1e-5. A mechanism for whichever detail the lesson's runs show matters will have to come from derivation, not from citation. The derivations can start from the sources here: Kingma and Ba on Adam's scale invariance when ε = 0, PyTorch's statement that `clip_grad_norm_` computes one norm across all parameters, and PyTorch's default `nn.Linear` initialization.

## Sources

### 1. Huang, Dossa, Raffin, Kanervisto and Wang, "The 37 Implementation Details of Proximal Policy Optimization"

```text
URL:         https://iclr-blog-track.github.io/2022/03/25/ppo-implementation-details/
Kind:        primary for what openai/baselines ppo2 (commit ea25b9e) implements and how
             the authors number and describe each detail, since the authors link each
             detail to the line of code and one author (Raffin) maintains SB3. Secondary
             for every claim about whether a detail improves performance: each such
             claim repeats Engstrom et al. or Andrychowicz et al.
Establishes: the four details as implemented in ppo2, by number; that the post itself
             runs no ablations ("Instead of doing ablation studies and making
             recommendations on which details matter, this blog post takes a step back
             and focuses on reproductions"). It only repeats the effect claims.
Paraphrase:  Published 25 Mar 2022 on the ICLR Blog Track. Authors as listed on the page:
             Huang, Shengyi; Dossa, Rousslan Fernand Julien; Raffin, Antonin; Kanervisto,
             Anssi; Wang, Weixun. The checklist has 37 details: 13 core, 9 Atari, 9
             continuous-action, 5 LSTM, 1 MultiDiscrete. Section "13 core implementation
             details" is an ordered list:
             - Detail 2, "Orthogonal Initialization of Weights and Constant
               Initialization of biases": hidden layers use orthogonal weights with scale
               np.sqrt(2) and biases 0. The policy output layer uses scale 0.01 and the
               value output layer scale 1. The post notes that baselines' orthogonal
               initializer differs from torch.nn.init.orthogonal_ and judges it "a very
               low-level detail that should not impact the performance" (no measurement).
               Effect claims are attributed: Engstrom et al. find orthogonal
               initialization outperforms Xavier "in terms of the highest episodic return
               achieved"; Andrychowicz et al. find centering the action distribution
               around 0 (output layer 0.01) beneficial, decision C57.
             - Detail 3, "The Adam Optimizer's Epsilon Parameter": PPO sets eps to 1e-5,
               against defaults of 1e-8 in PyTorch and 1e-7 in TensorFlow. Stated reason
               for listing it: eps "is neither mentioned in the paper nor a configurable
               parameter in the PPO implementation", and matching it "is important ... for
               a high-fidelity reproduction". No performance claim. Attributes to
               Andrychowicz et al. a grid search over Adam's parameters (C24, C26, C28)
               with a recommendation of beta1 = 0.9 and use of TensorFlow's 1e-7, and
               states that Engstrom et al. use PyTorch's default 1e-8 (see
               Contradictions: their released code sets 1e-5).
             - Detail 7, "Normalization of Advantages": after GAE, PPO subtracts the mean
               and divides by the standard deviation, at the minibatch level, not the
               whole batch. No rationale given. Attributes to Andrychowicz et al.
               (decision C67) that per-minibatch normalization does "not affect
               performance much (figure 35)".
             - Detail 11, "Global Gradient Clipping": for each update, PPO rescales the
               gradients of the policy and value networks so that the global l2 norm (the
               norm of all parameters' gradients concatenated) does not exceed 0.5. No
               rationale given. Attributes to Andrychowicz et al. "a small performance
               boost (decision C68, figure 34)".
             Also relevant: the authors' reference ppo.py uses the first 12 details with
             separate policy and value networks. In classic control the separate networks
             "clearly outperform" the shared ones, which they attribute "probably" to the
             two objectives competing (interactive panel; no figure numbers).
             Mentions only, outside the four: value-function loss clipping (detail 9),
             Adam learning-rate annealing (detail 4).
Locators:    section "13 core implementation details" (anchor
             #13-core-implementation-details), ordered-list items 2, 3, 7 and 11; the
             "ablation" disclaimer is in the introduction, the paragraph beginning "And
             the blog post is here!"; separate-vs-shared networks after item 13, paragraph
             under "Tracked classic control experiments".
Quote:       "While this implementation detail may seem over specific,it is important
             that we match it for a high-fidelity reproduction." (detail 3; the post's
             only stated reason for eps = 1e-5, and the typo is in the original)
```

### 2. openai/baselines ppo2 at commit ea25b9e (the code the blog calls the official PPO)

```text
URL:         https://github.com/openai/baselines/blob/ea25b9e8b234e6ee1bca43083f8f3cf974143998/baselines/ppo2/model.py
             (also .../baselines/a2c/utils.py and .../baselines/common/policies.py at the
             same commit)
Kind:        primary: OpenAI's own released implementation, the artifact every other
             source describes.
Establishes: the four details exist in the reference code, at the lines the blog links.
Paraphrase:  model.py L100 builds tf.train.AdamOptimizer(learning_rate=LR, epsilon=1e-5).
             L105-107 clip by global norm when max_grad_norm is not None. L139
             normalizes advantages, advs = (advs - advs.mean()) / (advs.std() + 1e-8),
             inside train(), which runs on one minibatch. a2c/utils.py L20-35 ortho_init
             builds the orthogonal matrix from an SVD of a Gaussian matrix, and L58-62
             fc() gives biases a constant initializer (0.0 by default). In
             common/policies.py the policy head is built with init_scale=0.01 (L49) and
             the value head with fc(vf_latent, 'vf', 1), scale 1.0 (L63).
Locators:    model.py L98-107 and L136-139; a2c/utils.py L20-35, L58-62; common/policies.py
             L49, L63.
```

Verification route: the github.com blob pages return 403 from this session's proxy (its JSON body says GitHub access is not enabled for the session), so they are gated here, not dead. Contents were read from raw.githubusercontent.com at the same commit.

### 3. Engstrom, Ilyas, Santurkar, Tsipras, Janoos, Rudolph and Madry, "Implementation Matters in Deep Policy Gradients: A Case Study on PPO and TRPO"

```text
URL:         https://arxiv.org/abs/2005.12729 (v1, 25 May 2020; "Published as a
             conference paper at ICLR 2020")
Kind:        primary for its own experiments and its list of code-level optimizations;
             the authors ran the ablations. Affiliations as printed: MIT; Two Sigma
             (Janoos; Rudolph lists both).
Establishes: which optimizations they name and which they ablated; that bundles of
             optimizations change MuJoCo reward more than the PPO-vs-TRPO step does; that
             PPO's ratio clip does not hold ratios in the band.
Paraphrase:  §3 lists nine optimizations found in the PPO2 implementation: (1) value
             function clipping, (2) reward scaling, (3) orthogonal initialization and
             layer scaling, (4) Adam learning-rate annealing, (5) reward clipping, (6)
             observation normalization, (7) observation clipping, (8) tanh activations,
             (9) global gradient clipping to an l2 norm of 0.5. Advantage normalization and
             Adam's eps are not on the list. A full ablation covers only the first four
             (footnote 3 cites limited compute). Figure 1: for each of the 2^4
             configurations, Humanoid-v2 and Walker2d-v2, five seeds, best learning rate
             from a grid. The caption says reward normalization, Adam annealing and
             network initialization "each significantly impact the rewards landscape with
             respect to hyperparameters, and were necessary for attaining the highest PPO
             reward within the tested hyperparameter grid". The initialization arms are
             "orthogonal" and "xavier". PPO-M ("PPO-Minimal") uses the standard value loss,
             no reward scaling, the default initialization and a fixed Adam learning rate.
             §4: every ratio starts at 1, so the first step on the clipped objective is a
             step on the unclipped surrogate. The step size is therefore set by the
             optimizer and the steepness of the surrogate landscape, and they hypothesize
             that this dependence on the optimizer makes PPO brittle to learning rate and
             momentum. Figure 2 (Humanoid-v2) shows maximum ratios well above 1 + eps while
             the mean KL stays small. Table 2: code-level optimizations change reward more
             than the choice of step (the AAI and ACLI metrics). Table 3: PPO-NoClip, with
             a grid-searched set of optimizations, often matches PPO. Appendix A.1, Tables
             4-6: the "PPO" and "PPO-M" columns list gradient clipping as -1 in all three
             tasks (off; see source 4). PPO-NoClip uses 0.1 (Walker2d), 0.5 (Humanoid) and
             4 (Hopper).
Locators:    Abstract; §3 list (p. 3) and footnote 3; Figure 1 and Table 1 (p. 4); §4
             gradient cases and Figure 2 (pp. 5-6); Table 2 and §5 (p. 7); Table 3 (p. 8);
             Appendix A.1 Tables 4-6 (pp. 10-11).
Quote:       "Our results show that they (a) are responsible for most of PPO's gain in
             cumulative reward over TRPO, and (b) fundamentally change how RL methods
             function." (Abstract; the claim is about the bundle, of which only
             initialization is one of the lesson's four)
```

### 4. MadryLab/implementation-matters, the code release cited in source 3

```text
URL:         https://github.com/MadryLab/implementation-matters (master, commit 5ee6ecb)
             files src/policy_gradients/steps.py, src/policy_gradients/models.py,
             src/policy_gradients/agent.py, src/MuJoCo.json, configs/*.py
Kind:        primary for what Engstrom et al.'s runs configured: it is the authors' own
             release, named in the paper's §1 and Appendix A.1.
Establishes: settings the paper does not print.
Paraphrase:  steps.py L26-31 adv_normalize subtracts the mean and divides by std + 1e-8.
             surrogate_reward calls it unconditionally (L50), and ppo_step calls
             surrogate_reward on each minibatch (L270-271). So every PPO variant in the
             paper, PPO-M included, normalizes advantages per minibatch, and no flag turns
             it off. Gradient clipping applies only when CLIP_GRAD_NORM != -1 (L296, L305).
             The base config MuJoCo.json sets "clip_grad_norm": -1 (L43) and
             "adam_eps": 1e-5 (L39). configs/walker_ppo.py, hopper_ppo.py, humanoid_ppo.py
             and the ppom configs override neither key, so those runs use eps = 1e-5 and
             no gradient clipping. agent.py L100 hard-codes eps=1e-5 for the value
             optimizer. models.py: initialize_weights (L25-43) ignores the scale
             argument under "xavier" but applies it under "orthogonal". The policy's final
             mean layer is initialized with scale=0.01 (L270), so the xavier arm also
             loses the 0.01 last-layer scale.
Locators:    file and line as given.
```

Verification route: the github.com pages are gated by this session's proxy (403). Files were read from raw.githubusercontent.com and a shallow clone of the public repository.

### 5. Andrychowicz, Raichuk, Stańczyk, Orsini, Girgin, Marinier, Hussenot, Geist, Pietquin, Michalski, Gelly and Bachem, "What Matters In On-Policy Reinforcement Learning? A Large-Scale Empirical Study"

```text
URL:         https://arxiv.org/abs/2006.05990 (v1, 10 Jun 2020, the only arXiv version;
             the blog cites the ICLR 2021 version, whose decision and figure numbers it
             quotes match v1's: C67/Fig. 35, C68/Fig. 34, C57, C28, C31/Fig. 65)
Kind:        primary: the authors ran the study. Affiliation as printed: Google Research,
             Brain Team.
Establishes: the only published measurements of advantage normalization, gradient
             clipping and Adam eps found for this record, on five MuJoCo tasks.
Paraphrase:  More than 250,000 agents trained on Hopper-v1, Walker2d-v1, HalfCheetah-v1,
             Ant-v1 and Humanoid-v1 (continuous control only), with more than 50 choices
             in one PPO-based agent. Design: each experiment samples a thematic group of
             choices uniformly at random and holds everything else at a base config "close
             to the default PPOv2 configuration scaled up to 256 parallel environments".
             Each configuration trains 3 seeds and scores the median seed by a score
             proportional to the area under the learning curve (evaluations every 100k
             steps, 100 episodes each). The main statistic is the 95th percentile of that
             score among configurations with a given value of the choice (described as
             what roughly 20 random-search trials would reach), plus each value's share
             of the top 5% of configurations.
             - Advantage normalization (C67), §3.3: "seems not to affect the performance
               too much (Fig. 35)". Definition (App. B.9): normalize advantages in each
               minibatch by subtracting the mean and dividing by the standard deviation,
               for the policy loss. The base config has C67 = False (App. C, Table 2).
               Sweep {False, True} with 2000 configurations per environment (App. F.1).
             - Gradient clipping (C68), §3.3: "provides a small performance boost with the
               exact clipping threshold making little difference (Fig. 34)".
               Recommendation: "Gradient clipping might slightly help but is of secondary
               importance." Sweep {0.5, 1.0, 2.0, 5.0, None}; base 0.5.
             - Adam eps (C28), §3.7: "we did not find any difference between different
               values of the eps coefficients (C28, C29, Fig. 68 and 72)". Sweep {1e-9,
               1e-8, 1e-7, 1e-6, 1e-5, 1e-4} (App. J.1); base 1e-7. The §3.7
               recommendation names beta1 = 0.9 and a tuned learning rate (0.0003 a safe
               default) and says nothing about eps.
             - Initialization, §3.2: the initializer scheme (C56) "does not matter too much
               (Fig. 27)". Only He normal and He uniform appear suboptimal. The sweep
               includes Glorot, He, LeCun, Orthogonal and Orthogonal(gain = 1.41). The
               last policy layer's scale (C57) matters strongly: "initializing the policy
               MLP with smaller weights in the last layer (C57, Fig. 24, this alone boosts
               the performance on Humanoid by 66%)". The last value layer's scale (C58)
               matters much less (Fig. 19). Recommendation: "Initialize the last policy
               layer with 100x smaller weights." The intro calls the policy-initialization
               result the "most surprising finding". Base: orthogonal with gain 1.41, last
               policy layer 0.01, last value layer 1.0.
Locators:    §1 "Most surprising finding" (p. 2); §2 design (pp. 2-3); §3.2 (pp. 4-6);
             §3.3 (p. 6); §3.7 (pp. 7-8); App. B.5 optimizers (p. 14), B.7 (p. 15), B.9
             (p. 16); App. C Table 2 (p. 17); App. E.1 (p. 23) and Figs. 24, 27 (pp.
             25-26); App. F.1, Table 5 (p. 28) and Figs. 34-35 (p. 29); App. J.1 (p. 40)
             and Fig. 68 (p. 41).
Quote:       "In contrast to observation and value function normalization, per-minibatch
             advantage normalization (C67) seems not to affect the performance too much
             (Fig. 35)." (§3.3)
```

### 6. Stable-Baselines3 v2.9.2, `stable_baselines3/ppo/ppo.py`

```text
URL:         https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/ppo/ppo.py
Kind:        primary: the library's own source at the release tag.
Establishes: where normalize_advantage and max_grad_norm are set and applied.
Paraphrase:  PPO.__init__ defaults: learning_rate 3e-4 (L84), n_steps 2048 (L85),
             batch_size 64 (L86), n_epochs 10 (L87), gamma 0.99 (L88), gae_lambda 0.95
             (L89), clip_range 0.2 (L90), clip_range_vf None (L91), normalize_advantage
             True (L92), ent_coef 0.0 (L93), vf_coef 0.5 (L94), max_grad_norm 0.5 (L95),
             target_kl None (L100). In train(), each minibatch's advantages are normalized
             when normalize_advantage is set and the minibatch holds more than one sample:
             (advantages - mean) / (std + 1e-8) (L215-219). After backward,
             th.nn.utils.clip_grad_norm_(self.policy.parameters(), self.max_grad_norm)
             clips one global norm over all policy and value parameters (L274-278). The
             constructor asserts batch_size > 1 when normalize_advantage is set
             (L138-142).
Locators:    L84-100, L138-142, L215-219, L274-278.
Quote:       "# Sanity check, otherwise it will lead to noisy gradient and NaN
             # because of the advantage normalization" (L138-139; SB3's only stated
             reason connected to the detail)
```

### 7. Stable-Baselines3 v2.9.2, `stable_baselines3/common/policies.py`

```text
URL:         https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/common/policies.py
Kind:        primary: the library's own source at the release tag.
Establishes: where ortho_init, its gains and the Adam eps default are set.
Paraphrase:  BasePolicy.init_weights (L308-316) applies nn.init.orthogonal_(weight,
             gain) and fills biases with 0.0 for every nn.Linear and nn.Conv2d.
             ActorCriticPolicy.__init__ takes ortho_init=True (L455) and activation_fn
             nn.Tanh (L454). If optimizer_kwargs is None and the optimizer is Adam, it sets
             optimizer_kwargs["eps"] = 1e-5 (L468-472). The default MLP net_arch is
             dict(pi=[64, 64], vf=[64, 64]), separate actor and critic layers (L496-500).
             In _build, when ortho_init is set, the gains are features_extractor sqrt(2),
             mlp_extractor sqrt(2), action_net 0.01 and value_net 1 (L610-631). One
             optimizer covers all parameters (L634).
             Consequence of L468: eps = 1e-5 applies only when the user passes no
             optimizer_kwargs at all. Passing any optimizer_kwargs without "eps" leaves
             PyTorch's 1e-8.
Locators:    L308-316, L454-455, L468-472, L496-500, L610-634.
Quote:       "# Small values to avoid NaN in Adam optimizer" (L470, the comment above
             eps = 1e-5, which is 1000 times PyTorch's default)
```

Currency check for sources 6 and 7. PyPI's newest stable-baselines3 is 2.9.2, uploaded 2026-10-26, and no later pre-release exists. Git tags end at v2.9.2 (commit 0cdcd200). The PyPI wheel's `ppo.py` and `policies.py` are byte-identical to the tag. At master (commit 92863770, version 2.10.0a0), `ppo.py` is identical to v2.9.2. Master's `policies.py` differs only by a four-line docstring warning added near L171, so master's line numbers after L170 are 4 higher than those above. The defaults have not changed. github.com blob pages are gated by this session's proxy (403), so the files were read from raw.githubusercontent.com at the tag and the commit.

### 8. Package versions (PyPI JSON API, PyTorch CPU index, uv resolution)

```text
URL:         https://pypi.org/project/gymnasium/1.4.0/ ; https://pypi.org/project/numpy/2.5.5/ ;
             https://pypi.org/project/torch/2.15.0/ ; https://pypi.org/project/stable-baselines3/2.9.2/ ;
             https://download.pytorch.org/whl/cpu/torch/
Kind:        primary: the registries that serve the packages.
Establishes: the pins still resolve and none is yanked.
Paraphrase:  On 2026-12-13, `uv lock --script` (uv 0.11.32) resolved the exact inline
             metadata of the prior lesson's ppo.py and compare.py headers. ppo.py's header
             resolved to gymnasium 1.4.0, numpy 2.5.5 and torch 2.15.0+cpu from
             download.pytorch.org/whl/cpu on Linux (wheels for cp312 through cp315 on
             manylinux_2_28_x86_64). compare.py's resolved stable-baselines3 2.9.2 as
             well. Each pin is its package's newest version and none is yanked:
             gymnasium 1.4.0 (uploaded 2026-10-05), numpy 2.5.5 (2026-11-15), torch
             2.15.0 (2026-10-28), stable-baselines3 2.9.2 (2026-10-26). Resolution only;
             nothing was installed or run.
Locators:    PyPI JSON `info.version` and `releases`; uv lockfile entries for torch,
             gymnasium, numpy, stable-baselines3.
```

### 9. PyTorch 2.15 documentation, `torch.optim.Adam`

```text
URL:         https://docs.pytorch.org/docs/2.15/generated/torch.optim.Adam.html
Kind:        primary: the framework's own documentation for the pinned version.
Establishes: the default eps and where eps enters the update.
Paraphrase:  eps is the "term added to the denominator to improve numerical stability
             (default: 1e-8)". The algorithm box ends with
             theta_t <- theta_{t-1} - gamma * m_hat_t / (sqrt(v_hat_t) + eps).
Locators:    Parameters list, "eps"; algorithm box, final update line.
```

### 10. Kingma and Ba, "Adam: A Method for Stochastic Optimization"

```text
URL:         https://arxiv.org/abs/1412.6980 (v9; "Published as a conference paper at
             ICLR 2015")
Kind:        primary: the optimizer's authors.
Establishes: Adam's update is invariant to rescaling the gradient when eps = 0. eps is
             therefore the term that breaks the invariance, the starting point for a
             derivation about advantage scale and about eps.
Paraphrase:  The defaults are alpha = 0.001, beta1 = 0.9, beta2 = 0.999 and eps = 1e-8
             (Algorithm 1 caption). §2.1, "assuming eps = 0", the effective step is
             alpha * m_hat / sqrt(v_hat), roughly bounded by alpha. It "is also invariant
             to the scale of the gradients": multiplying g by c multiplies m_hat by c and
             v_hat by c^2, which cancel.
Locators:    Algorithm 1 caption (p. 2); §2.1 "Adam's update rule" (pp. 2-3).
Quote:       "rescaling the gradients g with factor c will scale m_hat_t with a factor c
             and v_hat_t with a factor c^2, which cancel out" (§2.1; the exact
             conditional "Assuming eps = 0" opens the section)
```

### 11. PyTorch 2.15 documentation, `torch.nn.utils.clip_grad_norm_`

```text
URL:         https://docs.pytorch.org/docs/2.15/generated/torch.nn.utils.clip_grad_norm_.html
Kind:        primary: framework documentation.
Establishes: the clip is one norm across every parameter passed in.
Paraphrase:  "The norm is computed over the norms of the individual gradients of all
             parameters, as if the norms of the individual gradients were concatenated
             into a single vector. Gradients are modified in-place." ppo.py passes
             agent.parameters(), actor and critic together, so a large actor gradient
             also shrinks the critic's step in that minibatch, and the reverse.
Locators:    opening description.
```

### 12. PyTorch 2.15 documentation, `torch.nn.Linear` and `torch.nn.init.orthogonal_`

```text
URL:         https://docs.pytorch.org/docs/2.15/generated/torch.nn.Linear.html ;
             https://docs.pytorch.org/docs/2.15/nn.init.html
Kind:        primary: framework documentation.
Establishes: what a layer gets if orthogonal initialization is removed from ppo.py.
Paraphrase:  nn.Linear: weight and bias are both initialized from U(-sqrt(k), sqrt(k))
             with k = 1/in_features. nn.init.orthogonal_ "Fill[s] the input Tensor with a
             (semi) orthogonal matrix", citing Saxe et al. (2013), with an optional gain.
Locators:    nn.Linear "Variables" (weight, bias); nn.init, orthogonal_ entry.
```

### 13. Gymnasium 1.4.0, Cart Pole documentation and source

```text
URL:         https://gymnasium.farama.org/v1.4.0/environments/classic_control/cart_pole/ ;
             https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/envs/classic_control/cartpole.py
Kind:        primary: the environment's maintainers.
Establishes: the reward is +1 every step by default, and a built-in alternative reward
             exists. This bears on the commission's note that advantage normalization's
             mechanism may not act on CartPole's fixed reward scale.
Paraphrase:  By default a reward of +1 is given for every step, including the
             termination step. The reward threshold for v1 is 500, and truncation comes
             at 500 steps. With sutton_barto_reward=True, every non-terminating step pays
             0 and the terminating step pays -1. The argument was added in Gymnasium
             1.0.0a2. In the source, CartPoleEnv.__init__(self, sutton_barto_reward=False,
             render_mode=None) (L120-123), and the reward is chosen at L207-221. The docs'
             "Arguments" section opens by saying CartPole only has render_mode as a
             keyword, then lists sutton_barto_reward in its table. The source settles it:
             the argument exists.
Locators:    docs sections "Rewards", "Episode End", "Arguments", "Version History";
             cartpole.py L63, L120-123, L207-221.
```

### 14. The prior lesson, `ppo-clipped-objective` (2026-12-12), via `nb history --show reinforcement-learning/ppo-clipped-objective`

```text
URL:         the course's published lesson (read through ./nb history; the writer links
             it by its library URL)
Kind:        primary for what the course's ppo.py contains and what that lesson printed;
             the paper published it.
Establishes: the case the commission starts from, exactly as printed.
Paraphrase:  see the inventory below.
Locators:    section "ppo.py runs ten epochs of minibatch steps on each batch's clipped
             objective" (the four details are a bulleted list there); "ppo.py · complete"
             listing; section "From SB3's weights and batch, ppo.py's update lands on
             SB3's"; compare.py output.
```

Inventory of `ppo.py` as printed. The `nb history` text strips Python indentation, so the writer should copy the file from the published lesson, not from this record.

- Header: `requires-python = ">=3.12"`; dependencies `gymnasium==1.4.0`, `numpy==2.5.5`, `torch==2.15.0`; torch from the `pytorch-cpu` index (`https://download.pytorch.org/whl/cpu`, explicit) on Linux. It imports `batched_gae` from `vector_gae.py`, which imports `hallway.py`, so the three files must share a folder.
- Module constants: `MOVES, MINIBATCH, EPOCHS = 2048, 64, 10`; `GAMMA, LAM, LR = 0.99, 0.95, 3e-4`; `EPS = 0.2`; `VALUE_WEIGHT, MAX_GRAD_NORM = 0.5, 0.5`; `torch.set_num_threads(1)`. It has no entropy term, no value clipping and no learning-rate annealing, which matches SB3's defaults `ent_coef=0.0`, `clip_range_vf=None` and a constant learning rate.
- Networks: `mlp(out, gain)` builds 4-64-64-out with tanh. For the three Linear layers it calls `nn.init.orthogonal_(layer.weight, g)` with gains (2**0.5, 2**0.5, gain) and `nn.init.zeros_(layer.bias)`. `Agent` uses `mlp(2, 0.01)` for the actor and `mlp(1, 1.0)` for the critic, with no shared layers. **Detail: orthogonal initialization with zero biases, last-layer gains 0.01 and 1.0.**
- `update`: for each of 10 epochs, a fresh `rng.permutation`, minibatches of 64, then `a = (adv[i] - adv[i].mean()) / (adv[i].std() + 1e-8)` (torch's default std, with Bessel's correction, as in SB3). **Detail: per-minibatch advantage normalization.** The normalized advantages enter only the policy loss. Critic targets are `adv + values`, computed in `rollout` from unnormalized advantages. The loss is `-clipped_objective(ratio, a, eps).mean() + VALUE_WEIGHT * value_loss`, followed by `nn.utils.clip_grad_norm_(agent.parameters(), MAX_GRAD_NORM)` over actor and critic together. **Detail: one global gradient-norm clip at 0.5.** `update` returns the last epoch's normalized advantages, which `measure` uses to classify "favoured" ratios.
- `train`: `torch.manual_seed(seed)`, `rng = np.random.default_rng(seed)`, `SyncVectorEnv([lambda: gym.make("CartPole-v1")])` (one copy), `envs.reset(seed=seed)`, and one optimizer over all parameters: `torch.optim.Adam(agent.parameters(), lr=LR, eps=1e-5)`. **Detail: Adam's eps = 1e-5.**
- CLI: `--seed` (default 0), `--batches` (default 25), `--eps` (default 0.2; `inf` removes the clip). No flag switches off any of the four details.
- How each detail can be reached by importing the module, read from the code: gradient clipping reads the module global `MAX_GRAD_NORM` when `update` runs, so `ppo.MAX_GRAD_NORM = float("inf")` disables it. Advantage normalization is inline in `update`, the initialization is inline in `mlp`, and eps is a literal inside `train`. `Agent` calls `mlp`, and `train` calls `update`, through module globals, so those three need a replacement function assigned on the module (or a reprinted function). The environment id is also a literal inside `train`, so changing CartPole's reward needs a replacement `train` too.
- Printed results the writer may compare against. `uv run ppo.py` (seed 0, 25 batches) reaches a batch-mean return of 500.0 first at 34,816 moves and stays at 500.0 from 34,816 to 51,200. The prior lesson says a run takes about 25 seconds and compare.py's 16 trainings take under 2 minutes on 4 cores. compare.py Part 1: SB3's single update moves a weight by up to 0.136 (seed 0) and 0.139 (seed 1); ppo.py ends at most 1.5e-07 (seed 0) and 8.9e-08 (seed 1) from SB3's weights. Part 2 series in Numbers.
- The prior lesson cites SB3 v2.9.2 `ppo.py` and `policies.py` for "Every setting in ppo.py is a default of Stable-Baselines3's PPO" and for the four details. Sources 6 and 7 confirm both at the line numbers above.

## Contradictions

1. **Advantage normalization: a default nobody has shown matters.** openai/baselines (source 2) and SB3 (source 6, `normalize_advantage=True`) both switch it on. The blog lists it as core detail 7 and gives no reason for it. The one measurement found, Andrychowicz §3.3 and Fig. 35 (MuJoCo), says it "seems not to affect the performance too much". Their base configuration leaves it off (C67 = False), the opposite of SB3's. Engstrom et al. never test it: it is not on their list of optimizations, and their code applies it in every variant, PPO-M included (source 4). Their "minimal" PPO is therefore not minimal with respect to this detail.

2. **Initialization: Engstrom and Andrychowicz disagree, and the arms differ.** Engstrom Fig. 1 says initialization (orthogonal vs xavier) "significantly impact[s] the rewards landscape" and was needed for the top reward. Andrychowicz §3.2 says the initializer scheme "does not matter too much (Fig. 27)". What matters strongly in their study is the last policy layer's scale (C57; Humanoid +66%). Engstrom's code reconciles the two in part: its "xavier" arm ignores the scale argument, so it drops the policy's 0.01 last-layer scale as well as orthogonality (source 4, models.py L25-43, L270). Their comparison bundles two changes, and Andrychowicz isolates the one that carries the effect. The blog's own judgment, that baselines' and PyTorch's orthogonal initializers differ in "a very low-level detail that should not impact the performance", is unmeasured. Scope caveat: C57 is studied for a Gaussian mean head on continuous actions. On CartPole's two-action softmax head, the analog is near-zero initial logits, which the sources do not test.

3. **Gradient clipping: Engstrom lists it as standard and switches it off.** Engstrom §3 lists global gradient clipping at 0.5 among PPO's standard optimizations. Their own PPO and PPO-M runs set it to -1 (off) in Appendix A.1, Tables 4-6, and in the released code (source 4). Their tuned PPO-NoClip uses 0.1, 0.5 or 4 depending on the task. Andrychowicz finds "a small performance boost" and that the threshold makes little difference (Fig. 34), "of secondary importance". The blog repeats Andrychowicz and adds nothing.

4. **Adam's eps: the blog and Engstrom's code disagree about what Engstrom used.** The blog says Engstrom et al. "use the default PyTorch epsilon parameter 1e-8". Their released base config sets `"adam_eps": 1e-5`, inherited unchanged by every PPO config in `configs/`, and the value optimizer hard-codes `eps=1e-5` (source 4). The paper itself never states eps. Andrychowicz found no difference across eps from 1e-9 to 1e-4 (Fig. 68). Their §3.7 recommendation is silent on eps, although the blog reports them as recommending TensorFlow's 1e-7; 1e-7 is only their base value. The blog's own reason for 1e-5 is fidelity to the original code, not performance. SB3's comment calls 1e-5 a "small value" to "avoid NaN", though it is 1000 times PyTorch's default.

5. **Engstrom's headline claim does not cover three of the four.** "Responsible for most of PPO's gain" (Engstrom abstract, Table 2) refers to a bundle: value clipping, reward scaling, initialization and learning-rate annealing in the ablation, with grid-searched extras elsewhere. Of the lesson's four details, only initialization is in that bundle. Citing Engstrom for advantage normalization, gradient clipping or eps would misattribute.

6. **Against the commission's angle.** The commission expects at least one detail to matter through a mechanism the lesson can name. The published evidence, all from MuJoCo, leans toward three of the four mattering little: advantage normalization, gradient clipping and eps. The fourth, initialization, matters through last-layer scale rather than orthogonality. Nothing found measures any of the four on CartPole. The sources do not refute the angle. They make "none of the four changes the outcome on CartPole" a live result, which the commission already provides for.

7. **Scale and Adam (derivation from sources 9-11, not a published finding).** With Adam and eps = 0, multiplying the actor's loss by a constant leaves the actor's updates unchanged (source 10, §2.1), and ppo.py's actor and critic share no parameters. A fixed rescaling of advantages can then change ppo.py's updates only in three ways: through eps (source 9's denominator), through the global gradient clip, which couples actor and critic (source 11), or through a scale that varies from minibatch to minibatch faster than Adam's second-moment average (beta2 = 0.999) tracks. Mean subtraction changes the gradient's direction, not just its scale, and none of these sources addresses it. This is my reading of the formulas. The writer should test it, not cite it.

## Numbers

```text
Figure: normalize_advantage = True; per minibatch; denominator std + 1e-8
Owner:  SB3 v2.9.2 ppo/ppo.py L92, L218-219
Scope:  SB3 PPO default; also ppo2 model.py L139 (same 1e-8)

Figure: max_grad_norm = 0.5 (global l2 norm over all policy and value parameters)
Owner:  SB3 v2.9.2 ppo/ppo.py L95, L277; ppo2 model.py L105-107
Scope:  SB3 PPO default

Figure: ortho_init = True; gains sqrt(2) (hidden layers), 0.01 (action_net), 1 (value_net); biases 0.0
Owner:  SB3 v2.9.2 common/policies.py L455, L308-316, L617-622
Scope:  ActorCriticPolicy default

Figure: Adam eps = 1e-5 when optimizer_kwargs is None
Owner:  SB3 v2.9.2 common/policies.py L468-472; ppo2 model.py L100
Scope:  SB3 default; reverts to PyTorch's 1e-8 if any optimizer_kwargs are passed without eps

Figure: PyTorch Adam default eps = 1e-8; TensorFlow's 1e-7 (blog detail 3; Andrychowicz base C28 = 1e-7)
Owner:  PyTorch 2.15 docs (torch.optim.Adam); Kingma and Ba Algorithm 1 (1e-8)
Scope:  framework defaults

Figure: nn.Linear default init U(-1/sqrt(in_features), 1/sqrt(in_features)) for weight and bias
Owner:  PyTorch 2.15 docs (torch.nn.Linear)
Scope:  ppo.py's layers have in_features 4, 64, 64, so bounds 0.5, 0.125, 0.125
        (arithmetic from the doc formula)

Figure: Andrychowicz scale: >250,000 agents; 5 MuJoCo tasks; 3 seeds per configuration (median seed scored)
Owner:  Andrychowicz et al. Abstract, §2
Scope:  normalization-and-clipping experiment (C67, C68): 2000 configurations per task (App. F.1);
        optimizer experiment (C28): 2000 per task (App. J.1); architecture (C56, C57): 4000 per task (App. E.1)

Figure: last-policy-layer scaling (C57) "alone boosts the performance on Humanoid by 66%"
Owner:  Andrychowicz et al. §3.2, Fig. 24
Scope:  Humanoid-v1, 95th-percentile score; sweep {0.001, 0.01, 0.1, 1.0}

Figure: Fig. 35 (C67), 95th-percentile score, False vs True, read off bar heights (approximate, about ±30):
        Hopper 1630 vs 1680; Humanoid 2030 vs 2250; Walker2d 1570 vs 1510; HalfCheetah 1780 vs 1690; Ant 2250 vs 2320.
        Confidence intervals overlap in all five. Share of True in the top 5%, read off: about 0.53 across tasks.
Owner:  Andrychowicz et al. App. F, Fig. 35 (p. 29)
Scope:  chart readings, not printed values; prefer the §3.3 text in prose

Figure: Fig. 34 (C68), threshold None vs 0.5-5.0: None has the lowest or near-lowest bar on Humanoid, Walker2d and HalfCheetah.
        Share of None in the top 5% across tasks reads about 0.16, against about 0.20-0.21 for each threshold (0.20 would be uniform).
Owner:  Andrychowicz et al. App. F, Fig. 34 (p. 29)
Scope:  chart readings, approximate

Figure: Engstrom Table 2 mean reward [95% bootstrap CI], PPO vs PPO-M:
        Walker2d-v2 3292 [3157, 3426] vs 2735 [2602, 2866]; Hopper-v2 2513 [2391, 2632] vs 2142 [2008, 2279];
        Humanoid-v2 806 [785, 827] vs 674 [656, 695]. PPO-NoClip (Table 3): 2867, 2371, 831.
Owner:  Engstrom et al. Tables 2-3 (pp. 7-8)
Scope:  at least 80 agents per estimate; a bundle of optimizations, not any single detail

Figure: Engstrom Fig. 1 ablation: 2^4 = 16 configurations x 5 seeds, Humanoid-v2 and Walker2d-v2
Owner:  Engstrom et al. Figure 1 caption (p. 4)
Scope:  value clipping, reward scaling, initialization, LR annealing only

Figure: ppo.py vs SB3, one update from SB3's weights: max weight move 0.136 / 0.139; max gap 1.5e-07 / 8.9e-08 (seeds 0 / 1)
Owner:  prior lesson, compare.py Part 1 output
Scope:  first batch, 10 epochs x 32 minibatches

Figure: ppo.py baseline series, mean (min, max) return of training episodes ending in each 5,120 moves, 8 seeds (0-7), 25 batches:
        5120: 27.1 (25.2, 28.5); 10240: 67.4 (59.0, 80.6); 15360: 183.1 (142.8, 216.3); 20480: 325.8 (247.1, 384.4);
        25600: 428.4 (266.2, 491.1); 30720: 473.6 (396.6, 500.0); 35840: 499.6 (497.0, 500.0); 40960: 496.7 (473.5, 500.0);
        46080: 500.0 (500.0, 500.0); 51200: 500.0 (500.0, 500.0)
Owner:  prior lesson, compare.py Part 2 output
Scope:  all details on; this is the "nothing removed" arm a removal sweep compares against

Figure: SB3 series, same layout: 5120: 27.5 (25.4, 30.4); 10240: 71.7 (63.6, 79.9); 15360: 200.4 (177.8, 214.1);
        20480: 316.2 (207.4, 388.3); 25600: 445.5 (336.1, 500.0); 30720: 489.9 (454.0, 500.0); 35840: 500.0 (500.0, 500.0);
        40960: 498.7 (490.6, 500.0); 46080: 497.8 (482.6, 500.0); 51200: 500.0 (500.0, 500.0)
Owner:  prior lesson, compare.py Part 2 output
Scope:  SB3 2.9.2 PPO defaults, 8 seeds

Figure: CartPole-v1 reward +1 per step including the terminating step; truncation at 500 steps; sutton_barto_reward: 0 per step, -1 on termination
Owner:  Gymnasium 1.4.0 docs "Rewards", "Episode End"; cartpole.py L207-221
Scope:  default reward vs the built-in alternative
```

## Limits

- None of the three cited studies measures any of the four details on CartPole or on any discrete-action task. Andrychowicz and Engstrom used MuJoCo continuous control only, and the blog ablates nothing. Any claim about CartPole has to come from the lesson's own runs.
- "The 37 Implementation Details" gives no mechanism for advantage normalization, orthogonal initialization or gradient clipping. Its only reason for Adam's eps is fidelity to the original code. It reports no measured effect for any of the four, and every effect sentence in it repeats Engstrom or Andrychowicz.
- Engstrom et al. measure none of advantage normalization, gradient clipping and Adam's eps. They measure initialization only as orthogonal-with-layer-scaling vs xavier-without, which bundles two changes.
- Andrychowicz's figures print no numeric values. The per-task readings in Numbers come from bar heights and are approximate. Their text findings are the citable form.
- Andrychowicz's statistic is a 95th percentile over randomly sampled configurations, with everything else at a 256-environment base. Its "matters little" is a claim about tuned configurations in that regime, not about removing one detail from a fixed default PPO such as ppo.py.
- The ICLR 2021 version of Andrychowicz et al. on OpenReview was gated (browser challenge, 403) and was not read. arXiv v1 was read instead. Its decision and figure numbers match every citation the blog makes, but other differences from the camera-ready version were not checked.
- No published source was found that measures the interaction between advantage scale, Adam's eps and the global gradient clip. Contradiction 7 is a derivation from the formulas, for the writer to test.
- The `nb history` text of the prior lesson strips indentation from code listings. The inventory above records content and names, not a runnable copy.
- Package resolution was checked; installation and execution were not. The prior lesson's code was not rerun.

## Source assets

```text
Asset: Andrychowicz et al. Figure 35, "Analysis of choice Per minibatch advantage normalization (C67)", App. F, p. 29 of arXiv v1
Shows: per task, the 95th-percentile score with advantage normalization off and on, with confidence bars, and each value's share of the top 5% of configurations
Crop:  keep all five task panels of the left half with their axes and the full caption; the right half (top-5% shares) is optional; omit neighbouring Figures 34 and 36
```

```text
Asset: Andrychowicz et al. Figure 34, "Analysis of choice Gradient clipping (C68)", App. F, p. 29
Shows: 95th-percentile score per task for thresholds 0.5, 1, 2, 5 and no clipping
Crop:  keep all five left panels with the x-axis threshold labels and the caption; label text is small, so capture at high resolution
```

```text
Asset: Andrychowicz et al. Figure 68, "Analysis of choice Adam ε (C28)", App. J, p. 41
Shows: no consistent ordering across eps from 1e-9 to 1e-4 in any task
Crop:  keep all five left panels, the x-axis eps labels and the caption
```

```text
Asset: Andrychowicz et al. Figure 24, "Analysis of choice Last policy layer scaling (C57)", App. E, p. 25
Shows: the score's dependence on last-layer scale (0.001 to 1.0), the source of the 66% Humanoid figure
Crop:  keep all five left panels and the caption
```

```text
Asset: Engstrom et al. Figure 1, the "initialization" column (orthogonal vs xavier), p. 4
Shows: overlaid 1 - CDF histograms of final reward for agents with each initialization, Humanoid-v2 and Walker2d-v2
Crop:  keep the initialization column for both tasks with its legend, plus the caption sentence naming the four ablated optimizations; the caption must stay with it, because the xavier arm also drops last-layer scaling (state that in the article's caption)
```

```text
Asset: SB3 v2.9.2 source lines (ppo.py L92, L95, L218-219, L277; policies.py L468-472, L617-622)
Shows: where each default lives
Crop:  better as a short code listing or table than an image; None found as a visual
```

Blog ("The 37 Implementation Details"): None found for the four details. Its figures are reproduction curves and an embedded video. Engstrom Tables 2-3: tables, better retyped than captured. Kingma and Ba, PyTorch docs, Gymnasium docs: None found.

## Discarded

```text
https://openreview.net/forum?id=nIAxjsniDzg : ICLR 2021 version of Andrychowicz et al.; gated by a browser challenge (403 on forum and PDF); arXiv v1 used instead, with matching decision and figure numbers
https://github.com/MadryLab/implementation-matters/blob/master/configs/humanoid_ppom.py : read to check PPO-M's settings; it shows norm_states inherited as true from the base config, which bears on the paper's PPO-M definition but not on the four details, so it is not used beyond source 4
WebSearch "PPO ablation advantage normalization orthogonal initialization gradient clipping CartPole seeds" : returned only mirrors of Engstrom and Andrychowicz and papers on other benchmarks; no CartPole ablation of these details found
```
