# Evidence record: reinforcement-learning/the-surrogate-objective (researcher 01)

The primaries cover every step of the commissioned derivation. TRPO (arXiv v5) states the
identity that writes a new policy's return as the old return plus the old policy's advantages
accumulated under the new policy (Eq. 1 and 2), the surrogate that keeps the old policy's state
visitation, with a sentence saying it does so (Eq. 3), the match of value and gradient at the old
parameters (Eq. 4), the KL-penalized lower bound (Eq. 9), the max-KL and average-KL trust regions
(Eq. 11 and 12), the importance-sampled sample form (Eq. 14) and a line search on KL (Appendix C).
Kakade and Langford 2002 own the identity (Lemma 6.1), the first-order result for mixture policies
(Section 4.1, Eq. 4.2) and the conservative policy iteration bound (Theorem 4.1). PPO (arXiv v2)
owns the KL-penalized objective with the adaptive coefficient (Section 4, Eq. 8) and the clipped
objective for the pointer (Eq. 7). It also reports two results the lesson can use. Repeated steps on
the plain policy-gradient loss "often" give "destructively large policy updates" (Section 2.1). The
unconstrained ratio objective scored −0.39 on PPO's normalized benchmark, against 0.68 to 0.74 for
the adaptive KL penalty (Table 1). Stable-Baselines3 2.9.2, the current release, exposes `target_kl`
with a default of None. The documentation does not say what it does. The source shows that once a
sampled KL estimate on a minibatch exceeds 1.5 × `target_kl`, PPO skips every remaining minibatch
step and epoch on that batch. The evidence is thin where the commission needs a number. No source
gives a KL at which the surrogate stops predicting the true improvement. TRPO's δ = 0.01 and PPO's
d_targ values are hyperparameters tuned on MuJoCo tasks, and the bounds are worst-case, so the
lesson's own run has to supply that figure. Two findings bear on the run. The exact gradient match
holds only when the surrogate weights states the way the compared policy gradient does: by the
discounted visitation ρ_π when γ < 1. Nota and Thomas show that common estimators drop that γ^t
weight. Also, TRPO's equation numbers and the constant in its Theorem 1 differ between the PMLR and
arXiv versions.

## Sources

### 1. Schulman, Levine, Moritz, Jordan, Abbeel, "Trust Region Policy Optimization", arXiv v5

```text
URL:         https://arxiv.org/abs/1502.05477v5  (v5, revised 20 Apr 2017; 16-page PDF; read
             Sections 1-7, Section 8.1, Appendix A through Lemma 3, Appendix C)
Kind:        primary. The five authors (UC Berkeley, Department of Electrical Engineering and
             Computer Sciences, per the title block) introduced the surrogate-with-trust-region
             method and own its derivation, Theorem 1 and the practical algorithm. Secondary for
             Kakade and Langford's bound, which Eq. (6) restates in a modified form.
Establishes: firsthand: Eq. (3) surrogate, Eq. (4) first-order match, Theorem 1 / Eq. (9) bound,
             Eq. (11)-(14) trust-region problems, Appendix C line search, delta = 0.01.
             Repeats: the identity Eq. (1) (credited to Kakade & Langford 2002, reproved in
             Appendix A) and the CPI bound Eq. (6).
Locators:    arXiv v5 PDF. Eq. (1)-(6) p. 2; Theorem 1 and Eq. (7)-(11) p. 3; Eq. (12)-(14) p. 4;
             Section 6 p. 5; Eq. (17)-(18) pp. 5-6; Section 8.1 p. 7; Appendix A p. 10;
             Appendix C pp. 13-14.
```

Paraphrase, by locator:

- Setting (Section 2, p. 2): infinite-horizon discounted MDP, finite S and A, reward r(s), γ ∈ (0, 1),
  η(π) = E[Σ_t γ^t r(s_t)]. A_π = Q_π − V_π.
- Eq. (1): η(π̃) = η(π) + E_{s0,a0,…∼π̃}[Σ_t γ^t A_π(s_t, a_t)]. Actions are sampled from π̃; the
  advantage is the old policy's.
- Eq. (2): the same identity summed over states, η(π̃) = η(π) + Σ_s ρ_π̃(s) Σ_a π̃(a|s) A_π(s, a),
  where ρ_π(s) = P(s0 = s) + γP(s1 = s) + γ²P(s2 = s) + … is the unnormalized discounted visitation
  frequency. The text adds that the complex dependence of ρ_π̃ on π̃ makes Eq. (2) hard to optimize
  directly.
- Eq. (3): L_π(π̃) = η(π) + Σ_s ρ_π(s) Σ_a π̃(a|s) A_π(s, a). Quote, because the wording is the
  point the lesson must make: "Note that Lπ uses the visitation frequency ρπ rather than ρπ̃,
  ignoring changes in state visitation density due to changes in the policy."
- Eq. (4): L_{πθ0}(πθ0) = η(πθ0) and ∇θ L_{πθ0}(πθ)|θ=θ0 = ∇θ η(πθ)|θ=θ0, introduced as "Lπ matches
  η to first order (see Kakade & Langford (2002))". Quote: "Equation (4) implies that a
  sufficiently small step πθ0 → π̃ that improves Lπθold will also improve η, but does not give us
  any guidance on how big of a step to take."
