# Evidence record: reinforcement-learning/ucb-and-regret (researcher 01)

The sources support every step the commission asks the page to derive, in its
exact published form. Auer, Cesa-Bianchi and Fischer (2002) define UCB1 with the
index x̄_j + √(2 ln n / n_j), where n is the total number of plays so far and n_j
the plays of machine j. For rewards with support in [0, 1] they prove
E[T_i(n)] ≤ 8 ln n / Δ_i² + 1 + π²/3 from a Chernoff–Hoeffding bound of the form
P{S_n ≥ nμ + a} ≤ e^(−2a²/n), and they write the regret as Σ_j Δ_j E[T_j(n)].
Lattimore and Szepesvári state the same decomposition as Lemma 4.5. Their UCB
theorem carries different constants (16 log n / Δ_i and 3 Σ Δ_i) because it
assumes 1-subgaussian rewards and a confidence level tied to a known horizon, and
their Section 7.3 says so. Sutton and Barto's Section 2.7 uses c√(ln t / N_t(a)),
and their Figure 2.4 runs c = 2 on unit-variance Gaussian rewards. That is neither
UCB1's constant (c = √2) nor its reward assumption, although their bibliographic
note calls the rule UCB1. The angle's contrast between ε-greedy and UCB1 holds
only for a fixed ε. The same 2002 paper proves logarithmic regret for an ε-greedy
whose ε decays like 1/n when it is given a lower bound on the smallest gap, and
in the paper's own experiments a tuned decaying ε-greedy "performs almost always
best". The record is thin on two originals. Lai and Robbins (1985) and Hoeffding
(1963) were not opened, and what is recorded about them comes from the 2002 paper
and the two textbooks. Gymnasium 1.4.0 ships no bandit environment.

## Sources

### 1. Auer, Cesa-Bianchi and Fischer (2002), "Finite-time Analysis of the Multiarmed Bandit Problem"

```text
URL:         https://doi.org/10.1023/A:1013689704352 (publisher record: Machine
             Learning 47(2–3):235–256, 2002, Kluwer). The typeset journal version
             is free on Cesa-Bianchi's University of Milan page:
             https://homes.di.unimi.it/~cesabian/Pubblicazioni/ml-02.pdf
             (read in full there; the Springer page answers automated requests
             with a login redirect).
Kind:        primary. The authors introduce UCB1 and prove Theorem 1, so they own
             the algorithm, the bound and its constants. Secondary for what it
             reports of Lai and Robbins (1985) and Agrawal (1995).
Establishes: firsthand: the UCB1 rule, Theorem 1 and its proof, the
             Chernoff–Hoeffding form the proof uses, the regret identity (5),
             the ε_n-greedy result (Theorem 3), and the experiments of Section 4.
             Repeats: the Lai–Robbins rate (1) and lower bound.
Paraphrase:  see the itemized statements below; each gives the exact form.
Locators:    pages are the journal's printed pages 235–256.
```

Authors as the paper prints them (p. 235): Peter Auer, University of Technology
Graz, Austria; Nicolò Cesa-Bianchi, DTI, University of Milan, Crema, Italy; Paul
Fischer, Lehrstuhl Informatik II, Universität Dortmund, Germany. A preliminary
version appeared at ICML 1998, pp. 100–108 (footnote, p. 235).

Exact statements, in the paper's notation:

- **Setting (pp. 235–236).** K machines; plays of machine i give i.i.d. rewards
  X_{i,1}, X_{i,2}, … with unknown mean μ_i, independent across machines.
  T_i(n) is the number of times machine i has been played during the first n
  plays.
- **Regret definition (p. 236).** "the regret of A after n plays is defined by
  μ*n − μ_j Σ_{j=1}^K E[T_j(n)] where μ* = max_{1≤i≤K} μ_i". As typeset, μ_j
  sits outside the sum; the intended expression is μ*n − Σ_j μ_j E[T_j(n)], which
  is how eq. (5) on p. 241 uses it.
- **Gap (p. 237).** Δ_i = μ* − μ_i.
- **UCB1, Figure 1 (p. 237).** "Initialization: Play each machine once. Loop:
  Play machine j that maximizes x̄_j + √(2 ln n / n_j), where x̄_j is the average
  reward obtained from machine j, n_j is the number of times machine j has been
  played so far, and n is the overall number of plays done so far."
- **Theorem 1 (p. 237).** "For all K > 1, if policy UCB1 is run on K machines
  having arbitrary reward distributions P_1, …, P_K with support in [0, 1], then
  its expected regret after any number n of plays is at most
  [8 Σ_{i:μ_i<μ*} (ln n / Δ_i)] + (1 + π²/3)(Σ_{j=1}^K Δ_j)
  where μ_1, …, μ_K are the expected values of P_1, …, P_K." The bound holds for
  every n, and UCB1 takes no horizon as input (p. 237: "uniformly over n and
  without any preliminary knowledge about the reward distributions (apart from
  the fact that their support is in [0, 1])").
- **Pull-count bound, eq. (2) (p. 238).** "for any suboptimal machine j,
  E[T_j(n)] ≤ (8/Δ_j²) ln n plus a small constant." The proof's final line
  (p. 243) gives the constant: E[T_i(n)] ≤ 8 ln n / Δ_i² + 1 + π²/3.
- **Comparison with Lai–Robbins (p. 238).** "The leading constant 8/Δ_i² is worse
  than the corresponding constant 1/D(p_j‖p*) in Lai and Robbins' result (1). In
  fact, one can show that D(p_j‖p*) ≥ 2Δ_j² where the constant 2 is the best
  possible." UCB2 (Theorem 2) brings the leading constant arbitrarily close to
  1/(2Δ_j²).
- **Fixed ε (p. 239).** Quoted because the paper asserts it without proof:
  "Clearly, the constant exploration probability ε causes a linear (rather than
  logarithmic) growth in the regret."
