# Evidence record: reinforcement-learning/maximum-entropy-rl (researcher 01)

The sources support the commission's core equations. In the form the lesson will
code, the soft action value is Q(s,a) = r(s,a) + γ·E[V(s′)], the soft state value
is V(s) = α·log Σ_a exp(Q(s,a)/α), and the optimal policy is
π(a|s) = exp((Q(s,a) − V(s))/α). Haarnoja et al. 2017 state exactly this
(Theorems 1–3, eqs. 5–9) with α and γ. Ziebart et al. 2010 (ICML) and Ziebart's
2010 thesis (§6.2.2) derived the same recursion with α = 1 and no discount.
Levine 2018 (§3.1, eqs. 15–16) derives it for fixed stochastic dynamics. All
three state the α → 0 recovery of the ordinary Bellman equation. The record is
thin or contradicts the commission in four places. (1) No source supports "as α
grows the policy approaches uniform", and in an episodic gridworld with a
terminating goal the claim is false under the entropy form. The entropy bonus
pays the agent for every step it survives, so at large α the agent avoids the
goal (Yu et al. 2022 §5; researcher check below). The claim holds for a KL
penalty to a uniform action prior, or when episode length cannot depend on the
policy. (2) With γ = 1 and a −1 step reward, soft value iteration diverges once
α passes a threshold. Ziebart documents this (2008 p. 1434; thesis Remark 9.4,
Fig. 9.1), and on a two-corridor grid the threshold is α ≈ 0.73. (3) When
returns tie, the α → 0 limit of the soft policy is uniform over optimal *paths*,
not over actions, and it is not the policy that ordinary value iteration
extracts. A route with more equally good continuations gets more probability.
(4) "Robust when one route is blocked" has only partial support. Eysenbach &
Levine 2022 prove dynamics robustness only for MaxEnt RL run on a transformed,
pessimistic reward. A lesson run on a blocked route is therefore its own
evidence, not a cited result.

## Sources

### Ziebart, Bagnell & Dey 2010, "Modeling Interaction via the Principle of Maximum Causal Entropy" (ICML 2010)

```text
URL:         https://icml.cc/Conferences/2010/papers/28.pdf
             (author copy, same text: https://www.cs.cmu.edu/~bziebart/publications/maximum-causal-entropy.pdf)
Kind:        primary. The authors derive and own the maximum causal entropy
             recursion. It is the earliest peer-reviewed statement of the
             Q_soft / V_soft recursion that I opened.
Establishes: Firsthand. Maximizing causal entropy subject to feature-matching
             constraints gives a policy defined by a backward recursion, with
             log Z_{A|S} = θᵀF(S,A) + Σ_{S'} P(S'|S,A) log Z_{S'} and
             log Z_S = softmax_A log Z_{A|S}, where softmax_x f(x) := log Σ_x e^{f(x)}
             (Theorem 1, eq. 5). For MDPs this is written as
             Q_soft(A_t,S_t) = E_{S_{t+1}}[V_soft(S_{t+1})] and
             V_soft(S_t) = softmax_{A_t} Q_soft(A_t,S_t) + θᵀf_{S_t} (eq. 7). The
             paper also states that replacing softmax with max gives value
             iteration (§3.1.1).
Paraphrase:  The expectation over the next state sits outside the log-sum-exp, so
             future states have no causal influence on the current action. In
             the MDP form the reward θᵀf_S is attached to the state and added in
             V, not in Q. The paper presents the 2008 marginalize-over-future-
             states approach (its eq. 1, the "latent CRF") as giving neither
             prediction guarantees nor "a softened interpretation of optimal
             decision theory" for stochastic dynamics.
Locators:    §2.3 Theorem 1 and eq. 5 (p. 2); Algorithm 1 (p. 3, finite horizon T,
             backward from t = T); §3.1, §3.1.1 eq. 7 and the sentence after eq. 8
             (pp. 3–4).
Quote:       "by replacing the softmax function with the maximum, this algorithm
             becomes equivalent to the (stochastic) value iteration algorithm
             (Bellman, 1957)" (§3.1.1). Use it to tie the lesson's α → 0 check
             to the source.
Conventions: Undiscounted, finite horizon T. The base case is
             log Z_{A_T|S_T} = θᵀF(A_T,S_T) (Algorithm 1 line 3), which is V = 0
             after the last step. No temperature parameter: the scale of θ sets
             how random the policy is ("The relative magnitudes of the action
             values ... control the amount of stochasticity", §3.1.1).
Go deeper:   §3.1.1, eq. 7 and the paragraph after it: the soft recursion beside
             ordinary value iteration, in two lines.
```

People: Brian D. Ziebart, J. Andrew Bagnell, Anind K. Dey, School of Computer
Science, Carnegie Mellon University (title block).

### Ziebart 2010, "Modeling Purposeful Adaptive Behavior with the Principle of Maximum Causal Entropy" (PhD thesis, CMU-ML-10-110)