- Eq. (5)-(6): the conservative policy iteration mixture π_new = (1 − α)π_old + απ′ with
  π′ = argmax L_πold(π′), and the bound η(π_new) ≥ L_πold(π_new) − (2εγ/(1 − γ)²)α² with
  ε = max_s |E_{a∼π′}[A_π(s, a)]|. The authors say they "modified it to make it slightly weaker but
  simpler" and that it applies only to mixture policies.
- Theorem 1, Eq. (7)-(8), p. 3: with α = D_TV^max(π_old, π_new) (the largest total variation over
  states), η(π_new) ≥ L_πold(π_new) − (4εγ/(1 − γ)²)α², where in this version ε = max_{s,a} |A_π(s, a)|.
- Eq. (9): from D_TV² ≤ D_KL, η(π̃) ≥ L_π(π̃) − C·D_KL^max(π, π̃) with C = 4εγ/(1 − γ)². The gap
  between the true return and the surrogate is bounded by a term linear in the largest per-state KL.
- Algorithm 1 and Eq. (10): maximizing M_i(π) = L_πi(π) − C·D_KL^max(π_i, π) each iteration gives a
  non-decreasing η. The text calls this a minorization-maximization algorithm.
- Section 4, pp. 3-4: with the theory's C "the step sizes would be very small". Eq. (11) replaces the
  penalty with a constraint D_KL^max(θold, θ) ≤ δ ("a trust region constraint"). Eq. (12) replaces the
  max over states with the average KL under ρ_θold, described as "a heuristic approximation which
  considers the average KL divergence". The authors report that the average-KL constraint performed
  similarly to the max-KL one (end of Section 4; Section 8.1 calls the max-KL method somewhat
  slower).
