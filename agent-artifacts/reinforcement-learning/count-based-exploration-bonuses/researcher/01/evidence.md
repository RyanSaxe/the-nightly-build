# Evidence: count-based exploration bonuses (researcher 01)

The sources support the commission's three load-bearing claims. First, undirected exploration reaches the far end of a deep-sea or combination-lock chain with probability 2^−N (A^−H/2 in general) per episode (bsuite §2.2; Osband et al. 2019 §4; Jin et al. 2018 App. A). Second, MBIE-EB adds β/√n(s,a) inside the Bellman equation, and its optimism proof is an induction over value-iteration backups (Strehl and Littman 2008, Eq. (8), Theorem 2, App. B). Third, a Hoeffding bonus on Q-learning gives Õ(√(H⁴SAT)) regret (Jin et al. 2018, Theorem 1). Four findings complicate the angle, and the writer should see them before drafting. (1) On a deterministic chain, optimistic initial values with greedy action choice already reach the goal in polynomial time (Koenig and Simmons 1993; the idealized optimistic agent in Osband et al. 2019 needs Θ(N) episodes). So what defeats the exponential is optimism carried through the backup, and the 1/√N decay is the part Hoeffding sizes for noisy outcomes. (2) β/√N is undefined at N = 0. Both theorems supply the value of an untried pair through optimistic initialization, not through the bonus. (3) An unbiased random walk on a chain whose moves can be undone reaches the goal in polynomial time (Koenig and Simmons, Theorem 2). The exponential needs wrong moves that end or reset the attempt, as in deep sea, or a walk biased toward the wrong action. (4) "Polynomial" can be steep: an optimistic algorithm's learning time grew about as N⁵ on a chain (Osband and Van Roy 2017, Fig. 9). The evidence is thin in one place. No source I opened reports episodes-to-goal for a count-bonus agent on a deterministic deep-sea chain, so the writer's run must supply that number.

## Sources

### Strehl and Littman (2008), MBIE and MBIE-EB

```text
URL:         https://doi.org/10.1016/j.jcss.2007.08.009
             (Journal of Computer and System Sciences 74(8):1309–1331. ScienceDirect
             returned 403 to automated requests and I did not get past it. No arXiv or
             author-hosted copy found. Copy read: the published journal PDF posted on a
             UC Irvine course page,
             https://www.ics.uci.edu/~dechter/courses/ics-295/winter-2018/papers/2008-littman-aij-main.pdf,
             whose header and pagination match the journal, 1309–1331.)
Kind:        primary. The authors define MBIE-EB and prove its sample-complexity bound.
Establishes: firsthand: the MBIE-EB bonus, its constant β, the PAC-MDP theorem, the
             optimism proof, the RiverSwim and SixArms experiments and their tuned constants.
Paraphrase:  MBIE-EB keeps an empirical reward R̂ and transition model T̂ built from the
             first m visits of each (s,a). At every timestep it solves an augmented Bellman
             equation by value iteration and acts greedily on the solution. Pairs never
             tried get Q̃ = 1/(1−γ). Theorem 2: with the stated β and m, the agent is
             ε-optimal from its current state on all but polynomially many timesteps,
             with probability at least 1−δ. Lemma 7 (optimism) is proved by induction over
             value-iteration steps: if the next-state values are optimistic and the bonus
             covers the one-step sampling error, the backed-up value is optimistic.
Locators:    §1.2 p.1310 (rewards assumed in [0,1]; no value exceeds 1/(1−γ));
             §2 Definitions 1–2 p.1312 (sample complexity of exploration; PAC-MDP);
             §3 p.1313 (Q̃_0(s,a) = 1/(1−γ); counts n(s,a) stop at m);
             §3.1.3 p.1314 (Q̃ = 1/(1−γ) when n(s,a) = 0, "optimistic initialization");
             §3.2 Eq. (8) p.1316; §4.3.3 Lemma 7 p.1320; Theorem 2 p.1321 with proof to
             p.1322, Eqs. (17)–(18); §4.3.4 p.1322 (Õ form, Kakade lower bound);
             §6 pp.1326–1328 (experiments, Fig. 1 RiverSwim and SixArms, Figs. 2–3);
             App. B pp.1330–1331 (Lemma 7 proof, Eqs. (B.1)–(B.3)).
```

Exact statements, in the source's notation (M = ⟨S, A, T, R, γ⟩, rewards in [0, 1]):

