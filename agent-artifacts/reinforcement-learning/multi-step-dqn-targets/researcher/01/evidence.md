# Evidence: reinforcement-learning/multi-step-dqn-targets (researcher 01)

The printed sources carry the whole derivation the commission asks for. Sutton
and Barto print the n-step return for action values (7.4), the off-policy n-step
Sarsa update with the ratio product ρ_{t+1:t+n} (7.10, 7.11), the rule that the
Expected Sarsa form drops the last factor to ρ_{t+1:t+n−1} (p. 150), the
sentence that a zero ratio means the return "should be given zero weight and be
totally ignored" (p. 149), and the tree-backup return (7.16). With a greedy
target policy, the Expected Sarsa form is exactly DQN's n-step target, so the
exact correction is a product of n − 1 ratios over the stored intermediate
actions, and it is zero whenever one of them is not greedy. Rainbow prints the
uncorrected multi-step loss but never says it is uncorrected. Ape-X says it in
words. Rowland, Dabney and Munos prove what the uncorrected target converges to:
the action values of a policy that follows the behaviour policy for n − 1 of
every n steps. That is the formal version of the commission's "mix". Three
points in the commission need correcting. Rainbow's agent acted greedily on a
noisy network (ε = 0), so its data were not ε-greedy. In DQN, a target network
moves reward information back per target copy, not per update. Rainbow has no
note that its target is uncorrected. The evidence is thin on the bias itself. No
primary I found measures the bias of the uncorrected target against ε or data
age in a DQN. The two systematic studies measure performance, and in their tasks
the uncorrected target helped more than its bias hurt: uncorrected n-step was the
component that let DQN gain from larger, older buffers (Fedus et al.), and n = 20
was best in mountain car (Hernandez-Garcia and Sutton). The pilot below shows both effects at
laptop scale and matches the exact fixed point of the uncorrected target.

## Sources

### Sutton and Barto, Reinforcement Learning: An Introduction, 2nd ed.

```text
URL:         http://incompleteideas.net/book/the-book-2nd.html
             (full text: http://incompleteideas.net/book/RLbook2020.pdf)
Kind:        primary. The authors define and own the n-step algorithms and
             equations they present. MIT Press, 2018. The online PDF is the
             corrected text; its page numbers match the printed edition and
             the course's earlier citations (pp. 142-145, 288-291).
Establishes: the n-step action-value return, n-step Sarsa, off-policy n-step
             Sarsa with importance sampling, the Expected Sarsa variant's
             shorter ratio, per-decision control variates, the n-step tree
             backup, Watkins's Q(lambda) cutting traces at the first
             non-greedy action, and the Cliff Walking example.
Paraphrase:  see the per-equation list below.
Locators:    PDF page = printed page + 22.
Quote:       see the quotes below; each is wording the page may quote.
```

Equations and passages, as printed (2020 PDF):

- (7.1), p. 143. G_{t:t+n} = R_{t+1} + γR_{t+2} + ··· + γ^{n−1}R_{t+n} +
  γ^n V_{t+n−1}(S_{t+n}), for n ≥ 1, 0 ≤ t < T − n. If t + n ≥ T, G_{t:t+n} = G_t.
  (7.2), p. 143, is the n-step TD update. The course already taught both in
  `n-step-returns`.
- (7.3), p. 144. The error reduction property: the worst error of the expected
  n-step return is at most γ^n times the worst error of V_{t+n−1}.
- (7.4), p. 146. G_{t:t+n} = R_{t+1} + γR_{t+2} + ··· + γ^{n−1}R_{t+n} +
  γ^n Q_{t+n−1}(S_{t+n}, A_{t+n}), n ≥ 1, 0 ≤ t < T − n, with G_{t:t+n} = G_t if
  t + n ≥ T.
- (7.5), p. 146. Q_{t+n}(S_t, A_t) = Q_{t+n−1}(S_t, A_t) + α[G_{t:t+n} −
  Q_{t+n−1}(S_t, A_t)]. The book calls this n-step Sarsa. Pseudocode box
  "n-step Sarsa for estimating Q ≈ q* or q_π", p. 147.
- Figure 7.4, p. 147. A gridworld path ending at G. One-step Sarsa strengthens
  only the last action, and 10-step Sarsa strengthens the last 10. The caption
  says "much more is learned from the one episode."
- (7.7) and (7.8), p. 148. n-step Expected Sarsa: the same return with the last
  term γ^n V̄_{t+n−1}(S_{t+n}), where V̄_t(s) = Σ_a π(a|s) Q_t(s, a). V̄ of a
  terminal state is 0. With π greedy, V̄(s) = max_a Q(s, a), so (7.7) is the
  n-step target DQN, Rainbow and Ape-X use (derived; the book does not say
  this).
- Section 7.3 opens on p. 148: "Often, π is the greedy policy for the current
  action-value-function estimate, and b is a more exploratory policy, perhaps
  ε-greedy."
- (7.9) and (7.10), p. 148. Off-policy n-step TD weights the update by
  ρ_{t:t+n−1}, and ρ_{t:h} = Π_{k=t}^{min(h, T−1)} π(A_k|S_k) / b(A_k|S_k). The
  book calls ρ the importance sampling ratio and cross-references Eq. 5.3,
  which `off-policy-importance-sampling` taught.
- p. 149, quoted: "if any one of the actions would never be taken by π (i.e.,
  π(Ak|Sk) = 0) then the n-step return should be given zero weight and be
  totally ignored."
- (7.11), p. 149. Off-policy n-step Sarsa: Q_{t+n}(S_t, A_t) = Q_{t+n−1}(S_t, A_t)
  + αρ_{t+1:t+n}[G_{t:t+n} − Q_{t+n−1}(S_t, A_t)]. The ratio starts one step
  later than in (7.9). Quoted: "We do not have to care how likely we were to
  select the action; now that we have selected it we want to learn fully from
  what happens, with importance sampling only for subsequent actions."
  Pseudocode box "Off-policy n-step Sarsa", p. 149, initializes π "to be greedy
  with respect to Q".
- p. 150, quoted: "The off-policy version of n-step Expected Sarsa would use the
  same update as above for n-step Sarsa except that the importance sampling
  ratio would have one less factor in it. That is, the above equation would use
  ρt+1:t+n−1 instead of ρt+1:t+n ... This is because in Expected Sarsa all
  possible actions are taken into account in the last state; the one actually
  taken has no effect and does not have to be corrected for."
  With π greedy, that ratio is the product over the n − 1 stored actions
  A_{t+1}, ..., A_{t+n−1}, the ones the commission calls intermediate.
- Section 7.4, pp. 150-151, (7.13) and (7.14): per-decision returns with control
  variates. In (7.14), if ρ_{t+1} = 0 the return becomes R_{t+1} + γV̄(S_{t+1}),
  so with a greedy π it truncates at the first non-greedy action to a one-step
  Q-learning target there (derived from the printed equation). Pp. 151-152:
  importance sampling "also results in high variance updates, forcing the use
  of a small step-size parameter and thereby causing learning to be slow."