- Section 5, Eq. (13)-(14), p. 4: Eq. (13) expands L. They replace Σ_s ρ_θold(s)[…] by
  (1/(1 − γ)) E_{s∼ρθold}[…] (ρ normalized here), replace A by Q ("only changes the objective by a
  constant"), and importance-sample the action sum with a sampling distribution q:
  Σ_a πθ(a|s) A(s, a) = E_{a∼q}[πθ(a|s)/q(a|s) · A(s, a)]. Eq. (14): maximize
  E_{s∼ρθold, a∼q}[πθ(a|s)/q(a|s) · Q_θold(s, a)] subject to
  E_{s∼ρθold}[D_KL(πθold(·|s) ‖ πθ(·|s))] ≤ δ. Section 5.1 (single path) sets q = πθold.
- Section 6, p. 5, summary bullets: the theory justifies a KL penalty, but the theory's coefficient
  gives "prohibitively small steps", and "Empirically, it is hard to robustly choose the penalty
  coefficient, so we use a hard constraint instead of a penalty". The max-KL constraint is replaced
  by the average.
- Section 7, Eq. (17), pp. 5-6: the natural policy gradient is the special case of Eq. (12) with a
  linear approximation to L and a quadratic approximation to the KL constraint, whose matrix A(θold)
  is the Hessian of the average KL. Update θnew = θold + (1/λ)A(θold)⁻¹∇θL. The authors say
  enforcing the constraint at each update, rather than fixing the step size, "significantly improves
  the algorithm's performance on larger problems". Eq. (18): the standard policy gradient is the same
  linear objective under an ℓ2 constraint ½‖θ − θold‖² ≤ δ.
- Section 8.1, p. 7: "We used δ = 0.01 for all experiments" (locomotion). Table 2 (appendix,
  pp. 15-16) lists Stepsize (D_KL) 0.01.
- Appendix A, p. 10: Lemma 1 (Eq. 19) restates Eq. (1). The proof (Eq. 20-24) writes
  A_π(s, a) = E_{s′}[r(s) + γV_π(s′) − V_π(s)] and telescopes. Eq. (26)-(27) write η(π̃) and L_π(π̃)
  as the same sum of expected advantages Ā(s_t) and show they differ only in whether states are
  sampled under π̃ or π. The informal overview: "Surrogate loss Lπ(π̃) accounts for the the advantage
  of π̃ the first time that it disagrees with π, but not subsequent disagreements. Hence, the error
  in Lπ is due to two or more disagreements between π and π̃, hence, we get an O(α²) correction
  term, where α is the probability of disagreement." (The doubled "the" is in the source.)
- Appendix C, pp. 13-14: search direction s ≈ A⁻¹g by conjugate gradient, largest step
  β = sqrt(2δ / sᵀAs), then a line search on L_θold(θ) − X[D_KL(θold, θ) ≤ δ], where X is 0 when the
  constraint holds and +∞ otherwise: "we shrink β exponentially until the objective improves.
  Without this line search, the algorithm occasionally computes large steps that cause a
  catastrophic degradation of performance."
- Reference list: cites the natural gradient paper as "Kakade, Sham. A natural policy gradient. In
  Advances in Neural Information Processing Systems, pp. 1057–1063. MIT Press, 2002." and Kakade &
  Langford as "ICML, volume 2, pp. 267–274, 2002."

### 2. TRPO, conference version (ICML 2015, PMLR volume 37)

```text
URL:         https://proceedings.mlr.press/v37/schulman15.html  (PDF linked there, 9 pages; read
             Sections 2-5)
Kind:        primary. Same authors, the published conference text.
Establishes: that the conference text differs from arXiv v5 in notation, in equation numbering and
             in the constant of Theorem 1. Nothing here is needed on the page except to avoid
             mixing versions.
Paraphrase:  Written as cost minimization (cost c, "minimize" in every problem). Eq. (3) and (4) carry
             the same numbers and content as arXiv v5. From the bound section onward the numbers
             run one higher than v5: the KL bound is Eq. (10), the max-KL trust region Eq. (12), the
             average-KL problem Eq. (13), the importance-sampled problem Eq. (15). Theorem 1 here uses
             ε = max_s |E_{a∼π′}[A_π(s, a)]| and a constant 2εγ/(1 − γ)² (Eq. 8 and 10); arXiv v5
             uses ε = max_{s,a} |A_π(s, a)| and 4εγ/(1 − γ)².
Locators:    PMLR PDF pp. 2-4: Eq. (6)-(8), Theorem 1, Eq. (10), (12), (13), (15).
```

### 3. Kakade and Langford, "Approximately Optimal Approximate Reinforcement Learning" (ICML 2002)

```text
URL:         https://www.cs.cmu.edu/~jcl/papers/aoarl/Final.pdf  (author-hosted on John Langford's
             CMU page; 8 pages; read in full as page images because the PDF's text layer is garbled)
Kind:        primary. Sham Kakade (Gatsby Computational Neuroscience Unit, UCL) and John Langford
             (Computer Science Department, Carnegie Mellon University), per the title block. They
             own the identity, the policy advantage, conservative policy iteration and its bound.
Establishes: firsthand: Lemma 6.1 (the identity), Eq. (4.2) first-order improvement of a mixture,
             Theorem 4.1 (CPI bound), the CPI algorithm (Section 5).
Locators:    PDF pages (no proceedings page numbers printed). Section 2 p. 2; Eq. (3.2) p. 3;
             Section 4 and 4.1, Eq. (4.1), (4.2), Theorem 4.1 p. 4; Section 5 and Lemma 6.1 p. 6;
             proof of Theorem 4.1 in Section 8 (Appendix) p. 8. Proceedings pages 267-274 per the
             TRPO reference list; I did not see a proceedings copy to map page by page.
```

Paraphrase, by locator:

- Section 2, p. 2: values are normalized, V_π(s) = (1 − γ)E[Σ_t γ^t R(s_t, a_t)], so V and Q lie in
  [0, R] and A lies in [−R, R]. Eq. (2.1) defines the normalized discounted future-state distribution
  d_π,μ(s) = (1 − γ) Σ_t γ^t Pr(s_t = s; π, μ). The writer should not copy these constants into a
  derivation written in TRPO's unnormalized notation.
- Eq. (3.2), p. 3: the policy gradient ∇η_D = Σ_{s,a} d_π,D(s) ∇π(a; s) Q_π(s, a), credited to
  Sutton et al.
- Eq. (4.1), p. 4: the conservative update π_new(a; s) = (1 − α)π(a; s) + απ′(a; s), α ∈ [0, 1].
- Section 4.1, p. 4: the policy advantage 𝔸_π,μ(π′) ≡ E_{s∼d_π,μ}[E_{a∼π′(a;s)}[A_π(s, a)]], an average
  over states visited by the old policy π. "It is straightforward to show that
  ∂η_μ/∂α|_{α=0} = (1/(1 − γ))𝔸_π,μ", so Eq. (4.2): Δη_μ = (α/(1 − γ))𝔸_π,μ(π′) + O(α²). This is the
  first-order statement TRPO's Eq. (4) cites.
- Theorem 4.1, p. 4: with ε = max_s |E_{a∼π′(a;s)}[A_π(s, a)]|, for the mixture update and all
  α ∈ [0, 1], η_μ(π_new) − η_μ(π) ≥ (α/(1 − γ))(𝔸 − 2αγε/(1 − γ(1 − α))).
- Section 5, p. 6: conservative policy iteration repeats: get π′ from a greedy policy chooser,
  estimate 𝔸, stop if it is small, else update by Eq. (4.1) with α = (1 − γ)(𝔸̂ − ε/3)/(4R). The
  estimate samples s ∼ d_π,μ, picks a uniformly, and uses "importance sampling":
  x_i = n_a Q̂_i(s, a)(π′(a; s) − π(a; s)). This is an importance-sampled estimate over actions, with a
  uniform sampling distribution, not the ratio πθ/πθold.
- Lemma 6.1, p. 6: "For any policies π̃ and π and any starting state distribution μ,
  η_μ(π̃) − η_μ(π) = (1/(1 − γ)) E_{(a,s)∼π̃ d_π̃,μ}[A_π(s, a)]", proved by telescoping. The text after
  it names a "measure mismatch": the identity weights advantages by the new policy's state
  distribution.
- Name: neither this paper nor TRPO calls the identity the "performance difference lemma". K&L call
  it Lemma 6.1; TRPO calls it "the following useful identity" (Eq. 1) and Lemma 1 (Appendix A).

### 4. Schulman, Wolski, Dhariwal, Radford, Klimov, "Proximal Policy Optimization Algorithms", arXiv v2

```text
URL:         https://arxiv.org/abs/1707.06347v2  (v2, revised 28 Aug 2017; PDF read Sections 1-6.1)
Kind:        primary for its own objectives, the adaptive KL rule, Algorithm 1 and Table 1
             (authors at OpenAI, per the title block). Secondary where it restates TRPO
             (Eq. 3-5) and where it attributes the ratio objective to conservative policy iteration.
Establishes: firsthand: L^CPI notation (Eq. 6), L^CLIP (Eq. 7), L^KLPEN with the adaptive β rule
             (Eq. 8), Table 1 scores, Figure 2.
Locators:    Section 2.1 and 2.2 p. 2; Section 3 and Eq. (6)-(7) p. 3; Figure 2, Section 4 and
             Eq. (8) p. 4; Section 5 and Algorithm 1 p. 5; Section 6.1 and Table 1 pp. 5-6.
```

Paraphrase, by locator:

- Section 2.1, p. 2, Eq. (1)-(2): ĝ = Ê_t[∇θ log πθ(a_t|s_t) Â_t], obtained by differentiating
  L^PG(θ) = Ê_t[log πθ(a_t|s_t) Â_t]. Quote, because it is PPO's own statement of the problem the
  lesson opens on: "While it is appealing to perform multiple steps of optimization on this loss
  L^PG using the same trajectory, doing so is not well-justified, and empirically it often leads to
  destructively large policy updates (see Section 6.1; results are not shown but were similar or
  worse than the “no clipping or penalty” setting)."
- Section 2.2, p. 2: Eq. (3)-(4) give TRPO in sample form, with the constraint
  Ê_t[KL[πθold(·|s_t), πθ(·|s_t)]] ≤ δ. Eq. (5) is the penalized form Ê_t[r Â − β KL]. The paper says
  the theory "actually suggests using a penalty instead of a constraint", and that TRPO uses a
  constraint "because it is hard to choose a single value of β that performs well across different
  problems—or even within a single problem, where the the characteristics change over the course of
  learning". A fixed β optimized with SGD is "not sufficient".
- Section 3, p. 3: r_t(θ) = πθ(a_t|s_t)/πθold(a_t|s_t), so r(θold) = 1. Eq. (6):
  L^CPI(θ) = Ê_t[r_t(θ) Â_t]. "The superscript CPI refers to conservative policy iteration [KL02],
  where this objective was proposed. Without a constraint, maximization of L^CPI would lead to an
  excessively large policy update". Eq. (7), pointer only: L^CLIP = Ê_t[min(r_t Â_t,
  clip(r_t, 1 − ε, 1 + ε) Â_t)] with ε = 0.2 as the example; L^CLIP equals L^CPI to first order
  around θold.
