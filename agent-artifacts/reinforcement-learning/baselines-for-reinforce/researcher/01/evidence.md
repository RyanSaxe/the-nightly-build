# Evidence: reinforcement-learning/baselines-for-reinforce (researcher 01)

The sources support the derivation the commission asks for. Sutton and Barto state the
baseline form of the policy gradient theorem and the step that removes the baseline term
(§13.4, eq. 13.10 and the unnumbered line under it, printed p. 329). Williams states the
original condition on a reinforcement baseline (§4, p. 234) and proves that the baseline term
has zero expectation (Appendix A, Fact 2 and Lemma 1, pp. 249–250). Greensmith, Bartlett and
Baxter give a clean variance-minimizing baseline (Theorem 13, pp. 1489–1490): the return weighted
by the squared norm of the score, which is not the plain value. The evidence is thin or against
the commission in four places. First, "the choice of b changes only the variance" goes further
than the sources: Williams (§8.3, p. 245) and Chung, Thomas, Machado and Le Roux (2021) both
report that the baseline changes how a run behaves, beyond its variance, although the strongest
result in Chung et al. is for natural policy gradient and not for the plain REINFORCE update.
Second, Sutton and Barto's Figure 13.2 runs REINFORCE with a baseline at a policy step size
16 times larger than plain REINFORCE (2^-9 against 2^-13), so it does not compare the two at one
step size. Third, in a check I ran (not citable, the writer must rerun it), a baseline equal to
each cell's true value reduces the corridor's single-episode spread no more than a constant
does, so the corridor cannot show a state-dependent baseline beating a constant. Fourth, Sutton
and Barto's boxed algorithm updates w during the episode, so the baseline used at step t has
already absorbed returns that depend on A_t. That breaks Williams's independence condition by a
small amount. No source gives the exact variance-minimizing baseline for the episodic estimator
the course uses, the sum over t of (G_t − b(S_t)) ∇ ln π(A_t | S_t).

## Sources

### 1. Sutton and Barto, Reinforcement Learning: An Introduction, 2nd ed.

```text
URL:         http://incompleteideas.net/book/RLbook2020.pdf
Kind:        primary. The authors state and derive the baseline result in their own words, wrote the
             boxed algorithm, and ran Figure 13.2. They own those claims. For who introduced the
             baseline (Williams) and who analyzed a better one (Greensmith et al.), the book is
             secondary: it reports other people's work.
Establishes: firsthand: eq. 13.10, the zero-sum line, eq. 13.11, the boxed REINFORCE-with-baseline
             algorithm, Figure 13.2 and its step sizes, and that the corridor baseline in Figure 13.2
             is the single weight w. Repeats: that Williams introduced the baseline, that Greensmith,
             Bartlett and Baxter analyzed "an arguably better baseline", and Thomas and Brunskill's
             argument about action-dependent baselines.
Locators:    printed page numbers; PDF page = printed page + 22 (printed p. 329 is PDF p. 351).
             Copyright line: "© 2018, 2020 Richard S. Sutton and Andrew G. Barto", MIT Press.
             The host refused HTTPS (connection reset) and returned 503 on several HTTP attempts
             through this session's proxy; one HTTP download of the full 548-page PDF succeeded.
```

Passages, each with its locator:

- **§13.3, top of printed p. 329.** REINFORCE's expected update over an episode points along the
  performance gradient, but as a Monte Carlo method it "may be of high variance and thus produce
  slow learning." The published lesson already quotes this clause.
- **§13.4, printed p. 329, eq. 13.10.** The policy gradient theorem (13.5) is generalized with an
  arbitrary baseline b(s): ∇J(θ) ∝ Σ_s μ(s) Σ_a (q_π(s, a) − b(s)) ∇π(a | s, θ).
- **§13.4, printed p. 329, unnumbered line under 13.10.** This is the zero-expectation step. It is
  written for the sum over all actions, not for a sampled action.
  Quote: "The baseline can be any function, even a random variable, as long as it does not vary
  with a; the equation remains valid because the subtracted quantity is zero:
  Σ_a b(s)∇π(a|s, θ) = b(s)∇ Σ_a π(a|s, θ) = b(s)∇1 = 0."
- **§13.4, printed p. 329, eq. 13.11.** The update: θ_{t+1} = θ_t + α (G_t − b(S_t)) ∇π(A_t | S_t, θ_t) / π(A_t | S_t, θ_t).
  Quote: "Because the baseline could be uniformly zero, this update is a strict generalization of
  REINFORCE. In general, the baseline leaves the expected value of the update unchanged, but it
  can have a large effect on its variance."
- **§13.4, printed p. 329, same paragraph.** The bandit baseline of §2.8 "was just a number (the
  average of the rewards seen so far), but for MDPs the baseline should vary with state". The
  reason given: in states where all actions have high values a high baseline is needed to tell
  the better actions from the worse, and in states where all have low values a low baseline fits.
- **§13.4, printed pp. 329–330.** "One natural choice for the baseline is an estimate of the state
  value, v̂(S_t, w)". Because REINFORCE is Monte Carlo, "it seems natural to also use a Monte Carlo
  method to learn the state-value weights, w."