```text
URL:         https://www.cs.cmu.edu/~bziebart/publications/thesis-bziebart.pdf
Kind:        primary. It is the author's own derivation and the fuller treatment.
             Haarnoja et al. 2017 cite it for the proofs of their Theorems 1 and 2,
             and Levine 2018 §5.1 recommends it as the theory companion.
Establishes: Firsthand.
             (a) §6.2.2, "Soft Bellman Equation Interpretation", is a section
                 heading that uses the name. Theorem 6.8 (eqs. 6.5–6.6) gives
                 Q_soft(a_t,s_t) = E[V_soft(s_{t+1})|s_t,a_t] + θᵀf_{s_t,a_t} and
                 V_soft(s_t) = softmax_{a_t} Q_soft(a_t,s_t), with
                 π(a|s) = exp(Q_soft(s,a) − V_soft(s)).
             (b) Remark 6.9: if the parameters θ are scaled by α and α → ∞, the
                 soft maximum behaves like a maximum and the recurrence becomes
                 the Bellman equation.
             (c) Footnote 2 (p. 78): when two action sequences give equal reward,
                 the model prescribes a uniform distribution over those whole
                 sequences, while the Bellman equations choose one optimal action
                 arbitrarily.
             (d) Algorithm 9.1 (p. 112): state log-partition values by iterating
                 V ← softmax(φ(s), r(s,a) + Σ_z P(z|s,a) V(z)), with a terminal
                 potential φ(s). φ = −∞ everywhere except the goal forces
                 termination at the goal.
             (e) §9.1.3: infinite-horizon undiscounted convergence is not
                 guaranteed. Remark 9.4: strictly negative rewards do not ensure
                 convergence of the soft values. Fig. 9.1: with action cost ε and
                 two self-loops at s1, paths that cycle x times contribute
                 2^x e^{−xε}, so the partition function diverges for ε ≤ ln 2.
                 Theorem 9.5: discounting guarantees convergence.
             (f) Eq. 6.24 (Theorem 6.16): marginalizing future states gives
                 Q = softmax_{s'}[V(s') + log P(s'|s,a)] + θᵀf. Under that model
                 "the recovered policy is not equivalent to the corresponding
                 Markov decision process' optimal policy" (p. 84).
Paraphrase:  The soft value is a log-partition function over everything the agent
             could do from a state. In a deterministic MDP, e^{V(s)} sums
             e^{reward} over all paths, which is why tied paths share probability
             equally (Algorithm 9.5 builds these sums by matrix inversion, p. 115).
Locators:    §2.2.1 p. 19 (optional discount γ read as termination with
             probability 1 − γ); Corollary 6.5 p. 74; §6.1.5 p. 75 (goal-directed
             termination settings); §6.2.2 pp. 76–78 (Theorem 6.8, Fig. 6.2,
             Remark 6.9 and footnote 2); §6.3.3 eq. 6.24 p. 84; §9.1.1 eqs. 9.1–9.3
             p. 111; Algorithm 9.1 p. 112; Algorithm 9.5 p. 115; §9.1.3 pp. 115–117
             (Remarks 9.3–9.4, Fig. 9.1, Theorem 9.5); Appendix A eq. A.53 p. 204
             (discounted soft recursion).
Quote:       Footnote 2, p. 78: "When two action sequences provide equivalent
             reward, a uniform distribution over those entire sequences is
             prescribed under the maximum causal entropy model, while the Bellman
             equations arbitrarily choose one of the optimal actions to
             deterministically employ." The wording is evidence for the lesson's
             two-route case and for the path-versus-action distinction.
Conventions: Undiscounted finite horizon by default. γ is optional (eq. A.53:
             Q = γ·E[softmax Q] + θᵀf). Terminal handling uses the potential φ(s).
             In Algorithm 9.1 termination is one more option inside the softmax
             at every state where φ > −∞. A goal with V = 0 and no outgoing
             actions corresponds to φ(goal) = 0, φ = −∞ elsewhere, goal
             absorbing. The temperature runs the other way from the lesson's: α
             scales the rewards, so Ziebart's α → ∞ is the lesson's α → 0.
Go deeper:   §6.2.2 (pp. 76–78) for Theorem 6.8, the gap-to-probability picture
             (Fig. 6.2) and footnote 2. §9.1.3 (pp. 115–117) for why soft values
             can diverge where hard values do not.
```

### Ziebart, Maas, Bagnell & Dey 2008, "Maximum Entropy Inverse Reinforcement Learning" (AAAI 2008)

```text
URL:         https://aaai.org/papers/01433-aaai08-227-maximum-entropy-inverse-reinforcement-learning/
             (PDF linked from that page: https://cdn.aaai.org/AAAI/2008/AAAI08-227.pdf)
Kind:        primary. The authors introduce the model. Levine 2018 §5.4 says his
             use of "maximum entropy reinforcement learning" is based on this
             work.
Establishes: Firsthand. For deterministic MDPs, P(ζ|θ) = e^{θᵀf_ζ}/Z(θ) over
             paths (eq. 2): "plans with equivalent rewards have equal
             probabilities, and plans with higher rewards are exponentially more
             preferred." Z(θ) "always converges for finite horizon problems and
             infinite horizons problems with discounted reward weights. For
             infinite horizon problems with zero-reward absorbing states, the
             partition function can fail to converge even when the rewards of all
             states are negative" (p. 1434). Algorithm 1 computes the backward
             pass with Z_{s,0} = 1 at terminal states. The destination is "an
             absorbing state where no additional costs are incurred" (p. 1436).
             Fig. 2: three equal-reward paths from A to B. The maximum entropy
             model gives each 1/3. An action-based model (P(a|s) ∝ e^{Q*(s,a)})
             gives path 3 50% and paths 1 and 2 25% each, which the paper calls
             label bias (pp. 1436–1437).
Paraphrase:  Probability is assigned to whole paths by exponentiated total reward,
             so a branch point splits mass by how many good paths lie behind each
             branch. For stochastic dynamics the paper uses an approximation (eqs.
             3–4, "transition randomness has a limited effect on behavior").
             Algorithm 1 step 2 then computes Z_a = Σ_k P(s_k|s,a)·e^{reward}·Z_{s_k},
             which in log space is the optimistic log-E-exp backup that Levine
             2018 §2.3 criticizes.
Locators:    eq. 2 and the paragraph after it, p. 1434; eqs. 3–5 pp. 1434–1435;
             Algorithm 1 p. 1435; "Route Choice as an MDP" p. 1436; Fig. 2 and
             text pp. 1436–1437; "Related Work" p. 1438.
Quote:       "Under this model, plans with equivalent rewards have equal
             probabilities, and plans with higher rewards are exponentially more
             preferred." (p. 1434)
Conventions: Undiscounted. Rewards are on states (reward(f_ζ) = Σ θᵀf_s). Terminal
             states have Z = 1, i.e. V = 0. The infinite horizon is approximated
             by a large fixed number N of backward iterations. There is no
             temperature: the scale of θ sets how random the model is.
Go deeper:   Fig. 2 and the paragraph under it (p. 1436): equal-reward paths share
             probability equally under maximum entropy, and an action-level
             softmax gets this wrong.
```