- Section 4, p. 4, the KL-penalty variant. Quote, because it is the paper's own verdict: "In our
  experiments, we found that the KL penalty performed worse than the clipped surrogate objective,
  however, we've included it here because it's an important baseline." Each policy update:
  optimize Eq. (8), L^KLPEN(θ) = Ê_t[r_t(θ) Â_t − β KL[πθold(·|s_t), πθ(·|s_t)]], with several epochs
  of minibatch SGD; compute d = Ê_t[KL[πθold(·|s_t), πθ(·|s_t)]]; if d < d_targ/1.5 then β ← β/2; if
  d > d_targ × 1.5 then β ← β × 2. The new β is used for the next update. The paper says updates
  where KL "is significantly different from d_targ" occur but "are rare, and β quickly adjusts", that
  1.5 and 2 were "chosen heuristically, but the algorithm is not very sensitive to them", and that
  the initial β "is not important in practice".
- Section 5, Algorithm 1, p. 5: N actors each collect T timesteps; optimize the surrogate on the NT
  timesteps for K epochs with minibatch size M ≤ NT; then θold ← θ.
- Section 6.1, pp. 5-6, Table 1: 7 MuJoCo tasks (HalfCheetah, Hopper, InvertedDoublePendulum,
  InvertedPendulum, Reacher, Swimmer, Walker2d, all v1), 3 seeds each, 1 million timesteps per run.
  Each run is scored by the mean total reward of its last 100 episodes, shifted and scaled per
  environment so that a random policy scores 0 and the best result scores 1, and averaged over the
  21 runs. β was initialized at 1. The no-clipping-or-penalty score is negative because on
  HalfCheetah it ends below the initial random policy. Figures under Numbers.
- Figure 2, p. 4: L^CPI, the clipped term, L^CLIP and Ê_t[KL_t] along a linear interpolation from
  θold to the parameters after one PPO update, first update on Hopper-v1. The caption says the
  updated policy has a KL of about 0.02 from the initial one and that L^CLIP is largest there.

### 5. Kakade, "A Natural Policy Gradient" (NIPS 14, 2001), pointer only

```text
URL:         https://proceedings.neurips.cc/paper/2001/hash/4b86abe48d358ecf194c56c69108433e-Abstract.html
             (proceedings page lists "Advances in Neural Information Processing Systems 14
             (NIPS 2001)"; paper PDF linked there, read Sections 1-2)
Kind:        primary. Sham Kakade (Gatsby Computational Neuroscience Unit, per the title block)
             introduced the natural policy gradient.
Establishes: the natural gradient direction F(θ)⁻¹∇η(θ) with F the state-averaged Fisher matrix.
Paraphrase:  Average-reward setting with ergodic policies. Eq. (2): per-state Fisher matrix
             F_s(θ) = E_{π(a;s,θ)}[∂log π/∂θ_i · ∂log π/∂θ_j]. Eq. (3): F(θ) = E_{ρπ(s)}[F_s(θ)] under the
             stationary distribution. Eq. (4): natural gradient ∇̃η(θ) = F(θ)⁻¹∇η(θ), the steepest
             direction when distance is measured by this metric instead of the identity.
Locators:    Section 2, Eq. (2)-(4), PDF p. 2. TRPO Section 7, Eq. (17) gives the connection to the
             KL trust region in one equation.
```