- **ε_n-greedy, Figure 3 and Theorem 3 (pp. 239–240).** Parameters c > 0 and
  0 < d < 1; ε_n = min{1, cK/(d²n)}; with probability 1 − ε_n play the machine
  with the highest current average, otherwise a random arm. Theorem 3 requires
  0 < d ≤ min_{i:μ_i<μ*} Δ_i and bounds the probability of choosing a suboptimal
  machine at play n. The Remark (p. 240): for c > 5 the bound is of order
  c/(d²n) + o(1/n), and "unlike Theorems 1 and 2, here we need to know a lower
  bound d on the difference between the reward expectations of the best and the
  second best machine."
- **Weaker assumptions (p. 241).** Theorems 1–3 also hold when rewards are
  dependent across machines, and when a single arm's rewards satisfy only
  E[X_{i,t} | X_{i,1}, …, X_{i,t−1}] = μ_i.
- **Regret identity, eq. (5) (p. 241).** "the regret after n plays can be written
  as Σ_{j:μ_j<μ*} Δ_j E[T_j(n)]. So we can bound the regret by simply bounding
  each E[T_j(n)]."
- **Fact 1, Chernoff–Hoeffding bound (p. 242).** "Let X_1, …, X_n be random
  variables with common range [0, 1] and such that E[X_t | X_1, …, X_{t−1}] = μ.
  Let S_n = X_1 + ··· + X_n. Then for all a ≥ 0
  P{S_n ≥ nμ + a} ≤ e^(−2a²/n) and P{S_n ≤ nμ − a} ≤ e^(−2a²/n)."
  The paper cites these as standard, "see, e.g., the appendix of Pollard, 1984"
  (p. 241). It does not cite Hoeffding (1963) at this point.
- **Proof of Theorem 1 (pp. 242–243), step by step.**
  1. c_{t,s} = √((2 ln t)/s). ℓ is an arbitrary positive integer.
  2. T_i(n) = 1 + Σ_{t=K+1}^n {I_t = i} ≤ ℓ + Σ_{t=K+1}^n {I_t = i, T_i(t−1) ≥ ℓ}.
  3. Machine i is played at t only if
     X̄*_{T*(t−1)} + c_{t−1,T*(t−1)} ≤ X̄_{i,T_i(t−1)} + c_{t−1,T_i(t−1)}; the
     proof bounds this by a min over 0 < s < t and a max over ℓ ≤ s_i < t.
  4. Eq. (6): T_i(n) ≤ ℓ + Σ_{t=1}^∞ Σ_{s=1}^{t−1} Σ_{s_i=ℓ}^{t−1}
     {X̄*_s + c_{t,s} ≤ X̄_{i,s_i} + c_{t,s_i}}.
  5. That event implies at least one of (7) X̄*_s ≤ μ* − c_{t,s},
     (8) X̄_{i,s_i} ≥ μ_i + c_{t,s_i}, (9) μ* < μ_i + 2c_{t,s_i}.
  6. By Fact 1, P(7) ≤ e^(−4 ln t) = t^(−4) and P(8) ≤ e^(−4 ln t) = t^(−4).
     (With a = s·c_{t,s}, Fact 1 gives e^(−2s c²_{t,s}) = e^(−4 ln t).)
  7. "For ℓ = ⌈(8 ln n)/Δ_i²⌉, (9) is false": μ* − μ_i − 2c_{t,s_i} =
     μ* − μ_i − 2√(2(ln t)/s_i) ≥ μ* − μ_i − Δ_i = 0 for s_i ≥ (8 ln n)/Δ_i².
  8. E[T_i(n)] ≤ ⌈8 ln n/Δ_i²⌉ + Σ_{t=1}^∞ Σ_{s=1}^{t} Σ_{s_i=1}^{t} 2t^(−4)
     ≤ 8 ln n/Δ_i² + 1 + π²/3.
  The last step is not spelled out. Arithmetic: the triple sum is
  Σ_t t²·2t^(−4) = 2 Σ_t t^(−2) = 2·π²/6 = π²/3, and ⌈x⌉ ≤ x + 1.
- **Experiments (Section 4, pp. 245–249).** UCB1-TUNED replaces √(2 ln n / n_j)
  with √((ln n / n_j) min{1/4, V_j(n_j)}), where V_j(s) is the sample variance
  plus √(2 ln t / s); "performs substantially better than UCB1 in essentially
  all of our experiments. However, we are not able to prove a regret bound"
  (p. 245). The compared policies are UCB1-TUNED, UCB2 and ε_n-GREEDY on
  Bernoulli arms, 100,000 plays averaged over 100 runs (pp. 245–246). Plain UCB1
  does not appear in Figures 6–12. Summary (p. 247): "An optimally tuned
  εn-GREEDY performs almost always best", with exceptions on distributions 12
  and 14 "because εn-GREEDY explores uniformly over all machines, thus the policy
  is hurt if there are several nonoptimal machines, especially when their reward
  expectations differ a lot"; untuned, its performance "degrades rapidly". On
  parameter choice (p. 246): "If a parameter is chosen too small, then the regret
  grows linearly (exponentially in the semi-logarithmic plot)."

### 2. Lattimore and Szepesvári, *Bandit Algorithms* (Cambridge University Press, 2020), free online edition

```text
URL:         https://tor-lattimore.com/downloads/book/book.pdf (file dated
             2024-08-12 in the directory listing at
             https://tor-lattimore.com/downloads/book/)
Kind:        primary for its own lemmas, theorems, exercises and definitions,
             which the authors state and prove. Secondary for history and for
             what it reports of Auer et al. (2002) and Lai and Robbins (1985).
Establishes: firsthand: the regret definition (4.1), Lemma 4.5, Corollary 5.5
             and Hoeffding's inequality (5.8) as stated there, Algorithm 3 and
             Theorems 7.1, 7.2, Algorithm 6 and Theorem 8.1, Exercise 6.7 on
             ε-greedy, Theorem 16.2 and Table 16.1. Repeats: Lai–Robbins
             attribution and history.
Paraphrase:  see below.
Locators:    page numbers are the free online edition's. Its title page says
             the content matches the print edition "except that minor typos are
             corrected here" and that "the page numbers do not match between the
             versions". Theorem, lemma and equation numbers are the stable
             locators.
```