People: Brian D. Ziebart, Andrew Maas, J. Andrew Bagnell, Anind K. Dey, School of
Computer Science, Carnegie Mellon University.

### Haarnoja, Tang, Abbeel & Levine 2017, "Reinforcement Learning with Deep Energy-Based Policies" (ICML 2017, PMLR 70:1352–1361)

```text
URL:         https://proceedings.mlr.press/v70/haarnoja17a.html
             (arXiv v2 with appendices: https://arxiv.org/abs/1702.08165)
Kind:        primary. The authors state the soft Bellman equation and soft
             Q-iteration with α and γ and prove them in their Appendix A. Their
             claims in the introduction about robustness are motivation, not
             results.
Establishes: Firsthand.
             (a) §2.1, headed "Maximum Entropy Reinforcement Learning", eq. 2:
                 π*_MaxEnt = argmax_π Σ_t E[r(s_t,a_t) + αH(π(·|s_t))], where α
                 sets the relative weight of entropy and reward. Footnote 1: 1/α
                 can be folded into the reward.
             (b) Theorem 1, eqs. 4–6: Q*_soft(s_t,a_t) = r_t +
                 E[Σ_{l≥1} γ^l (r_{t+l} + αH(π*(·|s_{t+l})))], so the current
                 step's entropy is excluded. V*_soft(s_t) =
                 α log ∫ exp(Q*_soft(s_t,a′)/α) da′, and
                 π*(a_t|s_t) = exp((Q*_soft − V*_soft)/α).
             (c) Theorem 2, eq. 7, named "soft Bellman equation":
                 Q*_soft(s_t,a_t) = r_t + γ E_{s_{t+1}}[V*_soft(s_{t+1})].
             (d) Theorem 3, eqs. 8–9, "Soft Q-iteration": iterating the two
                 updates converges to Q*_soft and V*_soft. The paper calls them
                 "the soft Bellman backup operator". The contraction proof in
                 Appendix A.2 gives ‖TQ1 − TQ2‖ ≤ γ‖Q1 − Q2‖ and credits Fox et
                 al. 2016.
             (e) After Theorem 2: the hard equation is recovered "as α → 0, which
                 causes (5) to approach a hard maximum over the actions."
             (f) §2.1 and §4: the objective "differs qualitatively" from
                 Boltzmann exploration and PGQ, which "greedily maximize entropy
                 at the current time step, but do not explicitly optimize for
                 policies that aim to reach states where they will have high
                 entropy in the future."
             (g) §4: "In discrete state spaces, the maximum entropy policy can be
                 obtained exactly."
Paraphrase:  Everything beyond §2 (SVGD sampler, networks, replay) is outside this
             lesson's boundaries. Appendix A sets α = 1 and says the theory
             adapts by dividing rewards by α (A, after eq. 15).
Locators:    §2.1 eqs. 1–2 and footnote 1; §2.1 last two paragraphs (Boltzmann
             contrast; discount); §2.2 Theorem 1 (eqs. 4–6), Theorem 2 (eq. 7) and
             the paragraph after it; §3.1 Theorem 3 (eqs. 8–9) and the paragraph
             after it; §4 paragraphs 1 and 3; Appendix A (discounted objective),
             A.1 Theorem 4, A.2 eqs. 22–25; Appendix D.1 (α values), D.2 (horizons).
Quote:       "The soft Bellman equation is a generalization of the conventional
             (hard) equation, where we can recover the more standard equation as
             α → 0, which causes (5) to approach a hard maximum over the actions."
             (§2.2) The source states the α → 0 limit in these words.
Conventions: Infinite horizon, discounted by γ. The theory has no terminal states,
             and the contraction needs γ < 1. The experiments use horizon T = 500
             (T = 20 for the multi-goal task) and add a termination condition for
             the quadruped (Appendix D.2). α multiplies the entropy. V is a
             log-*sum* (integral) over actions with no 1/|A| prior, i.e. the
             entropy form. Episodic code that sets V(goal) = 0 extends the
             theory; the paper does not state it.
Go deeper:   §2 (about one page): the maximum entropy objective, Theorems 1–3,
             and the sentence on α → 0. Skip §3.2 onward until the SAC lesson.
```

People: Tuomas Haarnoja (UC Berkeley EECS), Haoran Tang (UC Berkeley Mathematics),
Pieter Abbeel (UC Berkeley EECS, OpenAI, ICSI), Sergey Levine (UC Berkeley EECS).

### Levine 2018, "Reinforcement Learning and Control as Probabilistic Inference: Tutorial and Review" (arXiv 1805.00909v3)