- Section 7.5, pp. 152-154. Tree backup, the multi-step method without
  importance sampling. (7.15), p. 153: G_{t:t+1} = R_{t+1} + γ Σ_a π(a|S_{t+1})
  Q_t(S_{t+1}, a). (7.16), p. 153: G_{t:t+n} = R_{t+1} + γ Σ_{a≠A_{t+1}}
  π(a|S_{t+1}) Q_{t+n−1}(S_{t+1}, a) + γπ(A_{t+1}|S_{t+1}) G_{t+1:t+n}.
  Pseudocode p. 154. With π greedy: if A_{t+1} is greedy, the first term is 0
  and the weight is 1, so the return continues. If it is not, the weight is 0
  and the first term is max_a Q(S_{t+1}, a), so the return stops there with a
  one-step Q-learning bootstrap (derived from (7.16)).
- Section 7.7 summary, p. 157, quoted: tree backup "is the natural extension of
  Q-learning to the multi-step case with stochastic target policies. It involves
  no importance sampling but, again if the target and behavior policies are
  substantially different, the bootstrapping may span only a few steps even if
  n is large."
- Bibliographical remarks, p. 158: n-step returns are due to Watkins (1989).
  Tree backup is due to Precup, Sutton and Singh (2000).
- Section 12.10, p. 312, quoted: "Watkins's Q(λ), which decays its eligibility
  traces in the usual way as long as a greedy action was taken, then cuts the
  traces to zero after the first non-greedy action." Figure 12.12, p. 313: the
  backup diagram ends "either with the end of the episode or with the first
  nongreedy action, whichever comes first." Eligibility traces are mention-only
  in the course, so this is pointer material.
- Example 6.6, Cliff Walking, p. 132. With ε = 0.1, "Q-learning learns values
  for the optimal policy, that which travels right along the edge of the cliff.
  Unfortunately, this results in its occasionally falling off the cliff because
  of the ε-greedy action selection. Sarsa, on the other hand, takes the action
  selection into account and learns the longer but safer path through the upper
  part of the grid." Reward −1 per step, −100 for stepping into the cliff, which
  "sends the agent instantly back to the start". `sarsa-and-q-learning` pointed
  readers to this example in its Go deeper band but did not work it.

Printing differences (book errata page, http://incompleteideas.net/book/errata.html):
the first printing's p. 149 pseudocode had the ρ product's upper limit as τ+n−1,
corrected to τ+n. On p. 155 the printing repeats one equation as (7.17) and
(7.18); the online PDF numbers the Q(σ) return (7.17). Cite the online PDF's
wording for p. 149 and p. 155.

### Hessel et al. 2018, "Rainbow" (AAAI)

```text
URL:         https://ojs.aaai.org/index.php/AAAI/article/view/11796
             (DOI 10.1609/aaai.v32i1.11796; the OJS page serves a bot check,
             so it is gated, not dead; arXiv: https://arxiv.org/abs/1710.02298)
Kind:        primary for its own loss, hyperparameters and ablation. Authors:
             Matteo Hessel, Joseph Modayil, Hado van Hasselt, Tom Schaul, Georg
             Ostrovski, Will Dabney, Dan Horgan, Bilal Piot, Mohammad Azar,
             David Silver (DeepMind). Proceedings of AAAI-18, pp. 3215-3222.
Establishes: the multi-step DQN loss as printed, with no importance ratio;
             n = 3 chosen from {1, 3, 5}; the ablation finding that removing
             multi-step learning hurt early and final median performance; that
             Rainbow acted greedily (ε = 0) on Noisy Nets.
Paraphrase:  The truncated n-step return from S_t is
             R_t^(n) = Σ_{k=0}^{n−1} γ_t^(k) R_{t+k+1} (Eq. 2). A multi-step DQN
             minimizes (R_t^(n) + γ_t^(n) max_{a'} q_θ̄(S_{t+n}, a') −
             q_θ(S_t, A_t))², where θ̄ is the target network. γ_t^(k) is the
             product of the discounts γ_{t+1}...γ_{t+k}, and γ_t = 0 at episode
             termination (Background, p. 3216). Rainbow combines this with
             double Q-learning: the online network picks the bootstrap action
             at S_{t+n}, the target network values it (p. 3217).
Locators:    Multi-step learning paragraph, Eq. (2) and the unnumbered loss,
             p. 3217. Double-Q combination, The Integrated Agent, p. 3217.
             Exploration and n tuning, Experimental Methods, p. 3218; Table 1
             (hyper-parameters), p. 3218. Ablation text, p. 3220; Figure 3,
             p. 3220; Figure 4, p. 3221.
Quote:       p. 3217: "Multi-step targets with suitably tuned n often lead to
             faster learning (Sutton and Barto 1998)."
             p. 3218: "The value of n in multi-step learning is a sensitive
             hyper-parameter of Rainbow. We compared values of n = 1, 3, and 5.
             We observed that both n = 3 and 5 did well initially, but overall
             n = 3 performed the best by the end."
             p. 3218: "Whenever using Noisy Nets, we acted fully greedily
             (ε = 0)". "For agents without Noisy Nets, we used ε-greedy but
             decreased the exploration rate faster than was previously used,
             annealing ε to 0.01 in the first 250K frames."
             p. 3220 (the one-sentence pointer): "Prioritized replay and
             multi-step learning were the two most crucial components of
             Rainbow, in that removing either component caused a large drop in
             median performance. Unsurprisingly, the removal of either of these
             hurt early performance. Perhaps more surprisingly, the removal of
             multi-step learning also hurt final performance." The same
             paragraph: "Rainbow performed better than either ablation in 53
             games out of 57" (AAAI text; the arXiv v1 text stops before that
             parenthesis).
```

What Rainbow does not say: I searched the full text (AAAI and arXiv) for
off-policy, importance, correction, Retrace and bias. The paper never states that
its multi-step target ignores the behaviour policy. The only importance-sampling
term in the paper is prioritized replay's exponent β. The page can show the
missing correction from the printed loss itself, which has no ratio, and quote
Ape-X for the words.

### Horgan et al. 2018, "Distributed Prioritized Experience Replay" (Ape-X, ICLR)

```text
URL:         https://arxiv.org/abs/1803.00933 (ICLR 2018; the OpenReview page
             https://openreview.net/forum?id=H1Dy---0Z serves a challenge, gated)
Kind:        primary for its own learning target and its statement about it.
             Authors: Dan Horgan, John Quan, David Budden, Gabriel Barth-Maron,
             Matteo Hessel, Hado van Hasselt, David Silver (DeepMind).
Establishes: an n-step double-Q target with no off-policy correction, stated
             in words by its authors; actors with fixed, different ε.
Paraphrase:  The loss is ½(G_t − q(S_t, A_t, θ))² with G_t = R_{t+1} + γR_{t+2}
             + ... + γ^{n−1}R_{t+n} + γ^n q(S_{t+n}, argmax_a q(S_{t+n}, a, θ),
             θ⁻). Returns are truncated if the episode ends in fewer than n
             steps. Each actor i of N runs ε_i-greedy with
             ε_i = ε^{1 + α i/(N−1)}, ε = 0.4, α = 7, held constant all of
             training. n = 3.
Locators:    Section 3.1, p. 4 (target and quote). Section 4.1, p. 6 (ε_i
             schedule, 2M-transition soft-limited replay, 360 actors). Appendix,
             p. 13 ("the multi-step loss (with n = 3)").
Quote:       p. 4: "Furthermore, we are using a multi-step return with no
             off-policy correction, which in theory could adversely affect the
             value estimation."
```

### Hernandez-Garcia and Sutton 2019, "Understanding Multi-Step Deep Reinforcement Learning: A Systematic Study of the DQN Target"

```text
URL:         https://arxiv.org/abs/1901.07510 (v2, 7 Feb 2019; the PDF footer
             carries the NIPS 2018 style line, and arXiv lists no venue)
Kind:        primary for its experiments and its definitions (J. Fernando
             Hernandez-Garcia and Richard S. Sutton, Department of Computing
             Science, University of Alberta). Secondary, and wrong, where it
             describes Rainbow (see Contradictions).
Establishes: n-step Q-learning's target written out; the authors' statement
             that it does not correct for the policy mismatch and that, for
             n > 1, it is unclear which policy's values it estimates; how a
             replay buffer makes even a "same policy" target off-policy;
             measured effects of off-policy correction, of n, and of target
             network period on mountain car.
Paraphrase:  n-step Q-learning target (Eq. 10): Ĝ_{t:t+n} = R_{t+1} +
             γĜ_{t+1:t+n}, base case max_a Q_t(S_{t+n}, a). Setup (Section 4):
             mountain car, γ = 1, ε-greedy with ε = 0.1 for every agent, not
             annealed; replay 20,000; mini-batch 32; replay start 1,000;
             RMSprop, α = 0.00025; one hidden layer of 1,000 ReLUs; 500
             episodes; 100 runs per agent; timeouts at 5,000 steps truncate the
             return and are not treated as termination. Section 3.1: buffer
             entries store π_k(A_k|S_k), the action's probability when stored,
             so the ratio π_t/π_k is computed at update time.
Locators:    Section 2.1, pp. 3-4 (Eqs. 7-10 and the quotes); Section 3,
             p. 4; Section 3.1, pp. 4-5; Section 4, p. 5; Section 4.1 and
             Table 1, pp. 5-6; Section 4.2 and Figure 2, pp. 6-7; Section 4.3
             and Table 2, pp. 7-8; Section 5, p. 8; Appendix A, Tables 3-5,
             pp. 10-12.
Quote:       p. 4: "n-step Q-learning does not fall exactly within the
             off-policy family of algorithms since it does not correct for the
             mismatch between the target and behaviour policy."
             p. 4: "For n greater than 1, it is not clear what is the policy
             corresponding to the action-values that are being estimated."
             p. 4: "Since the policy at the time of storing might not be equal
             to the policy at the time of sampling from the buffer, the target
             of the DQN loss has to be capable of estimating the return
             off-policy."
             p. 5: "Note that even when the behaviour and target policy are the
             same, the agent needs to compute the importance sampling ratio if
             it is to correct for the discrepancy between the policy at the
             time of storing and the policy at the time of sampling."
             p. 7: "The 20-step version of each algorithm performed better than
             with smaller values of n in terms of initial and overall
             performance. In terms of final performance, values of n ≥ 3
             performed similarly."
             p. 8: "it is possible to ignore off-policy correction without
             seeing an adverse effect in the overall performance of Sarsa and
             Q(σ). This finding is problem specific".
```

What it does and does not measure: Section 4.1 compares corrected and
uncorrected one-step Sarsa, Q(σ = 0.5) and decaying σ, where the only mismatch is
data age (the ε-greedy policy at storage against the ε-greedy policy at update).
It never runs a corrected n-step Q-learning, never varies ε, and never varies
buffer size. So it cannot say how n interacts with behaviour policy or data age.
The previous lesson's Go deeper line on this paper (n = 20 fastest, largest n
tried) checks out against p. 7.

