# Evidence record: reinforcement-learning/one-step-actor-critic (researcher 01)

The sources settle everything the brief asked for on the algorithm and its origin. Sutton and Barto's
current text (the 2020 second printing, read from the authors' own PDF and checked by hash) gives the
boxed one-step actor–critic on p. 332. It also says, on p. 331, that the one-step return "introduces
bias", and that this bias "is not due to bootstrapping as such; the actor would be biased even if the
critic was learned by a Monte Carlo method". That sentence supports the commission's angle: the bias
comes from the critic's error, not from TD learning. Do not quote the 2018 first printing. Its §13.5
said the reverse ("only through bootstrapping do we introduce bias"), and the authors rewrote that
paragraph for the 2020 printing. Barto, Sutton and Anderson (1983), read in full, built a two-element
learner for pole balancing. The adaptive critic element (ACE) learned a prediction p(t) and sent the
action element (ASE) the internal reinforcement r̂(t) = r(t) + γp(t) − p(t−1). That is the TD error in a
one-step-shifted time index. The paper never uses the words "actor" or "actor–critic", and the book
lists Witten (1977) beside it among the earliest actor–critic methods, so "introduced" needs care.
The evidence is thinnest on the derivation the commission puts at the centre. No source I read states
the bias decomposition for the discounted episodic case. Bhatnagar et al. (2009) give the
average-reward analogue (Lemma 3 and Lemma 4). Sutton et al.'s (2000) compatible-function condition
covers an action-value or advantage approximator with features ∇ln π. It does not cover the
state-value critic in §13.5's box, and the course curriculum does not schedule it. The page's own
derivation and run will have to carry that claim. The commission's "only when v̂ = v_π" is also
stronger than the algebra supports (see Contradictions).

## Sources

```text
URL:         http://incompleteideas.net/book/RLbook2020.pdf
             (landing page http://incompleteideas.net/book/the-book-2nd.html; errata
             http://incompleteideas.net/book/errata.html)
Kind:        primary. Sutton and Barto wrote the algorithm, the update equations and the statements
             about bias. For the history of actor–critic (§1.7, chapter 13 remarks) it is primary but
             interested: two of the three 1983 authors are describing their own work.
Establishes: firsthand: the boxed One-step Actor–Critic (episodic) algorithm; equations
             (13.12)–(13.14); the statements that the one-step return introduces bias and that this
             bias is not due to bootstrapping as such; the γ^t factor and its attribution to Thomas
             (2014); the authors' own account that the 1983 paper is the actor–critic architecture.
             Merely repeats: Witten 1977's priority (I did not open Witten).
Paraphrase:  §13.5 (p. 331). REINFORCE with baseline evaluates only the first state of a transition, so
             its estimate is made before the action and cannot assess it. Actor–critic also evaluates the
             second state. The discounted estimate of that state plus the reward is the one-step return
             G_{t:t+1}, which assesses the action. The one-step return is often better than the actual
             return in variance and "computational congeniality", even though it introduces bias.
             n-step returns and eligibility traces (Chapters 7 and 12) modulate how much bias. A value
             function used this way is a critic. The bias in the gradient estimate is not due to
             bootstrapping as such: the actor would be biased even with a Monte Carlo-trained critic.
             One-step methods are "fully online and incremental, yet avoid the complexities of
             eligibility traces". The update replaces REINFORCE's full return with the one-step return:
               (13.12) θ_{t+1} ≐ θ_t + α (G_{t:t+1} − v̂(S_t,w)) ∇π(A_t|S_t,θ_t)/π(A_t|S_t,θ_t)
               (13.13)         = θ_t + α (R_{t+1} + γ v̂(S_{t+1},w) − v̂(S_t,w)) ∇π(A_t|S_t,θ_t)/π(A_t|S_t,θ_t)
               (13.14)         = θ_t + α δ_t ∇π(A_t|S_t,θ_t)/π(A_t|S_t,θ_t)
             The natural critic to pair with it is semi-gradient TD(0). "Note that it is now a fully
             online, incremental algorithm, with states, actions, and rewards processed as they occur
             and then never revisited."
             Box (p. 332), "One-step Actor–Critic (episodic), for estimating π_θ ≈ π_*", in its order:
               Input: a differentiable policy parameterization π(a|s,θ)
               Input: a differentiable state-value function parameterization v̂(s,w)
               Parameters: step sizes α^θ > 0, α^w > 0
               Initialize policy parameter θ ∈ R^{d'} and state-value weights w ∈ R^d (e.g., to 0)
               Loop forever (for each episode):
                 Initialize S (first state of episode)
                 I ← 1
                 Loop while S is not terminal (for each time step):
                   A ~ π(·|S,θ)
                   Take action A, observe S', R
                   δ ← R + γ v̂(S',w) − v̂(S,w)      (if S' is terminal, then v̂(S',w) ≐ 0)
                   w ← w + α^w δ ∇v̂(S,w)
                   θ ← θ + α^θ I δ ∇ln π(A|S,θ)
                   I ← γI
                   S ← S'
             Update order, read off the box: δ is computed once, from the current w. The critic is
             updated first. The actor is then updated with that same δ (it is not recomputed after the
             w step). I multiplies only the actor step. I is reset to 1 at each episode start and
             multiplied by γ after each step, so at step t of an episode I = γ^t. The box does not say
             "γ^t" in words. The REINFORCE box (p. 328) carries γ^t explicitly, and the text there gives
             the reason: the text treats γ = 1 while "in the boxed algorithms we are giving the
             algorithms for the general discounted case". With γ = 1, I stays 1.
             After the box (p. 332): the n-step and λ-return versions replace the one-step return in
             (13.12) with G_{t:t+n} or G^λ_t.
             §13.4 (p. 329): any baseline that does not vary with a leaves the gradient valid, because
             Σ_a b(s)∇π(a|s,θ) = 0; "the baseline leaves the expected value of the update unchanged".
             §13.8 Summary (p. 337): a state-value baseline "reduces REINFORCE's variance without
             introducing bias"; "The critic introduces bias into the actor's gradient estimates, but is
             often desirable for the same reason that bootstrapping TD methods are often superior to
             Monte Carlo methods (substantially reduced variance)."
             Bibliographical remarks (p. 338): "Thomas (2014) first realized that the factor of γ^t, as
             specified in the boxed algorithms of this chapter, was needed in the case of discounted
             episodic problems." Under 13.5–6: actor–critic methods "were among the earliest to be
             investigated in reinforcement learning (Witten, 1977; Barto, Sutton, and Anderson, 1983;
             Sutton, 1984)"; the algorithms "are based on the work of Degris, White, and Sutton (2012)";
             they are "sometimes referred to as advantage actor–critic ("A2C") methods".
             §1.7 (p. 21): by 1981 the authors "developed a method for using temporal-difference learning
             combined with trial-and-error learning, known as the actor–critic architecture, and applied
             this method to Michie and Chambers's pole-balancing problem (Barto, Sutton, and Anderson,
             1983)". Same page: Witten (1977) "appears to be the earliest publication of a
             temporal-difference learning rule", proposing tabular TD(0) "as part of an adaptive
             controller for solving MDPs". p. 18: "Our use of the term 'critic' is derived from Widrow,
             Gupta, and Maitra's paper" (1973).
             The book does not teach compatible function approximation anywhere: the word "compatible"
             does not occur in its text.
Locators:    printed p. 331 (§13.5 opening, eqs. 13.12–13.14) = PDF p. 353; p. 332 (box) = PDF p. 354;
             p. 328 (REINFORCE box, γ^t paragraph) = PDF p. 350; p. 329 (§13.4, eq. 13.10) = PDF p. 351;
             p. 330 (REINFORCE-with-baseline box, step sizes) = PDF p. 352; p. 337 (§13.8) = PDF p. 359;
             p. 338 (remarks) = PDF p. 360; p. 21 (§1.7) = PDF p. 43; p. 18 = PDF p. 40.
             File checked: 548 pages, copyright page "© 2018, 2020", SHA-256
             2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6 (73,129,769 bytes),
             fetched from incompleteideas.net on 8 Dec 2026 after several 503 responses.
Quote:       p. 331: "Note that the bias in the gradient estimate is not due to bootstrapping as such;
             the actor would be biased even if the critic was learned by a Monte Carlo method."
             (The exact wording matters because the 2018 printing said the opposite; see
             Contradictions.)
```

```text
URL:         https://www.andrew.cmu.edu/course/10-703/textbook/BartoSutton.pdf
Kind:        primary (same authors), but the superseded 2018 first printing, hosted as a course copy
             with a previous reader's yellow highlighting. Recorded only to document the changed text.
Establishes: firsthand, what the 2018 printing said in §13.5 and §13.8.
Paraphrase:  p. 331: REINFORCE with baseline is not called actor–critic because its value function is
             "used only as a baseline, not as a critic", i.e. "not used for bootstrapping". "This is a
             useful distinction, for only through bootstrapping do we introduce bias and an asymptotic
             dependence on the quality of the function approximation." p. 337: "Using the state-value
             function for bootstrapping introduces bias but is often desirable ...". The box on p. 332 is
             identical to the 2020 box.
Locators:    printed p. 331 = PDF p. 353; p. 332 = PDF p. 354; p. 337 = PDF p. 359. PDF dated Sep 2018,
             copyright "© 2018".
Quote:       "for only through bootstrapping do we introduce bias and an asymptotic dependence on the
             quality of the function approximation" (2018 only; removed in 2020).
```

```text
URL:         https://doi.org/10.1109/TSMC.1983.6313077 (IEEE Xplore, gated). Free scan on Sutton's
             site: http://incompleteideas.net/papers/barto-sutton-anderson-83.pdf
Kind:        primary. The authors' own paper; it owns the ASE/ACE design and the pole-balancing result.
Establishes: firsthand: what the adaptive critic element computed and how its output drove the action
             element; the γ, λ, β values used; the result against Michie and Chambers's boxes system.
             It does not establish that it "introduced" actor–critic (it never uses the term).
Paraphrase:  A. G. Barto (Member, IEEE), R. S. Sutton and C. W. Anderson, Department of Computer and
             Information Science, University of Massachusetts, Amherst. "Neuronlike Adaptive Elements
             That Can Solve Difficult Learning Control Problems", IEEE Transactions on Systems, Man, and
             Cybernetics, vol. SMC-13, no. 5, pp. 834–846, September/October 1983.
             Task (§V, p. 838): balance a pole hinged to a cart by applying a fixed-magnitude left or
             right force at discrete steps; the only feedback is a failure signal when the pole falls
             past 12° or the cart hits the end of a 2.4 m track. A decoder maps the 4-D state to one of
             162 boxes, a one-hot vector (§VI–VII, pp. 838–839).
             ASE (§VII, pp. 839–841), the action element: output y(t) = f[Σ_i w_i(t)x_i(t) + noise(t)]
             (eq. 1), with f a threshold giving +1 (right) or −1 (left) and Gaussian noise; weights
             w_i(t+1) = w_i(t) + α r(t) e_i(t) (eq. 2); eligibility e_i(t+1) = δ e_i(t) + (1−δ) y(t) x_i(t)
             (eq. 3). Here δ is a trace-decay rate, not a TD error. External r is 0 during a trial and
             −1 at failure (p. 840).
             ACE (§VIII, pp. 841–843), the critic: it stores in each box "a prediction or expectation of
             the reinforcement that can eventually be obtained from the environment by choosing an
             action for that box" (p. 841) and uses it to send the ASE a reinforcement signal on every
             step, "thus permitting learning to occur throughout the pole-balancing trials rather than
             solely upon failure". "The central idea behind the ACE algorithm is that predictions are
             formed that predict not just reinforcement but also future predictions of reinforcement."
             Prediction p(t) = Σ_i v_i(t) x_i(t) (eq. 4); weights
             v_i(t+1) = v_i(t) + β[r(t) + γp(t) − p(t−1)] x̄_i(t) (eq. 5); trace
             x̄_i(t+1) = λ x̄_i(t) + (1−λ) x_i(t) (eq. 6); output (internal reinforcement)
             r̂(t) = r(t) + γp(t) − p(t−1) (eq. 7), which the ASE uses in place of r in eq. 2 (p. 841).
             γ is "related to Witten's [27] 'discount factor'"; γ = 0.95 in the simulations (p. 842).
             With r̂ substituted, the ASE and ACE updates "differ only in their forms of eligibility
             traces. The ASE's traces are conditional on its output, whereas the ACE's are not." (p. 842)
             So the same TD-error signal trains both elements, which is the structure of §13.5's box.
             The ACE is "most closely related to the methods of Samuel [24] and Witten [27]" and "was
             developed primarily by Sutton as a refinement of the adaptive element model of classical
             conditioning introduced by Sutton and Barto [9]" (p. 838).
             Results (§IX, pp. 843–844): ASE with ACE "easily able to outperform the boxes system"; it
             "tended to solve the problem before it had experienced 100 failures, whereas the boxes
             system tended not to". "The good performance of the ASE/ACE system was almost entirely due
             to the ACE's supplying reinforcement throughout trials." An ASE without an ACE "was not able
             to attain the level of performance shown by the boxes system" (p. 844).
             The ASE's update is a trace-weighted correlation of r̂ with y(t)x_i(t) for a noisy threshold
             unit, not ∇ln π of a softmax policy. The book's remarks (p. 337) call these early methods
             "related to policy gradients", not policy-gradient methods.
Locators:    journal pages 834–846; in the incompleteideas.net scan, PDF page n = journal page 833 + n.
             Abstract p. 834; §II p. 836; §IV p. 838; §VII pp. 839–841 (eqs. 1–3); §VIII pp. 841–843
             (eqs. 4–7, Fig. 3 on p. 842); §IX pp. 843–844 (Figs. 4–5, parameters); Appendix pp. 845–846.
             The scan has no text layer, so I read every page as an image. The words "actor" and
             "actor–critic" do not appear in it.
Quote:       p. 842: "r̂(t) = r(t) + γp(t) − p(t − 1)." (eq. 7; the exact form is the evidence that the
             critic's output was a TD error.)
```

```text
URL:         https://proceedings.neurips.cc/paper/1999/hash/464d828b85b0bed98e80ade0a5c43b0f-Abstract.html
             (PDF: https://proceedings.neurips.cc/paper_files/paper/1999/file/464d828b85b0bed98e80ade0a5c43b0f-Paper.pdf)
Kind:        primary. Sutton, McAllester, Singh and Mansour (AT&T Labs – Research) state and prove the
             compatibility condition.
Establishes: firsthand: the condition under which an approximate action-value function can replace Q^π
             in the policy gradient without changing it (Theorem 2), and what the condition forces the
             approximator to be.
Paraphrase:  Advances in Neural Information Processing Systems 12 (NIPS 1999), pp. 1057–1063.
             Theorem 2 (p. 1060): if f_w(s,a) has converged to a local optimum of the d^π- and
             π-weighted squared error against Q^π (eq. 3), and is compatible with the policy, meaning
             ∂f_w(s,a)/∂w = ∂π(s,a)/∂θ · 1/π(s,a) (eq. 4), then
             ∂ρ/∂θ = Σ_s d^π(s) Σ_a ∂π(s,a)/∂θ f_w(s,a) (eq. 5) exactly. The proof shows the error in
             f_w is orthogonal to ∂π/∂θ. §3 (p. 1061): for a softmax policy in features φ_sa, f_w must be
             w^T[φ_sa − Σ_b π(s,b)φ_sb], "linear in the same features as the policy, except normalized
             to be mean zero for each state", so f_w is better thought of as an approximation of the
             advantage A^π(s,a) = Q^π(s,a) − V^π(s). An arbitrary state function v(s) can be added
             without changing the result, which is the baseline argument. Footnote 1 (p. 1060):
             Tsitsiklis notes that f_w linear in those features "may be the only way to satisfy this
             condition". In the start-state formulation d^π(s) = Σ_t γ^t Pr{s_t = s | s_0, π} (p. 1059);
             this discounted weighting is where the box's I = γ^t comes from. p. 1058 cites Barto,
             Sutton and Anderson (1983) as an example of "'actor-critic' or policy-iteration
             architectures".
Locators:    p. 1058 (introduction); p. 1059 (formulations, Theorem 1); p. 1060 (eq. 3, Theorem 2,
             footnote 1); p. 1061 (§3, compatible features, advantage remark).
Quote:       none needed; paraphrase suffices.
```

```text
URL:         https://proceedings.neurips.cc/paper/1999/hash/6449f44a102fde848669bdd9eb6b76fa-Abstract.html
Kind:        primary. Konda and Tsitsiklis (MIT LIDS) own their convergence theorems.
Establishes: firsthand: even with critic features chosen from the actor's parameterization, a TD(λ<1)
             critic reaches the gradient only approximately; a TD(1) critic reaches it.
Paraphrase:  "Actor-Critic Algorithms", NIPS 12, pp. 1008–1014, average-cost setting. The critic is a
             linear q-function approximator whose features must span the subspace spanned by the
             actor's ψ_θ = ∇ln π (abstract, p. 1008; §3, pp. 1011–1012). The actor runs on a slower
             time scale than the critic. Theorem 2 (p. 1013): with a TD(1) critic,
             liminf_k ||∇λ(θ_k)|| = 0 w.p. 1. Theorem 3 (p. 1013): with a TD(α) critic, for every ε > 0
             there is α close enough to 1 that liminf_k ||∇λ(θ_k)|| ≤ ε. The authors expect TD(α<1) to
             do better in practice "because of much smaller variance" (p. 1013).
Locators:    abstract p. 1008; §3 pp. 1011–1012; Theorems 2–3 p. 1013.
Quote:       none.
```

```text
URL:         https://doi.org/10.1016/j.automatica.2009.07.008
             (authors' preprint: https://mohammadghavamzadeh.github.io/PUBLICATIONS/NAC-JR09.pdf)
Kind:        primary. Bhatnagar (Indian Institute of Science), Sutton and Lee (University of Alberta)
             and Ghavamzadeh (INRIA Lille) state and prove the lemmas.
Establishes: firsthand, in the average-reward setting: the TD error built from the true values is an
             unbiased estimate of the advantage; with an approximate critic the TD-error gradient
             estimate carries a bias term from the critic.
Paraphrase:  "Natural actor–critic algorithms", Automatica 45(11):2471–2482 (2009). Lemma 3 (preprint
             p. 4): with δ_t = r_{t+1} − Ĵ_{t+1} + V̂_{s_{t+1}} − V̂_{s_t} built from unbiased estimates of
             the true differential values and average reward, E[δ_t | s_t, a_t, π] = A^π(s_t, a_t).
             Lemma 4 (preprint p. 5): with the converged linear critic v^π, E[δ^π_t ψ_{s_t a_t} | θ] =
             ∇J(π) + Σ_s d^π(s)[∇V̄^π(s) − ∇v^{π⊤} f_s], where V̄^π is the one-step lookahead through the
             approximate critic (eq. 14). The authors call the second term "the error or bias in the
             estimate of the gradient of average reward that results from the use of function
             approximation". Their proof (eqs. 16–19) shows that the term built from the current
             state's critic value drops out, which is the same step as the commission's "only the
             next-state term survives".
Locators:    preprint pp. 4–5 (eqs. 12–19, Lemmas 3–4). Journal pagination 2471–2482 maps to preprint
             pp. 1–12, so Lemma 3 should fall on p. 2474. That page mapping is inferred; I did not open
             the journal version.
Quote:       none.
```

```text
URL:         https://proceedings.mlr.press/v32/thomas14.html
Kind:        primary. Philip S. Thomas (School of Computer Science, UMass Amherst) owns the bias result
             the book attributes to him.
Establishes: firsthand: dropping γ^t from a discounted actor–critic biases the gradient estimate, and
             this omission was common in published algorithms.
Paraphrase:  "Bias in Natural Actor-Critic Algorithms", ICML 2014, PMLR 32(1):441–448. The existing
             discounted natural actor-critics "do not produce unbiased estimates of the natural policy
             gradient ... since they are missing a γ^t term" (p. 441). Algorithms without the term
             "continue to be published (Degris et al., 2012)" (p. 443). NAC-LSTD "is not biased when
             γ = 1, because then the discounted and undiscounted state distributions are identical"
             (p. 443).
Locators:    p. 441 (§1); p. 443.
Quote:       none.
```

## Contradictions

- **The book changed its own statement about where the bias comes from.** 2018 printing, p. 331: "only
  through bootstrapping do we introduce bias and an asymptotic dependence on the quality of the
  function approximation". 2020 printing, same page: the one-step return "introduces bias", but "the
  bias in the gradient estimate is not due to bootstrapping as such; the actor would be biased even if
  the critic was learned by a Monte Carlo method". §13.8 changed the same way: "Using the state-value
  function for bootstrapping introduces bias" (2018) became "The critic introduces bias into the
  actor's gradient estimates" (2020). The errata page lists neither change. The 2020 wording agrees
  with the commission's angle (the bias is the critic's error, wherever the critic came from). Quote
  only the 2020 text, which is the copy at the brief's URL. Copies of the 2018 printing circulate on
  course sites.