```text
URL:         https://arxiv.org/abs/1805.00909
Kind:        primary for its own derivations (sections 2–4), all of which are
             reproduced in the text. Secondary for its history of who did what
             (section 5).
Establishes: Firsthand derivations.
             (a) §2.3: the log messages Q = log β_t(s,a) and V = log β_t(s) are
                 "soft" value functions, with V(s_t) = log ∫ exp Q(s_t,a_t) da_t
                 ≈ max_a Q for large Q. With deterministic dynamics the backup is
                 Q = r + V(s_{t+1}). With stochastic dynamics, inference gives
                 Q = r + log E[exp V(s_{t+1})] (eq. 7), which is optimistic and
                 "risk seeking".
             (b) §2.4: for deterministic dynamics, minimizing the KL between the
                 policy's trajectory distribution and the reward-weighted one
                 equals maximizing Σ_t E[r] + E[H(π(·|s_t))]: "sometimes referred
                 to as maximum entropy reinforcement learning or maximum entropy
                 control."
             (c) §2.5: an explicit temperature, p(O|s,a) = exp(r/α), is the same
                 as weighting the entropy by α, and "as α → 0, the optimal
                 solution approaches the standard optimal control solution."
                 Discount: Q ← r + γ E[V(s′)] is undiscounted value fitting with
                 an extra action-independent transition, of probability 1 − γ,
                 into a zero-reward absorbing state.
             (d) §3.1: holding the dynamics fixed gives the objective
                 Σ E[r + H(π)] (eq. 11) and the backup Q = r + E_{s′}[V(s′)],
                 V = log ∫ exp Q da (eq. 15), π = exp(Q − V) (eq. 16). This is
                 "a standard Bellman backup with a soft maximization for the value
                 function."
             (e) §2.3: the action prior p(a|s) is taken as uniform, 1/|A|, and
                 dropped. A non-uniform prior "can be incorporated instead into
                 p(O_t|s_t,a_t) via the reward function."
             (f) §5.2: Boltzmann exploration runs a Boltzmann policy on a hard-max
                 Q and "does not optimize the maximum entropy objective". Entropy
                 regularization (an entropy gradient added at visited states) "is
                 not, in general, equivalent to the maximum entropy objective,
                 which not only optimizes for a policy with maximum entropy, but
                 also optimizes the policy itself to visit states where it has
                 high entropy."
             (g) §5.4: "the use of the term 'maximum entropy reinforcement
                 learning' in this article is based on the work of Ziebart and
                 colleagues, who proposed the maximum entropy inverse reinforcement
                 learning algorithm (Ziebart et al., 2008)".
Paraphrase:  §2 with deterministic dynamics already gives the lesson's equations
             at α = 1. §3.1 is needed only for noisy transitions, where it puts
             E[V] in place of log E[exp V].
Locators:    §2.1 last two sentences (p. 2); §2.3 incl. eqs. 6–7 (pp. 4–5); §2.4
             (p. 6); §2.5 (p. 7); §3.1 eqs. 11–16 (pp. 8–9); §4.3 (pp. 12–13);
             §5.2 "Boltzmann Exploration" and "Entropy Regularization" (pp. 14–15);
             §5.4 first paragraph (p. 17).
Quote:       "This backup is peculiar, since it does not consider the expected
             value at the next state, but a 'soft max' over the next expected
             value." (§2.3, about eq. 7). The wording is evidence for which
             backup the code must avoid under noisy dynamics.
Conventions: Discrete-time finite horizon T, no discount ("omit discount factors
             for now", §2.1). The base case is p(O_T|s_T,a_T) ∝ exp(r(s_T,a_T)),
             i.e. Q_T = r_T. γ enters only as Q = r + γ E[V(s′)] (§2.5). α = 1
             throughout except §2.5. V is a log-sum over actions (entropy form)
             once the 1/|A| prior is dropped.
Go deeper:   §2.3 and §3.1 (pp. 4–9): where the log-sum-exp backup comes from,
             why it is optimistic under noisy dynamics, and how holding the
             dynamics fixed repairs it.
```

People: Sergey Levine, UC Berkeley (title block).

### Eysenbach & Levine 2022, "Maximum Entropy RL (Provably) Solves Some Robust RL Problems" (ICLR 2022)

```text
URL:         https://arxiv.org/abs/2103.06257
Kind:        primary for its theorems and experiments. Secondary where it reports
             what earlier work conjectured.
Establishes: Firsthand.
             (a) Theorem 4.1: the MaxEnt objective equals a robust objective in
                 which an adversary may lower the reward within the set of eq. 2.
                 The set depends on the policy.
             (b) Theorem 4.2: robustness to perturbed dynamics holds for MaxEnt RL
                 applied to a different, pessimistic reward
                 r̄ = (1/T)·log r + H[s_{t+1}|s_t,a_t] (eq. 3), with r > 0.
             (c) Lemma 4.3: the size ε of the robust set is at least T times the
                 policy's expected entropy, so a larger α gives a larger robust
                 set.
             (d) §5, Figs. 1, 4 and 5: SAC and TD3 policies are evaluated with an
                 obstacle added after training. The MaxEnt policy "often
                 navigates around the obstacle", while the standard RL policy
                 "almost always collides".
Paraphrase:  The intro states plainly that "MaxEnt RL is not robust with respect
             to the reward function it is trained on" and that "robustness is
             only achieved for relatively large entropy coefficients". §4.4 lists
             the limits: the robust set differs from standard H∞/KL sets, and r̄
             needs knowledge of the dynamics' entropy.
Locators:    Abstract; §1 paragraph 3; §3 (α = 1, discount folded into
             dynamics); §4.1 Theorem 4.1 and eq. 2; §4.2 eq. 3, Theorem 4.2,
             Lemma 4.3; §4.4; §5 "Intuition for why MaxEnt RL is robust" with
             Figs. 1, 4 and 5.
Quote:       "MaxEnt RL is not robust with respect to the reward function it is
             trained on." (§1). This sentence sets the scope of any robustness
             claim the lesson makes.
Conventions: Undiscounted, T steps; γ handled as a 1 − γ transition to an
             absorbing state (§3). α = 1 in the analysis.
Go deeper:   §1 and §4.3 "Worked examples": what kind of robustness the entropy
             term buys, and its price.
```