### Fedus et al. 2020, "Revisiting Fundamentals of Experience Replay" (ICML)

```text
URL:         https://proceedings.mlr.press/v119/fedus20a.html (PMLR 119:
             3061-3071). Appendix only in the arXiv version:
             https://arxiv.org/abs/2007.06700
Kind:        primary for its experiments and definitions. Authors: William
             Fedus, Prajit Ramachandran, Rishabh Agarwal, Yoshua Bengio, Hugo
             Larochelle, Mark Rowland, Will Dabney (Google Brain, MILA, DeepMind).
Establishes: definitions of replay capacity, age of a transition, age of the
             oldest policy and replay ratio; that DQN gained nothing from a 10x
             larger buffer while DQN with 3-step returns gained; that removing
             n-step from Rainbow removed the gain; that n > 1 still helped in
             offline training; that the authors call uncorrected n-step returns
             theoretically unjustified for off-policy data.
Paraphrase:  The n-step target is Σ_{k=0}^{n−1} γ^k r_{t+k} + γ^n max_a
             Q(s_{t+n}, a), "with intermediate actions generated according to a
             behavior policy μ" (Section 2.1). Age of a transition = gradient
             steps since it was generated; age of the oldest policy = age of the
             oldest transition in the buffer (Definitions 1-2). Replay ratio =
             gradient updates per environment transition (Definition 3); the
             Mnih et al. setting is 0.25, so a 1M buffer holds policies up to
             250k updates old. Base agent: Dopamine Rainbow, which keeps only
             C51, n-step returns (n = 3), Adam and prioritized replay
             (Appendix A.1), so it explores ε-greedily, unlike the paper's
             Rainbow; the ε value is not stated in the paper. Atari with sticky
             actions, 14-game subset for the capacity x age grid, 20 games
             elsewhere, 3 seeds per game.
Locators:    PMLR page numbers. Section 2.1, p. 3062. Definitions 1-3, Figure
             1, p. 3063. Section 3.2 and Figure 2, p. 3064. Table 1 and Section
             3.3, p. 3065. Section 4.1, Figures 5-7, p. 3066. Section 4.2,
             Figure 8, Section 5.1, p. 3067. Section 5.2 and Figure 9, p. 3068.
             arXiv appendix: A.1 p. 12; Figure 10 p. 13; Figure 11 p. 14;
             Figures 12-14 pp. 14-15; Figure 16 p. 16.
Quote:       Abstract, p. 3061: "Counterintuitively we show that theoretically
             ungrounded, uncorrected n-step returns are uniquely beneficial
             while other techniques confer limited benefit for sifting through
             larger memory."
             p. 3066: "Uncorrected n-step returns are not theoretically
             justified for off-policy data because they do not correct for
             differences between the behavior and target policies, but they
             are still used due to convenience and their empirical benefits."
             Footnote 1, p. 3066: "Larger buffers under a fixed replay ratio
             will contain data from older policies which potentially increases
             the discrepancy between the old behavior and current agent."
             p. 3067: "the uncorrected nature of n-step returns may hurt
             performance in regimes of high off-policyness."
```