Exact statements:

- **Regret, eq. (4.1) (§4.4, p. 60).** R_n(π, ν) = nμ*(ν) − E[Σ_{t=1}^n X_t],
  with μ*(ν) = max_a μ_a(ν).
- **Lemma 4.5, regret decomposition lemma (§4.5, p. 62; proof p. 63).** "For any
  policy π and stochastic bandit environment ν with A finite or countable and
  horizon n ∈ N, the regret R_n of policy π in ν satisfies
  R_n = Σ_{a∈A} Δ_a E[T_a(n)]." (4.5). Definitions on p. 62:
  Δ_a(ν) = μ*(ν) − μ_a(ν), the suboptimality gap; T_a(t) = Σ_{s=1}^t I{A_s = a},
  the number of times a was chosen by the end of round t. The proof (p. 63)
  writes R_n = Σ_a Σ_t E[(μ* − X_t) I{A_t = a}] (4.6) and uses
  E[(μ* − X_t) I{A_t = a} | A_t] = I{A_t = a} Δ_a.
- **Origin of the decomposition (§4.9, p. 68).** Its "origin is hard to
  pinpoint"; it does not appear in Robbins (1952) "but does appear in the work of
  Lai and Robbins [1985]."
- **Random regret and pseudo-regret (§4.8 note 4, pp. 67–68).**
  R̂_n = nμ* − Σ_t X_t (random regret) and R̄_n = nμ* − Σ_t μ_{A_t}
  (pseudo-regret); the pseudo-regret "filters" out the reward noise.
- **Corollary 5.5 (§5.3, p. 78).** If X_i − μ are independent and σ-subgaussian,
  then for ε ≥ 0, P(μ̂ ≥ μ + ε) ≤ exp(−nε²/(2σ²)) and
  P(μ̂ ≤ μ − ε) ≤ exp(−nε²/(2σ²)), with μ̂ = (1/n) Σ_t X_t. Deviation form (5.6),
  p. 78: with probability at least 1 − δ, μ ≤ μ̂ + √(2σ² log(1/δ)/n).
- **Bounded variables are subgaussian (Example 5.6(c), p. 79).** A zero-mean X
  in [a, b] almost surely is (b − a)/2-subgaussian, so rewards in [0, 1] are
  1/2-subgaussian.
- **Hoeffding's inequality, eq. (5.8) (§5.4 note 4, p. 80).** For independent
  X_t ∈ [a_t, b_t], P((1/n) Σ_t (X_t − E[X_t]) ≥ ε) ≤
  exp(−2n²ε² / Σ_t (b_t − a_t)²). Hoeffding's lemma, stated there:
  M_X(λ) ≤ exp(λ²(b − a)²/8) for zero-mean X in [a, b]. Exercise 5.11 (p. 84)
  asks for both proofs. With a_t = 0, b_t = 1 and a = nε this is Auer et al.'s
  Fact 1 for independent variables.
- **ε-greedy (Exercise 6.7, p. 98).** For 1-subgaussian rewards and k ≥ 2 arms,
  ε-greedy chooses each arm once, then the empirical best with probability 1 − ε_t
  and a uniformly random arm otherwise. (a) "if ε_t = ε > 0, then
  lim_{n→∞} R_n/n = (ε/k) Σ_{i=1}^k Δ_i." (b) With
  ε_t = min{1, Ck/(tΔ²_min)}, R_n ≤ C′ Σ_i (Δ_i + (Δ_i/Δ²_min)
  log max{e, nΔ²_min/k}). Section 6.3 (p. 96) credits Auer et al. (2002) with
  the analysis of ε-greedy with slowly decreasing exploration.
- **UCB index, eqs. (7.1)–(7.2) and Algorithm 3 (§7.1, p. 103).**
  UCB_i(t − 1, δ) = ∞ if T_i(t − 1) = 0, otherwise
  μ̂_i(t − 1) + √(2 log(1/δ) / T_i(t − 1)). Algorithm 3, UCB(δ): for t = 1, …, n
  choose A_t = argmax_i UCB_i(t − 1, δ).
- **Theorem 7.1 (p. 105; proof pp. 105–108).** "Consider UCB as shown in
  Algorithm 3 on a stochastic k-armed 1-subgaussian bandit problem. For any
  horizon n, if δ = 1/n², then R_n ≤ 3 Σ_{i=1}^k Δ_i + Σ_{i:Δ_i>0} 16 log(n)/Δ_i."
  The proof fixes a good event G_i, sets u_i = ⌈2 log(1/δ)/((1 − c)²Δ_i²)⌉ and
  chooses c = 1/2, giving E[T_i(n)] ≤ 3 + 16 log(n)/Δ_i² (p. 108).
- **Theorem 7.2 (p. 108).** With δ = 1/n², on 1-subgaussian bandits,
  R_n ≤ 8√(nk log(n)) + 3 Σ_{i=1}^k Δ_i.
- **Differences from UCB1, stated by the book (§7.3, p. 111).** "The version of
  UCB discussed here is most similar to that analysed by Auer et al. [2002a]
  under the name UCB1, but that algorithm used t rather than n in the confidence
  level"; Auer et al. consider pay-offs "confined to the [0, 1] interval, which
  are ensured to be 1/2-subgaussian"; "The basic structure of the proof of our
  Theorem 7.1 is essentially the same as that of theorem 1 of Auer et al.
  [2002a]." Note 1 of §7.2 (p. 110): δ = 1/n² requires the horizon in advance.
- **Theorem 8.1, anytime UCB (§8.1, pp. 117–118).** Algorithm 6: choose each arm
  once, then A_t = argmax_i μ̂_i(t − 1) + √(2 log f(t) / T_i(t − 1)) with
  f(t) = 1 + t log²(t). For any 1-subgaussian bandit, (8.2):
  limsup_{n→∞} R_n / log(n) ≤ Σ_{i:Δ_i>0} 2/Δ_i. §8.2 note 2 (p. 120): for
  Gaussian rewards a finer analysis allows f(t) = t.