People: Benjamin Eysenbach (Carnegie Mellon University, Google Brain), Sergey
Levine (UC Berkeley, Google Brain).

### Yu, Zhang & Xu 2022, "Do You Need the Entropy Reward (in Practice)?" (arXiv 2201.12434v1)

```text
URL:         https://arxiv.org/abs/2201.12434
Kind:        primary for its analysis and toy experiment (the authors ran them).
             It is an unrefereed arXiv preprint as of v1, which is the only
             version listed.
Establishes: Firsthand. In episodic MDPs the entropy reward "will change the
             policy's tendency of terminating an episode", because entropy
             bonuses are added before termination and not after. The authors call
             this "reward inflation" (§1, §5.2). In their SIMPLE CHAIN task (5
             nodes, −0.05 reward per non-terminal node, 0 at the terminal node,
             50-step time limit, uniform action entropy log 2 ≈ 0.7), SAC with
             fixed α = 0.2 earns about 0.2 × log 2 ≈ 0.14 of entropy reward per
             step. "the agent's policy becomes overly optimistic and never wants
             to reach the terminal state" (§5.1). Fig. 2: with fixed α, SAC's
             success rate stays near zero and its V estimate keeps rising
             (9 seeds, §5.3).
Paraphrase:  The mechanism is plain arithmetic about reward signs. It does not
             depend on SAC's function approximation, so it applies to tabular
             soft value iteration with a terminal goal at V = 0 (the researcher
             check below confirms this on a grid). Remedies the authors test:
             subtract a running mean of the entropy reward (SACZero), or drop the
             entropy reward from policy evaluation (SACLite).
Locators:    §1 paragraphs 2–3; §5.1 with Fig. 1; §5.2; §5.3 with Fig. 2 (pp. 3–4).
Quote:       "Thus due to entropy rewards, the agent's policy becomes overly
             optimistic and never wants to reach the terminal state." (§5.1)
Conventions: Episodic, discounted SAC backup (eq. 2), terminal Q = 0, a time limit
             treated as truncation (γ kept at the last step).
Go deeper:   §5.1–5.2 (one page): why a per-step entropy bonus changes whether an
             agent wants an episode to end.
```

People: Haonan Yu, Haichao Zhang, Wei Xu, Horizon Robotics, Cupertino, CA.

### Haarnoja et al. 2018, "Soft Actor-Critic Algorithms and Applications" (arXiv 1812.05905v2), for a mention only

```text
URL:         https://arxiv.org/abs/1812.05905
Kind:        primary for the temperature-tuning formulation.
Establishes: Firsthand. §5, "Automating Entropy Adjustment for Maximum Entropy
             RL", replaces a fixed temperature with a constraint that the
             expected entropy stay at least a target H̄ (eq. 11). The temperature
             becomes the dual variable of that constraint (eq. 18,
             J(α) = E[−α log π − αH̄]).
Paraphrase:  The authors' stated reason is that the right α depends on the
             reward's magnitude, which differs across tasks and changes during
             training.
Locators:    §5, first two paragraphs and eqs. 11, 18.
Conventions: Not needed. The commission allows a pointer only.
Go deeper:   Not for this lesson. The SAC lesson owns it.
```

### Conventions each source uses, side by side

| Source | Discount | End of episode | Temperature | Log-sum over actions |
|---|---|---|---|---|
| Ziebart et al. 2008 | none | terminal Z = 1 (V = 0); destination absorbing at zero cost; N backward sweeps | none (scale of θ) | sum, state rewards |
| Ziebart et al. 2010 ICML | none | finite T, base case log Z = θᵀF | none (scale of θ) | sum, reward in V |
| Ziebart 2010 thesis | optional γ (eq. A.53), read as 1 − γ termination | terminal potential φ(s) inside the softmax (Alg. 9.1) | α scales rewards; α → ∞ is hard | sum |
| Haarnoja et al. 2017 | γ < 1, infinite horizon | none in theory; T = 500 or 20 in experiments | α on entropy; α → 0 is hard | sum (∫), α·log∫exp(Q/α) |
| Levine 2018 | none; γ via 1 − γ absorbing transition | finite T, Q_T = r_T | α = 1; §2.5 α on entropy, α → 0 is hard | sum, uniform prior dropped |

Code that matches Haarnoja et al. 2017 at γ < 1, with the goal treated as
terminating (V(goal) = 0, no actions from the goal), also matches Levine's
γ-inserted backup and Ziebart's φ(goal) = 0 with an absorbing goal. The goal must
terminate. Under the entropy form, an absorbing goal with four self-loop actions
would earn α·log 4 per step and is a different MDP.

## Contradictions