What it does and does not measure: it measures performance relative to a
baseline, never the value error. It holds n = 3 for the capacity x age grid
(Figure 2), so that grid shows how a 3-step agent responds to data age, not how n
changes the response. Appendix Figure 16 runs the same grid for DQN and 3-step
DQN, but each curve is relative to its own agent, and both fall steeply as the
oldest policy ages. No figure isolates whether 3-step suffers more from old data
than 1-step. Section 5.1 tests whether a smaller contraction factor alone
(r_t + γ^n max_a Q(s_{t+1}, a)) explains the benefit, and finds it does not.

### Rowland, Dabney and Munos 2020, "Adaptive Trade-Offs in Off-Policy Learning" (AISTATS)

```text
URL:         https://proceedings.mlr.press/v108/rowland20a.html (PMLR 108:
             34-44; the proof is in the supplement). Full text with appendix:
             https://arxiv.org/abs/1910.07478 (v2, 30 Jul 2020)
Kind:        primary for Proposition B.1 and its framing of uncorrected returns
             (Mark Rowland, Will Dabney, Rémi Munos, DeepMind). Secondary where
             it reports that Rainbow and R2D2 use uncorrected returns; Will
             Dabney is also a Rainbow author.
Establishes: what the uncorrected n-step update converges to.
Paraphrase:  The n-step uncorrected target for Q̂(x_0, a_0) from a trajectory
             generated by μ is Σ_{s=0}^{n−1} γ^s r_s + γ^n E_{A∼π(·|x_n)}
             Q̂(x_n, A) (Eq. 2). The importance-weighted target multiplies the
             s-th reward by ρ_{1:s} and the bootstrap by ρ_{1:n−1} (Eq. 3). The
             uncorrected update approximates the operator (T^μ)^{n−1}T^π; the
             weighted one approximates (T^π)^n. Under the usual
             stochastic-approximation conditions the weighted updates converge
             to Q^π, and the uncorrected ones to the Q-function of the
             time-inhomogeneous policy that follows π for a single step, then
             μ for n − 1 steps, and repeats (Proposition B.1). The authors call
             this a trade of update variance for fixed-point accuracy.
Locators:    arXiv v2: Section 2, "n-step uncorrected returns" paragraph and
             Eqs. 2-3, p. 3; Figure 1, p. 2; Appendix B.1, Proposition B.1 and
             proof, p. 14.
Quote:       p. 3: "the uncorrected updates will converge to the value function
             of the time-inhomogeneous policy that follows π for a single step,
             followed by n − 1 steps of µ, and then repeats".
             p. 3: "Recently proposed agents such as Rainbow [Hessel et al.,
             2018] and R2D2 [Kapturowski et al., 2019] have made use of the
             uncorrected n-step return in constructing off-policy learning
             algorithms."
```

Proposition B.1 treats evaluation with fixed π and μ. In DQN control, π is greedy
in the current network and μ is ε-greedy in older ones, so the proposition
describes the target for one fixed pair of policies, not the moving process. The
pilot's `fixed_point.py` computes the self-consistent control version (μ
ε-greedy in the same Q) for the pilot environments.

### Munos, Stepleton, Harutyunyan and Bellemare 2016, "Safe and Efficient Off-Policy Reinforcement Learning" (Retrace)

```text
URL:         https://proceedings.neurips.cc/paper/2016/hash/c3992e9a68c5ae12bd18488bc579b30d-Abstract.html
             (arXiv: https://arxiv.org/abs/1606.02647, v2)
Kind:        primary for the definition of Retrace(λ).
Establishes: Retrace's one-line definition and its relation to importance
             sampling, Q*(λ) and tree backup.
Paraphrase:  A general return-based operator weights each TD error by a
             product of traces c_s (Eq. 3). Importance sampling uses c_s =
             π(a_s|x_s)/μ(a_s|x_s); off-policy Q^π(λ) and Q*(λ) use c_s = λ (no
             correction, contracts only when μ and π are close); TB(λ) uses
             c_s = λπ(a_s|x_s); Retrace(λ) uses c_s = λ min(1, π(a_s|x_s)/
             μ(a_s|x_s)), "an importance sampling ratio truncated at 1".
Locators:    Section 2, Eq. (3) and the four trace definitions, p. 3; Table 1,
             p. 4; "Proof of Watkins' Q(λ)" paragraph, p. 7 (arXiv page
             numbering; the NeurIPS PDF has the definition on p. 3 and Table 1
             on p. 4 as well).
Quote:       p. 3: "Retrace(λ): cs = λ min(1, π(as|xs)/µ(as|xs))."
```

Derived for the pointer, not printed in these words: with a greedy π, the
truncated ratio is 1 for a greedy stored action and 0 otherwise. So Retrace with a
greedy target cuts the return at the first non-greedy action, like Watkins's
Q(λ). Munos et al. prove Watkins's Q(λ) converges to Q* as a corollary (p. 7).

### Mnih et al. 2015, "Human-level control through deep reinforcement learning" (Nature)

```text
URL:         https://www.nature.com/articles/nature14236 (paywalled, gated;
             read from the DeepMind-hosted copy)
Kind:        primary for DQN's target.
Establishes: DQN's one-step loss with the target network.
Paraphrase:  L_i(θ_i) = E_{(s,a,r,s′)∼U(D)}[(r + γ max_{a′} Q(s′, a′; θ_i⁻) −
             Q(s, a; θ_i))²]; θ_i⁻ is updated to θ_i every C steps and held
             fixed between.
Locators:    Nature 518, p. 529, unnumbered display in the right-hand column;
             Methods, "Training algorithm for deep Q-networks" and Algorithm 1.
Quote:       none needed; `dqn-replay-and-target-networks` already prints and
             cites this loss.
```

### van Hasselt, Doron, Strub, Hessel, Sonnerat and Modayil 2018, "Deep Reinforcement Learning and the Deadly Triad"

```text
URL:         https://arxiv.org/abs/1812.02648 (v1; NeurIPS 2018 Deep RL
             Workshop per Fedus et al.'s reference list)
Kind:        primary for its experiments. Optional for this lesson.
Establishes: across 57 Atari games and 336 settings each, longer uncorrected
             multi-step returns (v(s) = max_a q(s, a) in G_t^(n)) made soft
             divergence rarer.
Paraphrase:  Hypothesis 4: longer multi-step returns diverge less, because the
             expected contraction after n steps is γ^n. Soft divergence means
             some |Q| above 100, the most any policy can earn with clipped
             rewards and γ = 0.99. For one-step Q-learning without a target
             network, 94% of runs soft-diverged at n = 1 and 21% at n = 10.
Locators:    Section 3, Hypothesis 4, p. 4; soft divergence defined, Section 4,
             p. 6; Figure 3a, p. 6; Section 4.3 text, p. 7.
Quote:       p. 7: "One-step Q-learning (n = 1) exhibits soft divergences on 94%
             of the runs. With n = 10, this reduced to 21%."
```