- **Theorem 16.2, asymptotic lower bound (§16.1, p. 207).** Definition 16.1: π is
  consistent over E if R_n(π, ν)/n^p → 0 for all ν ∈ E and all p > 0. For
  E = M_1 × ··· × M_k and π consistent over E,
  liminf_{n→∞} R_n / log(n) ≥ Σ_{i:Δ_i>0} Δ_i / d_inf(P_i, μ*, M_i), where
  d_inf(P, μ*, M) = inf_{P′∈M} {D(P, P′) : μ(P′) > μ*}. Table 16.1 (p. 209):
  for the Bernoulli family, d_inf = μ log(μ/μ*) + (1 − μ) log((1 − μ)/(1 − μ*)).
  §16.4 (p. 211): asymptotic optimality via consistency "first appeared in the
  seminal paper by Lai and Robbins [1985]".
- **Thompson sampling pointer.** Chapter 36, "Thompson Sampling", begins p. 460.
  The bibliography lists W. Thompson, "On the likelihood that one unknown
  probability exceeds another in view of the evidence of two samples",
  Biometrika 25(3/4):285–294, 1933.

### 3. Sutton and Barto, *Reinforcement Learning: An Introduction*, second edition (MIT Press, 2018; © 2018, 2020)

```text
URL:         http://incompleteideas.net/book/RLbook2020.pdf (authors' site;
             CC BY-NC-ND 2.0 as stated on the copyright page)
Kind:        primary for its own UCB rule, testbed and figures. Secondary for
             its attribution of UCB1 to Auer et al.
Establishes: firsthand: eq. (2.10), its definitions, the 10-armed testbed,
             Figures 2.4 and 2.6, and the authors' view on extending UCB beyond
             bandits. Repeats: the UCB1 attribution.
Paraphrase:  see below.
Locators:    printed page numbers of the 2020 PDF (PDF page = printed + 22).
```

- **Bandits as the single-state case (Part I introduction, p. 23).** "the special
  case of the reinforcement learning problem in which there is only a single
  state, called bandit problems." Chapter 2 opening (p. 25) calls the setting
  nonassociative, "one that does not involve learning to act in more than one
  situation."
- **ε-greedy definition (§2.2, pp. 27–28).** With small probability ε the agent
  selects "randomly from among all the actions with equal probability,
  independently of the action-value estimates."
- **10-armed testbed (§2.3, pp. 28–29).** 2000 randomly generated 10-armed
  problems; q*(a) drawn from a normal distribution with mean 0 and variance 1;
  the reward R_t is drawn from a normal distribution with mean q*(A_t) and
  variance 1; runs of 1000 time steps; results averaged over 2000 runs.
- **UCB rule, eq. (2.10) (§2.7, p. 35).** A_t = argmax_a [Q_t(a) + c√(ln t / N_t(a))],
  "where ln t denotes the natural logarithm of t", N_t(a) is "the number of times
  that action a has been selected prior to time t", and "the number c > 0
  controls the degree of exploration. If N_t(a) = 0, then a is considered to be a
  maximizing action" (p. 36). The brief's check is confirmed: the rule is
  c√(ln t / N_t(a)).
- **Figure 2.4 (p. 36).** Average reward over 1000 steps on the testbed, curves
  labeled "UCB c = 2" and "ε-greedy ε = 0.1". Caption: UCB "generally performs
  better than ε-greedy action selection, except in the first k steps, when it
  selects randomly among the as-yet-untried actions." Exercise 2.8 (p. 36) asks
  about the spike at step 11 and hints the spike is less prominent with c = 1.
- **Extension beyond bandits (p. 36).** UCB "is more difficult than ε-greedy to
  extend beyond bandits to the more general reinforcement learning settings",
  citing nonstationarity and large state spaces with function approximation; "In
  these more advanced settings the idea of UCB action selection is usually not
  practical."
- **Figure 2.6, parameter study (§2.10, p. 42).** Average reward over the first
  1000 steps against each method's parameter on a log scale from 1/128 to 4. Read
  off the plot (approximate): UCB's curve is highest at c = 1/2 and c = 1 (about
  1.47) and lower at c = 2 (about 1.38) and c = 4 (about 1.15).
- **Bibliographic note 2.7 (p. 44).** "The UCB algorithm we present here is called
  UCB1 in the literature and was first developed by Auer, Cesa-Bianchi and
  Fischer (2002)." Early upper-confidence work is credited to Lai and Robbins
  (1985), Kaelbling (1993b) and Agrawal (1995).
- **No definition of regret.** "Regret" appears in the book only in two
  reference titles (Agrawal 1995; Dick 2015). The course's textbook anchor does
  not define it.

### 4. Bubeck and Cesa-Bianchi (2012), "Regret Analysis of Stochastic and Nonstochastic Multi-armed Bandit Problems"

```text
URL:         https://arxiv.org/abs/1204.5721 (read v2, 3 Nov 2012; published in
             Foundations and Trends in Machine Learning)
Kind:        primary for its own Theorem 2.1 and proof (the authors state and
             prove the α-UCB bound). Secondary for Lai–Robbins, which its
             Theorem 2.2 is "extracted from" (p. 16).
Establishes: firsthand: definitions (1.1)–(1.3) and (2.1), Hoeffding's lemma in
             the form ψ(λ) = λ²/8, Theorem 2.1 and its three-event proof.
             Repeats: the Lai–Robbins lower bound for Bernoulli arms.
Paraphrase:  see below.
Locators:    printed page numbers of the arXiv PDF (PDF page = printed + 3).
```

Affiliations as printed: Sébastien Bubeck, Department of Operations Research and
Financial Engineering, Princeton University; Nicolò Cesa-Bianchi, Dipartimento di
Informatica, Università degli Studi di Milano.