1. **"As α grows the policy approaches uniform" fails with a terminating goal
   under the entropy form.** No source makes the claim. Haarnoja et al. 2017
   (§2.1) state that the objective favours "states where they will have high
   entropy in the future". A terminal state yields no further entropy, so at
   large α the agent is paid to stay out of it. Yu et al. 2022 (§5.1) show this
   with SAC on a 5-node chain. The researcher check below shows it on a grid:
   γ = 0.95, α = 1, two 6-move corridors, step reward −1. From the cell next to
   the goal, the soft-optimal policy enters the goal with probability 0.001, not
   0.25. V(start) is +7.53 although every move costs −1. The claim holds when the
   entropy term is replaced by a KL penalty to the uniform prior. That keeps
   Levine's 1/|A| prior (§2.3), which subtracts α·log|A| per step, and in the
   same check the probability of entering the goal then moves toward 0.25 (0.780
   at α = 1 and 0.464 at α = 5, both at γ = 0.95). The claim also holds when episode length cannot depend on the
   policy (fixed horizon, no action-dependent termination). Levine's §2.3 remark
   that dropping the uniform prior loses no generality is made for his
   fixed-horizon setting. It does not carry over to action-dependent termination.
   This is the researcher's reading of §2.3 combined with Yu et al.; no source
   says it.

2. **With γ = 1, soft value iteration diverges for large enough α even though
   every reward is negative.** Ziebart et al. 2008 (p. 1434) and the thesis
   (Remark 9.4, Fig. 9.1, threshold ε ≤ ln 2 for two self-loops) state this.
   Theorem 9.5 says discounting restores convergence, and Haarnoja's contraction
   factor is γ. With a constant step reward −1, the entropy form diverges iff
   α ≥ 1/ln ρ(N), where N counts the moves between non-terminal cells
   (researcher's derivation from Ziebart's Algorithm 9.5 series). On the
   two-corridor grid, ρ(N) = 3.932, so α* = 0.730. In the check, α = 0.72
   converges and α = 0.74 does not. A lesson that sweeps α upward with γ = 1
   will blow up past α ≈ 0.73 on a grid like this one. The KL-to-uniform form
   converged for every α tested at γ = 1.

3. **"Ordinary value iteration picks one route deterministically" describes
   argmax tie-breaking, not the Bellman equation.** Ziebart's thesis (footnote 2,
   p. 78) says the Bellman equations "arbitrarily choose one of the optimal
   actions". With an exact tie, any mixture of the tied actions is also optimal
   for the ordinary objective. The deterministic choice comes from extracting a
   greedy policy. The page can say so in a clause.

4. **When returns tie, the α → 0 limit of the soft policy is uniform over optimal
   paths, not actions, and differs from the value-iteration policy.** Ziebart
   2008 (eq. 2, Fig. 2) and the thesis (footnote 2) state this. In the check's
   4×4 grid ("...G / ..#. / .##. / S..."), two shortest paths begin with "up" and
   one with "right". As α → 0 the soft policy at the start goes to 0.667 up and
   0.333 right, and V_soft(start) = −6 + α·ln 3 to four decimals at α = 0.02 and
   0.1. Two consequences for the commission's wording. First, "keeps probability
   on both in proportion to their soft values" should read "in proportion to
   exp(Q_soft/α)". The ratio of two actions' probabilities is
   exp((Q1 − Q2)/α) (Haarnoja eq. 6; Ziebart thesis Fig. 6.2). Second, two
   routes with equal ordinary return split 50/50 only if each has the same
   number of equally good continuations, as two one-cell-wide corridors do. In
   an open room the route with more shortest paths gets more mass. When the
   counts differ, the soft policy's most likely first action can belong to the
   route with slightly lower return, if the gap in return is under α times the
   log of the path-count ratio. This is the researcher's derivation from the
   path-sum form.

5. **Noisy transitions need E[V(s′)], not log E[exp V(s′)].** Levine 2018 (§2.3
   eq. 7 versus §3.1 eq. 15) and Ziebart's thesis (eq. 6.24 versus eq. 6.5) say
   so, and Ziebart et al. 2010 ICML (§3.1) says the 2008 stochastic approach
   lacks the soft-Bellman interpretation. The 2008 paper's Algorithm 1 (step 2)
   computes the optimistic form. If the writer makes one route noisy, the code
   must take the expectation outside the log-sum-exp and should cite Haarnoja
   eq. 7, Levine §3.1 or Ziebart 2010, not Ziebart 2008. With deterministic
   dynamics the two forms coincide (Levine §2.3).

6. **"Robust when one route is perturbed" has only partial support.** Haarnoja
   et al. 2017 assert robustness in the introduction as motivation, with no
   result behind it. Eysenbach & Levine 2022 prove dynamics robustness only for
   MaxEnt RL applied to a transformed reward r̄ with r > 0 (Theorem 4.2), state
   that MaxEnt RL "is not robust with respect to the reward function it is
   trained on", and find robustness only at large α. Their empirical obstacle
   demos (Figs. 1, 4, 5) used SAC against TD3 with neural networks. A tabular
   run in which a soft policy, planned on the open grid, still reaches the goal
   after a corridor is blocked is the lesson's own result and should be reported
   as such. Large α also brings contradiction 1 into play, so the blocked-route
   success rate need not rise with α.

7. **Temperature direction differs across sources.** Ziebart (thesis Remark 6.9)
   scales rewards by α, so his α → ∞ recovers the hard equation. Haarnoja §2.2
   and Levine §2.5 put α on the entropy, so their α → 0 recovers it. Citing
   Ziebart for the lesson's "α → 0" needs a clause about the inversion.

8. **An entropy bonus at visited states is a different objective.** Levine
   (§5.2) distinguishes entropy regularization, an entropy gradient added at
   states the policy happens to visit, from the maximum entropy objective, which
   also steers the policy toward states where it can be random. Haarnoja (§2.1,
   §4) makes the same distinction for Boltzmann exploration and PGQ. If an
   earlier lesson described a PPO-style entropy coefficient as "adding entropy to
   the return", this lesson should say which one it means. I did not open the
   earlier lessons, so I cannot say what they wrote.

