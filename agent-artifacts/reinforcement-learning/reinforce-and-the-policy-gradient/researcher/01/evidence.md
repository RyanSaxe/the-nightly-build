# Evidence: reinforce-and-the-policy-gradient (researcher 01)

The sources support every element of the commission's case and its one idea,
with three corrections the writer needs before drafting. Sutton and Barto's
Example 13.1 gives the dynamics, the features, the −1 reward and "about 0.59"
and "about −11.6" exactly as the commission says; the exact optimum is
p = 2 − √2 ≈ 0.5858 with value −(6 + 4√2) ≈ −11.66, which the book leaves as
Exercise 13.1 and the authors' own figure code states. First correction: the
uniform policy that the book's default θ = 0 produces already scores −12.0,
within 0.35 of the optimum, so a run that starts from θ = 0 shows almost no
learning; the authors' code for Figure 13.1 starts from p(right) = 0.05
(value −82.1), a start the book's text never states. Second: the expectation of
the commission's estimator Σ_t G_t ∇ln π(A_t|S_t,θ) equals ∇J exactly when
γ = 1; the book's "∝" comes from normalizing visit counts into the on-policy distribution,
and its proportionality constant is the expected episode length, which in this
corridor equals −J. Third: Williams (1992) named REINFORCE as a class of updates
that already includes a baseline, and his episodic version multiplies one
end-of-episode reward by the summed eligibilities; the per-step G_t form is the
later textbook presentation. Sutton, McAllester, Singh and Mansour (2000) proved
the policy gradient theorem for the start-state case, but by their own account
and Sutton and Barto's, Marbach and Tsitsiklis obtained it first for average
reward. Current versions are gymnasium 1.4.0, numpy 2.5.5 and torch 2.15.0;
torch is not needed, because the softmax-linear score has a one-line closed
form. The record is thin only where the book is silent: it does not derive the
discounted case (Exercise 13.2), and it does not state Figure 13.1's initial
policy.

## Sources

### 1. Sutton and Barto, *Reinforcement Learning: An Introduction*, 2nd ed. (free PDF, 2020 printing)

```text
URL:         http://incompleteideas.net/book/RLbook2020.pdf
             (book page: http://incompleteideas.net/book/the-book-2nd.html, which links it as "Full Pdf")
             Page anchors work as http://incompleteideas.net/book/RLbook2020.pdf#page=N, with N the PDF
             page below. The site answers over http; https from this environment reset the connection
             or presented a self-signed certificate, so record the http address.
Kind:        primary. The authors own the example, the derivation and the algorithm statement as
             they present them. For the history of who proved what first, it is the authors'
             account of others' work (see entries 4 and 5).
Establishes: firsthand: Example 13.1, the softmax parameterization, the episodic policy gradient
             theorem and its proof, the REINFORCE derivation and pseudocode, Figure 13.1.
             Repeats: priority claims about Williams, Marbach and Tsitsiklis, Thomas (2014).
Locators:    PDF page = printed page + 22 throughout this chapter. PDF 548 pages, created 2022-04-26.
```

Paraphrase, by the brief's items (PDF page first, printed page in parentheses):

**Example 13.1, short corridor with switched actions. PDF p. 345 (printed p. 323).**
Reward is −1 per step. Three non-terminal states, two actions, right and left.
In the first and third states the actions have their usual effect, and left in
the first state causes no movement. In the second state they are reversed: right
moves left and left moves right. All states look identical under the function
approximation: x(s, right) = [1, 0]ᵀ and x(s, left) = [0, 1]ᵀ for all s. An
action-value method with ε-greedy selection "is forced to choose between just
two policies": right with probability 1 − ε/2 on every step, or left with that
probability. With ε = 0.1 these achieve, at the start state, "less than −44 and
−82, respectively". "The best probability is about 0.59, which achieves a value
of about −11.6." The graph plots J(θ) = v_πθ(S) against the probability of the
right action from 0 to 1, marks ε-greedy left, ε-greedy right and the optimal
stochastic policy, labels the y-axis top tick −11.6, and insets the corridor
with S at the left end and G at the right. Exercise 13.1 (PDF p. 346, printed
p. 324) asks for "an exact symbolic expression for the optimal probability"; the
book does not print the answer.

```text
Quote:       "The best probability is about 0.59, which achieves a value of about −11.6."
             (The commission and headline may lean on these exact words.)
```

**§13.1, softmax in action preferences and why a stochastic policy can be optimal. PDF pp. 344–345 (printed pp. 322–323).**
Policy gradient methods need π(a|s,θ) differentiable in θ; "to ensure
exploration we generally require that the policy never becomes deterministic".
Eq. (13.2): π(a|s,θ) = e^{h(s,a,θ)} / Σ_b e^{h(s,b,θ)}, which the book names
"soft-max in action preferences". Eq. (13.3): linear preferences
h(s,a,θ) = θᵀx(s,a). First advantage: the policy can approach a deterministic
one, whereas ε-greedy always keeps probability ε of a random action; a softmax
over action values cannot approach determinism, because action-value estimates
converge to true values that differ by finite amounts, unless a temperature is
lowered on a schedule that is hard to choose (p. 322–323). Second advantage:
selection with arbitrary probabilities. "In problems with significant function
approximation, the best approximate policy may be stochastic"; poker bluffing is
the book's example. "Action-value methods have no natural way of finding
stochastic optimal policies, whereas policy approximating methods can, as shown
in Example 13.1" (p. 323).