- **"Introduced the actor–critic architecture."** The book's authors say they developed "the
  actor–critic architecture" in 1981 and published it as Barto, Sutton and Anderson (1983) (§1.7,
  p. 21). That is an interested account by two of the three authors. The 1983 paper itself calls its
  parts the associative search element and the adaptive critic element. It never uses "actor" or
  "actor–critic". It says its critic is "most closely related" to the methods of Samuel and Witten
  (p. 838), and it cites Widrow et al.'s phrase "learning with a critic" (p. 837). The book's
  chapter 13 remarks list Witten (1977) first among the earliest actor–critic methods (p. 338). Phrasing the sources support: the 1983 pole
  balancer paired a learned critic with a learned action element, both trained by the critic's TD
  error, and it is the design the field now calls actor–critic. Saying "first" or "named it" is not
  supported.
- **The commission's "only when v̂ = v_π" is stronger than the algebra.** This is my derivation, not a
  source's, recorded so the writer and editor can check it. Write e(s) = v̂(s) − v_π(s), with e = 0 at
  terminal states (the box sets v̂(terminal) ≐ 0, and v_π(terminal) = 0). Then
  E[δ_t | S_t=s, A_t=a] = q_π(s,a) − v_π(s) + γE[e(S_{t+1}) | s,a] − e(s). That matches the
  commission. Multiply by ∇ln π(a|s) and average over a ~ π. The −e(s) term vanishes, because
  Σ_a ∇π(a|s) = 0. The per-state bias is γ Σ_a ∇π(a|s) Σ_{s'} p(s'|s,a) e(s'). v̂ = v_π is sufficient
  for zero bias, but it is not necessary. The bias is also zero in any state where every action leads
  to the same expected next-state critic error. One example, for any γ: a constant error c on every
  nonterminal state, at a state from which no action can end the episode. So the bias is the critic's
  next-state error *as it varies with the action*, not "exactly the critic's error". Bhatnagar et al.
  (2009, Lemma 4) give the average-reward analogue of this term. The writer's run can show the case
  directly. A critic whose error is the same constant on every state reachable in one step from s
  leaves the actor unbiased at s, provided no action from s ends the episode.
- **Compatible function approximation does not cover §13.5's critic.** Sutton et al.'s (2000)
  Theorem 2 needs an action-value or advantage approximator f_w(s,a), linear in ∇ln π, fitted by
  least squares against Q^π. The §13.5 critic is a state value v̂(s,w) trained by semi-gradient TD(0)
  and used inside δ. Konda and Tsitsiklis (2000) add that even with the right features, a TD(λ<1)
  critic reaches the gradient only to within ε, and only TD(1) reaches it exactly. A sentence saying
  that a well-chosen critic "removes the bias" in the one-step method would overstate both papers.
- **The I factor.** The commission's claim that the bias is the critic's alone holds only if the
  actor step keeps I = γ^t, or if γ = 1. Thomas (2014) shows that dropping γ^t biases a discounted
  actor–critic, and that published algorithms dropped it, including Degris, White and Sutton (2012).
  The book says its chapter 13 algorithms "are based on" that 2012 work (p. 338), but the book's
  boxes keep the factor. If the lesson uses γ < 1, its code must keep I, or the measured bias mixes
  two causes.
- **Citation details in the book's reference list.** The book prints the 1983 title as "Neuronlike
  elements that can solve difficult learning control problems" with pages 835–846. Sutton et al.
  (2000) print the same short title. The paper's own title page and Crossref give "Neuronlike
  Adaptive Elements That Can Solve Difficult Learning Control Problems", vol. SMC-13, no. 5,
  pp. 834–846, Sept./Oct. 1983. Cite the paper's own version.
- **Time indexing.** The 1983 paper writes the TD error as r̂(t) = r(t) + γp(t) − p(t−1), so it
  evaluates the transition that has just ended. The book's δ_t = R_{t+1} + γv̂(S_{t+1}) − v̂(S_t) is
  the same quantity indexed from the earlier state. If the page puts them side by side, it should
  say so.

## Numbers

```text
Figure: I = γ^t at step t of an episode (I ← 1 at episode start, I ← γI after each step)
Owner:  Sutton and Barto 2020, p. 332 (box); γ^t rationale p. 328; attribution to Thomas (2014) p. 338
Scope:  episodic, discounted case; with γ = 1, I = 1 throughout
```

```text
Figure: two step sizes, α^θ > 0 (actor) and α^w > 0 (critic)
Owner:  Sutton and Barto 2020, p. 332 (box)
Scope:  one-step actor–critic (episodic)
```

```text
Figure: critic step-size rule of thumb α^w = 0.1 / E[‖∇v̂(S_t,w)‖²_μ] (linear case)
Owner:  Sutton and Barto 2020, p. 330 (pointing to §9.6)
Scope:  linear value function, on-policy distribution μ; stated for REINFORCE with baseline
```

```text
Figure: Figure 13.2 step sizes: REINFORCE with baseline α^θ = 2^−9, α^w = 2^−6; plain REINFORCE α = 2^−13
Owner:  Sutton and Barto 2020, p. 330
Scope:  short-corridor gridworld, 1,000 episodes, averaged over 100 runs
```

```text
Figure: γ = 0.95
Owner:  Barto, Sutton and Anderson 1983, p. 842
Scope:  ACE discount in all pole-balancing simulations
```

```text
Figure: α = 1000, β = 0.5, δ = 0.9, γ = 0.95, λ = 0.8, σ = 0.01
Owner:  Barto, Sutton and Anderson 1983, p. 844
Scope:  ASE/ACE parameters for every run except one set of extreme values; "the only values we tried"
```

```text
Figure: 162 boxes (3 cart positions × 6 pole angles × 3 cart velocities × 3 pole angular velocities)
Owner:  Barto, Sutton and Anderson 1983, pp. 838–839
Scope:  decoder for the cart–pole state
```

```text
Figure: runs of 100 trials, or stopped at 500,000 time steps (about 2.8 h of simulated time); 10 runs per system
Owner:  Barto, Sutton and Anderson 1983, p. 843
Scope:  Figs. 4–5; Euler integration with 0.02 s steps (p. 846); failure at |θ| > 12° or |x| > 2.4 m (p. 843)
```

## Limits

- No source states the commission's bias decomposition for the discounted episodic case. The nearest
  is Bhatnagar et al. (2009, Lemmas 3–4), which is average-reward with a linear critic. The page's
  derivation and run are its own evidence for that step.
- Compatible function approximation is not taught in Sutton and Barto and is not on the series
  curriculum. Stage 5 lists natural gradients and the Fisher matrix as mention-only. So the writer
  cannot point to a later lesson that teaches it. What the writer can say, from Sutton et al. (2000):
  the condition requires an advantage-like approximator linear in ∇ln π, fitted by least squares to
  Q^π, which is not the §13.5 state-value critic. The next scheduled lesson (GAE and the λ-return)
  reduces the bias by moving toward the Monte Carlo return. The book says this on p. 331 ("we can
  flexibly modulate the extent of the bias with n-step returns and eligibility traces").
- I did not establish who first used the term "actor–critic". It is not in the 1983 paper. Sutton
  (1984, PhD thesis) is a candidate, but I did not open it.
- I did not open Witten (1977). Its place among the earliest actor–critic methods rests on the book's
  remarks (p. 338) and on the 1983 paper's own acknowledgment (p. 838).
- The errata page does not record when or why §13.5's opening paragraph was rewritten. I established
  only that the 2018 and 2020 printings differ.

## Source assets

```text
Asset: the boxed "One-step Actor–Critic (episodic)" algorithm, Sutton and Barto 2020, printed p. 332
       (PDF p. 354), top box
Shows: the update order (δ, then w, then θ with I, then I ← γI) and the terminal convention in one
       frame, as the reader will meet it in the book
Crop:  keep the whole box, including the title bar and the "(if S' is terminal ...)" note; omit the
       eligibility-traces box below it. The book is CC BY-NC-ND 2.0 (copyright page): reproduce it
       unaltered with attribution.
```

```text
Asset: Fig. 3, "ASE and ACE configured for pole-balancing task", Barto, Sutton and Anderson 1983,
       p. 842 (top of page)
Shows: the original two-element architecture: external reinforcement r enters the ACE, the ACE sends
       internal reinforcement r̂ to the ASE, and both read the same decoded state vector
Crop:  keep the full diagram and its caption; omit the body text. © 1983 IEEE, so reuse needs a
       rights decision. A redrawn inline SVG avoids that.
```

```text
Asset: Fig. 4, "Simulation results. Performance of boxes system and ASE/ACE system averaged over ten
       runs", Barto, Sutton and Anderson 1983, p. 843
Shows: time steps until failure against trials; the ASE-with-ACE curve rises far above the boxes curve
       in the later trials
Crop:  keep both axes, the legend and the caption. © 1983 IEEE. The lesson probably does not need it.
```

```text
Asset: Sutton et al. 2000; Konda and Tsitsiklis 2000; Bhatnagar et al. 2009; Thomas 2014
Shows: None found (equations and proofs only; nothing a figure carries better than an nb-math block)
Crop:  n/a
```

## Go-deeper pointers (requested by the brief)

- Sutton and Barto, 2nd ed. (2020), §13.5, pp. 331–332: the boxed one-step actor–critic and the
  paragraph on where its bias comes from. §13.8, p. 337, compares the baseline and the critic in two
  sentences.
- Barto, Sutton and Anderson (1983), §VIII "The Adaptive Critic Element (ACE)", pp. 841–843,
  eqs. (4)–(7) and Fig. 3: a critic whose output is a TD error, driving a separate action element, on
  cart–pole. §IX, p. 844, credits the result to the critic's per-step feedback.
- Sutton, McAllester, Singh and Mansour (2000), Theorem 2 and §3, pp. 1060–1061: the compatibility
  condition under which a learned critic leaves the policy gradient exact, and why that critic is an
  advantage function linear in ∇ln π.
- Optional: Bhatnagar et al. (2009), §3, Lemmas 3–4 (preprint pp. 4–5): the TD error as an unbiased
  advantage estimate with true values, and the bias term with an approximate critic, average-reward
  form.

## Discarded

```text
URL: https://web.stanford.edu/class/psych209/Readings/SuttonBartoIPRLBook2ndEd.pdf: a 2014–2015 in-progress draft of the 2nd edition (© 2014, 2015; 352 pages), superseded by the published text
URL: https://media.githubusercontent.com/media/JiwenJ/Public-Books/e2dc1442117375bacd6c11f555a34eff41b5d742/rl/RLbook2020.pdf: a third-party mirror I read while incompleteideas.net returned 503; byte-identical to the authors' file (same SHA-256), so the record cites the authors' URL instead
URL: https://media.githubusercontent.com/media/dimitarpg13/reinforcement_learning_and_game_theory/687e725639df940919ad6c175784bbcf749dcc8d/articles/ReinforcementLearning/Neuronlike_adaptive_elements_that_can_solve_difficult_learning_control_problems_Barto1983.pdf: a third-party scan of the 1983 paper with an added cover sheet; I read it first, then checked pp. 834 and 842 against the scan on Sutton's site, so the record cites the DOI and that scan
URL: https://ieeexplore.ieee.org/document/6313077: the DOI target; returned no readable content to an automated fetch (gated), so it is recorded as the DOI only
```