`dqn-replay-and-target-networks` already cites this paper for the triad. Use it
only if the page explains why practitioners accept the bias.

### Tool versions

```text
URL:         https://pypi.org/project/gymnasium/1.4.0/ ;
             https://pypi.org/project/torch/2.15.0/ ;
             https://download.pytorch.org/whl/cpu
Kind:        primary (the package indexes).
Establishes: gymnasium 1.4.0 (uploaded 2026-10-05) and torch 2.15.0 (uploaded
             2026-10-28) are still the latest releases on PyPI on 2026-12-02,
             so the pins in dqn.py and double_dqn.py are current.
Locators:    PyPI JSON API, releases list.
```

### Earlier lessons (nb history --show)

```text
URL:         nb history --show reinforcement-learning/<slug> for
             dqn-replay-and-target-networks (2026-11-30), double-q-learning
             (2026-12-01), n-step-returns (2026-11-10); also skimmed
             off-policy-importance-sampling (2026-11-09) and
             sarsa-and-q-learning (2026-11-05) because the commission links them
Kind:        primary for what the course has taught and printed.
Establishes: terms, notation and importable listings (next section).
```

## Earlier lessons and the listings this lesson can import

`nb history --show` prints listings with their indentation stripped. Copy any
imported file from the published lesson, not from the history text.