**§13.2, the policy gradient theorem, episodic case. PDF pp. 346–348 (printed pp. 324–326); on-policy distribution box PDF p. 221 (printed p. 199).**
Episodic performance is J(θ) = v_πθ(s0), eq. (13.4), with a fixed start state
s0. "From here on in our discussion we will assume no discounting (γ = 1) for
the episodic case, although for completeness we do include the possibility of
discounting in the boxed algorithms" (p. 324). The difficulty the theorem
removes: performance depends on the state distribution, the policy parameter
changes it, and that effect "is a function of the environment and is typically
unknown" (pp. 324, 326). Proof box (p. 325): expand ∇v_π(s) with the product
rule, substitute the Bellman equation for q_π, unroll repeatedly to get
Σ_x Σ_k Pr(s→x, k, π) Σ_a ∇π(a|x) q_π(x,a), then use η(s) and normalize to μ.
The statement, eq. (13.5), p. 326: ∇J(θ) ∝ Σ_s μ(s) Σ_a q_π(s,a) ∇π(a|s,θ).
"In the episodic case, the constant of proportionality is the average length of
an episode, and in the continuing case it is 1." μ is "the on-policy
distribution under π (see page 199)". The p. 199 box defines η(s), the expected
number of time steps spent in s per episode, by eq. (9.2)
η(s) = h(s) + Σ_s̄ η(s̄) Σ_a π(a|s̄) p(s|s̄,a), and μ(s) = η(s) / Σ_s' η(s'),
eq. (9.3). With discounting, γ "should be treated as a form of termination",
by including a factor γ in the second term of (9.2).

**§13.3, REINFORCE, including where γ^t enters. PDF pp. 348–351 (printed pp. 326–329).**
Eq. (13.6): ∇J(θ) ∝ E_π[Σ_a q_π(S_t,a) ∇π(a|S_t,θ)], because states under π
occur in the μ proportions (p. 326). Multiply and divide by π(a|S_t,θ), replace
a by the sample A_t, then use E_π[G_t|S_t,A_t] = q_π(S_t,A_t) to reach
∇J(θ) ∝ E_π[G_t ∇π(A_t|S_t,θ)/π(A_t|S_t,θ)] (p. 327). Eq. (13.8), the
REINFORCE update: θ_{t+1} = θ_t + α G_t ∇π(A_t|S_t,θ_t)/π(A_t|S_t,θ_t). The
book reads the two factors: move "proportional to the return", and "inversely
proportional to the action probability", since otherwise frequently selected
actions win because they are updated more often (p. 327). REINFORCE is Monte
Carlo, "well defined only for the episodic case with all updates made in
retrospect after the episode is completed" (p. 327). The identity
∇ln x = ∇x / x turns the fraction into ∇ln π, which the book calls the
eligibility vector, "the only place that the policy parameterization appears in
the algorithm" (pp. 327–328). The boxed pseudocode (p. 328) generates an
episode, then for t = 0 … T−1 sets G ← Σ_{k=t+1}^{T} γ^{k−t−1} R_k and
θ ← θ + α γ^t G ∇ln π(A_t|S_t,θ). The γ^t factor appears because the text
treats γ = 1 while the boxed algorithms give the discounted case; Exercise 13.2
(p. 328) asks the reader to generalize the p. 199 box, the theorem and its proof
so that (13.8) gains the γ^t factor. The book does not do that derivation in the
text. Figure 13.1 (p. 328): REINFORCE on the corridor, total reward per episode
averaged over 100 runs, 1000 episodes, α = 2^−12, 2^−13, 2^−14, with a dashed
line labelled v*(s0); caption: "With a good step size, the total reward per
episode approaches the optimal value of the start state." Convergence (p. 329):
the expected update over an episode is in the direction of the gradient, which
assures improvement for small α and convergence to a local optimum under
standard stochastic-approximation conditions for decreasing α; "as a Monte
Carlo method REINFORCE may be of high variance and thus produce slow learning."
Exercise 13.3, eq. (13.9), p. 329: for softmax with linear preferences,
∇ln π(a|s,θ) = x(s,a) − Σ_b π(b|s,θ) x(s,b).

**Bibliographical and historical remarks, chapter 13. PDF pp. 359–360 (printed pp. 337–338).**
The chapter's presentation "is based primarily on" Sutton, McAllester, Singh and
Mansour (2000), "who introduced the term 'policy gradient methods.'" One of the
earliest related works is Aleksandrov, Sysoyev and Shemeneva (1968). "Thomas
(2014) first realized that the factor of γ^t, as specified in the boxed
algorithms of this chapter, was needed in the case of discounted episodic
problems." §13.1: "Example 13.1 and the results with it in this chapter were
developed with Eric Graves." §13.2: the theorem "was first obtained by Marbach
and Tsitsiklis (1998, 2001) and then independently by Sutton et al. (2000)."
§13.3: "REINFORCE is due to Williams (1987, 1992)." §13.4: "The baseline was
introduced in Williams's (1987, 1992) original work."