- **Regret notions (p. 3).** Expected regret (1.2) compares with the arm best on
  the realized reward sequence; pseudo-regret (1.3) compares with the arm best in
  expectation, and R̄_n ≤ E R_n. Pseudo-regret (2.1), p. 8:
  R̄_n = nμ* − E Σ_t μ_{I_t}, rewritten on p. 9 as Σ_i Δ_i E T_i(n). The authors
  choose it because "in general one cannot hope to prove a bound on the expected
  regret (1.2) better than Θ(√n)" (p. 8).
- **Hoeffding's lemma (p. 10).** Condition (2.2), ln E e^(λ(X − EX)) ≤ ψ(λ) for
  λ ≥ 0, holds for X ∈ [0, 1] with ψ(λ) = λ²/8, "known as Hoeffding's lemma". Eq.
  (2.3): P(μ_i − μ̂_{i,s} > ε) ≤ e^(−sψ*(ε)).
- **α-UCB and Theorem 2.1 (pp. 10–11).** Index
  μ̂_{i,T_i(t−1)} + (ψ*)^(−1)(α ln t / T_i(t − 1)). Theorem 2.1: for α > 2,
  R̄_n ≤ Σ_{i:Δ_i>0} (αΔ_i/ψ*(Δ_i/2) ln n + α/(α − 2)). For [0, 1] rewards,
  ψ*(ε) = 2ε², giving (2.4): R̄_n ≤ Σ_{i:Δ_i>0} ((2α/Δ_i) ln n + α/(α − 2)).
  Arithmetic: with ψ*(ε) = 2ε² the bonus is √(α ln t / (2T_i)), so α = 4 is
  UCB1's √(2 ln t / T_i), and (2.4) becomes Σ (8 ln n / Δ_i + 2).
- **Proof structure (pp. 11–12).** I_t = i forces one of (2.5) the optimal arm's
  index ≤ μ*, (2.6) μ̂_{i,T_i(t−1)} > μ_i + (ψ*)^(−1)(α ln t / T_i(t − 1)), or
  (2.7) T_i(t − 1) < α ln n / ψ*(Δ_i/2). With u = α ln n / ψ*(Δ_i/2) (printed
  without a ceiling), E T_i(n) ≤ u + Σ_{t=u+1}^n (P(2.5) + P(2.6)), and a union
  bound over s ≤ t gives P(2.5) ≤ Σ_{s=1}^t t^(−α) = t^(1−α), the same for (2.6).
  This union runs over one sample count, where Auer et al.'s runs over pairs
  (s, s_i).
- **Lower bound, Theorem 2.2 (p. 13).** For a strategy with E T_i(n) = o(n^a) for
  every Bernoulli instance, suboptimal arm and a > 0,
  liminf R̄_n / ln n ≥ Σ_{i:Δ_i>0} Δ_i / kl(μ_i, μ*). Eq. (2.8):
  2(p − q)² ≤ kl(p, q) ≤ (p − q)²/(q(1 − q)).
- **ε-greedy (§2.4.5, pp. 18–19).** Reports Auer et al.: with ε_t = K/(d²t) and
  0 < d < min Δ_i, regret grows like (K ln n)/d², and performance "degrades
  quickly if d is not chosen as a tight lower bound".
- **Improved constants (§2.4.1, p. 16).** A peeling argument extends logarithmic
  regret to any α > 1, where the union-bound proof needs α > 2.

### 5. Gymnasium 1.4.0 package (Farama Foundation)

```text
URL:         https://pypi.org/project/gymnasium/1.4.0/ (wheel
             gymnasium-1.4.0-py3-none-any.whl, uploaded 2026-10-05; latest on
             PyPI at the time of checking)
Kind:        primary. The released package is the authority on what Gymnasium
             ships.
Establishes: firsthand: Gymnasium 1.4.0 registers no bandit environment.
Paraphrase:  The wheel's environment packages are box2d, classic_control,
             mujoco, phys2d, tabular and toy_text. The registry in
             gymnasium/envs/__init__.py registers CartPole, MountainCar,
             MountainCarContinuous, Pendulum, Acrobot, phys2d variants,
             LunarLander, BipedalWalker, CarRacing, Blackjack, FrozenLake,
             CliffWalking (including CliffWalkingSlippery-v1), Taxi-v4, tabular
             Blackjack and CliffWalking, the MuJoCo set and two compatibility
             wrappers. No file name in the wheel contains "bandit", and no
             Python file in it contains the string.
Locators:    gymnasium/envs/__init__.py in the 1.4.0 wheel; file listing.
```

### 6. Gymnasium documentation, "External Environments" page

```text
URL:         https://gymnasium.farama.org/environments/third_party_environments/
Kind:        primary for what Farama lists; it lists third-party packages it does
             not maintain.
Establishes: firsthand: the only bandit entry is Buffalo-Gym. The built-in
             families in the navigation are Classic Control, Box2D, Toy Text,
             MuJoCo and Atari.
Paraphrase:  Under "Other": "Buffalo-Gym: Multi-Armed Bandit Gymnasium", linking
             to https://github.com/foreverska/buffalo-gym.
Locators:    "Other" section.
```

### 7. Buffalo-Gym README

```text
URL:         https://github.com/foreverska/buffalo-gym
Kind:        primary for its own environments (the maintainer's README).
Establishes: firsthand: what the package's bandit environments are.
Paraphrase:  Buffalo-v0 (alias Bandit-v0) is a k-armed bandit with Gaussian
             rewards: "Arm center values are drawn from a normal distribution
             (0, arms)", and each pull adds N(0, 1) noise to the arm's center.
             Other environments are contextual, dueling, infinite-armed, stateful
             and fatigue bandits. MIT licence; 6 stars and no releases on the
             page when checked.
Locators:    README, environment list.
```

## Contradictions