- **§13.4, printed p. 330, boxed algorithm "REINFORCE with Baseline (episodic), for estimating
  π_θ ≈ π_*".** Inputs: a differentiable policy π(a | s, θ) and a differentiable state-value
  function v̂(s, w). Step sizes α^θ > 0, α^w > 0. For each step t = 0, …, T − 1 of a finished
  episode: G ← Σ_{k=t+1}^{T} γ^{k−t−1} R_k; δ ← G − v̂(S_t, w); w ← w + α^w δ ∇v̂(S_t, w);
  θ ← θ + α^θ γ^t δ ∇ ln π(A_t | S_t, θ). Both w and θ change inside the episode loop. (Symbols read
  from the rendered page image, not the text layer, which drops δ and γ.)
- **§13.4, printed p. 330, under the box.** The value step size is "relatively easy" to choose,
  with the linear-case rule of thumb α^w = 0.1/E[‖∇v̂(S_t, w)‖²_μ] (§9.6). "It is much less clear how
  to set the step size for the policy parameters, α^θ, whose best value depends on the range of
  variation of the rewards and on the policy parameterization."
- **§13.4, printed p. 330, Figure 13.2.** Two curves of "G_0, Total reward on episode, averaged
  over 100 runs" against Episode 1 to 1000, y-axis −90 to −10, with a dashed line at v_*(s_0).
  Legends: "REINFORCE with baseline α^θ = 2^-9, α^w = 2^-6" and "REINFORCE α = 2^-13" (exponents
  read at 300 dpi). Caption quote: "Adding a baseline to REINFORCE can make it learn much faster,
  as illustrated here on the short-corridor gridworld (Example 13.1). The step size used here for
  plain REINFORCE is that at which it performs best (to the nearest power of two; see Figure
  13.1)."
- **§13.4, printed p. 331, first paragraph.** "Here the approximate state-value function used in
  the baseline is v̂(s,w) = w. That is, w is a single component, w." (The book misspells
  "gridworld" as "gridword" in the sentence before.)
- **§13.5, printed p. 331, first paragraph.** This passage supports the one sentence naming
  actor-critic. The learned value in REINFORCE with baseline estimates the first state of each
  transition, and is "made prior to the transition's action and thus cannot be used to assess
  that action." Actor-critic methods also apply the value to the second state, forming the
  one-step return.
- **§13.8 Summary, printed p. 337.** "Adding a state-value function as a baseline reduces
  REINFORCE's variance without introducing bias."
- **Bibliographical and Historical Remarks, 13.4, printed p. 338.** "The baseline was introduced in
  Williams's (1987, 1992) original work. Greensmith, Bartlett, and Baxter (2004) analyzed an
  arguably better baseline (see Dick, 2015). Thomas and Brunskill (2017) argue that an
  action-dependent baseline can be used without incurring bias." Same page, 13.1: "Example 13.1
  and the results with it in this chapter were developed with Eric Graves."
- **§2.8 Gradient Bandit Algorithms, printed pp. 37–40.** The bandit version of the same idea,
  for a stage the course has not reached (bandits are stage 6). p. 37: the average reward R̄_t
  "serves as a baseline"; footnote 1 on p. 37: "In the empirical results in this chapter, the
  baseline R̄_t also included R_t." p. 38, Figure 2.5: the gradient bandit with and without a
  baseline when the true action values are drawn near +4. p. 39: B_t, "called the baseline, can be
  any scalar that does not depend on x", because the gradient of the probabilities sums to zero
  over actions. p. 40: "The choice of the baseline does not affect the expected update of the
  algorithm, but it does affect the variance of the update and thus the rate of convergence".
  The same page says the average reward "may not be the very best, but it is simple and works well
  in practice."

### 2. Eric Graves, `figure_13_2.py` in chapter_13_figures

```text
URL:         https://github.com/gravesec/chapter_13_figures/blob/master/figure_13_2.py
Kind:        primary for the settings of the Figure 13.2 experiment. Sutton and Barto (p. 338) say
             the chapter's corridor results "were developed with Eric Graves"; the GitHub profile
             gravesec gives the name Eric Graves, "PhD student researching reinforcement learning at
             the University of Alberta". The repository describes itself as "Code for the figures in
             Chapter 13". It does not state that this file produced the printed figure, so the match
             rests on the defaults agreeing with the book's legend.
Establishes: firsthand, the code's defaults and update order. It does not establish the printed
             figure's data.
Paraphrase:  Policy step sizes default to [2**-9, 2**-13], paired with baseline step sizes
             [2**-6, 0.]; a baseline step size of 0 leaves w at 0, which is plain REINFORCE. 100 runs
             of 1000 episodes, episodes capped at 1000 steps, random seed 2565. θ starts at
             np.log([[19], [1]]), commented "5% chance of taking action 'right'". w starts at 0, and
             the state feature is the constant [[1]], so v̂(s, w) = w. No discount. After each
             episode, learn() runs once per step in order: δ = G_t − w·x(s); w += β δ x(s);
             θ += α δ (eligibility vector). So w and θ both change between steps of one episode.
Locators:    class ReinforceWithBaseline (__init__, learn); experiment(); the argparse defaults
             under __main__. Fetched raw from raw.githubusercontent.com and checked on the GitHub
             page above with WebFetch; curl to github.com itself returned 403 from this session's
             proxy.
Quote:       self.theta = np.log([[19], [1]]) # 5% chance of taking action 'right'
```