Chapter summary (PDF p. 359, printed p. 337): the theorem "gives an exact
formula for how performance is affected by the policy parameter that does not
involve derivatives of the state distribution."

License, stated on the copyright page (PDF p. 4): Creative Commons
Attribution-NonCommercial-NoDerivs 2.0 Generic.

### 2. Book errata page

```text
URL:         http://incompleteideas.net/book/errata.html
Kind:        primary; the authors' own corrections to their text.
Establishes: that no erratum for the 2020 printing touches Example 13.1, §13.1–13.3 or the
             bibliographic remarks cited above. The only chapter 13 entries for the 2020
             printing are typos on printed pp. 335–336 ("actions spaces", "gaussian").
Paraphrase:  Earlier errata for the 2018 first printing (p. 327 equality should be
             proportional-to; p. 321 d → d'; p. 329 ℝ^m → ℝ^d) are already corrected in the
             2020 PDF used here: printed p. 327 shows ∝.
Locators:    "Errata for the second printing (2020)" section; "Errata for the first printing
             (2018)" section; "Notes" section gives the page = printed + 22 rule for PDF links.
```

### 3. The authors' code for Example 13.1 and Figure 13.1

```text
URL:         http://incompleteideas.net/book/code/code2nd.html (the book's code page, "Chapter 13:
             Policy Gradient Methods (this Python code is available at github)")
             https://github.com/gravesec/chapter_13_figures (files example_13_1.py, figure_13_1.py;
             the code page's direct file links, figure_13_1.py-remove and example_13_1.py-remove,
             are byte-identical to the GitHub copies)
Kind:        primary for the settings behind the book's Figure 13.1 and the exact optimum it
             plots. The book's own code page links it as the chapter's code.
Establishes: firsthand: the closed-form value of the start state, the exact optimal probability,
             Figure 13.1's initial policy, episode cap, runs, episodes and seed.
Paraphrase:  example_13_1.py: v_s(pi) = (4 − 2·pi)/(pi·pi − pi), the start-state value as a
             function of the right probability; pi_opt = 2 − sqrt(2); ε-greedy points at
             p = 0.05 and 0.95.
             figure_13_1.py: theta initialized to log([19, 1]), commented "5% chance of taking
             action 'right'"; --max_timesteps default 1000 per episode; 100 runs; 1000 episodes;
             α defaults 2^−12, 2^−13, 2^−14; random seed 2565; returns accumulated with γ = 1;
             θ updated step by step through the finished episode with the return-to-go, the
             eligibility vector evaluated at the already-updated θ (as in the book's box).
             The code assigns features as left = [1, 0], right = [0, 1], the reverse of the
             book's text; the relabeling is symmetric and changes nothing.
Locators:    example_13_1.py, function v_s and line pi_opt; figure_13_1.py, ReinforceAgent.__init__
             (theta), ReinforceAgent.x (features), argparse defaults in __main__.
```

### 4. Williams (1992), "Simple statistical gradient-following algorithms for connectionist reinforcement learning"

```text
URL:         https://doi.org/10.1007/BF00992696
             (resolves to https://link.springer.com/article/10.1007/BF00992696; Springer marks it
             "Open Access: N" but served the full PDF without a login on 2026-12-06)
Kind:        primary; Williams introduced and named the algorithm class.
             Author as printed: Ronald J. Williams, College of Computer Science, Northeastern
             University. Machine Learning 8(3), 229–256, May 1992, Kluwer.
Establishes: firsthand: the name and its expansion, the update form with a baseline, the theorem
             that the expected update follows the gradient, the episodic extension, Gaussian units.
Paraphrase:  The paper presents "a general class of associative reinforcement learning algorithms
             for connectionist networks containing stochastic units", called REINFORCE algorithms,
             shown to adjust weights along the gradient of expected reinforcement "in both
             immediate-reinforcement tasks and certain limited forms of delayed-reinforcement
             tasks" (abstract). Its performance measure is E{r|W}, expected reinforcement given the
             weights (§3, p. 233). §4 (pp. 233–234) defines the update Δw_ij = α_ij (r − b_ij) e_ij,
             where b_ij is a "reinforcement baseline" and e_ij = ∂ln g_i/∂w_ij is the
             "characteristic eligibility"; any algorithm of this form is a REINFORCE algorithm.
             Theorem 1 (p. 234): the expected update has nonnegative inner product with
             ∇_W E{r|W}, and with a common rate α, E{ΔW|W} = α ∇_W E{r|W}; equivalently
             (r − b_ij) ∂ln g_i/∂w_ij is an unbiased estimate of ∂E{r|W}/∂w_ij.
             §5, episodic REINFORCE (pp. 236–237): episodes of k steps with a single reinforcement
             r at the end; Δw_ij = α_ij (r − b_ij) Σ_{t=1}^{k} e_ij(t), eq. (11); Theorem 2 gives
             the same gradient property. For reward at every step, Williams says one can replace
             r by the summed rewards, and that when r is causal "there is a potentially better way
             to perform the necessary credit assignment", treating the interval as k overlapping
             episodic problems; "We omit further discussion of the details of this approach."
             §6 (p. 237 on) applies the framework to Gaussian units with learned mean and standard
             deviation. §8 (p. 244): "REINFORCE is generally very slow even when it succeeds.
             Episodic REINFORCE has been found to be especially slow", since it spreads credit
             "uniformly over all past times."
Locators:    abstract p. 229; §3 p. 233; §4 pp. 233–234 (acronym and Theorem 1 on p. 234);
             §5 pp. 236–237 (eq. 11 and Theorem 2 on p. 237); §6 from p. 237; §8.1 pp. 243–244;
             Appendix A p. 248 (proofs). Journal page = PDF page + 228.
Quote:       "The name is an acronym for 'REward Increment = Nonnegative Factor x Offset
             Reinforcement x Characteristic Eligibility,' which describes the form of the
             algorithm." (p. 234; the exact expansion is the evidence for the name.)
```