### 6. Stable-Baselines3 2.9.2 source, `stable_baselines3/ppo/ppo.py`

```text
URL:         https://github.com/DLR-RM/stable-baselines3/blob/v2.9.2/stable_baselines3/ppo/ppo.py#L258-L271
             The github.com page returned 403 from this sandbox (gated, not dead). I read the file
             at the same tag through raw.githubusercontent.com; `git ls-remote` lists
             refs/tags/v2.9.2 at 0cdcd200deef06b9ad0af72f6ddfb07c06c6df39. A reader-clickable copy
             of the same code that loaded here: https://stable-baselines3.readthedocs.io/en/v2.9.2/_modules/stable_baselines3/ppo/ppo.html
             (PPO.train). The master branch file was byte-identical on 2026-12-11.
Kind:        primary. The SB3 maintainers' implementation is the owner of what target_kl does.
Establishes: target_kl exists, defaults to None, and triggers early stopping of the epoch loop.
             Behaviour read from source; I did not run it.
Locators:    line 100 (default); lines 58-61 (docstring); train() lines 184-282: epoch loop
             line 204, KL estimate lines 258-265, stopping test lines 267-271, optimizer step
             line 278, outer break lines 281-282; logging line 290.
```

- Line 100: `target_kl: float | None = None`. Other defaults in the same signature: `n_epochs` 10,
  `batch_size` 64, `n_steps` 2048, `clip_range` 0.2.
- Docstring, lines 58-61, quoted because it is the only description users see: "Limit the KL
  divergence between updates, because the clipping is not enough to prevent large update see issue
  #213 (cf https://github.com/hill-a/stable-baselines/issues/213) By default, there is no limit on
  the kl div."
- What train() does: for each of `n_epochs` epochs, for each minibatch, it computes the ratio and the
  clipped loss. It then computes, without gradient, `approx_kl_div = mean((exp(log_ratio) - 1) -
  log_ratio)` with `log_ratio = log_prob - old_log_prob`. That is the current parameters' log
  probability minus the rollout policy's, on this minibatch only. If `target_kl` is set and
  `approx_kl_div > 1.5 * target_kl`, it sets `continue_training = False`, prints "Early stopping at
  step {epoch} due to reaching max kl" when verbose, and breaks before `optimizer.step()`. The outer
  loop then breaks too.
- Consequences, read from the control flow: the check runs before each minibatch step, so the step
  that pushed KL past the threshold is kept and nothing is rolled back. All remaining minibatches
  and epochs on this batch are skipped, and the next rollout proceeds as usual. The KL is measured
  against the policy that collected the batch, so it accumulates across epochs. Clipping stays on,
  and `target_kl` acts on top of it. SB3's PPO has no KL penalty term. The logged `train/approx_kl`
  is the mean over the last epoch's minibatches, because the list resets each epoch (line 205).

### 7. Stable-Baselines3 2.9.2 documentation, PPO page

```text
URL:         https://stable-baselines3.readthedocs.io/en/v2.9.2/modules/ppo.html#stable_baselines3.ppo.PPO
             (Parameters list, target_kl entry). Page title "Stable Baselines3 2.9.2 documentation".
Kind:        primary (the maintainers' documentation), but less complete than the source.
Establishes: that the documented parameter exists with the docstring text above, and that the docs
             do not mention early stopping, the 1.5 factor or the KL estimator.
Paraphrase:  The page introduction says the main idea of PPO is that "after an update, the new
             policy should be not too far from the old policy. For that, ppo uses clipping to avoid
             too large update." The signature shows target_kl = None. The /en/master/ page is the
             2.10.0a0 development build with the same target_kl text; /en/stable/ returned 404.
Locators:    class PPO signature and its Parameters list.
```

### 8. PyPI release record for stable-baselines3

```text
URL:         https://pypi.org/project/stable-baselines3/2.9.2/
Kind:        primary (the package index record of the maintainers' release).
Establishes: 2.9.2 is the latest release, uploaded 2026-10-26 (PyPI JSON API, checked 2026-12-11).
             The index lists no 2.9.1; the release before 2.9.2 is 2.9.0 (2026-06-15).
Locators:    project page; https://pypi.org/pypi/stable-baselines3/json "info.version".
```

### 9. Schulman, "Approximating KL Divergence" (blog, 2020-03-07)

```text
URL:         http://joschu.net/blog/kl-approx.html
Kind:        primary for the estimator, which its author defines; the SB3 code cites this post.
Establishes: k3 = (r − 1) − log r with r = p(x)/q(x) and x ∼ q is an unbiased, always-positive
             estimator of KL[q, p].
Paraphrase:  In SB3, the samples come from the rollout policy (q = πθold) and r = πθ/πθold, so the
             estimate targets KL(πθold ‖ πθ). TRPO Eq. (14) and PPO Eq. (8) use the same direction.
             SB3's code comment calls it "reverse KL". On a tabular task the lesson can compute the
             exact KL instead, and needs this only if it describes what target_kl measures.
Locators:    definitions of k1, k2, k3 in the first half of the post.
```

### 10. Nota and Thomas, "Is the Policy Gradient a Gradient?" (AAMAS 2020), arXiv v3