### 3. Williams 1992

```text
URL:         https://link.springer.com/article/10.1007/BF00992696
Kind:        primary. Williams defines the REINFORCE class, names the reinforcement baseline, and
             proves the theorems himself.
Establishes: firsthand: the original statement of the reinforcement baseline and its condition,
             the unbiasedness theorem, the proof that the baseline term vanishes, and his report on
             choosing a baseline. Repeats: Dayan's (1990) variance-minimizing result and Sutton's
             (1984) reinforcement comparison, which he cites.
Locators:    Ronald J. Williams, College of Computer Science, Northeastern University. Machine
             Learning 8, 229–256 (1992), Kluwer. Printed page = PDF page + 228. Read from the
             Springer PDF at https://link.springer.com/content/pdf/10.1007/BF00992696.pdf;
             equations checked against rendered page images.
```

Passages:

- **§4 "REINFORCE algorithms", pp. 233–234.** The update Δw_ij = α_ij (r − b_ij) e_ij, "where α_ij
  is a learning rate factor, b_ij is a reinforcement baseline, and e_ij = ∂ln g_i/∂w_ij is called
  the characteristic eligibility of w_ij." The condition, quoted from p. 234: "Suppose further
  that the reinforcement baseline b_ij is conditionally independent of y_i, given W and x^i, and
  the rate factor α_ij is nonnegative and depends at most on w^i and t." The acronym, p. 234:
  "REward Increment = Nonnegative Factor × Offset Reinforcement × Characteristic Eligibility".
  "Offset Reinforcement" is r − b.
- **Theorem 1, p. 234.** For any REINFORCE algorithm the inner product of E{ΔW | W} and
  ∇_W E{r | W} is nonnegative, and with a common rate α, E{ΔW | W} = α ∇_W E{r | W}. Quote: "The
  last sentence of the theorem is equivalent to the claim that for each weight w_ij the quantity
  (r − b_ij) ∂ln g_i/∂w_ij represents an unbiased estimate of ∂E{r | W}/∂w_ij."
- **End of §4, p. 236, eqs. 9–10.** Reinforcement comparison (credited to Sutton, 1984) keeps an
  adaptive estimate r̄ of upcoming reinforcement and uses it as the baseline. It is a REINFORCE
  algorithm "as long as the computation of r̄ is never based on the current value of y_i (or the
  current value of r)." Eq. 10 is the exponential average r̄(t) = γ r(t − 1) + (1 − γ) r̄(t − 1).
  r̄ may also be "a function of the current input pattern x^i". Quote: "While the analytical
  results given here offer no basis for comparing various choices of reinforcement baseline in
  REINFORCE algorithms, it is generally believed that the use of reinforcement comparison leads
  to algorithms having superior performance in general."
- **§5 "Episodic REINFORCE algorithms", pp. 236–237, eq. 11.** Δw_ij = α_ij (r − b_ij) Σ_{t=1}^{k}
  e_ij(t), with one reinforcement r at the end of an episode of k steps. The baseline must be
  "independent of any of the output values y_i(t)". Theorem 2 (p. 237) is the same result as
  Theorem 1 for this form. This baseline is one number per episode, not a per-step b(S_t)
  subtracted from G_t. The per-step form with G_t is Sutton and Barto's eq. 13.11.
- **§8.3 "Choice of reinforcement baseline", pp. 245–246.** The analysis "offers no basis for
  choosing among various choices of reinforcement baseline". Quote: "extensive empirical
  investigation of such algorithms leads to the inescapable conclusion that use of an adaptive
  reinforcement baseline incorporating something like the reinforcement comparison strategy can
  greatly enhance convergence speed, and, in some cases, can lead to a big difference in
  qualitative behavior as well." Example given: a single Bernoulli unit with r always positive
  and b = 0 behaves like a biased random walk with nonzero probability of converging to the
  inferior output. With b between the two possible rewards, every update moves toward the better
  output. On the variance-minimizing baseline (Williams 1986, Dayan 1990), quoted from pp.
  245–246: "This turns out to yield not the mean reinforcement as in the usual reinforcement
  comparison approach, but another quantity that is more difficult to estimate effectively.
  Dayan's simulation results seem to suggest that use of such a reinforcement baseline offers a
  slight improvement in convergence speed over the use of mean reinforcement, but a more
  convincing advantage remains to be demonstrated."
- **§8.2, p. 245, top.** With Gaussian units, "if r is always nonnegative and reinforcement
  comparison is not used (i.e., b = 0), REINFORCE may cause σ to converge to 0 before μ has moved
  to the top of any hill."
- **Appendix A.1, Fact 2, p. 249.** Σ_{ξ∈Y_i} ∂g_i(ξ, w^i, x^i)/∂w_ij = 0, because the probabilities
  sum to 1.
- **Appendix A.1, Lemma 1 and its proof, pp. 249–250.** E{Δw_ij | W, x^i} = α_ij ∂E{r | W, x^i}/∂w_ij.
  The proof splits the expected update into a reinforcement term and a baseline term. Because
  E{b_ij | W, x^i, y_i = ξ} = E{b_ij | W, x^i} by assumption, the baseline term equals
  E{b_ij | W, x^i} Σ_ξ ∂g_i/∂w_ij, which is 0 by Fact 2. This is the original zero-expectation
  step, and the course already uses the same identity (see source 7).