## Numbers

```text
Figure: soft Bellman backup Q = r + γ E[V(s′)], V = α log Σ_a exp(Q/α), π = exp((Q − V)/α)
Owner:  Haarnoja et al. 2017, eqs. 5–9 (Theorems 1–3)
Scope:  discounted infinite horizon; continuous or discrete actions (∫ becomes Σ)

Figure: Fig. 2 path probabilities: 1/3 each (maximum entropy) vs 50% / 25% / 25% (action-based Boltzmann on Q*)
Owner:  Ziebart et al. 2008, p. 1436
Scope:  three equal-reward paths from A to B in a deterministic MDP

Figure: non-convergence threshold ε ≤ ln 2 (action cost ε, two self-loops)
Owner:  Ziebart 2010 thesis, Fig. 9.1, p. 116
Scope:  undiscounted infinite horizon, deterministic toy MDP

Figure: entropy reward ≈ 0.14 per step (α = 0.2 × log 2) vs task reward −0.05 per step
Owner:  Yu et al. 2022, §5.1
Scope:  SIMPLE CHAIN, 5 nodes, 50-step limit, SAC with fixed α, 9 seeds (Fig. 2)

Figure: robust-set size ε ≥ T · E[H_π(a|s)]
Owner:  Eysenbach & Levine 2022, Lemma 4.3
Scope:  discrete actions, horizon T, α = 1

Figure: Haarnoja 2017 experiment temperatures: α = 10 (multi-goal), α = 0.1 (swimmer, maze, pretraining); fine-tuning anneals α log-linearly to 0.001 within 20 epochs
Owner:  Haarnoja et al. 2017, Appendix D.1
Scope:  deep soft Q-learning experiments only; not a tabular recommendation

Figure: two-corridor grid, γ = 1, step −1: ρ(N) = 3.9319, divergence threshold α* = 1/ln ρ = 0.7304; α = 0.72 converges, α = 0.74 does not
Owner:  researcher check (script below), from Ziebart thesis §9.1.3 and Alg. 9.5
Scope:  grid "#.....# / #S###G# / #.....#", 4 moves, wall bump = stay, entropy form

Figure: same grid, γ = 0.95, α = 1, entropy form: P(enter goal from the adjacent cell) = 0.001, V(start) = +7.530; KL form: 0.780 and −10.148
Owner:  researcher check
Scope:  goal terminal with V = 0

Figure: same grid, γ = 1, α = 0.1, entropy form: V(start) = −5.931 (hard −6), π(start) up/down = 0.500/0.500
Owner:  researcher check
Scope:  equal corridors split evenly

Figure: path-count grid, γ = 1: π(start) → up 0.667, right 0.333; V_soft(start) = −6 + α ln 3 (−5.9780 at α = 0.02, −5.8901 at α = 0.1)
Owner:  researcher check, from Ziebart 2008 eq. 2 and thesis footnote 2
Scope:  grid "...G / ..#. / .##. / S...", two shortest paths up-first, one right-first
```

The writer runs the lesson's own experiments. The researcher-check numbers are
here so the editor can test the contradictions, not to be printed.

## Limits

- I did not read Fox, Pakman & Tishby 2016 (G-learning), Todorov 2007
  (linearly solvable MDPs), Rawlik et al. 2012 or Kappen 2005. Haarnoja §1 and
  §4 cite all four as earlier soft or KL-regularized formulations. The record
  therefore supports "Ziebart et al. 2010 derived the soft Bellman recursion for
  maximum causal entropy" and "Haarnoja et al. 2017 stated it as the soft
  Bellman equation for RL with α and γ". It does not support any claim about who
  first wrote a log-sum-exp Bellman backup.
- No source states that the policy approaches uniform as α grows. In the
  episodic entropy form the claim is contradicted (contradiction 1). The lesson
  either drops it, restricts it to the KL-to-uniform form or a fixed horizon, or
  shows the goal-avoidance as the run's own finding.
- No source proves that a soft policy planned on one grid succeeds more often
  after a route is blocked in a tabular MDP, under the reward it was planned
  with. Eysenbach & Levine 2022 cover a transformed reward and deep-RL
  demonstrations only.
- No source supplies a tabular two-route gridworld. The environment comes from
  the writer or from an earlier lesson. Per the brief, I did not read earlier
  lessons, so I cannot confirm which environment fits or what `gaussian-policies`
  and `policy-learning-diagnostics` said about entropy.
- Haarnoja 2017's theory has no terminal states. A V(goal) = 0 convention in
  the lesson's code extends it, consistent with Levine's absorbing-state reading
  and Ziebart's terminal Z = 1. No single source states the discounted episodic
  version with a terminal goal in the lesson's exact form.

## Source assets

```text
Asset: Ziebart et al. 2008, Fig. 2 (p. 1436): three numbered paths from A to B
Shows: path-level probability (1/3 each) against action-level Boltzmann (50/25/25), from the text beside it
Crop:  keep A, B and the path numbers 1–3; the probabilities are in the body text, not the figure, so the caption must carry them
```

```text
Asset: Ziebart 2010 thesis, Fig. 6.2 (p. 77): two action-value curves, their soft maximum, and a zoomed panel of the gaps
Shows: V_soft sits above both Q curves, and each action's probability is the exponentiated gap Q − V
Crop:  keep both panels; the right panel's gaps are the point
```