### 5. Sutton, McAllester, Singh and Mansour (2000), "Policy gradient methods for reinforcement learning with function approximation"

```text
URL:         https://proceedings.neurips.cc/paper_files/paper/1999/hash/464d828b85b0bed98e80ade0a5c43b0f-Abstract.html
             (PDF: https://proceedings.neurips.cc/paper_files/paper/1999/file/464d828b85b0bed98e80ade0a5c43b0f-Paper.pdf)
Kind:        primary for what the paper proves. Authors as printed: Richard S. Sutton, David
             McAllester, Satinder Singh, Yishay Mansour, AT&T Labs – Research, Florham Park, NJ.
             Advances in Neural Information Processing Systems 12 (NIPS 1999), pp. 1057–1063.
Establishes: firsthand: Theorems 1–3 and the paper's own statement of priority.
Paraphrase:  Theorem 1 (Policy Gradient), p. 1059: for any MDP, in the average-reward or
             start-state formulation, ∂ρ/∂θ = Σ_s d^π(s) Σ_a ∂π(s,a)/∂θ Q^π(s,a), eq. (2). In the
             start-state formulation ρ(π) = E{Σ_t γ^{t−1} r_t | s0, π} and
             d^π(s) = Σ_t γ^t Pr{s_t = s | s0, π}, "a discounted weighting of states" (unnormalized,
             so eq. (2) is an equality). The key point the authors draw: the expression has no
             ∂d^π/∂θ term, so "the effect of policy changes on the distribution of states does not
             appear", which makes sampling convenient. Using actual returns R_t in place of Q^π
             gives "Williams's episodic REINFORCE algorithm", Δθ_t ∝ ∂π(s_t,a_t)/∂θ · R_t /
             π(s_t,a_t), with the 1/π correcting "for the oversampling of actions preferred by π";
             the update as written carries no γ^t factor.
             Theorem 2 (Policy Gradient with Function Approximation), p. 1060: if f_w is a local
             optimum of the squared error to Q^π and satisfies the compatibility condition
             ∂f_w/∂w = ∂π/∂θ · 1/π, then the gradient is exact with f_w in place of Q^π, eq. (5).
             §3, p. 1061: for a Gibbs (softmax) policy linear in features φ_sa, compatibility
             forces f_w = wᵀ[φ_sa − Σ_b π(s,b) φ_sb], best read as an advantage approximation; an
             arbitrary function of state can be added, analogous to reinforcement baselines.
             Theorem 3 (Policy Iteration with Function Approximation), p. 1061: with compatible
             approximators, bounded second derivatives of π, bounded rewards and step sizes with
             α_k → 0, Σα_k = ∞, the sequence of policies satisfies lim ∂ρ(π_k)/∂θ = 0. Abstract:
             "we prove for the first time that a version of policy iteration with arbitrary
             differentiable function approximation is convergent to a locally optimal policy."
             Priority, p. 1059: "This way of expressing the gradient was first discussed for the
             average-reward formulation by Marbach and Tsitsiklis (1998) ... We extend their results
             to the start-state formulation and provide simpler and more direct proofs. Williams's
             (1988, 1992) theory of REINFORCE algorithms can also be viewed as implying (2)."
             p. 1058: REINFORCE "learns much more slowly than RL methods using value functions".
Locators:    abstract p. 1057; introduction p. 1058; §1 and Theorem 1 p. 1059; Theorem 2 p. 1060;
             §3 pp. 1060–1061; Theorem 3 p. 1061; Appendix (proof of Theorem 1, both formulations)
             pp. 1062–1063. Journal page = PDF page + 1056.
```

### 6. Nota and Thomas, "Is the Policy Gradient a Gradient?" (AAMAS 2020; arXiv v3, 16 Oct 2026)