### 4. Greensmith, Bartlett and Baxter 2004

```text
URL:         https://www.jmlr.org/papers/v5/greensmith04a.html
Kind:        primary. The authors state and prove the optimal-baseline theorems.
Establishes: firsthand: that a baseline is an additive control variate whose integral is zero, the
             variance-minimizing baseline in their setting, and how far the average-value baseline
             can fall short of it. Repeats: Dayan's (1990) two-action result, which their Example 1
             recovers.
Locators:    Evan Greensmith (Research School of Information Sciences and Engineering, Australian
             National University), Peter L. Bartlett (Computer Science Division and Department of
             Statistics, UC Berkeley), Jonathan Baxter (Panscient Pty. Ltd.). "Variance Reduction
             Techniques for Gradient Estimates in Reinforcement Learning", JMLR 5 (2004) 1471–1530.
             Printed page = PDF page + 1470. PDF at
             https://www.jmlr.org/papers/volume5/greensmith04a/greensmith04a.pdf; theorems checked
             against rendered page images.
```

Passages:

- **Abstract, p. 1471.** "For the baseline technique, we compute the optimal baseline, and show
  that the popular approach of using the average reward to define the baseline can be
  suboptimal."
- **§3.5, p. 1479, eq. 7.** A baseline adds the control variate π_i ∇p_ij b(i), whose integral is
  Σ_i π_i b(i) ∇(1) = 0. "Thus, we are free to select an arbitrary b(i) with consideration for the
  variance minimization alone." Same page: the variance of a vector estimate is the trace of its
  covariance, E[(A − E[A])′(A − E[A])].
- **§5.3, Theorem 13, pp. 1489–1490.** In a controlled POMDP, with a baseline that may depend only
  on the observation y, the variance-minimizing baseline is
  b*_Y(y) = E_π[(∇μ_u(y)/μ_u(y))² J_β(j) | y] / E_π[(∇μ_u(y)/μ_u(y))² | y].
  The squared term is the squared norm of the score vector ∇ ln μ_u(y). Restricted to constant
  baselines, the minimum is at b* = E_π[(∇μ_u(y)/μ_u(y))² J_β(j)] / E_π[(∇μ_u(y)/μ_u(y))²].
  In the lesson's notation, the optimal baseline in a state is that state's return averaged with
  each action weighted by ‖∇ ln π(a | s)‖². Scope: GPOMDP, the average-reward criterion
  approximated with a discount β, and samples analyzed as if independent and drawn from the
  stationary distribution (§3.5, p. 1479).
- **Example 1, p. 1491.** For two actions the optimal constant baseline is
  b* = μ_{u2} E[r | u1] + μ_{u1} E[r | u2] + R_β, and with β = 0, "we regain the result of Dayan
  (1990)". Each action's expected reward is weighted by the other action's probability, while
  the mean reward weights each by its own.
- **Corollary 15, pp. 1491–1492.** The same result for a fully observed MDP, with the baseline a
  function of the state.
- **Theorem 16 and Corollary 17, p. 1492.** Extra variance from any baseline equals
  E_π[(∇μ_u(y)/μ_u(y))² (b_Y(y) − b*_Y(y))²]. Quote: "the sub-optimality of the choice
  b = E_π J_β(i) depends on the independence of the random variables (∇μ_u(y)/μ_u(y))² and J_β(j);
  if they are nearly independent, E_π J_β(i) is a good choice."

This is the clean source for the commission's one-sentence side result: the variance-minimizing
baseline weights returns by the squared norm of the score, so it differs from the state value
except when those two are uncorrelated.

### 5. Weaver and Tao 2001

```text
URL:         https://arxiv.org/abs/1301.2315
Kind:        primary for their own theorem; secondary for Dayan's 1990 result, which they summarize.
Establishes: firsthand: Theorem 1 on the constant reward baseline in GPOMDP. Repeats: Dayan's
             two-action formula as eq. 1.
Paraphrase:  For GPOMDP with a constant baseline subtracted from every reward R_s (not from a return
             or value), the variance-minimizing constant tends to the long-term average reward as
             the discount γ → 1 and t → ∞. The paper proves this only for each column Q_s of the
             estimate. Quote, p. 540: "The proof of theorem 1 (regarding variance minimization of
             G_t = Σ Q_s) is more complicated, due to covariance terms Cov(Q_i, Q_j), and is not
             covered here. The full result can be found in (Weaver and Tao, 2001)." Footnote 2
             makes it subject to the regularity conditions of Marbach and Tsitsiklis (1998) and
             Baxter and Bartlett (1999).
Locators:    Lex Weaver and Nigel Tao, Department of Computer Science, Australian National
             University. UAI 2001, pp. 538–545. Dayan's result: §2.1, eq. 1, p. 539. Theorem 1 and
             §3.1: p. 540. Figure 4 (variance-minimizing constant against b/r̄ for four γ): p. 543.
Quote:       Theorem 1, p. 540: "The constant baseline, b*, which minimizes the variance of the
             gradient estimate, G_t, satisfies lim_{t→∞} lim_{γ→1} b* = r̄."
```