dqn.py, printed in full in `dqn-replay-and-target-networks` ("Each step on a
Q-network moves the target it aims at"):

- Header: requires-python ">=3.11"; dependencies torch==2.15.0, gymnasium==1.4.0;
  torch from the explicit pytorch-cpu index (https://download.pytorch.org/whl/cpu).
- Constants: GAMMA = 0.99, LR = 1e-3, BATCH = 64, STEPS = 50_000, START = 1_000,
  EPS_STEPS = 10_000, BUFFER = 50_000, PERIOD = 250 (updates between copies),
  EVAL_EVERY = 2_500, EVAL_EPISODES = 5.
- `q_network()`: Linear(4, 64), ReLU, Linear(64, 64), ReLU, Linear(64, 2). It
  takes exactly 4 observation numbers and returns 2 action values.
- `class Replay(capacity)`: circular buffer of one-step transitions with fixed
  4-number observations. `add(s, a, r, s_next, terminated)`;
  `sample(rng, n)` returns tensors (S, A, R, S_next, T). It stores no truncation
  flag and no per-transition discount, so it cannot build n-step targets as is.
  A lesson needs either a new buffer that keeps transitions in order with an
  episode-end flag, or n-step tuples precomputed at insertion with their own
  discount γ^k, since a window cut by truncation after k < n steps must still
  bootstrap with γ^k.
- `greedy(q, s)`: argmax action as int.
- `evaluate(q, env)`: mean greedy return and mean max_a Q(s0, a) over
  EVAL_EPISODES episodes; works for any env with 4-number observations.
- `train(seed, buffer=BUFFER, period=PERIOD, batch=BATCH)`: hard-codes
  `gym.make("CartPole-v1")`, so it cannot be reused for a new environment.
- `main()`: flags --seed, --buffer, --target-period, --batch.
- A new environment can import `q_network`, `Replay` and `greedy` only if it has 4
  observation numbers and 2 actions. The pilot did this; it works.

double_dqn.py, printed in full in `double-q-learning` ("A second table removes
Q-learning's upward bias only if it learns from other samples"):

- Imports BATCH, BUFFER, EPS_STEPS, GAMMA, LR, PERIOD, EVAL_EPISODES, EVAL_EVERY,
  START, STEPS, Replay, greedy, q_network from dqn.py.
- `evaluate(q, env)` returns (mean max_a Q(s0, a), mean discounted return).
- `train(seed, target="double", steps=STEPS)`: CartPole-v1 again, evaluation env
  with max_episode_steps=1_000; target "double" or "dqn".
- The Double DQN target lines (theta picks, theta^- values):
  `best = q(S_next).argmax(dim=1, keepdim=True)`,
  `next_value = q_target(S_next).gather(1, best).squeeze(1)`. Rainbow and Ape-X
  both put this double-Q bootstrap at S_{t+n}.
- Also in that lesson: double_q.py (numpy only, tabular Example 6.7): `argmax`,
  `choose`, `target`, `update`, `run`, `curves`. Not useful here.

From `dqn-replay-and-target-networks` also: one_update.py (`grad`, `target`,
`step`) and removals.py (`run`, VERSIONS). Neither is reusable here.

nstep.py, printed in full in `n-step-returns` ("Four-step TD learns a 19-state
random walk faster than TD(0) or Monte Carlo"):

- Header: requires-python ">=3.10", no dependencies.
- SIZE = 19; `walk(rng, start, size=SIZE)` yields (S_{t+1}, R_{t+1});
  `nstep_td(V, n, alpha, start, moves)` does tabular n-step TD prediction with no
  discount. Its running-sum trick (G = C[h] − C[tau]) works only for γ = 1.
- sweep.py imports it: NS, ALPHAS, `expected_td`, `run`, `main` (--expected,
  --size, --episodes, --first). Not useful for control.

Terms and results the course has taught that this lesson can use by name:

- n-step return G_{t:t+n}, Eq. 7.1, its update 7.2, and "the n-step error is the
  first n TD errors" (`n-step-returns`). Watkins's name "corrected n-step
  truncated return" also appears there.
- The importance-sampling ratio as a product of per-move ratios π/b (Eq. 5.3),
  coverage, and a zero factor when the target policy never takes a move. Its
  off_policy.py has `ratio(steps, target, behavior)`. Its Why this matters says
  "Off-policy n-step methods ... later in the course, are built on the same
  ratio" (`off-policy-importance-sampling`).
- SARSA with fixed ε rests at the best ε-soft policy's values q̃; Q-learning
  rests at q* whatever policy acts (`sarsa-and-q-learning`). That lesson's Go
  deeper points to Example 6.6 (p. 132) but did not work it.
- DQN loss, θ⁻, C, replay, the termination flag in the target, CartPole
  (`dqn-replay-and-target-networks`). Double DQN target and its CartPole
  comparison that did not settle (`double-q-learning`).

## Tool check and pilot

All files are in /tmp/claude-0/rl-researcher-msd/pilot/. Run with `uv run
<file>` from that folder. uv 0.11.32, a 4-core container, `torch.set_num_threads(1)`.
These are researcher checks, not page code, and use few seeds.

Tool check:

- `uv run versions.py` with the prior lessons' header resolved Python 3.11.18,
  torch 2.15.0+cpu (a 199.8 MiB wheel from the CPU index, CUDA unavailable),
  gymnasium 1.4.0, numpy 2.4.6.
- `uv run envs.py` defines two `gym.Env` subclasses and runs
  `gymnasium.utils.env_checker.check_env` on each. Both pass. check_env prints one
  warning for an env constructed directly: "Not able to test alternative render
  modes due to the environment not having a spec. Try instantiating the
  environment through `gymnasium.make`". Registering the env and building it with
  `gymnasium.make` avoids the warning.
- dqn.py's `q_network` and `greedy` import and train on a new 4-observation,
  2-action environment. The pilot's dqn.py is my re-indented transcription of
  the history text (constants, `q_network`, `Replay`, `greedy` only).

Pilot environments (envs.py):

- Corridor: cells 0-11, start at 0; action 0 left (wall at 0), action 1 right;
  entering cell 11 pays +1 and terminates; 200-step truncation. Observation:
  p = 2x/11 − 1 and [p, p², sin πp, cos πp]. With γ = 0.9, q* at cell x is
  0.9^(10−x).
- Ledge: from the start, action 1 enters a 4-cell ledge and action 0 a 6-cell
  detour; both end at a goal paying +1. On the ledge, action 1 steps forward and
  action 0 falls off (−1, terminates). On the detour, action 1 steps forward
  and action 0 waits. Observation [is_start, is_ledge, is_detour, progress]. With
  γ = 0.9, q*(start, ledge) = 0.9^4 = 0.656 and q*(start, detour) = 0.9^6 =
  0.531, so the ledge is optimal. It is a 2-action version of the cliff.

pilot_nstep.py: uncorrected n-step targets built at sampling time from a buffer
that keeps the whole run in order (`SeqReplay`), bootstrapping from the target
network's max at the last step, γ^k for a window cut after k steps, no bootstrap
after termination. Adam 1e-3, batch 64, γ = 0.9.

Result A, corridor, one fixed buffer of 3,000 uniformly random steps, target
copied every 100 updates. max_a Q at cells 0, 3, 6, 9, 10 (2 seeds):

```text
true q*                      0.35 0.48 0.66 0.90 1.00
n=1 seed 0, 250 updates      0.18 0.17 0.13 0.86 1.07
n=1 seed 0, 500 updates      0.14 0.14 0.47 0.92 0.97
n=1 seed 0, 1000 updates     0.12 0.51 0.64 0.91 1.00
n=1 seed 0, 2000 updates     0.35 0.48 0.66 0.90 1.00
n=3 seed 0, 250 updates      0.09 0.08 0.22 0.76 1.06
n=3 seed 0, 500 updates      0.07 0.12 0.27 0.65 0.97
n=3 seed 0, 1000 updates     0.08 0.17 0.33 0.68 0.97
n=3 seed 0, 2000 updates     0.06 0.15 0.35 0.69 0.98
n=1 seed 1: 250/500/1000/2000 0.21 0.18 0.17 0.86 1.07 | 0.16 0.16 0.38 0.95 0.97 | 0.10 0.50 0.64 0.89 1.02 | 0.35 0.48 0.66 0.90 1.00
n=3 seed 1: 250/500/1000/2000 0.10 0.12 0.29 0.69 0.89 | 0.07 0.17 0.38 0.77 0.99 | 0.09 0.20 0.40 0.73 0.98 | 0.09 0.16 0.36 0.74 1.02
exact uncorrected fixed point, n=3, uniform behaviour (fixed_point.py)
                             0.079 0.161 0.344 0.733 1.000
```

Two readings. With n = 1, the value at a cell k moves from the goal becomes right
after roughly k target copies, about one transition per copy: cell 3 (8 moves
out) is right after 10 copies, cell 0 (11 moves out) after 20 but not after 10.
With n = 3 the values settle within about 5 to 10 copies, but on the
uncorrected fixed point, not on q*. On uniformly random data that fixed point is 4.4 times too low
at cell 0. A propagation experiment therefore needs near-greedy behaviour. With
ε-greedy behaviour the corridor's n = 3 fixed point sits close to q*: 0.325 at
cell 0 for ε = 0.1, 0.301 for ε = 0.2, against 0.349.

Result B, ledge, online ε-greedy with ε = 0.2 after 1,000 random warm-up steps,
20,000 steps, target copied every 250 updates, 2 seeds. Each run took about 17 s.

```text
buffer = whole run (warm-up included)
  n=1: Q(start, detour) 0.531, 0.531; Q(start, ledge) 0.658, 0.654 -> ledge
  n=5: Q(start, detour) 0.477, 0.492; Q(start, ledge) -0.029, 0.007 -> detour
sample only the newest 2,000 transitions (pilot_window.py 2000)
  n=1: Q(start, detour) 0.530, 0.532; Q(start, ledge) 0.655, 0.653
  n=5: Q(start, detour) 0.491, 0.504; Q(start, ledge) 0.106, 0.141
```

The uncorrected 5-step target turns the greedy choice at the start from the
ledge to the detour. Removing the old ε = 1 warm-up data from the sample raises
the 5-step ledge estimate toward the stationary ε = 0.2 fixed point (0.161,
below), so the age and mix of the data in the buffer moved the estimate. Two
seeds only; the writer must rerun before reporting.

fixed_point.py iterates Q ← (T^μ)^{n−1} T^π Q on a table to the exact fixed
point (Rowland et al.'s Proposition B.1), with π greedy in Q and μ ε-greedy in
the same Q. Ledge results, Q(start, ledge)/Q(start, detour) and the greedy
choice:

```text
eps 0.05: n=1 0.656/0.531 L; n=2 0.583/0.527 L; n=3 0.550/0.526 L; n=4 0.549/0.525 L; n=5 0.518/0.525 D; n=6 0.518/0.525 D
eps 0.1:  n=1 0.656/0.531 L; n=2 0.513/0.523 D; n=3 0.449/0.520 D; n=4 0.446/0.518 D; n=5 0.390/0.518 D; n=6 0.390/0.518 D
eps 0.2:  n=1 0.656/0.531 L; n=2 0.376/0.514 D; n=3 0.262/0.509 D; n=4 0.256/0.503 D; n=5 0.161/0.503 D; n=6 0.161/0.503 D
```

In this environment the bias grows with n and with ε. n = 5 and n = 6 agree
because a 5-step window from the start already ends at the goal or a fall. At
ε = 0.05 the choice flips only from n = 5; at ε = 0.1 and 0.2 it flips from n = 2.
For n = 5 and ε = 0.2 the ledge value is a Monte Carlo return under ε-greedy
moves: 0.9^4 × 0.9^4 − Σ_{i=0}^{3} 0.1 × 0.9^i × 0.9^{i+1} = 0.4305 − 0.2698 =
0.161, which matches. In the first product, one 0.9^4 is the chance of four
forward steps (1 − ε/2 = 0.9 each) and the other is γ^4; 0.1 is the chance of
falling at one step.

Runtime: the corridor experiment (3,000 steps, 2,000 updates, n = 1 and 3) took
about 5 s per seed. A 20,000-step ledge run took about 17 s on one core.

## Contradictions

- The commission asks for Rainbow's "note that the target is uncorrected". There
  is none. Rainbow prints a loss without a ratio (p. 3217) and says nothing
  about off-policy correction. The words belong to Ape-X (p. 4), Fedus et al.
  (p. 3066) and Hernandez-Garcia and Sutton (p. 4). Rowland et al. (p. 3)
  report that Rainbow uses the uncorrected return.
- The commission's mechanism has the intermediate actions "chosen by the
  behavior policy that collected it (ε-greedy on an older network)" and names
  Rainbow. Rainbow acted fully greedily (ε = 0) on a noisy network (p. 3218).
  Its stored actions are still off-policy with respect to the current greedy
  policy, through the noise and through data age, but not through ε. Ape-X fits
  the ε-greedy description (fixed ε_i per actor). The Dopamine Rainbow in Fedus
  et al. drops Noisy Nets and explores ε-greedily.
- The commission says the one-step target moves reward information back "one
  transition per update". In DQN the target network is fixed for C updates, so
  each copy lets targets reach one transition further (n with n-step). The pilot
  shows about one cell per copy for n = 1 (Result A). The network's
  generalization can spread values further within a period. In tabular TD(0)
  without a target network, `n-step-returns` described it as "about one state
  per pass over an episode". No source states the per-copy rule; it follows from
  the loss with θ⁻ held fixed (Mnih et al. p. 529).
- Hernandez-Garcia and Sutton (pp. 1-2) say Retrace(λ) is "a key component" of
  architectures "such as Rainbow". Rainbow's own paper describes an uncorrected n-step return and never
  mentions Retrace. Do not cite Hernandez-Garcia and Sutton for Rainbow's
  method.
- The angle says the bias grows with n, ε and data age. Exact fixed points in the
  pilot's ledge grow with n and ε, and the pilot's window check moved with data
  age. But the performance studies cut against the bias mattering in their
  tasks. Hernandez-Garcia and Sutton: n = 20 uncorrected Q-learning had the best
  overall return in mountain car (−153.80) and no n was too large (p. 7). Fedus
  et al.: uncorrected 3-step was the only component that let DQN gain from a
  10x buffer, whose data are older (p. 3066), and n > 1 still helped offline,
  their worst case for off-policy data (p. 3067). Rainbow: multi-step was one of
  its two most important parts (p. 3220). These tasks lack a costly exploratory
  action next to the best path, which is where the pilot's bias changes the
  greedy action. No source tests such a task with a deep agent.
- Off-policy correction made things worse in the one systematic test.
  Hernandez-Garcia and Sutton's corrected one-step Sarsa averaged −829.33 over
  500 episodes against −308.92 uncorrected (Table 1, p. 6). It helped only early
  in training. Sutton and Barto give the general reason: importance sampling has
  high variance and forces small steps (pp. 151-152).
- Mild support for the angle in the same study: n = 20 Q-learning's final return
  (−128.48, CI −129.77 to −127.19) is worse than n = 10 (−125.24, CI −126.1 to
  −124.38) with non-overlapping intervals (Table 4, p. 11), while its early
  return is better. The authors do not attribute this to bias.
- Possible error in Hernandez-Garcia and Sutton's Table 5 (p. 12): the Sarsa n = 1
  and n = 3 rows are identical (−308.92, SD 61.42), though Tables 3 and 4 give
  different n = 1 and n = 3 values. Do not use Table 5's Sarsa rows.
- Sutton and Barto's first printing differs from the online PDF on p. 149
  (pseudocode ratio limit) and p. 155 (equation numbering), per the errata page.
  The equations quoted here come from the online PDF.

## Numbers

```text
Figure: n = 3 (Rainbow's choice from n ∈ {1, 3, 5})
Owner:  Hessel et al. 2018, p. 3218 and Table 1
Scope:  57 Atari games, one setting for all games

Figure: ε = 0.0 with Noisy Nets; agents without Noisy Nets annealed ε to 0.01 over the first 250K frames
Owner:  Hessel et al. 2018, p. 3218 and Table 1
Scope:  Rainbow and its ablations

Figure: target network period 32K frames; learning starts after 80K frames
Owner:  Hessel et al. 2018, Table 1, p. 3218
Scope:  Rainbow

Figure: Rainbow beat both the no-multi-step and no-prioritization ablations in 53 of 57 games
Owner:  Hessel et al. 2018, p. 3220
Scope:  area under the learning curve per game (Figure 4)

Figure: n = 3; ε_i = 0.4^(1 + 7i/(N−1)), from 0.4 down to 0.4^8 ≈ 0.00066; N = 360 actors
Owner:  Horgan et al. 2018, Section 4.1 p. 6 and Appendix p. 13
Scope:  Ape-X DQN on Atari; 0.4^8 is my arithmetic

Figure: overall return over 500 episodes, n-step Q-learning, n = 1, 3, 5, 10, 20:
        −350.88, −241.36, −198.77, −161.34, −153.80 (SD 78.82, 77.51, 37.22, 21.00, 18.03)
Owner:  Hernandez-Garcia and Sutton 2019, Table 5, p. 12
Scope:  mountain car, γ = 1, ε = 0.1, 100 runs each

Figure: first-50-episode return, n-step Q-learning, n = 1, 3, 5, 10, 20:
        −1155.34, −758.80, −608.56, −404.38, −304.97
Owner:  Hernandez-Garcia and Sutton 2019, Table 3, p. 10
Scope:  same

Figure: last-50-episode return, n-step Q-learning, n = 1, 3, 5, 10, 20:
        −441.00, −131.98, −126.22, −125.24, −128.48
Owner:  Hernandez-Garcia and Sutton 2019, Table 4, p. 11
Scope:  same

Figure: overall return, corrected vs uncorrected (one-step): Sarsa −829.33 vs −308.92;
        Q(σ=0.5) −580.18 vs −305.45; decaying σ −485.13 vs −294.87; all p < 1e−5
Owner:  Hernandez-Garcia and Sutton 2019, Table 1, p. 6
Scope:  mountain car, 100 runs; correction for data age only

Figure: 20-step overall return at target periods 500 / 1000 / 2000: Q-learning −151.77 / −153.80 / −160.55;
        Retrace −193.11 / −235.83 / −310.73; Tree Backup −193.73 / −243.15 / −338.62
Owner:  Hernandez-Garcia and Sutton 2019, Table 2, p. 8
Scope:  mountain car, 100 runs

Figure: median relative improvement from 1M to 10M replay capacity: DQN +0.1% (fixed replay ratio),
        −0.4% (fixed oldest policy); Rainbow +28.7%, +18.3%
Owner:  Fedus et al. 2020, Table 1, p. 3065
Scope:  Dopamine agents, Atari; the caption does not name the game set

Figure: DQN plus one component, median change from 1M to 10M: + 3-step +24.8%, + PER +1.5%,
        + Adam −0.6%, + C51 −3.0%
Owner:  Fedus et al. 2020, arXiv Figure 10 captions, p. 13 (Figure 5 in the main text)
Scope:  20 games, fixed replay ratio

Figure: Rainbow minus one component, median change from 1M to 10M: − n-step −2.3%, − PER +17.3%,
        − Adam +27.0%, − C51 +26.6%
Owner:  Fedus et al. 2020, arXiv Figure 11 captions, p. 14 (Figure 6 in the main text)
Scope:  20 games, fixed replay ratio

Figure: Rainbow median % improvement over the 1M / 250k baseline, rows = age of oldest policy,
        columns = capacity 100,000 / 316,228 / 1,000,000 / 3,162,278 / 10,000,000:
        25,000,000: −74.9 / −76.6 / −77.4 / −72.1 / −54.6
         2,500,000: −78.1 / −73.9 / −56.8 / −16.7 /  28.7
           250,000: −70.0 / −57.4 /   0.0 /  13.0 /  18.3
            25,000: −31.9 /  12.4 /  16.9 /  --   /  --
Owner:  Fedus et al. 2020, Figure 2, p. 3064 (25th/75th percentiles in arXiv Figure 13)
Scope:  Dopamine Rainbow (n = 3), 14 games, 3 seeds; ages in gradient updates

Figure: replay ratio 0.25 for 1M capacity, so the oldest policy is 250k updates old
Owner:  Fedus et al. 2020, p. 3063
Scope:  Mnih et al. 2015 hyperparameters

Figure: soft divergence in 94% of runs at n = 1, 21% at n = 10
Owner:  van Hasselt et al. 2018, p. 7, Figure 3a p. 6
Scope:  one-step Q-learning target without target network, Atari, all other settings pooled

Figure: q*(start, ledge) = 0.656, q*(start, detour) = 0.531; uncorrected n = 5 fixed point at ε = 0.2: 0.161 / 0.503
Owner:  pilot fixed_point.py (this record)
Scope:  pilot Ledge, γ = 0.9; full table in the pilot section
```

## Limits

- No primary measures the bias of the uncorrected n-step target as a function of
  ε, n or data age in a DQN. The page's bias claims must rest on the derivation
  (Sutton and Barto's ratio, Rowland et al.'s fixed point) and the lesson's own
  runs.
- No source states that the bias grows monotonically with n in general. It does
  in the pilot ledge. Proposition B.1 gives the fixed point for each n but proves
  no monotonicity.
- Proposition B.1 covers fixed π and μ. I found no primary result for the
  control case with a moving greedy target and ε-greedy behaviour on older
  networks. I did not open Kozuno et al. 2021 (Peng's Q(λ)), which may cover
  it; nothing in the commission needs it.
- Rainbow does not say its target is uncorrected (see Contradictions).
- Fedus et al. do not state the ε of their Dopamine agents. I could not read the
  Dopamine config (repository not reachable from this session).
- The per-copy propagation rule for DQN is derived and seen in the pilot, not
  stated by any source.
- Peng and Williams 1996 not opened; none of the sources the page needs cite it
  for a claim the page makes.
- Fedus et al.'s figures give medians across games, not per-game value errors,
  so they cannot show a bias directly.

## Source assets

Sutton and Barto (CC BY-NC-ND 2.0 per the copyright page; a crop may count as a
derivative, so check before capturing):

```text
Asset: Figure 7.4, three gridworld panels: path taken, values raised by one-step Sarsa, values raised by 10-step Sarsa (p. 147)
Shows: one episode raises only the last action's value under one-step Sarsa and the last 10 under 10-step Sarsa
Crop:  keep all three panels and their headings; the caption can be paraphrased

Asset: Figure 12.12, Watkins's Q(λ) backup diagram ending at "First non-greedy action" (p. 313)
Shows: the corrected return for a greedy target stops at the first exploratory action
Crop:  keep the right-hand chain with the "First non-greedy action" label; the λ weights on the left can go

Asset: Example 6.6 Cliff Walking grid with "Safer path" and "Optimal path" (p. 132)
Shows: the ε-aware (Sarsa) route and the optimal (Q-learning) route on one grid
Crop:  the grid only; the learning curve beside it is not needed

Asset: the 3-step tree-backup diagram (p. 152) and Figure 7.5's four 4-step diagrams with the ρ labels (p. 155)
Shows: which half-steps need importance sampling for Sarsa, tree backup, Expected Sarsa and Q(σ)
Crop:  Figure 7.5 whole; the ρ labels are the point
```

Hessel et al. 2018:

```text
Asset: Figure 3, median human-normalized score against frames for Rainbow, DQN and six ablations including "no multi-step" (p. 3220)
Shows: the no-multi-step curve falls below Rainbow early and stays below
Crop:  keep the legend and axes; the next lesson (Rainbow's ablation) may want it more

Asset: Figure 4, per-game drops for each ablation (p. 3221)
Shows: game-by-game effect of removing multi-step
Crop:  too dense for this lesson; None needed
```

```text
Hernandez-Garcia and Sutton 2019
Asset: Figure 2, six panels of average return over 50-episode intervals for n = 1, 3, 5, 10, 20 per algorithm (p. 7)
Shows: larger n learns faster for every algorithm, most for Q-learning and Sarsa
Crop:  the Q-learning panel (bottom left) alone carries the point; keep its n labels and axis label
```

```text
Fedus et al. 2020
Asset: Figure 2 table, capacity x oldest-policy grid (p. 3064)
Shows: younger data help a 3-step agent at every capacity
Crop:  better rebuilt as a table from the numbers above than captured

Asset: Figures 5 and 6, median relative improvement bars for DQN additions and Rainbow ablations (p. 3066)
Shows: only n-step decides whether a bigger, older buffer helps
Crop:  keep the bar labels and the y-axis; both panels side by side
```

```text
Rowland et al. 2020
Asset: Figure 1, three scatter plots of contraction rate, fixed-point bias and variance for n-step uncorrected returns (n = 1 to 20), importance-corrected returns, Retrace and α-Retrace (arXiv p. 2)
Shows: uncorrected returns trade lower variance and faster contraction for fixed-point bias as n grows
Crop:  the plot of fixed-point bias against contraction rate, with the blue n-step points and their legend
```

```text
Ape-X, Mnih et al. 2015, Munos et al. 2016, van Hasselt et al. 2018
Asset: None found that carries this lesson's argument better than prose or an equation. Retrace's Table 1 (p. 4) is better reproduced as a small HTML table if used.
```

## Discarded

```text
https://ojs.aaai.org/index.php/AAAI/article/view/11796 via WebFetch: returned HTTP 520 and a bot check; read the AAAI PDF at https://cdn.aaai.org/ojs/11796/11796-13-15324-1-2-20201228.pdf instead and record the OJS page as the address.
https://raw.githubusercontent.com/google/dopamine/master/dopamine/agents/rainbow/configs/rainbow.gin: 404; GitHub API access to the repository is not enabled here, so the Dopamine ε is unconfirmed.
Hernandez-Garcia and Sutton 2019, pp. 1-2, as a source for what Rainbow does: misattributes Retrace(λ) to Rainbow.
```