```text
URL:         https://arxiv.org/abs/1906.07073v3  (v3, revised 16 Oct 2026; arXiv comment:
             "Corrections and clarifications to mathematical statements, Figure 1, and discussion
             of prior work; main result and original counterexamples retained")
Kind:        primary for its theorem and its literature survey. Chris Nota and Philip S. Thomas,
             College of Information and Computer Sciences, University of Massachusetts Amherst.
Establishes: the commonly implemented policy-gradient update that drops the outer γ^t weight
             need not be the gradient of the discounted objective, or of any function, when γ < 1.
Paraphrase:  Section 3: the discounted policy gradient is E[Σ_t γ^t ψ(S_t, A_t) Q_γ(S_t, A_t)], and
             the usual update E[Σ_t ψ(S_t, A_t) Q_γ(S_t, A_t)] omits γ^t. Theorem 4.4: for every
             γ ∈ [0, 1) there is a finite episodic MDP in which that update is not a gradient. At
             γ = 1 the two coincide, and one-step episodes are unaffected. Section 6: the result
             "does not ... preclude gradients of fixed-batch surrogate objectives, such as those
             used by PPO and TRPO: a surrogate with its data and value estimates held fixed is
             distinct from the field obtained as the sampling policy changes." Section 6.2: all
             eight policy-gradient algorithms in stable-baselines omit explicit outer discount
             weighting in their actor updates.
Locators:    Section 3 p. 2; Theorem 4.4 p. 3; Section 6 and 6.2 pp. 5-6.
```

### 11. Achiam, Held, Tamar, Abbeel, "Constrained Policy Optimization" (ICML 2017)

```text
URL:         https://arxiv.org/abs/1705.10528  (v1, the only version; read Sections 3 and 5)
Kind:        primary for its bounds. Authors at UC Berkeley and OpenAI, per the paper's footnote.
Establishes: a bound on the true improvement in terms of the AVERAGE divergence under the old
             policy's state distribution, which TRPO's theory did not give.
Paraphrase:  d^π(s) = (1 − γ) Σ_t γ^t P(s_t = s | π). Corollary 1, Eq. (5): J(π′) − J(π) ≥
             (1/(1 − γ)) E_{s∼d^π, a∼π′}[A^π(s, a) − (2γε^{π′}/(1 − γ)) D_TV(π′ ‖ π)[s]] with
             ε^{π′} = max_s |E_{a∼π′}[A^π(s, a)]|. The text says the first term uses d^π instead of
             d^{π′} and equals J(π′) − J(π) to first order (citing Kakade & Langford). Corollary 3:
             the bound still holds with E[D_TV] replaced by sqrt(½ E_{s∼d^π}[D_KL(π′ ‖ π)[s]]).
             Section 5.2: "Until now, the particular choice of trust region for (8) was
             heuristically motivated". Proposition 1, Eq. (9): an update with average KL ≤ δ has
             J(π_{k+1}) − J(π_k) ≥ −sqrt(2δ)γε/(1 − γ)².
Locators:    Section 5.1 Theorem 1, Corollary 1 (Eq. 5), Corollary 3, pp. 3-4; Section 5.2,
             Eq. (8)-(9), Proposition 1, p. 4.
```

### 12. Ilyas, Engstrom, Santurkar, Tsipras, Janoos, Rudolph, Madry, "A Closer Look at Deep Policy Gradients" (ICLR 2020)

```text
URL:         https://arxiv.org/abs/1811.02553v4  (v4, ICLR 2020 version; read Section 2.3)
Kind:        primary for its own measurements. Authors at MIT and Two Sigma, per the title block.
Establishes: on deep-RL tasks with sampled estimates, the surrogate can stop predicting the true
             reward for a reason other than policy drift: too few samples.
Paraphrase:  On Humanoid-v2 the surrogate and true-reward landscapes along the update direction
             align early in training. Later the surrogate "becomes much less predictive of the
             true reward in the relevant sample regime", and directions that increase it often
             decrease true reward. With orders of magnitude more samples, TRPO's step direction
             matches the true reward much more closely. PPO's step still often lowers true reward.
Locators:    Section 2.3, "The surrogate objective landscape", p. 6; Figure 6 (TRPO) p. 7;
             Figure 7 (PPO) p. 8.
```

## Contradictions

- **TRPO versions disagree on Theorem 1 and on equation numbers.** arXiv v5 states ε = max_{s,a} |A|
  and C = 4εγ/(1 − γ)². The PMLR conference version states ε = max_s |E_{a∼π′}[A]| and C = 2εγ/(1 −
  γ)², and from the KL bound onward its numbers run one higher (average-KL problem Eq. 13 there,
  Eq. 12 in v5; importance-sampled problem Eq. 15 there, Eq. 14 in v5). It is also written for
  costs and minimization. This record uses v5 throughout. A page that links the PMLR version but
  cites v5 numbers would send the reader to the wrong equation.
- **The exact gradient match depends on the state weighting.** TRPO's surrogate weights states by the
  unnormalized discounted visitation ρ_π (Eq. 3), and Eq. (4) holds for that weighting. PPO's
  Ê_t averages uniformly over collected timesteps (Eq. 1 and 6). With γ < 1 those two weightings
  differ, and Nota and Thomas (Theorem 4.4) show the uniform-timestep update need not be the
  gradient of any function. So a run that compares the surrogate's gradient at θold with the exact
  ∇η will match only if the surrogate uses the same state weighting as the exact gradient: γ^t (or
  ρ_π) weighting when γ < 1, or γ = 1 on an episodic task. TRPO's bounds (Eq. 8 and 9) are stated
  for γ ∈ (0, 1) only, so with γ = 1 the lesson gets the exact match but not TRPO's bound. This is
  the writer's choice to make; the sources settle only what each choice implies.