- Eq. (8), §3.2 p.1316: Q̃(s,a) = R̂(s,a) + γ Σ_{s'} T̂(s'|s,a) max_{a'} Q̃(s',a') + β/√n(s,a). Here "R̂ and T̂ form the empirical model based on the first m experiences for each state-action pair … and β is a constant provided as input to the algorithm."
- §3.1.3 p.1314: "we simply define Q̃(s,a) = 1/(1 − γ) for those (s,a) for which n(s,a) = 0, a process referred to as optimistic initialization." App. B uses Q̃^(0) = 1/(1−γ) as the base case for MBIE-EB.
- Theorem 2, p.1321 (quote, because the wording is the evidence): "Suppose that ε and δ are two real numbers between 0 and 1 and M = ⟨S, A, T, R, γ⟩ is any MDP. There exists an input m = m(1/ε, 1/δ), satisfying m(1/ε, 1/δ) = O(|S|/(ε²(1−γ)⁴) + 1/(ε²(1−γ)⁴) · ln(|S||A|/(ε(1−γ)δ))), and β = (1/(1 − γ))√(ln(2|S||A|m/δ)/2) such that if MBIE-EB is executed on MDP M, then the following holds. Let A_t denote MBIE-EB's policy at time t and s_t denote the state at time t. With probability at least 1 − δ, V_M^{A_t}(s_t) ⩾ V*_M(s_t) − ε is true for all but O(|S||A|/(ε³(1−γ)⁶) · (|S| + ln(|S||A|/(ε(1−γ)δ))) · ln(1/δ) · ln(1/(ε(1−γ)))) timesteps t."
- §4.3.4 p.1322: ignoring log factors, the Theorem 1 and 2 bound is Õ(|S|²|A|/(ε³(1−γ)⁶)). "This bound matches the bound given by Kakade [10] in the analysis of the R-Max algorithm." The best known lower bound, also Kakade's, is Ω̃(|S||A|/(ε(1−γ))).
- Lemma 7, p.1320: "Suppose MBIE-EB is executed on any MDP M with β = (1/(1 − γ))√(ln(2|S||A|m/δ)/2). Then, with probability at least 1 − δ/2, Q̃(s,a) ⩾ Q*(s,a) will always hold."
- Proof of Lemma 7, App. B p.1330. X_i := r_i + γV*(s_i), with 0 ⩽ X_i ⩽ 1/(1−γ) and E[X_i] = Q*(s,a). Hoeffding gives Pr[E[X_1] − (1/k)Σ_{i=1}^k X_i ⩾ β/√k] ⩽ e^{−2β²(1−γ)²}, and the stated β makes the right side δ/(2|S||A|m). Union bound (B.2): R̂(s,a) + γ Σ_{s'} T̂(s'|s,a)V*(s') − Q*(s,a) ⩾ −β/√k for all timesteps and pairs, with probability ⩾ 1 − δ/2, where k = n_t(s,a). Induction over iterates: Q̃^(i+1)(s,a) = R̂(s,a) + γ Σ_{s'} T̂(s'|s,a) Ṽ^(i)(s') + β/√n(s,a) ⩾ R̂(s,a) + γ Σ_{s'} T̂(s'|s,a) V*(s') + β/√n(s,a) ⩾ Q*(s,a). The first inequality is the inductive hypothesis and the second is (B.2). Footnote 13 assumes value iteration halts after finitely many iterations.
- Inside the proof of Theorem 2 (Eq. (17), p.1321), the analysis requires β/(√m(1−γ)) ⩽ ε₁. A known pair still carries the bonus β/√m, and that bonus must be small on the value scale.
- §6 pp.1326–1328. Experiments use γ = 0.95, the first 5000 steps, value iteration stopped when changes fall below 0.01, and m = ∞ for both MBIE variants. "The MBIE-EB algorithm has one parameter C, which corresponds to β/R_max in Eq. (8)." The best settings from "a broad search" were C = 0.4 on RiverSwim (Fig. 2) and C = 0.8 on SixArms (Fig. 3). RiverSwim has six states. Swimming left with the current reaches the leftmost state and "yields a small reward of five units". Reaching the rightmost state against the current pays "ten thousand units", and swimming right is stochastic. Footnote 3, p.1313: setting m very large or infinite "actually improves the performance of the algorithm when computation is ignored."

### Jin, Allen-Zhu, Bubeck and Jordan (2018), "Is Q-learning Provably Efficient?"

```text
URL:         https://proceedings.neurips.cc/paper/2018/hash/d3b1fb02964aa64e257f9f26a31f72cf-Abstract.html
             (NeurIPS 2018. Copy read: arXiv v1, https://arxiv.org/abs/1807.03765, the only
             arXiv version. I checked the NeurIPS PDF's Algorithm 1 and Theorem 1 against it
             and they match.)
Kind:        primary. The authors define UCB-Hoeffding Q-learning and prove its regret.
Establishes: firsthand: the model-free Hoeffding bonus, the learning rate it needs, the
             regret theorem, a matching-order lower bound, the regret-to-PAC conversion.
             Their App. A also restates the combination-lock argument for ε-greedy, which
             they credit to Koenig and Simmons and Kearns and Singh.
Paraphrase:  Episodic MDP with H steps per episode, step-dependent transitions P_h and
             rewards r_h in [0,1]. Q is initialized to H. After each visit, Q-learning
             updates with the learning rate α_t = (H+1)/(H+t) and adds the bonus
             b_t = c√(H³ι/t) inside the target. With probability 1−p the regret is
             O(√(H⁴SATι)). They call α_t = O(H/t) "essential" and say this choice
             separates their guarantee from "earlier highly inefficient results that
             require exponentially many samples in H" (§1 p.2).
Locators:    §1 p.2 (takeaways: UCB instead of ε-greedy; learning rate O(H/t), not 1/t);
             Table 1 p.3 (ε-greedy Q-learning row Ω(min{T, A^{H/2}}) "if 0 initialized");
             §2 p.4 (setting, regret definition); Algorithm 1 and Eq. (3.1) p.5;
             Theorem 1 p.6; Theorem 2 pp.6–7; Theorem 3 p.7; §3.1 p.7 (PAC conversion);
             Lemma 4.3 pp.9–10 (optimism, proved by induction on h = H, …, 1);
             App. A p.13 (combination lock).
```

Exact statements, in the source's notation (S = |S|, A = |A|, T = KH total steps, ι := log(SAT/p)):

- Algorithm 1, p.5: "1: initialize Q_h(x,a) ← H and N_h(x,a) ← 0 for all (x,a,h) ∈ S × A × [H]. … 5: Take action a_h ← argmax_{a'} Q_h(x_h, a'), and observe x_{h+1}. 6: t = N_h(x_h,a_h) ← N_h(x_h,a_h) + 1; b_t ← c√(H³ι/t). 7: Q_h(x_h,a_h) ← (1 − α_t)Q_h(x_h,a_h) + α_t[r_h(x_h,a_h) + V_{h+1}(x_{h+1}) + b_t]. 8: V_h(x_h) ← min{H, max_{a'∈A} Q_h(x_h,a')}." The count is incremented before the bonus is computed, so t ⩾ 1 and the bonus never divides by zero. Episodes are undiscounted, with V_{H+1} = 0.
- Eq. (3.1), p.5: α_t := (H + 1)/(H + t).
- Theorem 1, p.6 (quote): "There exists an absolute constant c > 0 such that, for any p ∈ (0, 1), if we choose b_t = c√(H³ι/t), then with probability 1 − p, the total regret of Q-learning with UCB-Hoeffding (see Algorithm 1) is at most O(√(H⁴SATι)), where ι := log(SAT/p)." The paper gives no numeric value for c.
- Regret, p.5: Regret(K) = Σ_{k=1}^K [V*_1(x_1^k) − V_1^{π_k}(x_1^k)], with the start state chosen by an adversary.
- Theorem 2, pp.6–7: with a Bernstein-style bonus, regret is O(√(H³SATι) + √(H⁹S³A³)·ι²).
- Theorem 3, p.7: any algorithm has expected regret at least Ω(√(H²SAT)).
- §3.1, p.7: Theorems 1 and 2 find ε-optimal policies in the PAC setting with Õ(H⁵SA/ε²) and Õ(H⁴SA/ε²) samples.
- Lemma 4.3, pp.9–10: with probability at least 1 − p, 0 ⩽ (Q_h^k − Q_h^*)(x,a) ⩽ α_t^0 H + Σ_{i=1}^t α_t^i (V_{h+1}^{k_i} − V_{h+1}^*)(x_{h+1}^{k_i}) + β_t for all (x,a,h,k). The left inequality is optimism, "by induction on h = H, H−1, …, 1". Notation clash: Jin's β_t := 2Σ_{i=1}^t α_t^i b_i ⩽ 4c√(H³ι/t) is a weighted sum of bonuses, not a bonus scale.
- App. A, p.13. Combination lock: a special state s* and a special action a*. For steps h ⩽ H/2, only a* at s* keeps the agent at s*. Any other state or action moves it uniformly over S \ {s*}. The only reward is r_H(s*, a*) = 1. "For this MDP, for the Q-learning algorithm (or its Sarsa variant) with zero initialization, unless the algorithm picks a path with prefix (s*, a*, …, s*, a*), the reward value of the path is always zero and thus the algorithm will not change Q_h(s,a) for any s, a, h. … Unfortunately, this can happen with probability at most A^{−H/2}, and therefore the algorithm must suffer H/2 regret per round unless K ⩾ Ω(A^{H/2})."

### Osband et al. (2019 arXiv; ICLR 2020), "Behaviour Suite for Reinforcement Learning" (bsuite)

```text
URL:         https://arxiv.org/abs/1908.03568  (read v3, the ICLR 2020 camera-ready)
Kind:        primary. The authors define the deep sea environment and run the experiment.
Establishes: firsthand: deep sea's rules, the 2^−N reach probability under uniformly
             random actions, and the result that DQN and A2C fail to solve deep sea within
             10k episodes while Bootstrapped DQN scales.
Paraphrase:  An N×N grid. The agent starts top-left and descends one row per step, so an
             episode lasts N steps. In each state a random but fixed mapping assigns
             actions {0,1} to left and right. Moving right costs 0.01/N per step. Moving
             right at every step earns an extra +1. Uniformly random actions reach the
             reward with probability 2^−N per episode. The score counts runs whose average
             regret drops below 0.9 faster than the 2^N episodes "expected by dithering".
Locators:    §2.2 p.6 (rules and 2^−N; Figure 3 diagram); p.7 Figure 4a–b (scaling plot,
             dashed line at 2^N); App. A.4.1 p.14 (sizes N = [5..50], 10k episodes).
Quote:       "a policy that explores with actions uniformly at random has probability 2^−N
             of reaching the rewarding state in any episode." (§2.2 p.6)
```

### Osband, Van Roy, Russo and Wen (2019), "Deep Exploration via Randomized Value Functions"

```text
URL:         https://jmlr.org/papers/v20/18-339.html  (JMLR 20, 2019, pp. 1–61; copy read:
             arXiv v5, https://arxiv.org/abs/1703.07608, whose header gives the same JMLR
             pagination)
Kind:        primary. The authors define Example 1 and derive learning times for
             each exploration family.
Establishes: firsthand: the (1/2)^N reach probability and expected 2^N episodes for random
             actions; Θ(2^N) for dithering; Θ(N) for an optimistic agent; ∞ for myopic
             exploration (Table 1). Also their critique of count and pseudo-count bonuses.
Paraphrase:  Deep sea with cost 0.01/N for "right" only along the diagonal, and treasure
             (+1) or bomb (−1) in the bottom-right cell. Optimal return is 0.99 with
             treasure. Dithering (Boltzmann; footnote 1 says ε-greedy is similar) moves
             toward the chest only through random perturbations, so it needs Θ(2^N)
             episodes. Myopic exploration (an information bonus for one step) stops moving
             right once it knows the action labels. An agent that assumes treasure until
             disproved, and therefore moves right whenever it knows how, learns within N
             episodes. The minimal expected learning time is (N+1)/2 episodes.
Locators:    §2 pp.5–6 (bonus critique); §4 Example 1 pp.8–9 (Figure 1, p.9); p.10
             (optimal learner within N episodes, expected (N+1)/2; greedy rule Eq. (4.1)
             breaks ties uniformly); pp.10–11 (dithering Θ(2^N), footnote 1 on ε-greedy;
             myopic; optimistic within N); Table 1 p.12.
Quote:       "these approaches add uncertainty bonus that is uncoupled across states, which
             can lead to a substantial negative impact on statistical efficiency"
             (§2 p.6, on density-model and pseudo-count bonuses)
```

### Koenig and Simmons (1993), "Complexity Analysis of Real-Time Reinforcement Learning"

```text
URL:         https://idm-lab.org/bib/abstracts/Koen93a.html  (AAAI-93, pp. 99–105; copy read:
             the author-hosted PDF linked from that page, papers/aaai93.pdf, 8 PDF pages
             without printed page numbers)
Kind:        primary. The authors prove the bounds. It is also the origin Jin et al. cite
             for the combination lock.
Establishes: firsthand: zero-initialized goal-reward Q-learning performs a random walk;
             optimistic initialization (or an action-penalty reward) makes greedy Q-learning
             polynomial, O(en) steps and O(n³) without duplicate actions, tight on a chain
             with reset arcs; a random walk is polynomial on 1-step invertible state spaces.
             Repeats Whitehead (1991) for the exponential random-walk claim and Thrun (1992)
             for counter-based exploration being polynomial.
Paraphrase:  Deterministic, goal-directed domains with n = |S| and e = Σ_s |A(s)|. Q-learning
             with learning rate 1 (footnote 2). Zero-initialized Q-learning with a reward
             only on entering the goal changes no Q-value until it first reaches the goal.
             Undirected exploration then has nothing to go on and performs a random walk,
             which "can be exponential in n" [Whitehead 1991]. With −1 per action and
             zero-initialized Q, or with goal reward and all Q-values set to one (the two
             behave identically when ties break the same way), greedy Q-learning reaches the
             goal in O(en) steps (Theorem 1). Figure 3 is a chain 1…n with arcs back to
             earlier states, on which at least (1/6)n³ − (1/6)n steps may be needed.
             Theorem 2: zero-initialized goal-reward Q-learning, a random walk, reaches the
             goal in O(en) steps on average if every action can be undone in one step.
Locators:    Introduction, PDF p.1 (Whitehead and Thrun summaries); "Q-Learning", PDF p.2
             (Figure 2 algorithm; "undirected" vs "directed" after Thrun);
             "Complexity of Reaching a Goal State", PDF p.3 (random walk);
             "Using a Different Task Representation", PDF pp.3–4 (Definitions 1–2,
             Lemmas 1–2, Theorem 1); Figure 3 PDF p.4; "Using Different Initial Q-values"
             PDF p.4; "Gridworlds", Theorem 2, PDF p.5.
Quote:       "although Q-learning performs undirected exploration, its worst-case complexity
             is polynomial in n" (PDF p.4, about the optimistically initialized case)
```

Exact theorem statements (PDF pp.4–5). Definition 2: an undiscounted Q-learning algorithm with action-penalty representation is "admissible iff its initial Q-values are consistent and its action selection step is 'a := argmax_{a'∈A(s)} Q(s,a')'". Theorem 1: "An admissible Q-learning algorithm with action-penalty representation reaches a goal state and terminates after at most O(en) steps." Theorem 2: "A zero-initialized Q-learning algorithm with goal-reward representation reaches a goal state and terminates in at most O(en) steps on average if the state space is 1-step invertible." A state space is 1-step invertible iff it has no duplicate actions and every action a in s has some a' in succ(s,a) with succ(succ(s,a), a') = s.

### Osband and Van Roy (2017), "Why is Posterior Sampling Better than Optimism for Reinforcement Learning?"

```text
URL:         https://proceedings.mlr.press/v70/osband17a.html  (ICML 2017; copy read: arXiv
             v3, https://arxiv.org/abs/1607.00215)
Kind:        primary for its own experiments and conjecture. It is an interested party:
             the paper argues for posterior sampling over optimism.
Establishes: firsthand: on a stochastic chain with S = H = N, optimistic UCRL2's learning
             time grows with slope ≈5 on a log10–log10 plot, against ≈3 for PSRL; BEB (a
             count bonus) and UCRL2 also scale polynomially until a cap, while ε-greedy fails
             beyond short chains; shrinking the confidence sets does not change the scaling,
             and aggressive shrinking leaves some seeds unconverged.
Paraphrase:  Two actions, left and right, on a chain. Read from Figure 7: "right" succeeds
             with probability 1 − 1/N and otherwise moves left, and rewards are N(0,1) at
             s_1 and N(1,1) at s_N. The text says every policy except always-right has zero
             expected reward. Ten seeds, N = 2..100, up
             to ten million episodes. "Learning time" is the first K at which average regret
             is at most 0.1. They state that inefficient exploration takes Ω(2^N) episodes,
             citing Osband et al. 2014.
Locators:    §5.3 pp.7–8 (Figure 7 chain, p.7; Figure 8 regret curves, p.8; Figure 9 slopes,
             p.8; definition of learning time, p.8); App. D p.14 (Figure 13: BEB, BOLT,
             EpsilonGreedy, GaussianPSRL, PSRL, UCRL2; §D.1 and Figure 14: rescaling).
Quote:       "rescaling for tighter confidence sets can sometimes give better empirical
             performance. However, it does not change the fundamental scaling of the
             algorithm. Also, for aggressive scalings some seeds may not converge at all."
             (App. D.1 p.14)
```

### Bellemare et al. (2016), "Unifying Count-Based Exploration and Intrinsic Motivation"

```text
URL:         https://proceedings.neurips.cc/paper/2016/hash/afda332245e2af431fb7b672a68b659d-Abstract.html
             (NIPS 2016; copy read: arXiv v2, https://arxiv.org/abs/1606.01868)
Kind:        primary for pseudo-counts and their bonus. It restates MBIE-EB (secondary for that).
Establishes: firsthand: the pseudo-count derived from a density model, and the Atari bonus
             form and constant.
Paraphrase:  The pseudo-count N̂_n(x) solves ρ_n(x) = N̂_n(x)/n̂ and ρ'_n(x) = (N̂_n(x)+1)/(n̂+1),
             where ρ'_n is the density model's probability of x after one more observation
             of x. With a tabular empirical model it equals the visit count. The DQN-based
             agent adds R⁺_n(x,a) := β(N̂_n(x) + 0.01)^−1/2 to the reward, with β = 0.05. The
             count is per state only.
Locators:    §1 p.1 (MBIE-EB written as V(x) = max_a [R̂(x,a) + γE_P̂[V(x')] + βN(x,a)^−1/2]);
             §3.1 Eqs. (1)–(2) p.3; §4 Theorem 1 and the Kolter–Ng remark p.5; §6.1 Eq. (4)
             p.6; Montezuma's Revenge, 15 of 24 rooms, p.7; App. C.4 p.16 (A3C+ with
             β = 0.01); App. C.5 pp.17–19 (N̂^−1/2 vs N̂^−1 bonuses).
Quote:       none needed.
```

Pseudo-count, Eq. (2), p.3: N̂_n(x) = ρ_n(x)(1 − ρ'_n(x)) / (ρ'_n(x) − ρ_n(x)) = n̂ ρ_n(x).

### Brafman and Tennenholtz (2002), "R-max"

```text
URL:         https://www.jmlr.org/papers/v3/brafman02a.html  (JMLR 3 (2002) 213–231; PDF read
             from jmlr.org)
Kind:        primary.
Establishes: firsthand: R-max's optimistic fictitious model and its polynomial-time guarantee.
Paraphrase:  Every unknown entry is modeled as paying the maximal reward R_max and leading
             to a fictitious absorbing state G_0. The agent follows an optimal T-step
             policy for this model, and an entry becomes known after K_1 visits. Theorem 2:
             with probability at least 1 − δ, it attains expected return within 2ε of the
             best policy whose ε-return mixing time is T, within a number of steps
             polynomial in N, k, T, 1/ε and 1/δ. The paper calls this the "implicit
             explore or exploit" property.
Locators:    §1 p.214 (fictitious model with R_max); §3 pp.218–219 (algorithm: Initialize,
             Compute and Act, Observe and update); §4 Theorem 2 p.220.
```

Theorem 2, p.220 (quote): "Let M be an SG with N states and k actions. Let 0 < δ < 1, and ε > 0 be constants. Denote the policies for M whose ε-return mixing time is T by Π_M(ε, T), and denote the optimal expected return achievable by such policies by Opt(Π_M(ε, T)). Then, with probability of no less than 1 − δ the R-max algorithm will attain an expected return of Opt_M(Π(ε, T)) − 2ε within a number of steps polynomial in N, k, T, 1/ε, and 1/δ." The paper is written for zero-sum stochastic games (SG), "a model that is more general than Markov Decision Processes" (§1 p.214).

### Kearns and Singh, "Near-Optimal Reinforcement Learning in Polynomial Time" (E3)

```text
URL:         https://www.cis.upenn.edu/~mkearns/papers/reinforcement.pdf  (author-hosted
             preprint dated January 1998; journal version Machine Learning 49 (2002)
             209–232, not read)
Kind:        primary (preprint of the authors' own result).
Establishes: firsthand: E3 and its polynomial main theorem.
Paraphrase:  E3 tracks a set of "known" states. In unknown states it performs "balanced
             wandering". In known states it computes, offline, a T-step policy on the
             partial model that is guaranteed to either exploit or explore. Theorem 3
             (Main Theorem): actions and computation polynomial in 1/ε, 1/δ, N, T and R_max.
Locators:    §5 Theorem 3 (Main Theorem), printed p.10 (PDF p.11); the algorithm is named
             on printed p.21 and its box starts on p.22 (PDF pp.22–23).
```

### Sutton and Barto, Reinforcement Learning: An Introduction, 2nd ed.

```text
URL:         http://incompleteideas.net/book/RLbook2020.pdf  (authors' site; 2020 printing
             of the 2018 second edition)
Kind:        primary for Dyna-Q+ (Sutton introduced Dyna, and the book defines the Dyna-Q+
             bonus). Secondary for its remarks on E3 and R-max.
Establishes: firsthand: the Dyna-Q+ bonus r + κ√τ applied in planning updates; the exercise
             contrasting a bonus inside value updates with a bonus used only in action
             selection; optimistic initial values as a temporary exploration drive.
Paraphrase:  Dyna-Q+ tracks how many time steps τ have passed since each pair was last tried
             in real interaction. "Planning updates are done as if that transition produced a
             reward of r + κ√τ, for some small κ." The bonus grows with time since the last
             try, opposite to a count bonus, and it targets environments that change.
             Footnote 1: untried actions may enter planning, modeled as returning to the same
             state with reward 0. Exercise 8.4 asks whether the bonus must change the value
             estimates, or could be used "solely in action selection", choosing the a that
             maximizes Q(S_t,a) + κ√(τ(S_t,a)). §2.6 calls optimistic initial values "a
             simple trick" whose "drive for exploration is inherently temporary".
Locators:    §8.3 pp.166–168 (Examples 8.2–8.3, Figures 8.4–8.5; bonus on p.168; Exercise
             8.4 p.168; footnote 1 p.168); §2.6 pp.34–35; Bibliographical and Historical
             Remarks 8.3, p.192 (E3 and R-max).
Quote:       "if the modeled reward for a transition is r, and the transition has not been
             tried in τ time steps, then planning updates are done as if that transition
             produced a reward of r + κ√τ, for some small κ." (p.168)
```

S&B, Remarks 8.3, p.192: E3 and R-max "take the idea of exploration bonuses and optimistic initialization to its logical extreme, in which all incompletely explored choices are assumed maximally rewarding … guaranteed to find a near-optimal solution in time polynomial in the number of states and actions. This is usually too slow for practical algorithms but is probably the best that can be done in the worst case." They date R-max 2003.

### Mapping to the commission's β/√N(s,a)

| Source | Bonus as written | Count | What plays the role of β | Where the bonus enters | Untried pair (N = 0) |
|---|---|---|---|---|---|
| MBIE-EB (Strehl and Littman 2008, Eq. (8)) | β/√n(s,a) | n(s,a): visits to (s,a), capped at m | β = (1/(1−γ))√(ln(2\|S\|\|A\|m/δ)/2) in the theorem; tuned C = β/R_max in the experiments (0.4, 0.8) | added to R̂(s,a) inside the empirical Bellman equation, solved by value iteration every step | Q̃(s,a) = 1/(1−γ) |
| UCB-Hoeffding Q-learning (Jin et al. 2018, Alg. 1) | b_t = c√(H³ι/t) | t = N_h(x,a) after incrementing (one count per step h) | c√(H³ι), with ι = log(SAT/p) and c an unspecified absolute constant | added inside the one-step Q-learning target, with α_t = (H+1)/(H+t) and V clipped at H | Q_h(x,a) = H at start |
| Pseudo-count bonus (Bellemare et al. 2016, Eq. (4)) | β(N̂_n(x) + 0.01)^−1/2 | pseudo-count of the state x only | β = 0.05 (DQN), 0.01 (A3C+) | added to the environment reward | the +0.01 keeps the bonus finite |
| Dyna-Q+ (S&B §8.3) | κ√τ | τ: time steps since the pair was last tried (grows) | κ, "small" | added to the modeled reward in planning updates only | untried actions allowed in planning, modeled as a self-loop with reward 0 |
| UCB1 (course, `ucb-and-regret`) | √(2 ln t / N_t(a)) | N_t(a) | √(2 ln t), which grows with t | action selection only | each arm pulled once first |

Both theorems size the bonus with Hoeffding, as UCB1 does. MBIE-EB's Hoeffding step uses values in [0, 1/(1−γ)], so the width is scaled by 1/(1−γ). Its confidence level is the fixed δ/(2|S||A|m), where UCB1 uses a schedule in t, so its β is a constant (App. B p.1330). For a deterministic chain where state k can only be reached at step k, Jin's per-step counts N_h(x,a) equal N(x,a). Jin's episodes are undiscounted with horizon H, so a chain episode of length N corresponds to H = N.

## Contradictions

1. **Optimism, not the count's decay, is what beats the exponential on a deterministic chain.** Koenig and Simmons prove that greedy Q-learning with optimistic initial values reaches the goal in O(en) steps, O(n³) without duplicate actions, with no bonus at all (Theorem 1 and "Using Different Initial Q-values", PDF p.4). Osband et al. 2019's optimistic agent learns deep sea within N episodes (p.11, Table 1 p.12). R-max is the same idea (p.214), and Sutton and Barto group bonuses and optimistic initialization together (p.192). The 1/√n shape comes from Hoeffding on a noisy one-step target (Strehl and Littman App. B p.1330), so it matters when one visit does not settle a pair's outcome. The commission's chain is deterministic. My inference, not tested by any source: a removal test that keeps optimistic initialization and drops the decaying bonus may still succeed on that chain, and the page should not attribute that success to the 1/√N term. The commission's mechanism, optimism carried back through Bellman backups, is what MBIE-EB's Lemma 7 proof shows, and it survives.

2. **The bonus of an untried pair is not defined by β/√N.** At N = 0 the formula divides by zero. MBIE-EB sets Q̃ = 1/(1−γ) for n(s,a) = 0 (§3.1.3 p.1314; base case in App. B p.1330). Jin initializes Q_h = H and computes the bonus only after a visit (Alg. 1 lines 1, 6). Bellemare adds 0.01 inside the root (Eq. (4)). Dyna-Q+ lets untried actions into planning with a modeled reward of 0 (S&B footnote 1 p.168). My reasoning, not a source claim: a model-free agent that adds β/√N to the reward only after visiting, starting from Q = 0, gives every tried action a positive value and leaves untried actions at 0, so greedy choice would not try the untried action at the frontier. The commission's phrase "the bonus of an untried pair many steps away" needs one of these devices on the page.

3. **"Plans its way" describes model-based bonuses literally. For Q-learning, the bonus moves back one step per update.** MBIE-EB re-solves Eq. (8) by value iteration every timestep (§3.2, §4.2), so a change at the frontier reaches every upstream pair at once. Dyna-Q+ spreads the bonus through planning updates. Jin's model-free agent moves it back one backup per visit. The paper calls its learning rate α_t = O(H/t) "essential" and says the choice is "crucial to obtain regret that is not exponential in H" (§1 p.2; p.5 after Eq. (3.1)). Uniform 1/t weights would let stale next-state values hurt the Q estimate (§4 p.8).

4. **The exponential needs irreversible mistakes or a walk biased toward the wrong action.** Koenig and Simmons, Theorem 2 (PDF p.5): a zero-initialized random walk reaches the goal in O(en) steps on average if every action can be undone in one step. Deep sea gets the exponential because an episode has exactly N steps, so one move away from the diagonal ends the attempt (bsuite §2.2; Osband et al. 2019 p.8). Jin's combination lock gets it because a wrong action sends the agent uniformly over S \ {s*} (App. A). If the commission's "turn back" moves the agent one cell left without ending the episode, an unbiased random walk is polynomial. ε-greedy with the wrong action as its greedy choice is a biased walk, and the writer has to derive that case. No source I opened derives it.

5. **Polynomial can be steep, and optimism can be far slower than alternatives.** Osband and Van Roy 2017, Fig. 9 p.8: log10 learning time against log10 N has slope ≈5 for UCRL2, ≈4 for Gaussian PSRL and ≈3 for PSRL. Fig. 8 p.8 and the text say PSRL is "many orders of magnitude more efficient than UCRL2". Osband et al. 2019 (§2 p.6) argue that bonuses "uncoupled across states" hurt statistical efficiency. MBIE-EB's own bound is Õ(|S|²|A|/(ε³(1−γ)⁶)) (§4.3.4). These sources favor posterior sampling, their authors' method. What they report from their own runs is evidence; their preference for posterior sampling is not.

6. **The theorem's β does not work as a practical setting.** From Eq. (18): β = (1/(1−γ))√(ln(2|S||A|m/δ)/2) exceeds the largest possible value, 1/(1−γ), whenever ln(2|S||A|m/δ) > 2. That holds for any δ < 1 once |S||A|m ⩾ 4, so a once-visited pair's bonus alone exceeds every value in the MDP (my arithmetic from Eq. (18)). The authors' own experiments instead tuned C = β/R_max to 0.4 and 0.8 by broad search (§6 p.1328). Bellemare et al. tuned β to 0.05 and 0.01. Jin gives no number for c. On the other side, too small a β fails: in Osband and Van Roy's rescaling sweep, "for aggressive scalings some seeds may not converge at all" (App. D.1 p.14). That supports the commission's permitted limit, β too small to overcome the tempting reward, but on a stochastic chain and for UCRL2 and the Bayesian algorithms, not for β/√N Q-learning.

7. **PAC-MDP counts timesteps, not episodes to first reach the goal.** Strehl and Littman, Definition 1 p.1312: sample complexity is the number of timesteps on one long trajectory, with no resets, at which the policy is not ε-optimal from the current state. Turning this into "episodes until the agent first reaches the far end grow polynomially" takes an argument the writer has to state. One version: until the goal is found, every timestep is non-ε-optimal if ε is below the goal's value gap. Jin's statement is regret over K episodes, from which the writer can make a similar argument.

8. **Errors and inconsistencies inside sources.**
   - Osband et al. 2019, p.9: "Even for a moderate value of N = 50, this is over a quintillion episodes." In fact 2^50 = 1,125,899,906,842,624 ≈ 1.13 × 10^15, a quadrillion. A quintillion (10^18) is about 2^60. Do not repeat the source's word.
   - Osband et al. 2019, p.12: the text says pure exploitation and myopic approaches "require Θ(2^N) episodes", while Table 1 on the same page lists ∞ for both. The p.10–11 discussion supports ∞ ("unlikely to ever learn an optimal policy").
   - bsuite: §2.2 runs N = 10, 12, …, 50, while App. A.4.1 lists N = [5..50].
   - The deep sea variants differ. In bsuite, right costs 0.01/N in every state and +1 is paid for going right at every step. In Osband et al. 2019, right costs 0.01/N only on the diagonal and the chest holds +1 or −1.
   - Sutton and Barto date R-max 2003. The JMLR header says "Published 10/02", volume 3 (2002).

9. **The exponent of the count matters (reported, not verified).** Bellemare et al. (§4 p.5) report that Kolter and Ng (2009) showed no algorithm with a bonus at most βN^−1 can guarantee PAC-MDP optimality. Their Atari comparison found the N̂^−1/2 bonus ahead of N̂^−1 at 200 million frames, and they "hypothesize" that the N̂^−1 bonus decays too abruptly (App. C.5 p.19). I could not open Kolter and Ng, so this is one retelling.

10. **The textbook anchor is a different bonus.** The Dyna-Q+ bonus κ√τ grows with time since the last try, for environments that change (S&B p.168). It is not a count bonus. S&B Exercise 8.4 does pose the commission's question: bonus inside value updates, or bonus used only to choose actions. Osband et al. 2019's "myopic exploration", which rewards one-step information without propagating it, never learns deep sea (pp.10–11, Table 1). That is the closest source statement that a bonus left out of the backup fails on the chain.

## Numbers

```text
Figure: 2^−N probability per episode that uniformly random actions reach the deep sea reward
Owner:  Osband et al., bsuite, §2.2 p.6; also Osband et al. 2019 p.9 ("(1/2)^N")
Scope:  deep sea of size N (N×N grid, N steps per episode), two actions

Figure: 2^N expected episodes before observing the chest under random actions
Owner:  Osband et al. 2019, p.9
Scope:  Example 1, size N

Figure: Θ(2^N) dithering; Θ(N) optimistic; Θ(N) randomized; ∞ pure exploitation and myopic;
        Θ(N) optimal, with expected (N+1)/2
Owner:  Osband et al. 2019, Table 1 p.12; (N+1)/2 on p.10
Scope:  expected episodes to learn an optimal policy in Example 1

Figure: A^−H/2 upper bound on the probability of the rewarding path; ε-greedy Q-learning
        regret Ω(min{T, A^{H/2}}) when zero-initialized
Owner:  Jin et al. 2018, App. A p.13; Table 1 p.3
Scope:  combination lock, A actions, horizon H; K episodes, T = KH steps

Figure: b_t = c√(H³ι/t); α_t = (H+1)/(H+t); ι = log(SAT/p); Q initialized to H
Owner:  Jin et al. 2018, Algorithm 1 and Eq. (3.1) p.5
Scope:  t = visits to (x,a) at step h, including the current one

Figure: regret O(√(H⁴SATι)) with probability 1−p (UCB-Hoeffding); O(√(H³SATι) + √(H⁹S³A³)·ι²)
        (UCB-Bernstein); lower bound Ω(√(H²SAT)); PAC Õ(H⁵SA/ε²) and Õ(H⁴SA/ε²) samples
Owner:  Jin et al. 2018, Theorems 1–3 pp.6–7; §3.1 p.7
Scope:  episodic tabular MDP, rewards in [0,1], T total steps

Figure: β = (1/(1−γ))√(ln(2|S||A|m/δ)/2)
Owner:  Strehl and Littman 2008, Theorem 2 p.1321, Eq. (18)
Scope:  rewards in [0,1]; m visits used per pair; failure probability δ

Figure: all but O(|S||A|/(ε³(1−γ)⁶) · (|S| + ln(|S||A|/(ε(1−γ)δ))) · ln(1/δ) · ln(1/(ε(1−γ))))
        non-ε-optimal timesteps, with probability ≥ 1−δ; Õ(|S|²|A|/(ε³(1−γ)⁶)) ignoring logs;
        lower bound Ω̃(|S||A|/(ε(1−γ))) (Kakade, as reported)
Owner:  Strehl and Littman 2008, Theorem 2 p.1321; §4.3.4 p.1322
Scope:  one continuing trajectory, discounted, any finite MDP

Figure: m = O(|S|/(ε²(1−γ)⁴) + 1/(ε²(1−γ)⁴) · ln(|S||A|/(ε(1−γ)δ)))
Owner:  Strehl and Littman 2008, Theorem 2 p.1321
Scope:  visits after which a pair's model stops updating

Figure: C = β/R_max = 0.4 (RiverSwim), 0.8 (SixArms); γ = 0.95; first 5000 steps; m = ∞
Owner:  Strehl and Littman 2008, §6 pp.1326–1328, Figs. 2–3
Scope:  best settings from a broad parameter search

Figure: RiverSwim: 6 states; leftmost reward 5; rightmost reward 10,000; start in state 1 or 2
Owner:  Strehl and Littman 2008, §6 p.1327, Fig. 1
Scope:  stochastic chain; taken from their earlier paper [19]

Figure: β = 0.05 with a +0.01 offset (Double DQN agent); β = 0.01 (A3C+, and in App. C.5)
Owner:  Bellemare et al. 2016, Eq. (4) p.6; App. C.4 p.16; App. C.5 p.19
Scope:  Atari 2600, pseudo-counts over states

Figure: O(en) steps; O(n³) with no duplicate actions; at least (1/6)n³ − (1/6)n steps on the
        Figure 3 chain
Owner:  Koenig and Simmons 1993, Theorem 1 and Figure 3, PDF p.4
Scope:  deterministic goal-reaching, optimistic or action-penalty Q-learning, greedy action
        choice, n states, e state-action pairs, learning rate 1

Figure: slopes ≈5 (UCRL2), ≈4 (Gaussian PSRL), ≈3 (PSRL) of log10 learning time against log10 N
Owner:  Osband and Van Roy 2017, Figure 9 p.8
Scope:  stochastic chain, S = H = N, N = 2..100, 10 seeds, up to 10^7 episodes; learning time =
        first K with average regret ≤ 0.1

Figure: deep sea sweep N = 10, 12, …, 50 (main text) or [5..50] (appendix); 10k episodes;
        right-move cost 0.01/N; bonus +1
Owner:  Osband et al., bsuite, §2.2 p.6; App. A.4.1 p.14
Scope:  per-run average regret; score = share of runs that beat 2^N episodes
```

## Limits

- No source I opened states ε-greedy's per-episode reach probability when the greedy action is the wrong one, (ε/|A|)^N for a deep-sea-style chain. Sources give 2^−N for uniform random actions (bsuite; Osband et al. 2019), A^−H/2 for the zero-initialized combination lock (Jin App. A), and Θ(2^N) for dithering, with ε-greedy only in a footnote saying "a similar observation holds" (Osband et al. 2019, fn. 1 p.11). The writer's derivation must carry the ε-greedy formula.
- No source reports episodes-to-goal for a count-bonus agent (MBIE-EB, or Q-learning with β/√N added to the reward) on a deterministic deep-sea chain. The nearest are the idealized optimistic agent's Θ(N) (Osband et al. 2019), and BEB and UCRL2 on a stochastic chain (Osband and Van Roy 2017, Figs. 9 and 13). The run must supply the polynomial growth.
- No theorem I opened covers the commission's likely agent: model-free Q-learning with a fixed β/√N added to the reward, a constant or 1/N step size, and discounting. Jin's guarantee needs α_t = (H+1)/(H+t), Q initialized to H, V clipped at H and b_t = c√(H³ι/t) with c unspecified. MBIE-EB is model-based and solves its model every step. On the page, the guarantee has to be stated for those algorithms, not transferred to the lesson's code.
- I read Strehl and Littman from a copy of the published article on a UC Irvine course page, not an author-hosted or arXiv copy. ScienceDirect returned 403 to automated requests, and I found no author copy. The header and pagination (JCSS 74, 1309–1331) match the journal, and the URL recorded is the DOI.
- I did not open Whitehead (1991) or Thrun (1992). Their claims appear here only as Koenig and Simmons report them: random walks can take exponential time, and counter-based directed exploration is polynomial.
- I did not open Kolter and Ng (2009). The icml.cc link returned 404 and no author copy turned up. The "βN^−1 bonus is not PAC-MDP" claim rests on Bellemare et al.'s retelling.
- For E3 I read only the authors' January 1998 preprint, not the 2002 Machine Learning version. The pointer should cite the journal version, and its wording may differ from the preprint.
- R-max's Theorem 2 says "polynomial" without exponents. For an explicit R-max-class bound, the best source here is Strehl and Littman's statement that their Õ(|S|²|A|/(ε³(1−γ)⁶)) matches Kakade's R-max analysis (§4.3.4), which is a retelling of Kakade.

## Source assets

```text
Asset: bsuite Figure 3, the deep sea grid diagram (boat top-left, chest bottom-right,
       left/right arrows), §2.2 p.6. The same drawing is Figure 1 in Osband et al. 2019, p.9.
Shows: the N×N geometry, that each step descends one row, and why a single "left" ends any
       chance of the chest.
Crop:  keep the 1…N row and column labels, boat and chest; omit the page caption text.

Asset: bsuite Figure 4b, "Examining learning scaling. Dashed line at 2^N for reference", p.7.
Shows: episodes until average regret < 0.9 against deep sea size for A2C (actor_critic_rnn),
       DQN and Bootstrapped DQN. DQN and A2C sit at the 10k cap from N = 10; Bootstrapped
       DQN rises slowly to N = 50.
Crop:  keep all three panels, the axis labels and the dashed 2^N curve; the summary-score
       bar chart (4a) can go.

Asset: Osband et al. 2019, Table 1, p.12.
Shows: expected episodes to learn deep sea by exploration family (optimal, pure
       exploitation, myopic, dithering, optimistic, randomized).
Crop:  whole table with its caption. Note the text/table mismatch in Contradictions 8.

Asset: Strehl and Littman 2008, Eq. (8), §3.2 p.1316.
Shows: the MBIE-EB augmented Bellman equation, with the bonus inside the backup.
Crop:  the single displayed equation and the sentence defining R̂, T̂ and β.

Asset: Strehl and Littman 2008, Figure 1 (top), RiverSwim, p.1327.
Shows: a published chain with a small reward at one end, a large reward at the other and a
       costly "swim right"; a stochastic cousin of the commission's chain.
Crop:  RiverSwim only (top half); omit SixArms.

Asset: Jin et al. 2018, Algorithm 1 box, p.5.
Shows: the eight-line UCB-Hoeffding Q-learning loop: optimistic initialization to H, count
       increment, bonus inside the target, clipping at H.
Crop:  the full algorithm box.

Asset: Koenig and Simmons 1993, Figure 3, "A worst-case example", PDF p.4.
Shows: a chain 1…n with arcs back to earlier states, the shape on which random walks are
       slow and optimistic Q-learning needs Θ(n³) steps.
Crop:  the diagram with "start" and "goal" labels.

Asset: Osband and Van Roy 2017, Figure 9, p.8.
Shows: log10 learning time against log10 N with fitted slopes 5, 4, 3 for UCRL2, Gaussian
       PSRL and PSRL; polynomial growth read off as a slope.
Crop:  the plot with legend and slope labels; mention in the caption that the chain is
       stochastic (Figure 7, p.7).

Asset: Osband and Van Roy 2017, Figure 13, App. D p.14.
Shows: log episodes before average regret < 0.1 against log chain length for BEB, BOLT,
       EpsilonGreedy, GaussianPSRL, PSRL and UCRL2. Count-bonus BEB rises on a straight line
       until a cap. EpsilonGreedy fails beyond short chains.
Crop:  keep the BEB, EpsilonGreedy and UCRL2 panels and the learnSuccess legend; the
       logarithm base is not stated on the axis, so do not quote values from it.

Bellemare et al. 2016: none this lesson needs (its Montezuma's Revenge room map, Figure 3
p.7, belongs to the next lesson).
Brafman and Tennenholtz 2002: None found.
Kearns and Singh preprint: None found.
Sutton and Barto §8.3: Figure 8.5 (shortcut maze) shows Dyna-Q+ against Dyna-Q on a
changing maze, not a count bonus. None found for this lesson.
```

## Discarded

```text
https://www.jmlr.org/papers/volume10/strehl09a/strehl09a.pdf: Strehl, Li and Littman (2009),
    "Reinforcement Learning in Finite MDPs: PAC Analysis". Read far enough to see that it
    covers R-max, Delayed Q-learning and lower bounds, not the MBIE-EB theorem the commission
    names. It would add a second R-max bound, which the pointer does not need.
https://www.sciencedirect.com/science/article/pii/S0022000008000767: publisher page for
    Strehl and Littman; HTTP 403 to automated requests (gated, not dead). Recorded by DOI
    instead.
https://icml.cc/Conferences/2009/papers/447.pdf: wrong paper (Welling, "Herding Dynamical
    Weights to Learn"), opened while looking for Kolter and Ng.
https://icml.cc/imls/conferences/2009/papers/332.pdf: Kolter and Ng (2009); HTTP 404, not read.
https://openreview.net/forum?id=rygf-kSYwH: bsuite's ICLR page sits behind a browser check;
    arXiv v3 (the camera-ready) used instead.
```