- **Fixed ε against decaying ε.** The commission contrasts "a fixed ε" with UCB1,
  and the sources support that for fixed ε: Auer et al. p. 239 assert linear
  growth, and Lattimore and Szepesvári Exercise 6.7(a) give the slope,
  lim R_n/n = (ε/k) Σ Δ_i. The same sources show an ε-greedy whose ε decays like
  1/t also reaches logarithmic regret (Auer et al. Theorem 3, pp. 239–240; L&S
  Exercise 6.7(b), p. 98; Bubeck and Cesa-Bianchi §2.4.5, pp. 18–19). The cost is
  that it needs a lower bound d on the smallest gap, which UCB1 does not (Auer et
  al. Remark, p. 240). A page that says "ε-greedy has linear regret" without
  "fixed" would be contradicted by the paper that introduced UCB1.
- **UCB1 loses the 2002 paper's own experiments.** UCB1 is not among the policies
  plotted in Section 4. The authors report that UCB1-TUNED beats UCB1 "in
  essentially all of our experiments" (p. 245) and that "an optimally tuned
  εn-GREEDY performs almost always best" (p. 247), except where several
  suboptimal arms have widely different means (distributions 12 and 14). The
  theory favours UCB1 because it needs no tuning and no gap knowledge, not
  because it wins every run.
- **Sutton and Barto's constant and reward model.** Their bibliographic note
  (p. 44) calls eq. (2.10) UCB1, but Figure 2.4 uses c = 2, a bonus of
  √(4 ln t / N_t(a)). UCB1's √(2 ln n / n_j) is c = √2. Their testbed rewards are
  unit-variance Gaussians (pp. 28–29), outside Theorem 1's support-in-[0, 1]
  assumption, so Theorem 1 says nothing about Figure 2.4. Their own parameter
  study (Figure 2.6, p. 42) puts UCB's best c on the testbed near 1/2 to 1, not 2.
- **Textbook constants differ from the 2002 constants.** Auer et al. Theorem 1:
  8 ln n / Δ_i per arm plus (1 + π²/3) Σ_j Δ_j, for [0, 1] rewards and the bonus
  √(2 ln n / n_j) with n the plays so far. L&S Theorem 7.1: 16 log(n)/Δ_i per arm
  plus 3 Σ_i Δ_i, for 1-subgaussian rewards and the bonus √(4 log n / T_i(t − 1))
  (δ = 1/n², horizon known in advance). L&S §7.3 (p. 111) names the two
  differences (t against n in the confidence level; [0, 1] rewards are
  1/2-subgaussian), and their proof's c = 1/2 choice sets the 16. L&S Theorem 8.1
  lowers the asymptotic constant to 2/Δ_i per arm for an anytime index with
  log f(t), f(t) = 1 + t log² t. Bubeck and Cesa-Bianchi's α-UCB at α = 4 gives
  8 ln n / Δ_i + 2 per arm. As printed, their Theorem 2.1's additive term
  α/(α − 2) carries no Δ_i factor.
- **Variable names collide with the commission's.** The commission writes the
  bonus as √(2 ln t / n) with n the arm's count. Auer et al. use n for the total
  number of plays and n_j for the count (Figure 1). L&S use t for the round, n for
  the horizon and T_i(t − 1) for the count. Sutton and Barto use t for the time
  step and N_t(a) for the count. There is also an off-by-one. Auer et al.'s index
  at play t uses the plays done so far, t − 1 (their proof writes
  c_{t−1,T_i(t−1)}, p. 242), while Sutton and Barto use ln t at step t with
  N_t(a) counted before t.
- **Regret, pseudo-regret and what a run measures.** Auer et al. and L&S define
  regret as an expectation (Auer p. 236; L&S (4.1)). Bubeck and Cesa-Bianchi call
  the same expectation the pseudo-regret (2.1). L&S use "pseudo-regret" for the
  random quantity nμ* − Σ_t μ_{A_t} (§4.8 note 4). The decomposition is exact for
  Σ_t Δ_{A_t} averaged over runs. A run that scores realized rewards (nμ* − Σ X_t)
  adds reward noise that the decomposition does not contain.
- **Auer et al.'s Theorem 1 proof, step (6).** This is the researcher's reading;
  no source states it, and a search found no erratum. Eq. (6) re-indexes from
  c_{t−1,·} to c_{t,·} while keeping upper limits t − 1. It also extends t to ∞
  before step 7 uses ln t ≤ ln n to rule out (9), which needs t ≤ n. The next
  display sums s and s_i up to t, which covers the dropped terms, and keeping
  t ≤ n until (9) is ruled out repairs the second point. The constant
  8 ln n/Δ_i² + 1 + π²/3 is unaffected. A derivation on the page should keep
  t ≤ n until event (9) is ruled out. Bubeck and Cesa-Bianchi's three-event
  proof (pp. 11–12) does this explicitly by putting ln n in (2.7).
- **Auer et al., Theorem 3's threshold.** The statement (p. 240) says
  n ≥ cK/d; the proof (p. 243) says n ≥ cK/d². This only matters if the page
  states Theorem 3.
- **The lower bound's scope.** Auer et al. (p. 236) report the Lai–Robbins lower
  bound as holding "for any allocation strategy" under "some mild assumptions".
  L&S Theorem 16.2 and Bubeck–Cesa-Bianchi Theorem 2.2 state it only for
  consistent policies (regret o(n^p) on every instance in the class), and it is
  asymptotic. "ln T is the right rate" is true in that sense. A policy tuned to
  one instance can do better on that instance (L&S Figure 16.1 caption,
  "over-specialized" policy, p. 206).
- **Carrying the bonus to states.** Sutton and Barto (p. 36) judge UCB action
  selection "usually not practical" with large state spaces and function
  approximation. The commission's forward link to count bonuses in MDPs runs
  against this textbook view. This lesson only points forward, so the page should
  not claim more than that the next lesson takes it up.

## Numbers