```text
Asset: Ziebart 2010 thesis, Fig. 9.1 (p. 116): two-state example with self-loops at s1 and one move to s2
Shows: why soft values diverge with strictly negative rewards (2^x e^{−xε})
Crop:  keep both self-loops and the s1→s2 edge; the threshold ε ≤ ln 2 is in the caption, so keep the caption
```

```text
Asset: Haarnoja et al. 2017, Fig. 1 (multi-goal point mass): trajectories reaching all four goals, and Q contours at three states
Shows: a soft-optimal policy keeping several equally good goals
Crop:  keep the left panel with all four goals and the trajectories; this came from a deep network with an SVGD sampler, which the commission excludes, so use it only as an outside illustration if at all
```

```text
Asset: Eysenbach & Levine 2022, Fig. 1 (pusher with an obstacle added at evaluation)
Shows: a MaxEnt (SAC) policy's spread of routes keeps some successes when one route is blocked; TD3's single route collides
Crop:  keep the train / evaluate panels and the obstacle; deep RL, not tabular
```

```text
Asset: Yu et al. 2022, Fig. 1 (left) and Fig. 2 (SIMPLE CHAIN, fixed-α panels)
Shows: the chain layout, and SAC's success rate staying near 0 while its V estimate climbs
Crop:  keep the episodic chain (left of Fig. 1) and the two fixed-α panels of Fig. 2 with their axis labels
```

Levine 2018: None found that carries this lesson's argument. Its Fig. 1 is the
control-as-inference graphical model, which this lesson does not teach.
Haarnoja et al. 2018 (temperature tuning): None found, mention only.

## Discarded

```text
https://openreview.net/forum?id=PtSAD3caaA2: Eysenbach & Levine's OpenReview page answered with a bot challenge; recorded the arXiv page, which carries the ICLR 2022 version
https://www.aaai.org/Library/AAAI/2008/aaai08-227.php: old AAAI library URL, redirects to a wpengine staging host; recorded the aaai.org paper page instead
https://aaai.org/papers/aaai08-227: 404
```

## Check script (researcher, throwaway)

Run with `python3 check.py` (numpy only). It produces every researcher-check
number above. It is not a lesson listing.

```python
import numpy as np
MOVES = [(-1, 0), (0, 1), (1, 0), (0, -1)]                      # up right down left; bump = stay
def grid(rows):
    cells = {(r, c): None for r, row in enumerate(rows) for c, ch in enumerate(row) if ch != '#'}
    idx = {rc: i for i, rc in enumerate(cells)}
    find = lambda ch: next(idx[rc] for rc in idx if rows[rc[0]][rc[1]] == ch)
    nxt = np.array([[idx.get((r + dr, c + dc), i) for dr, dc in MOVES] for (r, c), i in idx.items()])
    return nxt, find('S'), find('G')
def soft_vi(nxt, goal, alpha, gamma, form="entropy", sweeps=200000, tol=1e-10):
    V = np.zeros(len(nxt))
    for k in range(sweeps):
        Q = -1.0 + gamma * V[nxt]                                 # reward -1 per move
        m = Q.max(1)
        Vn = m + alpha * np.log(np.exp((Q - m[:, None]) / alpha).sum(1))   # alpha * logsumexp(Q/alpha)
        if form == "kl": Vn -= alpha * np.log(4)                  # KL to a uniform prior instead of entropy
        Vn[goal] = 0.0                                            # goal terminates: no actions, no entropy
        if np.abs(Vn - V).max() < tol: break
        V = Vn
    Q = -1.0 + gamma * Vn[nxt]
    pi = np.exp((Q - Q.max(1, keepdims=True)) / alpha); pi /= pi.sum(1, keepdims=True)
    return Vn, pi, k < sweeps - 1
two = ["#.....#", "#S###G#", "#.....#"]                          # two 6-move corridors
nxt, s, g = grid(two); above = int(np.where(nxt[:, 2] == g)[0][0])
for gamma in (1.0, 0.95):
    for alpha in (0.1, 0.5, 0.72, 0.74, 1.0, 5.0):
        for form in ("entropy", "kl"):
            V, pi, ok = soft_vi(nxt, g, alpha, gamma, form)
            print(f"g={gamma} a={alpha:<4} {form:7} converged={ok!s:5} V(S)={V[s]:10.3f} "
                  f"pi(S)up/down={pi[s,0]:.3f}/{pi[s,2]:.3f} pi(enter G from above)={pi[above,2]:.3f}")
N = np.zeros((len(nxt), len(nxt)))
for i in range(len(nxt)):
    for j in nxt[i]:
        if i != g and j != g: N[i, j] += 1
rho = max(abs(np.linalg.eigvals(N))); print(f"rho={rho:.4f} alpha*=1/ln(rho)={1/np.log(rho):.4f}")
paths = ["...G", "..#.", ".##.", "S..."]                         # 2 shortest paths start 'up', 1 starts 'right'
nxt, s, g = grid(paths)
for alpha in (0.02, 0.1, 0.3):
    V, pi, ok = soft_vi(nxt, g, alpha, 1.0)
    print(f"paths a={alpha}: pi(S) up={pi[s,0]:.3f} right={pi[s,1]:.3f} V(S)={V[s]:.4f} vs -6+a*ln3={-6+alpha*np.log(3):.4f}")
```

The diverging runs (γ = 1, α ≥ 0.74, entropy form) stop at the sweep cap. They
print converged=False and a large, still-growing V(S), not a fixed value. At
α = 0.3 on the path-count grid, V(S) = −5.5489 departs from −6 + α ln 3 = −5.6704
because longer paths start to count, so the α ln(count) reading holds only at
small α. The whole script runs in under 10 seconds on a CPU.