Not the clean citation for this lesson. It is about a reward baseline in a continuing,
average-reward estimator, and its full proof is in a report I did not read.

### 6. Chung, Thomas, Machado and Le Roux 2021

```text
URL:         https://arxiv.org/abs/2008.13773 (v3, 19 Feb 2021); published version
             https://proceedings.mlr.press/v139/chung21a.html (ICML 2021, PMLR 139, pp. 1999–2009)
Kind:        primary. The authors prove their propositions and run their own experiments.
Establishes: firsthand: that two baselines with equal variance can produce different learning
             behaviour; that natural policy gradient with some baselines, including the
             variance-minimizing one in a constructed three-arm bandit, can converge to a suboptimal
             policy; that plain policy gradient on their two-arm bandit converges in probability.
             Repeats: the formula for the variance-minimizing baseline of plain policy gradient,
             which they credit to Peters and Schaal (2008) and Greensmith et al. (2004).
Locators:    Wesley Chung (Mila, McGill University), Valentin Thomas (Mila, University of Montreal;
             Google Research, Brain Team, Montreal), Marlos C. Machado (Google Research, Brain Team,
             Montreal; "Now at Google DeepMind, Edmonton"), Nicolas Le Roux (Mila, McGill; Mila,
             University of Montreal; Google Research). Page numbers below are arXiv v3's.
```

Passages:

- **§2.1, p. 3.** For plain policy gradient, b*_θ = E[r(a_i) ‖∇ log π_θ(a_i)‖²] / E[‖∇ log π_θ(a_i)‖²]
  (Appendix D.1). Because variance is quadratic in the baseline, b* + ε and b* − ε give equal
  variance. With natural policy gradient on a three-arm bandit (Fig. 1), the lower baseline makes
  the policy commit quickly, sometimes to a suboptimal arm. The higher one keeps the policy
  spread out longer and every run reaches the optimal arm. The authors call these "committal"
  and "non-committal". When r(a_i) − b is negative, the update lowers the probability of the action
  just taken.
- **§2.1, p. 4.** The value function as baseline can be written V^π = b*_θ − Cov(r, ‖∇ log π‖²) /
  E[‖∇ log π‖²] (Appendix D.3). The covariance typically turns negative during training, which makes
  V^π a higher baseline than b*.
- **§3.1, pp. 4–5, Fig. 2 and Propositions 1–2.** Two-arm bandit, rewards 1 and 0, sigmoid policy,
  natural policy gradient. Fig. 2 caption: with b = −1, "The number of runs that converged to the
  suboptimal solution are 5%, 14% and 22%" for α = 0.05, 0.1, 0.15, over 100 runs of 200 steps. p. 5:
  "Note that using vanilla (non-natural) PG would, on the contrary, yield a bounded variance. In
  fact, we prove a convergence result in its favour in Appendix B (Prop. 4)."
- **§4.3, p. 8.** With plain policy gradient, "the policy may still remain stuck near a suboptimal
  policy when using a negative baseline", although Proposition 4 guarantees convergence in
  probability.
- **Appendix A.1, "Vanilla policy gradient".** "While we have no theory indicating that we may
  converge to a suboptimal arm with vanilla policy gradient, we can still observe some effect in
  terms of learning speed in practice (see Figures 8 to 11)."
- **§6 Conclusion.** Quote: "As opposed to the common belief that baselines only provide benefits
  through variance reduction, we showed that they can significantly affect the optimization
  process in ways that cannot be explained by the variance and that lower variance can even
  sometimes be detrimental."

### 7. The published lesson `reinforcement-learning/reinforce-and-the-policy-gradient`

```text
URL:         nb history --show reinforcement-learning/reinforce-and-the-policy-gradient
             (published 2026-12-06; title "A policy's own episodes estimate the gradient of its
             expected return")
Kind:        primary for its own code and printed output, which the series counts as evidence.
             Secondary for everything it cites.
Establishes: firsthand: the corridor's code, J(p), the gradient check's table, the REINFORCE run,
             and the identity Σ_a π ∇ln π = 0 printed on the page.
Locators:    sections "Three cells the agent can't tell apart", "Softmax over two preferences",
             "Where the corridor's rules drop out", "Does the average match the exact gradient?",
             "REINFORCE from p = 0.05"; listings corridor.py, reinforce.py, check_gradient.py,
             learn.py.
```

What the new lesson can reuse:

- **The zero-expectation identity is already on the page.** In "Where the corridor's rules drop
  out" the lesson shows Σ_a π(a | s, θ) ∇ ln π(a | s, θ) = Σ_a ∇π(a | s, θ) = ∇1 = 0, and uses it to drop
  the rewards R_1, …, R_t that came before A_t from step t's term. Subtracting b(S_t) is the same
  argument applied to a different quantity fixed before A_t. The new lesson can link that step
  instead of re-deriving the identity.
- **corridor.py** (gymnasium==1.4.0, numpy==2.5.5, Python ≥ 3.12): `RIGHT, LEFT = 0, 1`, `GOAL = 3`,
  `move(cell, action)`, `ShortCorridor` (observation always 0; the true cell is in
  `self.cell`), `make(cap=1000)` (TimeLimit wrapper), `start_value(p)` (solves the three cells'
  Bellman equations and returns J(p) = v_0).