- **The measure of distance: max KL in the theory, average KL in practice.** TRPO's bound uses the
  largest per-state KL (Eq. 9, 11). The average KL under ρ_θold (Eq. 12) is called "a heuristic
  approximation". CPO later bounds the true improvement with the average KL, but through a square
  root (Corollary 1 and 3) rather than linearly. If the lesson says KL measures how far the policy
  moved, the average-KL version has a guarantee only through CPO's bound. That bound's penalty
  shrinks as the square root of KL, against KL itself in TRPO's Eq. (9), so for small steps it is
  the weaker guarantee.
- **Who proposed the ratio objective.** PPO says L^CPI is the objective "proposed" in conservative
  policy iteration. Kakade and Langford wrote the policy advantage as an expectation over π′
  (Section 4.1) and estimated it with uniform-action importance sampling (Section 5). They did not
  write the ratio πθ/πθold. TRPO's Section 5 writes the explicit importance-sampled form (Eq. 14).
  The commission's attribution of the surrogate-with-trust-region to TRPO matches the sources. The
  first-order idea belongs to Kakade and Langford.
- **Penalty versus constraint.** The theory gives a penalty (TRPO Eq. 9 and 10; PPO Eq. 5). TRPO uses
  a constraint because a penalty coefficient is hard to choose (Section 6). PPO's adaptive β moves
  the coefficient toward a KL target and still occasionally lands far from it (Section 4), and it
  scored below clipping (Table 1). None of this contradicts the commission. It does mean a KL
  penalty with a fixed coefficient does not by itself bound the KL of the step.
- **KL direction.** TRPO Eq. (14), PPO Eq. (8) and SB3's estimator all use KL(πold ‖ πθ). CPO writes
  D_KL(π′ ‖ π), new against old; Corollary 3 holds either way because total variation is symmetric
  and Pinsker's inequality applies in both directions. SB3's code comment calls its estimate "reverse
  KL". The lesson should state the direction once and keep it.
- **SB3 documentation versus source.** The documentation describes `target_kl` only as a limit on KL
  "between updates" and does not say that it stops the epoch loop, or that the threshold is
  1.5 × `target_kl`. Both facts come from the source.
- **Date of the natural gradient paper.** The NeurIPS proceedings page lists it under NIPS 2001.
  TRPO's reference list dates it 2002 (the MIT Press proceedings). The commission's "Kakade 2001"
  matches the proceedings site.
- **A second cause of mismatch.** Ilyas et al. show the surrogate can mispredict the true reward
  because of sampling noise, separately from policy drift. If the lesson estimates the surrogate from
  sampled episodes rather than computing it exactly, part of any measured gap is noise. Exact
  computation on a small tabular task removes this cause.

## Numbers

```text
Figure: δ = 0.01 (KL step size) for all TRPO locomotion experiments
Owner:  TRPO arXiv v5, Section 8.1 p. 7; Table 2 "Stepsize (DKL) 0.01"
Scope:  per policy update, average KL under ρ_θold, MuJoCo swimmer/hopper/walker (2015)

Figure: C = 4εγ/(1 − γ)², ε = max_{s,a} |A_π(s, a)|  (KL-penalty coefficient in the lower bound)
Owner:  TRPO arXiv v5, Theorem 1 (Eq. 8) and Eq. (9), p. 3
Scope:  γ ∈ (0, 1), finite MDP, exact advantages; the bound uses max-over-states KL.
        (PMLR version: C = 2εγ/(1 − γ)² with ε = max_s |E_{a∼π′}[A]|.)

Figure: CPI bound η(π_new) ≥ L(π_new) − (2εγ/(1 − γ)²)α², ε = max_s |E_{a∼π′}[A_π(s, a)]|
Owner:  Kakade & Langford 2002 Theorem 4.1 (original, normalized-value form, p. 4);
        TRPO v5 Eq. (6) restates it "slightly weaker but simpler"
Scope:  mixture policies π_new = (1 − α)π_old + απ′ only

Figure: PPO adaptive-KL rule: halve β if d < d_targ/1.5; double β if d > 1.5 × d_targ; β₀ = 1
Owner:  PPO arXiv v2, Section 4 p. 4; β₀ from Table 1 caption p. 6
Scope:  d = mean KL[πθold, πθ] over the batch after each policy update

Figure: PPO Table 1, average normalized score (random policy = 0, best = 1):
        no clipping or penalty −0.39;
        clipping ε = 0.1: 0.76, ε = 0.2: 0.82, ε = 0.3: 0.70;
        adaptive KL d_targ = 0.003: 0.68, 0.01: 0.74, 0.03: 0.71;
        fixed KL β = 0.3: 0.62, β = 1: 0.71, β = 3: 0.72, β = 10: 0.69
Owner:  PPO arXiv v2, Section 6.1, Table 1, p. 6
Scope:  21 runs (7 MuJoCo v1 tasks × 3 seeds), 1M timesteps each, last-100-episode mean;
        the −0.39 is pulled down by HalfCheetah, where the run ends below the random policy

Figure: KL ≈ 0.02 between θold and the parameters after one PPO update, where L^CLIP peaks
Owner:  PPO arXiv v2, Figure 2 caption, p. 4
Scope:  first policy update on Hopper-v1 with the Section 6.1 hyperparameters; one update

Figure: SB3 PPO stops the epoch loop when the sampled KL on a minibatch exceeds 1.5 × target_kl
Owner:  stable_baselines3/ppo/ppo.py at v2.9.2, lines 267-271
Scope:  per rollout batch; KL measured against the rollout policy; default target_kl = None (off)

Figure: SB3 release checked: 2.9.2, uploaded to PyPI 2026-10-26; master docs build 2.10.0a0
Owner:  PyPI JSON API; Read the Docs page titles
Scope:  checked 2026-12-11

Figure: CPO average-KL trust-region worst case: J(π_{k+1}) − J(π_k) ≥ −sqrt(2δ)γε/(1 − γ)²
Owner:  Achiam et al. 2017, Proposition 1, Eq. (9), p. 4
Scope:  update satisfying average KL ≤ δ under the old policy's states; ε = max_s |E_{a∼π_{k+1}}[A^{π_k}]|
```