```text
Figure: UCB1 index x̄_j + √(2 ln n / n_j); natural log
Owner:  Auer et al. 2002, Figure 1, p. 237
Scope:  n = total plays so far; n_j = plays of machine j; after one initial play of each machine

Figure: Theorem 1 regret bound 8 Σ_{i:μ_i<μ*} (ln n / Δ_i) + (1 + π²/3) Σ_{j=1}^K Δ_j
Owner:  Auer et al. 2002, Theorem 1, p. 237
Scope:  any K > 1, any n; reward distributions with support in [0, 1]

Figure: E[T_i(n)] ≤ 8 ln n / Δ_i² + 1 + π²/3 (1 + π²/3 ≈ 4.29)
Owner:  Auer et al. 2002, proof of Theorem 1, p. 243
Scope:  each suboptimal machine i; n plays

Figure: ℓ = ⌈(8 ln n) / Δ_i²⌉; per-event probability t^(−4)
Owner:  Auer et al. 2002, p. 243 (ℓ), pp. 242–243 (t^(−4))
Scope:  c_{t,s} = √((2 ln t)/s)

Figure: Chernoff–Hoeffding bound P{S_n ≥ nμ + a} ≤ e^(−2a²/n), and the same for the lower tail
Owner:  Auer et al. 2002, Fact 1, p. 242; same inequality as L&S eq. (5.8), p. 80
Scope:  X_t in [0, 1] with E[X_t | X_1..X_{t−1}] = μ; all a ≥ 0

Figure: D(p_j‖p*) ≥ 2Δ_j², constant 2 best possible
Owner:  Auer et al. 2002, p. 238 (Bubeck–Cesa-Bianchi eq. (2.8) for Bernoulli kl)
Scope:  consequence: UCB1's leading constant 8/Δ² is at least 16 times the Lai–Robbins constant 1/D (researcher arithmetic: 8/Δ² = 16·(1/(2Δ²)) ≥ 16/D)

Figure: ε_n = min{1, cK/(d²n)}; for c > 5, error probability of order c/(d²n) + o(1/n)
Owner:  Auer et al. 2002, Figure 3 (p. 239), Theorem 3 and Remark (p. 240)
Scope:  needs 0 < d ≤ min gap

Figure: fixed ε: lim R_n / n = (ε/k) Σ_i Δ_i
Owner:  Lattimore and Szepesvári, Exercise 6.7(a), p. 98
Scope:  1-subgaussian rewards, k ≥ 2 arms, ε-greedy that explores uniformly over all k arms

Figure: Theorem 7.1: R_n ≤ 3 Σ_i Δ_i + Σ_{i:Δ_i>0} 16 log(n)/Δ_i; E[T_i(n)] ≤ 3 + 16 log(n)/Δ_i²
Owner:  Lattimore and Szepesvári, Theorem 7.1, pp. 105–108
Scope:  1-subgaussian; δ = 1/n² (horizon n known)

Figure: Theorem 7.2: R_n ≤ 8√(nk log n) + 3 Σ_i Δ_i
Owner:  Lattimore and Szepesvári, Theorem 7.2, p. 108
Scope:  1-subgaussian; δ = 1/n²

Figure: limsup R_n / log n ≤ Σ_{i:Δ_i>0} 2/Δ_i
Owner:  Lattimore and Szepesvári, Theorem 8.1, eq. (8.2), p. 118
Scope:  Algorithm 6, f(t) = 1 + t log² t; 1-subgaussian

Figure: α-UCB, [0, 1] rewards: R̄_n ≤ Σ_{i:Δ_i>0} ((2α/Δ_i) ln n + α/(α − 2)); α = 4 is UCB1's bonus
Owner:  Bubeck and Cesa-Bianchi 2012, Theorem 2.1 and eq. (2.4), p. 11
Scope:  α > 2

Figure: Sutton and Barto UCB: c = 2 against ε-greedy ε = 0.1
Owner:  Sutton and Barto, Figure 2.4, p. 36
Scope:  10-armed testbed: k = 10, q*(a) ~ N(0, 1), rewards ~ N(q*(A_t), 1), 1000 steps, 2000 runs (pp. 28–29)

Figure: Auer et al. experiments: 100,000 plays, averaged over 100 runs
Owner:  Auer et al. 2002, p. 246
Scope:  Bernoulli arms; policies UCB1-TUNED, UCB2 (α = 0.001), ε_n-GREEDY; no plain UCB1

Figure: Gymnasium 1.4.0, uploaded to PyPI 2026-10-05; 0 bandit environments registered
Owner:  Gymnasium 1.4.0 wheel on PyPI
Scope:  built-in registry only
```

Full series kept for possible reuse. These are Auer et al.'s Bernoulli instances
(table, p. 245; entries are each arm's probability of reward 1):

```text
Distribution  K   Means
1             2   0.9, 0.6
2             2   0.9, 0.8
3             2   0.55, 0.45
11            10  0.9, 0.6 ×9
12            10  0.9, 0.8, 0.8, 0.8, 0.7, 0.7, 0.7, 0.6, 0.6, 0.6
13            10  0.9, 0.8 ×9
14            10  0.55, 0.45 ×9
```

The paper calls 1 and 11 "easy" and 3 and 14 "hard" (p. 246). Distribution 12 is
the shape the commission describes: one close gap (0.1) and farther gaps (0.2,
0.3).

Researcher arithmetic from Theorem 1's per-arm bound, 8 ln n/Δ² + 1 + π²/3,
with the Bernoulli Lai–Robbins count ln n / kl(μ, μ*) for comparison. Best arm
μ* = 0.9, as in distribution 12. Both columns are bounds or asymptotic rates,
not run results.

```text
Arm mean  Gap  kl(μ, 0.9)  2Δ²    Thm 1 bound n=10^3 / 10^4 / 10^5   ln n / kl at n=10^3 / 10^4 / 10^5
0.8       0.1  0.0444      0.020  5530 / 7373 / 9215                 156 / 207 / 259
0.7       0.2  0.1537      0.080  1386 / 1846 / 2307                  45 /  60 /  75
0.6       0.3  0.3112      0.180   618 /  823 / 1028                  22 /  30 /  37
```

For a gap of 0.1 the bound exceeds n at n = 1,000 and is 74% of n at
n = 10,000, so on short runs it carries no information about the close arm.

## Limits

- **Lai and Robbins (1985) not opened.** Record: T. L. Lai and Herbert Robbins,
  Department of Statistics, Columbia University; "Asymptotically efficient
  adaptive allocation rules", Advances in Applied Mathematics 6(1):4–22, 1985,
  https://doi.org/10.1016/0196-8858(85)90002-8 (metadata and affiliations from
  OpenAlex; OpenAlex marks it free to read at the publisher). ScienceDirect
  answered the automated fetch with 403, the session's policy blocked a
  browser-style retry, and no repository copy was found. The page's one sentence
  can rest on Auer et al. p. 236 (eq. (1) and the lower-bound sentence), L&S
  Theorem 16.2 (p. 207) and §8.3/§16.4, and Bubeck–Cesa-Bianchi Theorem 2.2
  (p. 13). The original's theorem numbers and exact conditions are unverified.