```text
URL:         https://arxiv.org/abs/1906.07073
Kind:        primary for its theorem. Authors as printed: Chris Nota and Philip S. Thomas, College of
             Information and Computer Sciences, University of Massachusetts Amherst. Version read:
             v3, with a revision note: "corrections and clarifications to the mathematical
             statements, Figure 1, and discussion of prior work. The main result and the original
             counterexamples are retained."
Establishes: firsthand: dropping the outer γ^t gives an update that need not be the gradient of any
             function; at γ = 1 the two coincide.
Paraphrase:  §3 (p. 2): the discounted policy gradient is ∇J_γ(θ) = E[Σ_t γ^t ψ(S_t,A_t) Q_γ(S_t,A_t) | θ];
             omitting the outer γ^t gives the "episode-summed" update ∇J?(θ). Theorem 4.4 (p. 3):
             for every γ ∈ [0,1) there is a finite episodic MDP and a smooth policy
             parameterization for which that update field "is not a gradient, even locally". The
             same page: "At γ = 1, the update field F_1 coincides with the true undiscounted
             policy gradient." The abstract adds a counterexample where exact expected updates
             drive the policy toward a globally pessimal deterministic limit, and a survey finding
             misstatements in highly cited papers.
Locators:    abstract; §3 p. 2; §4, Theorem 4.4 and the γ = 1 remark, p. 3.
```

### 7. PyPI release metadata for gymnasium, numpy and torch

```text
URL:         https://pypi.org/project/gymnasium/1.4.0/
             https://pypi.org/project/numpy/2.5.5/
             https://pypi.org/project/torch/2.15.0/
             (read through the JSON API at https://pypi.org/pypi/<name>/json on 2026-12-06)
Kind:        primary; the package index is the publisher of record for released versions.
Establishes: the latest release of each as of 2026-12-06, its upload date, its Python floor.
Paraphrase:  gymnasium 1.4.0, uploaded 2026-10-05, requires Python >=3.10, depends on numpy>=1.22.0,
             cloudpickle, typing-extensions, farama-notifications. Previous: 1.3.0 (2026-04-22).
             numpy 2.5.5, uploaded 2026-11-15, requires Python >=3.12. Previous: 2.5.4 (2026-10-10).
             torch 2.15.0, uploaded 2026-10-28, requires Python >=3.11; on Linux it pulls
             cuda-toolkit 13.2.2, nvidia-cudnn-cu13 and related wheels. Previous: 2.14.1 (2026-09-30).
             No release in the last six of any of the three is yanked.
Locators:    each project's release page; "Requires: Python" in the sidebar; file list sizes.
```

### 8. Gymnasium 1.4.0 release notes and checker source

```text
URL:         https://github.com/Farama-Foundation/Gymnasium/releases/tag/v1.4.0
             https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/utils/env_checker.py
             (check_returned_data_not_reused, line 273)
             https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/utils/passive_env_checker.py
             (data_shares_objects, line 179; env_data_reuse_passive_checker, line 221)
Kind:        primary; the Farama Foundation's own release notes and code.
Establishes: one 1.4.0 checker change that bears on a hand-written corridor environment.
Paraphrase:  New in 1.4.0: check_env and the passive checker run by make verify that reset and
             step return observation and info objects that share no memory across calls. check_env
             asserts (fails); the passive checker only warns. The comparison is by identity:
             numpy arrays are compared with np.shares_memory, dicts by identity and contents, and
             immutable values such as a Python int are ignored. The docstring: an array or dict
             "that an environment intends to be constant must also be copied into each
             observation or info". No change to reset/step signatures, TimeLimit or register is
             listed.
Locators:    release notes, "New Features", env checker bullet; env_checker.py lines 273–307;
             passive_env_checker.py lines 179–247.
```

Researcher check of the checker (throwaway script, gymnasium 1.4.0, numpy 2.5.5,
`uv run`): a corridor with Discrete(1) observations returning the int 0 passed
check_env; one returning a fresh np.zeros(1) each call passed; one returning the
same stored array and the same stored info dict failed with "The observations
returned by `env.reset() (call 1)` and `env.step() (call 2)` share an object".

## Contradictions

**The uniform policy is already near-optimal, and the book's figure does not start there.**
The commission frames the case as deterministic and ε-greedy policies doing badly
against a stochastic optimum. That holds, but the book's default initialization
"θ ∈ ℝ^{d'} (e.g., to 0)" (box, PDF p. 350) gives p(right) = 0.5, whose value is
−12.0, within 0.35 of −11.66. Every p from 0.5 to 2/3 scores −12.0 or better
(J(p) = −12 exactly at p = 1/2 and p = 2/3). A REINFORCE run from θ = 0 starts at the plateau and shows little. Figure
13.1's curves start near −90 because the authors' code initializes θ = log[19, 1],
p(right) = 0.05, value −82.1 (entry 3); the book's text does not say so. The
curve is also flat around the optimum, so a run can reach near-optimal return
while p stays well below 0.59 (see the researcher check in Numbers).