- **reinforce.py**: `policy(theta)`, `episode(env, theta, rng)` (returns arrays of actions and
  rewards only; it does not record cells), `estimate(theta, actions, rewards, log=True)` (computes
  G @ score with no baseline argument; returns [g, −g]), and `reinforce(env, theta, alpha, episodes,
  rng)`, which sums the episode at one θ before stepping.
- **check_gradient.py**: `exact_gradient(theta, h=1e-5)` by central difference on `start_value`, and
  `main(seed=0)`, which plays 200,000 episodes at each p in (0.05, 0.5, 2 − √2) from one generator.
- **learn.py**: 100 runs × 5,000 episodes from p = 0.05 with α = 2^-13, printing percentiles of p.
- The estimate is always [g, −g], so the corridor's gradient has one free component (θ_R).
- Every corridor return is negative. The published lesson notes that, with no baseline, "every term
  lowers the probability of its own action". This connects to Chung et al.'s "non-committal"
  description of a high baseline (source 6).

## Contradictions

**"The choice of b changes only the variance."** Sutton and Barto (p. 329) and Greensmith et al.
(p. 1479) support the narrow claim: the expected update is unchanged and b can be chosen for
variance alone. Two primaries say the baseline also changes how learning behaves. Williams, §8.3
(p. 245): an adaptive baseline "can lead to a big difference in qualitative behavior as well",
with b = 0 and positive rewards giving a nonzero probability of converging to the worse output.
Chung et al., §2.1 and §6: two baselines with identical variance give committal and non-committal
learning, and lower variance "can even sometimes be detrimental". Their strongest results are for
natural policy gradient. For plain policy gradient they prove convergence on the two-arm bandit
(Prop. 4) and report only effects on learning speed, plus some runs stuck for a while with a
negative baseline. A safe wording: the baseline leaves the mean of the estimate unchanged and
changes how single estimates spread around it. The variance is the usual measure of that spread,
and not the only effect on a run.

**Figure 13.2 changes two things at once.** The baseline run uses α^θ = 2^-9 and the plain run uses
α = 2^-13, a factor of 16 (p. 330). The caption says 2^-13 is plain REINFORCE's best step to the
nearest power of two, so the figure shows that a baseline allows a larger step. It does not show
the two methods at one step size. A writer who says "Figure 13.2 shows the baseline's effect" needs
that qualification.

**Is the variance-minimizing baseline the value or the average reward?** Sutton and Barto (p. 329)
call the state value a natural choice. Williams (§8.3), Greensmith et al. (Theorem 13, Corollary
17) and Chung et al. (§2.1) say the variance-minimizing baseline is a score-weighted average, not
the mean. Weaver and Tao (Theorem 1) say the optimal constant reward baseline tends to the average
reward as γ → 1. These do not conflict once the setting is fixed. Weaver and Tao subtract the
baseline from each reward in a continuing GPOMDP estimate. Greensmith et al. subtract it from the
discounted value J_β. The lesson subtracts it from G_t, which matches Greensmith et al. Sutton and
Barto's §2.8 (p. 40) says the average reward "may not be the very best".

**A baseline learned inside the episode breaks Williams's condition.** Williams (p. 234) requires b
to be conditionally independent of the output, and for reinforcement comparison (p. 236) that r̄
"is never based on the current value of y_i (or the current value of r)". Sutton and Barto's box
(p. 330) and Graves's `learn()` update w at every step of the finished episode, before the next
step's θ update. At step t, w has absorbed G_0, …, G_{t−1}, and G_{t−1} = R_t + G_t depends on A_t.
So the baseline at step t is not independent of A_t. With α^w = 2^-6 the effect is likely small, but
it means the zero-expectation argument does not hold exactly for the boxed algorithm. Sutton and
Barto's §2.8 footnote (p. 37) says their bandit baseline "also included R_t", the same kind of
departure. To keep the derivation exact in code, fix w for the whole episode, compute the episode's
estimate, then update w, as `reinforce()` already does for θ. This is my reading of the passages.
No source states it.

**State-dependent baselines on the corridor.** Sutton and Barto (p. 329) say "for MDPs the baseline
should vary with state", and the commission notes that the corridor's aliasing forces a constant.
The zero-expectation step needs b fixed given the history up to S_t, not given the observation
only (the published lesson's argument conditions on "everything up to S_t", and Williams conditions
on W and x^i). So a baseline that reads the true cell, or the time step, is still unbiased on the
corridor even though the policy cannot see the cell. My check below found that such a baseline
does not reduce the spread more than a constant does.

**Researcher's check (not citable; the writer must rerun anything the page uses).** I wrote a
throwaway numpy simulation of the corridor that draws actions in the same order as `episode()` in
reinforce.py (one `rng.random()` per step). With seed 0 and 200,000 episodes per p, looping p over
(0.05, 0.5, 2 − √2) from one generator, it reproduces the published b = 0 row exactly: mean 75.52,
s.d. 233.0, 35.7% wrong sign at p = 0.05, and mean 2.06, s.d. 27.1, 48.9% wrong sign at p = 0.5.
The θ_R component with a constant baseline is Σ_t (G_t − b) s_t, where s_t = 1 − p after right and
−p after left. Results, seed 0 (seed 2 in brackets):