## Limits

- No source gives a KL value at which the surrogate stops predicting the true improvement. TRPO's
  δ = 0.01 and PPO's d_targ grid are tuned hyperparameters on MuJoCo tasks, and the bounds (TRPO
  Eq. 9, CPO Corollary 1 and 3) are worst-case. The figure the commission asks for has to come from
  the lesson's own run.
- I did not run Stable-Baselines3. The `target_kl` behaviour is read from the 2.9.2 source.
- The Kakade and Langford PDF carries no proceedings page numbers. Locators are PDF pages plus
  section, equation and lemma numbers; the 267-274 page range comes from TRPO's reference list.
- The github.com page for the SB3 source returned 403 here. Its content was confirmed through the
  raw file at tag v2.9.2 and through the Read the Docs source page.
- Per the brief, I did not read the course's earlier lessons. I cannot say whether the course's
  policy-gradient lesson kept the γ^t factor, which decides whether this lesson's gradient check
  needs discounted state weighting (see Contradictions).
- The commission asked only for pointers on natural gradients and the clipped objective. Neither
  is developed beyond its locator.

## Source assets

TRPO arXiv v5
```text
Asset: None found. The paper has no figure of the surrogate or of the bound; the argument is
       carried by Eq. (2), (3), (4) and (9), which the writer can typeset.
```

TRPO PMLR version
```text
Asset: None found.
```

Kakade and Langford 2002
```text
Asset: None found. Its figures (3.1-3.3) illustrate exploration problems with policy gradients,
       not the identity or the bound.
```

PPO arXiv v2
```text
Asset: Figure 2, p. 4: L^CPI, E_t[clip(r_t, 1−ε, 1+ε)A_t], L^CLIP and E_t[KL_t] plotted against
       the linear interpolation factor from θold (0) to the updated parameters (1), first
       update on Hopper-v1.
Shows: the unclipped ratio surrogate L^CPI keeps rising along the step while the mean KL grows,
       and the clipped objective peaks at a KL of about 0.02. It shows no true-return curve, so
       it cannot show the surrogate diverging from the truth; the lesson's own run has to.
Crop:  keep the legend, the x-axis label and the curves together, with the caption's KL ≈ 0.02
       sentence alongside. Figure 1 on p. 3 is clipping-only and belongs to the PPO lesson.
```

Kakade 2001
```text
Asset: None found.
```

Stable-Baselines3 2.9.2 source and documentation
```text
Asset: None found. Lines 258-271 of ppo.py are better quoted as a code listing than captured.
```

Schulman, "Approximating KL Divergence"
```text
Asset: None found.
```

Nota and Thomas
```text
Asset: None found that this lesson needs. Figure 1 is a two-state counterexample MDP about
       discounting, outside the lesson's idea.
```

Achiam et al. (CPO)
```text
Asset: None found.
```

Ilyas et al.
```text
Asset: Figure 6, p. 7: true-reward and surrogate landscapes for TRPO on Humanoid-v2 along the
       update direction and a random direction, at Step 0 and Step 300 of training, with the
       update computed from few (2,000) or many (10^6) state-action pairs.
Shows: at Step 0 the two landscapes agree in both regimes; at Step 300 they disagree in the
       2,000-pair regime.
Crop:  keep the "Few / Many state-action pairs" headers, the step labels and the
       "Surrogate / True reward" legend; the caption must say the true reward was estimated
       with 10^6 state-action pairs per point. Deep-RL and sampled, so it suits a sentence on
       noise, not the lesson's main figure.
```

## Discarded

```text
https://homes.cs.washington.edu/~sham/papers/rl/aoarl.pdf: a different build of the Kakade and Langford paper (232,770 bytes, GNU Ghostscript 5.50, created 2002-04-23) with a garbled text layer; I used Final.pdf from Langford's CMU page instead.
https://people.eecs.berkeley.edu/~pabbeel/cs287-fa09/readings/KakadeLangford-icml2002.pdf: a course-reading mirror, the same size (236,662 bytes) as the CMU Final.pdf; the author-hosted copy is the better address.
http://hunch.net/~jl/projects/RL/aoarl/Final.pdf: another copy of Final.pdf (same size, 236,662 bytes); the CMU address is used.
https://stable-baselines3.readthedocs.io/en/master/modules/ppo.html: the 2.10.0a0 development build; the record pins the 2.9.2 release page, whose target_kl text is the same.
https://stable-baselines3.readthedocs.io/en/stable/modules/ppo.html: returned 404.
```