**"Any ε-greedy policy does badly" holds only for the small, fixed ε the book uses.**
The book's claim is for a given ε; at ε = 0.1 the two available policies score
−44.2 and −82.1. An ε-greedy policy that is greedy on right with
ε = 2(√2 − 1) ≈ 0.83 selects right with probability 1 − ε/2 = 2 − √2, the exact
optimum. Nothing in an action-value method would choose that ε, and this assumes
the course's ε-greedy draws the random action uniformly from both actions, as the
book's 1 − ε/2 does. The commission's sentence is safe if it says "with a small
ε" or "with ε chosen in advance".

**Deterministic policies never finish an episode.**
The commission says any deterministic policy "does badly". Always-right loops
between the first two states (right in the second state moves back to the
first), and always-left stays in the first state; neither reaches G, so the value
is −∞, and the book's curve falls off the bottom of its axis at p = 0 and p = 1.
A Gymnasium version needs truncation for such policies. The authors' code caps
episodes at 1000 steps (entry 3).

**Equality versus proportionality.**
The commission writes ∇J(θ) = E[Σ_t G_t ∇ln π(A_t|S_t,θ)]. With γ = 1 this is an
exact equality: η(s) counts expected visits per episode, so
Σ_s η(s) Σ_a ∇π q = E[Σ_t Σ_a ∇π(a|S_t) q(S_t,a)]. The book writes "∝" in
(13.5)–(13.6) and on p. 327 because it averages over a single time step drawn
from μ = η/Ση; the constant is the average episode length (p. 326). In this
corridor the expected episode length equals −J (reward −1 per step), so the
constant is 12 at p = 0.5 and 82.1 at p = 0.05. Sutton et al. (2000) state the
start-state theorem as an equality with an unnormalized d^π (entry 5). A
researcher check confirmed the equality numerically (Numbers).

**The book's "−11.6" truncates.**
The exact optimum is −(6 + 4√2) = −11.657, which rounds to −11.7 at one decimal.
The book prints "about −11.6" and labels its axis −11.6; the authors' example code
adds a tick at −11. Quote the book's words as the book's, and give −11.66 or the
closed form for the lesson's own number.

**The figures' "v*(s0)" is the best value within the feature-limited policy class, not the MDP's optimal value.**
Figures 13.1 and 13.2 draw a dashed line labelled v*(s0) at about −11.6. An agent
that could tell the states apart would go right, left (which moves right), right,
and finish in 3 steps with value −3. If the course defined v* as the optimal value
over all policies, the book's label conflicts with that definition.

**Williams's REINFORCE is not the per-step G_t update, and it includes a baseline.**
The commission ties REINFORCE to Σ_t G_t ∇ln π. Williams defined REINFORCE as any
update α(r − b)e with a reinforcement baseline b (p. 234); the acronym's "Offset
Reinforcement" is r − b. His episodic version multiplies one end-of-episode
reward by the summed eligibilities over a fixed k-step episode (eq. 11, p. 237)
and only sketches the causal, reward-to-go refinement before omitting it.
Sutton et al. (2000) call the R_t-weighted update "Williams's episodic REINFORCE
algorithm" (p. 1059); Sutton and Barto call the baseline-free G_t update "the
classical REINFORCE algorithm (Willams, 1992)" [sic] and treat the baseline in
§13.4. A lesson that "does not teach baselines" can say REINFORCE with b = 0 and
attribute the G_t form to the textbook presentation.

**Credit for the theorem is shared.**
Sutton and Barto (PDF p. 360) and Sutton et al. themselves (p. 1059) say Marbach
and Tsitsiklis obtained the gradient expression first, for average reward;
Sutton et al. extended it to the start-state formulation and gave simpler proofs.
Sutton et al. (2000) did introduce the term "policy gradient methods" (S&B p. 338)
and proved Theorems 2 and 3. The log-derivative estimator itself predates all
three; S&B name Aleksandrov, Sysoyev and Shemeneva (1968) as one of the earliest
related works but do not describe it, and this record did not open it.

**Where γ^t belongs.**
If the lesson states a discounted version, the factor γ^t multiplies each step's
term: S&B's box (PDF p. 350), Thomas (2014) as credited on PDF p. 360, and Nota
and Thomas's §3 formula. Sutton et al. (2000) write the REINFORCE update without
γ^t (p. 1059). Nota and Thomas prove that update need not be the gradient of any
function for γ < 1, and that it coincides with the true gradient at γ = 1. The
corridor uses γ = 1, so the lesson's derivation and gradient check do not hit this.

**The book's pseudocode updates θ inside the episode.**
The boxed algorithm and the authors' code change θ after each step of a finished
episode, so later steps' eligibility vectors are evaluated at an already-moved θ.
The per-episode sum Σ_t G_t ∇ln π(A_t|S_t,θ) at a fixed θ is the unbiased
estimate; for a gradient check, compute it at fixed θ and average.

**A secondary source misstates the example.**
The rlforge documentation says the book's text gives reward "1 per step"; that is
a text-extraction artifact (pdftotext drops the minus sign on PDF p. 345; the
rendered page shows −1). The same page lists middle-state dynamics that are not
reversed. Implement from the rendered page.