| p | baseline b | mean | s.d. of one episode's estimate | share pointing the wrong way |
|---|---|---|---|---|
| 0.5 | 0 | 2.06 (2.02) | 27.1 (26.8) | 48.9% (49.0%) |
| 0.5 | J(0.5) = −12.00 | 2.03 (1.96) | 16.7 (16.4) | 39.3% (39.4%) |
| 0.5 | each cell's true value v(cell) | – (1.97) | – (17.0) | – (45.7%) |
| 0.05 | 0 | 75.52 (76.88) | 233.0 (235.7) | 35.7% (35.6%) |
| 0.05 | J(0.05) = −82.11 | 75.73 (76.50) | 148.9 (150.8) | 22.4% (22.5%) |
| 0.05 | each cell's true value v(cell) | – (76.58) | – (154.0) | – (20.3%) |

A dash means that combination was not run with seed 0. With seed 1 and 100,000 episodes, the v(cell) baseline gave s.d. 17.6 against 17.1 for b = J at
p = 0.5, and 148.1 against 145.3 at p = 0.05. A constant baseline near the start value cuts the
s.d. by about 38% at p = 0.5 and leaves the mean where it was. Knowing the cell does not help. The
variance-minimizing constant for this episodic estimator, E[gS]/E[S²] with S = Σ_t s_t, came out at
−12.37 (seed 0) and −12.26 (seed 2) at p = 0.5, close to J(0.5) = −12.00. At p = 0.05 it came out at
−91.3 and −91.9. At p = 0.05 this lowest-variance constant gave 24.4–24.7% wrong signs, more than
the 22.4–22.5% from b = J(0.05). That is a small instance of Chung et al.'s point that variance
does not decide everything. These are single-seed checks at fixed θ. They do not say how learning
curves compare.

## Numbers

```text
Figure: one episode's estimate of the θ_R component at p = 0.5, no baseline: exact 2.00, mean 2.06,
        s.e. 0.06, s.d. 27.1, 48.9% of single estimates with the wrong sign
Owner:  published lesson reinforce-and-the-policy-gradient, output of check_gradient.py (seed 0)
Scope:  200,000 episodes at fixed θ, undiscounted corridor, cap 1,000 steps (none cut)
```

```text
Figure: same table at p = 0.05: exact 75.89, mean 75.52, s.e. 0.52, s.d. 233.0, 35.7% wrong sign;
        at p = 0.586: exact 0.00, mean −0.02, s.e. 0.06, s.d. 25.5
Owner:  published lesson, check_gradient.py output (seed 0)
Scope:  200,000 episodes per row, same generator across rows
```

```text
Figure: J(0.05) = −82.11, J(0.5) = −12.00, J(0.586) = −11.66, J(0.95) = −44.21;
        p* = 2 − √2 ≈ 0.586; J(p) = −2(2 − p)/(p(1 − p))
Owner:  published lesson, corridor.py output and closed form; Sutton and Barto Example 13.1 reports
        "about 0.59" and "about −11.6"
Scope:  start-cell value, undiscounted, −1 per step
```

```text
Figure: Figure 13.2 step sizes: with baseline α^θ = 2^-9, α^w = 2^-6; without baseline α = 2^-13
Owner:  Sutton and Barto, Figure 13.2, printed p. 330; matched by figure_13_2.py defaults
Scope:  100 runs, episodes 1–1,000, y-axis G_0 averaged over runs, −90 to −10
```

```text
Figure: Figure 13.2 run settings: θ starts at p(right) = 0.05, w starts at 0, cap 1,000 steps,
        seed 2565, 100 runs of 1,000 episodes
Owner:  Eric Graves, figure_13_2.py
Scope:  code defaults, not confirmed as the printed figure's exact run
```

```text
Figure: per-cell values at p = 0.5: v = (−12, −10, −6) for cells 0, 1, 2; expected visits per
        episode (6, 4, 2); expected length 12. At p = 0.05: v = (−82.11, −62.11, −60.00), visits
        (41.05, 21.05, 20.00)
Owner:  researcher's computation from the three cells' Bellman equations and the visit equations
        (the same system start_value solves); the writer should reprint it from code
Scope:  fixed p, undiscounted
```

```text
Figure: fixed point of Sutton and Barto's Monte Carlo w update on the corridor at fixed p:
        w = E[Σ_t G_t] / E[T] = visit-weighted mean of the cell values = −10.33 at p = 0.5,
        −71.59 at p = 0.05 (not J(p), which is −12.00 and −82.11)
Owner:  researcher's computation: setting the expected update Σ_t (G_t − w) to zero gives the
        ratio, evaluated with the visits and values above; the writer should reprint it from code
Scope:  fixed policy; during learning p moves, so w trails a moving target
```

```text
Figure: share of 100 natural-policy-gradient runs stuck on the suboptimal arm with b = −1: 5%, 14%,
        22% for α = 0.05, 0.1, 0.15
Owner:  Chung et al., Fig. 2 caption, arXiv v3 p. 5
Scope:  two-arm bandit, rewards 1 and 0, sigmoid policy, 200 steps per run; natural, not plain,
        policy gradient
```

## Limits