- **Hoeffding (1963) not opened.** "Probability Inequalities for Sums of Bounded
  Random Variables", JASA 58(301):13–30, https://doi.org/10.1080/01621459.1963.10500830
  (closed access per OpenAlex). The NCSU repository copy of the 1962 Institute of
  Statistics mimeo (ISMS 326) sits behind a bot-detection challenge. The form the
  proof uses is recorded from Auer et al. Fact 1 (which cites Pollard 1984, also
  not opened) and L&S eq. (5.8). The original's theorem number for the inequality
  is not recorded.
- **No source gives UCB1's realized pull-count constant.** Theorem 1 is an upper
  bound. Researcher's inference, not a sourced claim: a suboptimal arm stops
  being pulled once μ_i + √(2 ln t / s) falls below roughly μ*, which suggests
  about 2 ln n / Δ² pulls, a quarter of the bound's 8 ln n / Δ². L&S Theorem 8.1's
  2/Δ_i per arm is for a slightly different index (log f(t) in place of ln t). A
  run that lands far below the bound is consistent with Theorem 1 and does not
  check its constant 8.
- **The (6) observation has no source.** No published erratum or note was found.
  It is recorded under Contradictions as the researcher's reading.
- **Sutton and Barto Figure 2.6 values are read off a plot,** not printed numbers.
- **Bandit Algorithms page numbers** are the free online edition's and differ
  from the Cambridge print edition. Cite theorem, lemma and equation numbers
  where possible.
- **Gymnasium check covers released 1.4.0 only.** The main branch on GitHub was
  not inspected for unreleased additions. Among third-party packages, only the
  one Farama lists was checked: Buffalo-Gym, whose basic bandit has Gaussian
  rewards with randomly drawn centers. It is not a fixed-mean Bernoulli bandit
  and so is outside Theorem 1's [0, 1] assumption. Nothing found argues against
  the lesson writing its own environment.
- **Mention-only items not researched beyond a pointer:** Thompson sampling (L&S
  Chapter 36, p. 460; Thompson 1933 as listed in L&S's bibliography, not opened)
  and count bonuses in MDPs (no sources gathered).
- Everything else the commission and brief asked for was established: the UCB1
  theorem and constants, the Hoeffding form in the proof, the regret
  decomposition in a standard text, the Sutton and Barto rule and its c, and the
  Gymnasium check.

## Source assets

**Auer, Cesa-Bianchi and Fischer (2002)**

```text
Asset: Figure 1, "Sketch of the deterministic policy UCB1" (boxed pseudocode, p. 237)
Shows: the whole algorithm as its authors stated it: one initial play per machine, then the index with n_j and n defined
Crop:  keep the box and its caption; omit Theorem 1 above it, which the page should typeset itself
```

```text
Asset: Figure 7, right panel: regret against plays, semi-log x-axis, distribution 2 (0.9, 0.8) (p. 247)
Shows: an ε_n-GREEDY run with c = 0.05 bending upward while UCB-tuned and UCB2 stay low: a too-small exploration parameter gives regret that grows linearly in plays
Crop:  keep the legend and both axis labels; the caption must say plain UCB1 is not plotted and that the ε-greedy shown has decaying ε
```

**Lattimore and Szepesvári, *Bandit Algorithms***

```text
None found. Figure 7.1 (p. 109) compares UCB with explore-then-commit, which the course has not taught; the rest is equations the page should typeset.
```

**Sutton and Barto, second edition**

```text
Asset: Figure 2.4, UCB c = 2 against ε-greedy ε = 0.1, average reward over 1000 steps (p. 36)
Shows: the course textbook's own comparison, including the spike at step 11 after each arm is tried once
Crop:  keep both curve labels, the axes and the caption; the page must note that c = 2 is not UCB1's √2 and that the rewards are Gaussian
```

```text
Asset: Figure 2.6, parameter study, average reward over the first 1000 steps against parameter value (p. 42)
Shows: UCB's sensitivity to c on the testbed, best near 1/2 to 1
Crop:  keep the UCB and ε-greedy curves and the x-axis with its four parameter symbols; the shared x-axis mixes ε, α, c and Q_0, so the caption must say which symbol each curve uses
```

**Bubeck and Cesa-Bianchi (2012)**

```text
None found. The survey has no figures for this material.
```

**Gymnasium 1.4.0, the External Environments page, Buffalo-Gym**

```text
None found.
```

## Discarded

```text
https://cs.utexas.edu/~shivaram/readings/b2hd-LaiRobbins1985.html: reading-list stub with citation only; its download link points to the list's homepage
https://cs.utexas.edu/~shivaram/readings/b2hd-Hoeffding1963.html: reading-list stub surfaced in search; citation only, no text
https://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.674.1620: CiteSeerX record for Lai–Robbins now redirects to web.archive.org, which did not connect from this session
https://repository.lib.ncsu.edu/bitstream/1840.4/2170/1/ISMS_1962_326.pdf: returns a bot-detection challenge page in place of the Hoeffding mimeo
https://link.springer.com/article/10.1023/A:1013689704352: login redirect; the same typeset article was read from the author-hosted PDF
https://arxiv.org/pdf/2509.21547: seen only as a search-result summary claiming Bubeck and Cesa-Bianchi state UCB1 with a constant 6 in place of 8; not opened, and the survey's §2.2–2.4 give 2α = 8 at α = 4
```