## Numbers

Closed form used below (derived from Example 13.1's dynamics with γ = 1; matches
the authors' `v_s` in entry 3 and a linear solve of the Bellman equations): with
p the probability of right in every state,
v1 = v2 − 1/p, v3 = −1 + (1 − p)v2, v2 = (p − 3)/(p(1 − p)), and
J(p) = v1 = −2(2 − p)/(p(1 − p)). With θ = [θ_R, θ_L] and the book's features,
p = σ(θ_R − θ_L) and ∇_θ J = [g, −g] with g = 2(p² − 4p + 2)/(p(1 − p)).
Score vectors: ∇ln π(right) = [1 − p, −(1 − p)], ∇ln π(left) = [−p, p].

```text
Figure: optimal probability of right ≈ 0.59 ("about 0.59")
Owner:  Sutton & Barto, Example 13.1, PDF p. 345
Scope:  feature-limited policy class, start state, γ = 1

Figure: optimal probability of right = 2 − √2 = 0.5858
Owner:  authors' example_13_1.py (pi_opt); derivable as Exercise 13.1 (PDF p. 346)
Scope:  same

Figure: optimal value ≈ −11.6 ("about −11.6"); exact −(6 + 4√2) = −11.657
Owner:  Sutton & Barto, Example 13.1, PDF p. 345 (approximate); closed form above (exact)
Scope:  value of start state, return per episode, γ = 1

Figure: ε-greedy (ε = 0.1) values "less than −44 and −82"; exact −44.21 (right, p = 0.95) and −82.11 (left, p = 0.05)
Owner:  Sutton & Barto, Example 13.1, PDF p. 345; exact from closed form
Scope:  start state, γ = 1

Figure: uniform policy (θ = 0, p = 0.5) value −12.00
Owner:  closed form above; θ = 0 default from S&B box, PDF p. 350
Scope:  start state

Figure: ε for which ε-greedy-right equals the optimum: 2(√2 − 1) = 0.828
Owner:  closed form above
Scope:  ε-greedy with the random action drawn from both actions

Figure: value of the optimal policy with distinguishable states: −3
Owner:  Example 13.1 dynamics (right, left, right)
Scope:  not representable with the book's features

Figure: proportionality constant in (13.5) = average episode length = −J(p): 12.0 at p = 0.5; 82.1 at p = 0.05; 11.66 at p*
Owner:  S&B §13.2, PDF p. 348 (the constant); closed form (the values)
Scope:  episodic, γ = 1, reward −1 per step

Figure: expected visits per episode η = [6, 4, 2] at p = 0.5; [5.83, 4.12, 1.71] at p*; [41.05, 21.05, 20.0] at p = 0.05
Owner:  S&B eq. (9.2), PDF p. 221, solved for this corridor
Scope:  states 1–3 in order from the start

Figure: exact gradient g = 75.89 at p = 0.05; 2.00 at p = 0.5; 0 at p*
Owner:  closed form above
Scope:  ∇_θ J = [g, −g]

Figure: Figure 13.1 settings: θ0 = log[19, 1] (p = 0.05); cap 1000 steps; 100 runs; 1000 episodes; α ∈ {2^−12, 2^−13, 2^−14}; seed 2565
Owner:  authors' figure_13_1.py (entry 3); α values and 100 runs also on S&B PDF p. 350
Scope:  the book's figure only

Figure: Figure 13.2 settings: REINFORCE with baseline α_θ = 2^−9, α_w = 2^−6; plain REINFORCE α = 2^−13
Owner:  S&B Figure 13.2, PDF p. 352
Scope:  out of this lesson's scope (baselines); recorded for the pointer only

Figure: gymnasium 1.4.0 (2026-10-05, Python >=3.10); numpy 2.5.5 (2026-11-15, Python >=3.12); torch 2.15.0 (2026-10-28, Python >=3.11)
Owner:  PyPI (entry 7)
Scope:  latest releases as of 2026-12-06; a script pinning numpy 2.5.x needs requires-python >=3.12

Figure: wheel sizes, CPython 3.12: torch 2.15.0 539.2 MB (manylinux x86_64), 138.6 MB (macOS arm64); nvidia-cudnn-cu13 9.26.0.51 519 MB (Linux x86_64, pulled by torch); numpy 2.5.5 15.7 MB (manylinux x86_64)
Owner:  PyPI file listings (entry 7)
Scope:  download cost of `uv run` on a fresh machine
```

J(p) series for a chart (closed form; p = probability of right):

```text
p     0.05    0.10    0.15    0.20    0.25    0.30    0.35    0.40    0.45    0.50
J   −82.11  −42.22  −29.02  −22.50  −18.67  −16.19  −14.51  −13.33  −12.53  −12.00
p     0.55    0.60    0.65    0.70    0.75    0.80    0.85    0.90    0.95
J   −11.72  −11.67  −11.87  −12.38  −13.33  −15.00  −18.04  −24.44  −44.21
```

Researcher checks (throwaway code, not sources; the writer's own runs supersede them):

- Unbiasedness of the sum-form estimate at fixed θ, 200,000 episodes each, γ = 1:
  at p = 0.05 the mean estimate was 75.52 (standard error 0.52) against the exact
  75.89; at p = 0.5 it was 2.056 (standard error 0.061) against 2.00. Per-episode
  standard deviation of each component: 233 at p = 0.05 and 27 at p = 0.5, so a
  single episode's estimate is mostly noise. A gradient check at p = 0.5 needs on
  the order of 10^5 episodes for a few percent precision; at p = 0.05 the ratio of
  gradient to noise is about four times better.
- Figure 13.1's settings reproduced in plain Python (θ0 for p = 0.05, step-by-step
  updates, 1000-step cap), 100 runs per seed: at α = 2^−13 the final p had median
  0.48 across runs (range 0.40–0.57) and last-100-episode mean return −12.3 to −12.4
  over two seeds; at α = 2^−14, median p 0.34 and −15.0. At α = 2^−12, over five
  seeds, 1 to 6 of 100 runs ended with p below 0.2 or above 0.9 (the extremes
  reached p ≈ 0 and p ≈ 1), where episodes run into the 1000-step cap; the median run stayed at −11.6 to −12.1, and those few runs
  pull the 100-run mean to between −21.6 and −71.3. This is consistent with the
  book's α = 2^−12 curve levelling near −42, which the book does not explain.

## Limits

- The book states the optimum only approximately ("about 0.59", "about −11.6"); the exact 2 − √2 is in the authors' example code and in the derivation, not in the book's text.
- The book does not state Figure 13.1's initial policy or episode cap; both come only from the authors' code.
- The book does not derive the discounted episodic theorem or the γ^t factor in the text; it sets that as Exercise 13.2 and credits Thomas (2014), which this record did not open. Nota and Thomas (entry 6) and Sutton et al. (entry 5) give the discounted statement.
- Williams (1992) never writes the per-step return-to-go update; the G_t form cannot be cited to him as his formula, only as an instance of his class.
- Aleksandrov, Sysoyev and Shemeneva (1968) and Marbach and Tsitsiklis (1998, 2001) were not opened; the record holds their priority only as Sutton and Barto and Sutton et al. report it.
- Whether torch is needed is a judgment, not a sourced fact. The evidence for numpy: eq. (13.9) gives the score in closed form, J(θ) has a closed form for the exact gradient, and torch's Linux wheel is 539 MB plus CUDA wheels against numpy's 16 MB.
- The 1.4.0 checker behavior was verified on a minimal environment, not on the writer's environment.
- The researcher checks above are single-script results that the writer should rerun before any number from them reaches the page.
- What earlier lessons taught (for example how `epsilon-greedy-exploration` defines ε-greedy, or how the course defined v*) was not checked, per the brief.

## Source assets

```text
Asset: Example 13.1 graph, Sutton & Barto PDF p. 345 (printed p. 323): J(θ) = v_πθ(S) against
       probability of right, with ε-greedy left, ε-greedy right and the optimal stochastic policy
       marked, and the corridor inset (S, the switched middle state, G).
Shows: the whole case in one picture: two near-deterministic policies far down the curve and a
       flat optimum near 0.59, with the corridor drawn beside it.
Crop:  keep the axes and their labels, the −11.6 tick, all three marked points and the inset;
       omit the example's prose box above. The book is CC BY-NC-ND 2.0, so a crop must be verbatim
       and attributed. The closed form above lets the lesson redraw it as inline SVG instead,
       which the series direction prefers.

Asset: Figure 13.1, Sutton & Barto PDF p. 350 (printed p. 328): REINFORCE learning curves on the
       corridor for α = 2^−12, 2^−13, 2^−14, averaged over 100 runs, with the v*(s0) line.
Shows: step-size sensitivity, including the α = 2^−12 curve levelling near −42.
Crop:  keep the legend labels on each curve, the axis labels and the caption; the figure is someone
       else's runs, so it can only support a pointer, not stand in for the lesson's own result.

Asset: §13.2 proof box, Sutton & Barto PDF p. 347 (printed p. 325).
Shows: every step of the episodic proof with its justification in the margin.
Crop:  the whole box; better retyped as an annotated equation than captured.

Williams (1992): None found. The paper's content is equations and prose.
Sutton et al. (2000): None found. The paper has no figures.
Nota and Thomas: Figure 1 (p. 3) is a counterexample MDP for γ < 1; not needed for a γ = 1 lesson.
PyPI and Gymnasium sources: None found.
```

## Discarded

```text
https://rlforge.readthedocs.io/en/latest/environments/short_corridor.html: secondary; says the book's text gives reward "1 per step" (a pdftotext artifact) and lists middle-state transitions that are not reversed; superseded by the rendered book page.
http://incompleteideas.net/book/code/figure_13_1.py-remove (and example_13_1.py-remove): the same files as the GitHub repository in entry 3; recorded there by the repository address instead of this fetch route.
```