- No source states the exact variance-minimizing baseline for the episodic estimator
  Σ_t (G_t − b(S_t)) ∇ ln π(A_t | S_t). Greensmith et al.'s Theorem 13 treats per-step samples as
  independent draws from a stationary distribution, which ignores covariance between steps of one
  episode. Weaver and Tao say the covariance terms make the full proof harder. The page's sentence
  on the side result should cite Greensmith et al. for the form (score-weighted, not the plain
  value) and not claim it is exact for the course's estimator.
- Peters and Schaal (2008), whom Chung et al. credit for the plain-policy-gradient formula, was not
  read. The copy at is.mpg.de returned a bot-detection challenge to both curl and WebFetch.
- Williams (1986) and Dayan (1990), the original variance-minimizing-baseline sources, were not
  read. They are known here only through Williams §8.3, Greensmith et al. Example 1, and Weaver
  and Tao §2.1.
- Weaver and Tao's full proof (the technical report they cite) was not read.
- No source compares REINFORCE with and without a baseline on the corridor at one step size, or
  reports per-episode spread with a baseline there. The writer's runs have to supply both.
- No source tests a state-dependent baseline on the corridor. My check is the only evidence and is
  not citable.
- No source reports how much the within-episode w update in the boxed algorithm biases the
  estimate. The contradiction above rests on reading the pseudocode against Williams's condition.
- Action-dependent baselines (Thomas and Brunskill 2017, cited by Sutton and Barto p. 338) and Dick
  (2015) are out of scope and were not read.

## Source assets

```text
Asset: Sutton and Barto, Figure 13.2, printed p. 330 (PDF p. 352): learning curves of REINFORCE with
       and without a baseline on the corridor, with the dashed v_*(s_0) line
Shows: read by eye from the plot, the curve with a learned constant baseline is near the v_*(s_0)
       line by about episode 100, while the plain curve closes the gap over several hundred
       episodes. The book prints no numbers for these curves.
Crop:  keep both curves, both legends with their step sizes (the 2^-9 against 2^-13 difference is
       part of the evidence), the axis labels, and the caption sentence on plain REINFORCE's step
       size
```

```text
Asset: Sutton and Barto, boxed algorithm "REINFORCE with Baseline (episodic)", printed p. 330
Shows: the four lines of the per-step update, with w and θ both changing inside the episode loop
Crop:  the whole box; better re-typeset as math than captured, since the lesson may change the
       update order
```

```text
Asset: Sutton and Barto, Figure 2.5, printed p. 38: gradient bandit with and without a baseline when
       action values are drawn near +4
Shows: dropping the baseline cuts the share of optimal actions when every reward is large and
       positive
Crop:  keep all four curves and the "with baseline" and "without baseline" labels. Bandits are not
       yet taught, so use it only with a sentence of setup.
```

```text
Asset: Chung et al., Fig. 1, arXiv v3 p. 3: four simplex plots of natural policy gradient on a
       three-arm bandit with baselines b* − 1/2, b*, b* + 1/2 and V^π
Shows: equal-variance baselines send runs to different corners of the simplex
Crop:  keep all four panels and their labels; the black true-gradient path must stay visible
```

```text
Asset: Weaver and Tao, Figure 4, p. 543: estimate error against b/r̄ for four discount factors
Shows: the best constant reward baseline moves toward the average reward as γ → 1
Crop:  keep all four γ panels and the axis label b/r̄
```

Williams 1992: None found. Greensmith, Bartlett and Baxter 2004: None found. Graves's
`figure_13_2.py`: None found (code only; the plot it writes is not in the repository listing).

## Go deeper lines

One line per paper, in terms the course has taught.

- Sutton and Barto, §13.4 (printed pp. 329–331): eq. 13.10, the zero line under it, and the boxed
  algorithm are the textbook statement derived here, and Figure 13.2 runs it on the same corridor
  at a 16-times larger policy step.
- Williams 1992, Appendix A, Lemma 1 (pp. 249–250), and §8.3 (pp. 245–246): Lemma 1 is the original
  proof that the baseline term vanishes, and §8.3 reports that the baseline changes how runs end
  and that the variance-minimizing baseline is not the mean reward. (The published lesson's Go
  deeper row already points to §4 and §5.)
- Greensmith, Bartlett and Baxter 2004, §3.5 (eq. 7) and §5.3 (Theorem 13, Example 1, Corollary
  17): the baseline as a control variate, the variance-minimizing baseline that weights returns by
  the squared score, and when the average value comes close to it.
- Chung, Thomas, Machado and Le Roux 2021, §2.1 and §3.1: two baselines with the same variance send
  a policy to different places, so variance does not settle the choice of baseline.
- Weaver and Tao 2001, Theorem 1 and §3.1 (p. 540): optional; a reward baseline in an
  average-reward estimator, where the best constant tends to the average reward.

## Discarded

```text
https://is.mpg.de/fileadmin/user_upload/files/publications/Neural-Netw-2008-21-682_4867%5B0%5D.pdf: Peters and Schaal 2008; returned a bot-detection page to curl and WebFetch, so the passage could not be checked.
http://incompleteideas.net/book/the-book-2nd.html: the book's landing page; returned 503 through this session's proxy on every attempt. The PDF itself is recorded instead.
```
