# Evidence: reinforcement-learning/prioritized-replay (researcher 01)

The two primaries settle everything the lesson needs about the method. Schaul et
al. (2016) define the Blind Cliffwalk, both priority variants, α, β, the IS weight
and its max-normalization, and the max-priority rule for new transitions. Hessel et
al. (2018) state in their own words that prioritized replay and multi-step returns
were "the two most crucial components of Rainbow" on the median human-normalized
score over 57 Atari games, and that dueling and double Q-learning made little
aggregate difference. The record is thin in four places. Neither paper tabulates the
numbers the lesson will quote from figures (Cliffwalk update counts, ablation
medians), so those are visual readings. The PER paper does not give α, β or ε for
its Cliffwalk runs. Rainbow never states how many runs per game it used; only a
secondary (Agarwal et al. 2021) says "a single run". And Rainbow's "no priority"
ablation removed KL-loss prioritization, not |δ| prioritization. Two findings
narrow the commission's angle without sinking it. At 200M frames the no-priority,
no-multi-step and no-distribution curves sit within about 13 points of each other,
so the clear separation is early in training. Obando-Ceron & Castro (2021) found
prioritized replay was never among the two most consequential removals on nine
small environments. The lesson can say what Rainbow found on Atari. It cannot say
prioritized replay is generally the most important part.

## Sources

### 1. Schaul, Quan, Antonoglou, Silver, "Prioritized Experience Replay" (ICLR 2016)

```text
URL:         https://arxiv.org/abs/1511.05952  (read v4, 25 Feb 2016, PDF at https://arxiv.org/pdf/1511.05952v4; arXiv comment: "Published at ICLR 2016")
Kind:        primary. The authors introduced the method and ran every experiment reported.
Establishes: firsthand: the Blind Cliffwalk and its results, both sampling variants, the IS correction, the Atari results and hyperparameters.
Locators:    PDF page numbers of v4 (the paper's own printed page numbers match).
```

Authors and affiliation as printed (p. 1): Tom Schaul, John Quan, Ioannis
Antonoglou and David Silver, Google DeepMind.

**Blind Cliffwalk: environment (§3.1, p. 2; Figure 1 left and caption, p. 3).**
Paraphrase: a chain of n states with two actions, a "right" one and a "wrong" one.
The wrong action terminates the episode (dashed red arrows). The right action moves
along the chain; the last right action, from state n, gives reward 1 (green arrow
labelled R=1); reward is 0 elsewhere. The caption says "We chose a representation
such that generalizing over what action is 'right' is not possible." §3.1: "the
chance that a random sequence of actions will lead to the reward is 2^−n", and the
rare successes "are hidden in a mass of highly redundant failure cases".

**Blind Cliffwalk: learner and protocol (Appendix B.1, p. 13).**
- Learner: Q-learning, with Q(s, a) := θᵀφ(s, a), tabular (one-hot φ) or linear.
  TD error δ_t := R_t + γ_t max_a Q(S_t, a) − Q(S_{t−1}, A_{t−1}) (Eq. 2); update
  θ ← θ + η·δ_t·φ(S_{t−1}, A_{t−1}) (Eq. 3, written as stochastic gradient ascent).
- Linear case: one-hot state vector "concatenated with a constant bias feature of
  value 1". "To make generalization across actions impossible, we alternate which
  action is 'right' and which one is 'wrong' for each state."
- Initialization: "θ_i ∼ N(0, 0.1)" (the paper does not say whether 0.1 is the
  standard deviation or the variance).
- n varies "from 2 to 16". Discount γ = 1 − 1/n, "which keeps values on
  approximately the same scale independently of n", so a fixed step size η = 1/4
  is used in all experiments.
- Memory: "filled by exhaustively executing all 2^n possible sequences of actions
  until termination (in random order)". Exactly one sequence succeeds. Total
  transitions 2^(n+1) − 2, "at the frequency that it would be encountered when
  acting online with a random behavior policy". The memory is fixed; there is no
  acting during learning.
- Measured: number of updates until the mean-squared error between the Q estimates
  and the ground truth falls below 10^−3.
- Check of the transition count (my arithmetic, not the paper's): the 2^(n−k)
  sequences whose first wrong action is at step k each contribute k transitions,
  and the all-right sequence contributes n, so Σ_{k=1..n} k·2^(n−k) + n =
  (2^(n+1) − n − 2) + n = 2^(n+1) − 2. It matches the paper.

**The oracle (§3.1, p. 2).** "This oracle greedily selects the transition that
maximally reduces the global loss in its current state (in hindsight, after the
parameter update)." No further procedure is given.

**Figure 1 right (p. 3).** "Median number of learning steps required to learn the
value function as a function of the size of the total number of transitions in the
replay memory." Log-log axes, labelled "#samples" (x) and "updates needed" (y).
Oracle (bright blue) against uniform (black); faint lines are min/max over 10
independent runs.

**Greedy TD-error prioritization (§3.2, p. 3).** The algorithm "stores the last
encountered TD error along with each transition", replays the one with the largest
|δ| and applies a Q-learning update. "New transitions arrive without a known
TD-error, so we put them at maximal priority in order to guarantee that all
experience is seen at least once." Footnote 2: "a random (or optimistic)
initialization of the Q-values is necessary with greedy prioritization. If
initializing with zero instead, unrewarded transitions would appear to have zero
error initially, be placed at the bottom of the queue, and not be revisited until
the error on other transitions drops below numerical precision."

**Figure 2 (p. 4).** "Median number of updates required for Q-learning to learn the
value function on the Blind Cliffwalk example, as a function of the total number of
transitions (only a single one of which was successful and saw the non-zero
reward). Faint lines are min/max values from 10 random initializations. Black is
uniform random replay, cyan uses the hindsight-oracle to select transitions, red
and blue use prioritized replay (rank-based and proportional respectively)."
"Left: Tabular representation, greedy prioritization. Right: Linear function
approximation, both variants of stochastic prioritization." In the left panel the
red legend entry reads "greedy".

**Why greedy is replaced (§3.3, pp. 3–4).** TD errors are updated only for replayed
transitions, so a transition with low error on first visit "may not be replayed
for a long time"; greedy is "sensitive to noise spikes"; and it "focuses on a small
subset of the experience", which "makes the system prone to over-fitting".

**Sampling distribution, Eq. (1) (§3.3, p. 4).**
P(i) = p_i^α / Σ_k p_k^α, "where p_i > 0 is the priority of transition i. The
exponent α determines how much prioritization is used, with α = 0 corresponding to
the uniform case."
- Proportional: "p_i = |δ_i| + ε, where ε is a small positive constant that
  prevents the edge-case of transitions not being revisited once their error is
  zero."
- Rank-based: "p_i = 1/rank(i), where rank(i) is the rank of transition i when the
  replay memory is sorted according to |δ_i|. In this case, P becomes a power-law
  distribution with exponent α." The authors expect rank-based to be "more
  robust, as it is insensitive to outliers".
- "Both variants of stochastic prioritization lead to large speed-ups over the
  uniform baseline on the Cliffwalk task, as shown on Figure 2 (right)."
- Implementation (p. 4; Appendix B.2.1, pp. 13–14): rank-based uses k segments of
  equal probability with one sample per segment; proportional uses a "sum-tree"
  whose leaves are priorities and whose internal nodes are sums, giving O(log N)
  update and sampling; for a minibatch of k, [0, p_total] is split into k equal
  ranges and one value is drawn uniformly from each.

**Algorithm 1, "Double DQN with proportional prioritization" (p. 5).**
Line 2 initializes p_1 = 1. Line 6: "Store transition (S_{t−1}, A_{t−1}, R_t, γ_t,
S_t) in H with maximal priority p_t = max_{i<t} p_i". Line 9: sample j ∼ P(j) =
p_j^α / Σ_i p_i^α. Line 10: "Compute importance-sampling weight w_j = (N ·
P(j))^−β / max_i w_i". Line 11: Double DQN TD error. Line 12: "Update transition
priority p_j ← |δ_j|". Line 13: accumulate Δ ← Δ + w_j·δ_j·∇_θ Q(S_{j−1}, A_{j−1}).

**IS weights and annealing (§3.4, p. 5).** "Prioritized replay introduces bias
because it changes this distribution in an uncontrolled fashion, and therefore
changes the solution that the estimates will converge to (even if the policy and
state distribution are fixed)."
w_i = (1/N · 1/P(i))^β, which "fully compensates for the non-uniform probabilities
P(i) if β = 1". The weights are folded in by using w_i·δ_i in place of δ_i, and the
paper calls this "thus weighted IS, not ordinary IS" (see Contradictions). "For
stability reasons, we always normalize weights by 1/max_i w_i so that they only
scale the update downwards." Unbiased updates matter most "near convergence at the
end of training"; "we linearly anneal β from its initial value β_0 to 1". The
choice of β "interacts with choice of prioritization exponent α". The paper gives
a second reason for IS: prioritization replays high-error transitions many times
while "the IS correction reduces the gradient magnitudes (and thus the effective
step size in parameter space)".

**Normalization and β (Appendix B.2.1, p. 14).** "whenever importance sampling is
used, all weights w_i were scaled so that max_i w_i = 1 ... as β approaches 1, the
normalization constant grows, which reduces the effective average update in a
similar way to annealing the step-size η."

**Atari setup and hyperparameters (§4, p. 6; Appendix B.2.2, p. 14, Tables 2–3).**
Baselines replay from a sliding window of the last 10^6 transitions, minibatches of
32, one update per 4 new transitions, "so all experience is replayed 8 times on
average"; rewards and TD errors clipped to [−1, 1]. The only change from the
baseline besides sampling: step size η reduced by a factor of 4. Chosen by "a
coarse grid search (evaluated on a subset of 8 games)": α = 0.7, β_0 = 0.5
(rank-based) and α = 0.6, β_0 = 0.4 (proportional). Table 2 grid: α ∈ {0, 0.4,
0.5, 0.6, 0.7, 0.8}, β ∈ {0, 0.4, 0.5, 0.6, 1}, η ∈ {η_b, η_b/2, η_b/4, η_b/8}
with η_b = 0.00025. Table 3: arrows denote linear annealing reaching the limit "at
the end of training"; the rank-based variant on plain DQN was "an early version
without IS", where bias was corrected by annealing α from 0.5 to 0.

**Atari results (Table 1, p. 7; Table 6 caption, p. 20).** Human-starts evaluation.
Table 6: scores "from a single training run each".

**Figure 12 (p. 19).** Rank-based prioritization with full IS (β = 1) against
uniform (α = 0) and uncorrected prioritization (β = 0) on "a few selected games":
"Compared to uncorrected prioritized replay, importance sampling makes learning less
aggressive, leading on the one hand to slower initial learning, but on the other
hand to a smaller risk of premature convergence and sometimes better ultimate
results. Compared to uniform replay, fully corrected prioritization is on average
better."

**Off-policy link (§6 "Off-policy Replay", pp. 8–9).** "we recover weighted IS with
w = ρ, α = 0, β = 1 and rejection sampling with p = min(1; ρ), α = 1, β = 0, in
the proportional variant." Useful for the lesson's link to the course's
off-policy importance sampling lesson.

### 2. Hessel et al., "Rainbow: Combining Improvements in Deep Reinforcement Learning" (AAAI 2018)

```text
URL:         https://arxiv.org/abs/1710.02298  (v1, 6 Oct 2017, the only arXiv version; 14 pages with appendix)
             https://ojs.aaai.org/index.php/AAAI/article/view/11796  (AAAI-18 proceedings version, pp. 3215–3222, no appendix)
Kind:        primary. The authors built the agent and ran the ablation.
Establishes: firsthand: the ablation design, the metric, the per-component findings in the authors' words, Rainbow's prioritization hyperparameters.
Locators:    arXiv v1 PDF page numbers, with AAAI printed page numbers where they differ.
```

Authors as printed: Matteo Hessel, Joseph Modayil, Hado van Hasselt, Tom Schaul,
Georg Ostrovski, Will Dabney, Dan Horgan, Bilal Piot, Mohammad Azar, David Silver;
all DeepMind.

**Ablation design (arXiv p. 6; AAAI p. 3220, "Ablation studies").** "Since Rainbow
integrates several different ideas into a single agent, we conducted additional
experiments to understand the contribution of the various components, in the
context of this specific combination." "In each ablation, we removed one component
from the full Rainbow combination." The AAAI text adds "and trained the resulting
agent on all Atari games". Three views: Figure 3 (median human-normalized score
against frames), Figure 2 bottom row (number of games above 20%, 50%, 100%, 200%,
500% of human), Figure 4 (per-game gain or loss "averaged over the full learning
run").

**Metric (arXiv p. 4, "Evaluation Methodology"; Figure 3 caption, p. 6).** 57 Atari
2600 games; scores normalized per game so that "0% corresponds to a random agent
and 100% to the average score of a human expert"; evaluation every 1M environment
steps, pausing learning and evaluating for 500K frames; episodes truncated at 108K
frames. Figure 3: "Median human-normalized performance across 57 Atari games, as a
function of time. We compare our integrated agent (rainbow-colored) to DQN (gray)
and to six different ablations (dashed lines)." 200M frames on the x-axis. Mean is
"potentially less informative, as it is dominated by a few games (e.g., Atlantis)".

**The authors' findings, in order (arXiv p. 6; AAAI p. 3220). Quote, because the
ranking is the claim the lesson rests on.**
- "Prioritized replay and multi-step learning were the two most crucial components
  of Rainbow, in that removing either component caused a large drop in median
  performance. Unsurprisingly, the removal of either of these hurt early
  performance. Perhaps more surprisingly, the removal of multi-step learning also
  hurt final performance. Zooming in on individual games (Figure 4), we see both
  components helped almost uniformly across games (the full Rainbow performed
  better than either ablation in 53 games out of 57)."
- "Distributional Q-learning ranked immediately below the previous techniques for
  relevance to the agent's performance. Notably, in early learning no difference is
  apparent, as shown in Figure 3, where for the first 40 million frames the
  distributional-ablation performed as well as the full agent."
- Noisy Nets: "the agent performed better when Noisy Nets were included ...
  performance was worse in aggregate (red line in Figure 3). While the removal of
  Noisy Nets produced a large drop in performance for several games, it also
  provided small increases in other games (Figure 4)."
- Dueling: "In aggregate, we did not observe a significant difference when
  removing the dueling network from the full Rainbow."
- Double Q-learning: "the observed difference in median performance (Figure 3) is
  limited, with the component sometimes harming or helping depending on the game."
  The authors hypothesize that the distributional support [−10, 10] clips returns
  and "counteracts the overestimation bias of Q-learning", and that "the
  importance of double Q-learning may increase if the support of the distributions
  is expanded." This is the paper's stated interaction between parts.
- Discussion (arXiv p. 6; AAAI p. 3220): "within the integrated algorithm, all but
  one of the components provided clear performance benefits." The paper does not
  name the one.

**Figure 4 caption.** arXiv p. 7: "Performance is the area under the learning
curve, normalized relative to the Rainbow agent and DQN. Two games where DQN
outperforms Rainbow are omitted. The ablation leading to the strongest drop is
highlighted for each game. The removal of either prioritization or multi-step
learning reduces performance across most games, but the contribution of each
component varies substantially per game." AAAI p. 3221 names the omitted games:
"Venture and Bowling, where DQN outperformed Rainbow, are omitted."

**How Rainbow prioritizes (arXiv pp. 2–3; AAAI pp. 3216–3217).** PER is described
as sampling "with probability p_t relative to the last encountered absolute TD
error: p_t ∝ |R_{t+1} + γ_{t+1} max_{a'} q_θ̄(S_{t+1}, a') − q_θ(S_t, A_t)|^ω,
where ω is a hyper-parameter". "New transitions are inserted into the replay buffer
with maximum priority, providing a bias towards recent transitions. Note that
stochastic transitions might also be favoured, even when there is little left to
learn about them." In the integrated agent, "all distributional Rainbow variants
prioritize transitions by the KL loss, since this is what the algorithm is
minimizing: p_t ∝ (D_KL(Φ_z d_t^(n) || d_t))^ω."

**Prioritization hyperparameters (arXiv p. 4; AAAI p. 3218; Table 1).** "For replay
prioritization we used the recommended proportional variant, with priority exponent
ω of 0.5, and linearly increased the importance sampling exponent β from 0.4 to 1
over the course of training. The priority exponent ω was tuned comparing values of
{0.4, 0.5, 0.7}. Using the KL loss of distributional DQN as priority, we have
observed that performance is very robust to the choice of ω." Also: DQN variants
wait 200K frames before learning; "with prioritized replay, it is possible to start
learning sooner, after only 80K frames." Table 1 rows: min history 80K frames;
Adam learning rate 0.0000625; exploration ε 0.0; Noisy σ_0 0.5; target network
period 32K frames; Adam ε 1.5 × 10^−4; prioritization type proportional;
prioritization exponent ω 0.5; IS β 0.4 → 1.0; multi-step n 3; 51 atoms;
support [−10, 10]. Appendix Table 4 (arXiv p. 10): memory 1M transitions, update
every 4 agent steps, minibatch 32, discount 0.99. "In all Rainbow's variants we
used a learning rate of α/4" with α = 0.00025 (Rainbow's α is the learning rate).

**Headline scores (Table 2, arXiv p. 5).** Median normalized score of the best
snapshot: Rainbow 223% (no-ops), 153% (human starts); Prioritized DDQN 140% /
128% (published scores). No ablation scores are tabulated anywhere in the paper,
including the appendix tables 5 and 6.

**Runs per game.** Not stated anywhere in the arXiv v1 text (main body or appendix)
or in the AAAI text. Searched for "seed", "run", "independent", "variance".

**Pointers (one each, not to be taught).** Dueling networks: Wang et al., "Dueling
Network Architectures for Deep Reinforcement Learning",
https://arxiv.org/abs/1511.06581. Distributional RL (C51): Bellemare, Dabney,
Munos, "A Distributional Perspective on Reinforcement Learning", ICML 2017,
https://arxiv.org/abs/1707.06887. Noisy nets: Fortunato et al., "Noisy Networks for
Exploration", ICLR 2018, https://arxiv.org/abs/1706.10295. Titles and venues
confirmed from the arXiv abstract pages; contents not read.

### 3. Obando-Ceron & Castro, "Revisiting Rainbow: Promoting more Insightful and Inclusive Deep Reinforcement Learning Research" (ICML 2021)

```text
URL:         https://arxiv.org/abs/2011.14826  (read v2, 21 May 2021)
             https://proceedings.mlr.press/v139/ceron21a.html  (PMLR 139, pp. 1373–1383)
Kind:        primary for its own reruns; it is a different group's experiment, so it tests Hessel et al. from outside.
Establishes: firsthand: ablations of Rainbow on four classic-control tasks and five MinAtar games, with many seeds.
Locators:    arXiv v2 PDF pages.
```

Authors as printed: Johan S. Obando-Ceron and Pablo Samuel Castro (PMLR lists
Johan Samir Obando Ceron).

- Method (§4.1, p. 3): same add-one and remove-one design as Hessel et al.,
  "sweeping over learning rates for each"; built on Dopamine with noisy nets,
  double DQN and dueling added back. CartPole, Acrobot, LunarLander, MountainCar
  with MLPs of 2 layers × 512 units, trained on CPU; MinAtar's five games
  (Asterix, Breakout, Freeway, Seaquest, SpaceInvaders) with one conv layer and one
  linear layer.
- Seeds (Figure 1 and Figure 2 captions, p. 4): classic control "averaged over 100
  independent runs (shaded areas show 95% confidence intervals)"; MinAtar
  "averaged over 10 independent runs (shaded areas show 90% confidence
  intervals)".
- Their summary (§4.2, p. 4): "the performance of the different components is not
  uniform throughout all environments; a finding which is consistent with the
  results observed by Hessel et al. (2018). However, if we were to suggest a single
  agent that balances the tradeoffs of the different algorithmic components, our
  analysis would be consistent with Hessel et al. (2018): combining all components
  produces a better overall agent." Distributional RL "when added on its own to
  DQN, may actually hurt performance", and performance "can sometimes increase
  when distributional RL is removed from Rainbow".
- Conclusion (§7, p. 8): "we were able to reproduce, at a high-level, the findings
  of Hessel et al. (2018)". With 10 runs on classic control "the confidence
  intervals were very wide and inconclusive"; 100 runs tightened them.
- Ranking of removals (Appendix F, p. 18). The tables "list the algorithmic
  components that had the most positive effect". Row "Rainbow −" (removal from
  Rainbow), Table 4 (classic control): CartPole Mult/Noi, Acrobot Mult/Noi,
  LunarLander Dist/Mult, MountainCar Mult/Noi. Table 5 (MinAtar): Asterix
  Dist/Mult, Breakout Mult/Dist, Freeway Dist/Due, Seaquest Mult/Due,
  SpaceInvaders Dist/Mult. Table 6, most important single component on removal:
  multi-step (classic control), distributional (MinAtar). Prioritized replay
  appears in no "Rainbow −" cell. It does appear among the top additions: to DQN
  on Acrobot ("Prio/ Mult") and to QR-DQN, IQN, M-DQN and M-IQN in several cells.
  Table 6 lists it as the most important addition to QR-DQN, M-DQN and M-IQN on
  MinAtar.
- Their Figures 1 and 2 (bottom rows, p. 4), read by eye at the final iteration:
  the "No Prioritized" curve lies inside or next to Rainbow's band in all nine
  environments, and ends above Rainbow on MinAtar Asterix (about 45 vs 42) and
  Seaquest (about 13 vs 10), with overlapping bands.
- Their PER differs from Hessel et al.'s. The paper does not list PER exponents.
  The released code (`revisiting_rainbow/Agents/rainbow_agent_new.py`, lines
  298–334 at commit 7cd2bc6, https://github.com/JohanSamir/revisiting_rainbow)
  sets loss weights to 1/sqrt(P) normalized by the minibatch maximum, so β is
  fixed at 0.5 with no annealing, and sets priority to sqrt(loss), so the priority
  exponent is 0.5 on the loss. The code comment, inherited from Dopamine, reads:
  "The original prioritized experience replay uses a linear exponent schedule 0.4
  -> 1.0. Comparing the schedule to a fixed exponent of 0.5 on 5 games (Asterix,
  Pong, Q*Bert, Seaquest, Space Invaders) suggested a fixed exponent actually
  performs better, except on Pong."
- §3 (p. 3) prices Hessel et al.'s evidence at "approximately 34,200 GPU hours".
  That figure assumes five runs per game ("it is common to use at least five
  independent runs"). It does not report what Hessel et al. ran.

### 4. Agarwal, Schwarzer, Castro, Courville, Bellemare, "Deep Reinforcement Learning at the Edge of the Statistical Precipice" (NeurIPS 2021)

```text
URL:         https://arxiv.org/abs/2108.13264  (read v4, 5 Jan 2022)
Kind:        secondary on Rainbow's run count. Different authors (Google Research / Mila) reporting on Hessel et al. from outside; no citation for the claim is given.
Establishes: repeats, without a source, that Hessel et al. reported results from one run.
Locators:    p. 8, footnote 9.
```

Quote, because the wording is the only evidence for the commission's "one run"
caveat: "Dopamine Rainbow differs from that of Hessel et al. [42] by not including
double DQN, dueling architecture and noisy networks. Also, results in [42] were
reported using a single run without sticky actions." The paper's acknowledgements
thank Matteo Hessel and Tom Schaul among others, which places the authors close
to the source but does not make the footnote a primary.

### 5. Package and API checks (gymnasium, numpy, torch on CPU), December 2026

```text
URL:         https://pypi.org/project/gymnasium/1.4.0/
             https://pypi.org/project/numpy/2.4.6/
             https://pypi.org/project/torch/2.15.0/
             https://gymnasium.farama.org/api/env/
             https://numpy.org/doc/stable/reference/random/generated/numpy.random.Generator.choice.html
             https://docs.pytorch.org/docs/2.15/generated/torch.multinomial.html
Kind:        primary. The package index and each project's own documentation.
Establishes: current releases, their Python floors, and the call signatures a PER listing would use.
Locators:    PyPI JSON metadata (queried 2026-12-05); the named API entries.
```

- gymnasium: latest 1.4.0 (uploaded 2026-10-05), requires Python ≥ 3.10.
  `Env.reset(*, seed=None, options=None) -> (obs, info)` and `Env.step(action) ->
  (obs, reward, terminated, truncated, info)`, from the docs page.
- numpy: latest 2.5.5 (2026-11-15), requires Python ≥ 3.12. The course's pin
  2.4.6 (2026-05-18) requires Python ≥ 3.11. `Generator.choice(a, size=None,
  replace=True, p=None, axis=0, shuffle=True)`, from the v2.5 manual.
- torch: latest 2.15.0 (2026-10-28), requires Python ≥ 3.11, wheels for macOS
  arm64, Linux x86_64/aarch64, Windows amd64. `torch.multinomial(input,
  num_samples, replacement=False, *, generator=None, out=None)`, from the 2.15
  docs. The unversioned "stable" docs URL redirects to the 2.15 page.
- Run check in this session (uv 0.11.32, Python 3.13): a script pinned to
  `numpy==2.4.6` and `gymnasium==1.4.0` ran `rng.choice(N, size=k, p=P)`, the
  weight `(N*P[idx])**-beta / max`, a custom `gymnasium.Env` with
  `spaces.Discrete`, `reset(seed=1)` returning `(0, {})`, and a 5-tuple `step`.
  A script pinned to `torch==2.15.0` (the CPU build, `2.15.0+cpu`, from the
  PyTorch CPU index) ran `torch.multinomial(P, 8, replacement=True,
  generator=g)`, IS-weighted squared TD loss and `backward()`. Torch alone printed
  a harmless `UserWarning: Failed to initialize NumPy`; listing gymnasium or
  numpy as a dependency removes it.
- The course's DQN lessons pin `torch==2.15.0` and `gymnasium==1.4.0`, both
  current. The lesson `reporting-results-across-seeds` declares
  `requires-python = ">=3.10"` with `numpy==2.4.6`, which needs ≥ 3.11; a new
  listing that pins numpy 2.4.6 should declare ≥ 3.11.

## Contradictions

1. **"One run per game" is not stated by Rainbow.** The commission lists it among
   "the caveats the paper states". Hessel et al. never give a run or seed count
   (arXiv v1 with appendix; AAAI). The only source is a secondary footnote
   (Agarwal et al. 2021, p. 8, fn. 9). The PER paper does state "a single training
   run each" for its own Atari table (p. 20). The page should attribute the
   one-run fact to Agarwal et al., or say the paper reports no run count.

2. **The ranking is clearest early in training.** The authors say removing
   prioritization or multi-step "caused a large drop in median performance" and
   that both removals "hurt early performance", and they single out multi-step as
   also hurting "final performance". Pixel readings of Figure 3 (Numbers below)
   put no priority ≈ 135%, no multi-step ≈ 142% and no distribution ≈ 148% at
   200M frames, against Rainbow ≈ 210–220%. At 25M frames the gap is far wider (no
   priority ≈ 63%, no multi-step ≈ 45%, no distribution ≈ 115%). The figure
   supports "removing either costs the most" over the run as a whole. At the last
   frame, distributional RL is within about 13 points of them.

3. **"53 games out of 57" does not match Figure 4 if read as "better than both".**
   In Figure 4 the no-priority bar rises above the Rainbow line (the ablation's area
   under the curve exceeded Rainbow's) on 6 of the 55 plotted games: beam_rider,
   breakout, defender, krull, road_runner (barely) and seaquest. Pixel detection
   on the 600-dpi render confirms the six. So Rainbow beat the no-priority ablation
   in at most 51 of 57 games on that measure. The sentence works if "either" means
   "at least one of the two". The no-multi-step row also rises above the line on
   beam_rider, breakout and seaquest, which leaves 4 games where both ablations
   beat Rainbow, and 57 − 4 = 53. That reading is my inference. Quote the sentence
   as written, and do not paraphrase it as "removing prioritized replay hurt 53 of
   57 games".

4. **Rainbow ablated KL-loss prioritization, not |δ| prioritization.** The lesson
   teaches P(i) ∝ |δ_i|^α. In Rainbow "all distributional Rainbow variants
   prioritize transitions by the KL loss", so the "no priority" curve removes
   KL-loss prioritization from a distributional agent. The paper does not say what
   the no-distribution ablation used as priority. It presumably used |δ|.

5. **The ranking did not carry to small environments for prioritized replay.**
   Obando-Ceron & Castro found multi-step the most important removal on classic
   control and distributional on MinAtar. Prioritized replay was never among the
   top two removals in nine environments (Appendix F). Their PER used a fixed β of
   0.5 and sqrt-loss priorities, not Rainbow's 0.4 → 1 schedule, so the comparison
   is not like for like. They still conclude that their results reproduce Hessel
   et al. "at a high-level". This changes what the lesson can say: the Atari
   finding is the reason to teach PER, but it is benchmark- and agent-specific.
   Multi-step's importance did transfer to classic control.

6. **Revisiting Rainbow's Table 5 disagrees with its own Figure 2 on Breakout.**
   Table 5 lists "Mult/ Dist" as the most positive components for Rainbow −
   Breakout. Figure 2 shows No Distributional ending highest on Breakout (about
   12.7 vs Rainbow about 11.3). Either the table is in error or it uses a measure
   it does not state. Neither reading involves prioritization, but cite the table
   with care.

7. **PER's "weighted IS" is not the course's weighted IS.** PER §3.4 says folding
   w_i into the update "is thus weighted IS, not ordinary IS", and §6 says w = ρ,
   α = 0, β = 1 "recover[s] weighted IS". The course's `off-policy-importance-sampling`
   lesson defines weighted IS as dividing by the sum of the ratios (Sutton & Barto
   eq. 5.6). PER divides by max_i w_i, a single constant. Arithmetic (mine, for
   the editor to check): with β = 1 and the max taken over the whole buffer,
   w_i = (1/(N·P(i))) · c with c = N · min_j P(j), so Σ_i P(i)·w_i·g_i =
   c · (1/N) Σ_i g_i. The expected update is the uniform one scaled by c ≤ 1. That
   is ordinary IS times a constant, which matches PER B.2.1's remark that the
   normalizer acts like a smaller step size. With per-minibatch normalization, as in
   the Revisiting Rainbow code, c varies by batch. The page should not adopt PER's
   label without saying which normalization it means. Also, after max-normalization
   the factor N cancels: w_i / max_j w_j = (min_j P(j) / P(i))^β.

8. **Internal inconsistencies in PER.**
   - §4 says the grid search used "a subset of 8 games". Appendix B.2.2 lists 7:
     Breakout, Pong, Ms. Pac-Man, Q*bert, Alien, Battlezone, Asterix.
   - §3.3 defines proportional priority as |δ_i| + ε. Algorithm 1 line 12 writes
     p_j ← |δ_j| without ε.
   - Algorithm 1 line 10 divides by "max_i w_i" without saying whether the max
     runs over the minibatch or the whole memory. B.2.1 says only "all weights w_i
     were scaled so that max_i w_i = 1".

9. **Notation clash between the papers.** Rainbow writes the priority exponent as
   ω and uses α for the learning rate. It writes "p_t ∝ |δ|^ω", which treats the
   priority and the sampling probability as one quantity. PER separates the
   priority p_i from the probability P(i) = p_i^α / Σ p_k^α. Use PER's notation on
   the page and translate Rainbow's ω = 0.5 to α = 0.5.

10. **Version differences in Rainbow.** The Figure 3 caption says curves are
    "smoothed with a moving average over 5 points" (arXiv) and "over 10 points"
    (AAAI); the plotted curves look the same. Only the AAAI caption of Figure 4
    names Venture and Bowling. The ablation paragraphs are otherwise word for word
    the same.

11. **Commission phrasing on growth with n.** The commission says uniform replay
    "needs a number of updates that grows exponentially with n". PER's text says
    the environment needs "an exponential number of random steps until the first
    non-zero reward" (exploration), and calls the oracle's advantage an
    "exponential speed-up". Its figures plot updates against memory size, not n.
    Read from Figure 2 left, uniform's curve has a log-log slope of about 1 against
    memory size N = 2^(n+1) − 2, so updates grow roughly in proportion to N and
    therefore exponentially in n. The commission's sentence holds, but the paper
    shows it through N.

## Numbers

```text
Figure: P(i) = p_i^α / Σ_k p_k^α; α = 0 is uniform
Owner:  Schaul et al. 2016, Eq. (1), §3.3, p. 4
Scope:  both stochastic variants

Figure: proportional p_i = |δ_i| + ε; rank-based p_i = 1/rank(i), rank by |δ_i| over the memory
Owner:  Schaul et al. 2016, §3.3, p. 4
Scope:  ε unspecified ("a small positive constant")

Figure: w_i = (N · P(i))^−β, divided by max_i w_i; full correction at β = 1
Owner:  Schaul et al. 2016, §3.4 p. 5; Algorithm 1 line 10 p. 5; B.2.1 p. 14
Scope:  N = memory size; max set unspecified

Figure: new transitions stored with priority max_{i<t} p_i; p_1 = 1
Owner:  Schaul et al. 2016, Algorithm 1 lines 2 and 6, p. 5; §3.2 p. 3
Scope:  stochastic and greedy variants

Figure: Cliffwalk n = 2 to 16; γ = 1 − 1/n; η = 1/4; θ_i ∼ N(0, 0.1); converged when Q MSE < 10^−3
Owner:  Schaul et al. 2016, Appendix B.1, p. 13
Scope:  tabular and linear Q-learning on a fixed memory

Figure: memory holds 2^(n+1) − 2 transitions, exactly one with reward 1; random success chance 2^−n
Owner:  Schaul et al. 2016, Appendix B.1 p. 13; §3.1 p. 2
Scope:  e.g. n = 10 gives 2,046 transitions

Figure: 10 runs per point; median plotted, faint min/max
Owner:  Schaul et al. 2016, Figure 1 and Figure 2 captions, pp. 3–4
Scope:  all Cliffwalk curves

Figure: Figure 2 left (tabular), read by eye at the largest memory (about 5×10^4 transitions): uniform ≈ 8×10^5 updates, greedy ≈ 1×10^5, oracle ≈ 1.2×10^3
Owner:  Schaul et al. 2016, Figure 2 left, p. 4 (visual reading; treat as ±50%)
Scope:  median of 10 runs

Figure: Figure 2 left at 10^3 transitions, by eye: uniform ≈ 2×10^4, greedy ≈ 2–3×10^3, oracle ≈ 5×10^2 updates
Owner:  Schaul et al. 2016, Figure 2 left, p. 4 (visual reading)
Scope:  median of 10 runs

Figure: Atari PER hyperparameters: rank-based α = 0.7, β_0 = 0.5; proportional α = 0.6, β_0 = 0.4; β → 1 linearly by end of training; step size 0.00025/4
Owner:  Schaul et al. 2016, §4 p. 6; Table 3 p. 14
Scope:  Double DQN base, 57 games

Figure: DQN replays each transition 8 times on average (memory 10^6, minibatch 32, one update per 4 transitions)
Owner:  Schaul et al. 2016, §1 p. 1 and §4 p. 6
Scope:  baseline replay

Figure: PER Atari medians: DQN 48% → rank-based 106% (49 games); Double DQN 111% → rank-based 113%, proportional 128% (57 games); proportional beats Double DQN on 42 of 57 games
Owner:  Schaul et al. 2016, Table 1, p. 7
Scope:  human-starts, best snapshot, single training run per game

Figure: Rainbow PER: proportional, ω (= PER's α) 0.5 from {0.4, 0.5, 0.7}; β 0.4 → 1.0 linearly over training; priority = KL loss; learning starts at 80K frames
Owner:  Hessel et al. 2018, arXiv p. 4 / AAAI p. 3218, text and Table 1
Scope:  all Rainbow variants

Figure: ablation metric: median human-normalized score over 57 Atari games, 0–200M frames, evaluated every 1M steps
Owner:  Hessel et al. 2018, arXiv pp. 4 and 6, Figure 3
Scope:  one curve per agent; run count unstated

Figure: Figure 3 at 200M frames, pixel readings (±5 points): Rainbow ≈ 210–220%, no double ≈ 209%, no dueling ≈ 205%, no noisy ≈ 165–180% (falling at the end), no distribution ≈ 148%, no multi-step ≈ 142%, no priority ≈ 135%, DQN ≈ 37%
Owner:  Hessel et al. 2018, Figure 3, arXiv p. 6 (my reading of the plot; the paper tabulates none of these)
Scope:  smoothed median curves

Figure: Figure 3 series, pixel readings (no priority / no multi-step / no distribution / no noisy / no dueling / no double): 25M ≈ 63 / 45 / 115 / 119 / 122 / 117%; 50M ≈ 108 / 105 / 118 / 135 / 148 / 150%; 100M ≈ 120 / 116 / 137 / 152 / 167 / 164%; 150M ≈ 129 / 132 / 144 / 161 / 183 / 198%; 200M ≈ 135 / 142 / 148 / 169 / 206 / 209%. Rainbow ≈ 115% at 25M, ≈ 150% at 50M, ≈ 180% at 100M, ≈ 200% at 150M
Owner:  Hessel et al. 2018, Figure 3, arXiv p. 6 (my reading)
Scope:  for a redrawn chart only if captioned as read from the paper's figure

Figure: distributional ablation matches full Rainbow for the first 40M frames
Owner:  Hessel et al. 2018, arXiv p. 6 (authors' words)
Scope:  median curve

Figure: "full Rainbow performed better than either ablation in 53 games out of 57"
Owner:  Hessel et al. 2018, arXiv p. 6
Scope:  ambiguous; see Contradictions 3

Figure: no-priority ablation above Rainbow on 6 of 55 plotted games (area under curve)
Owner:  Hessel et al. 2018, Figure 4, arXiv p. 7 (my count from the figure)
Scope:  Venture and Bowling omitted

Figure: Rainbow final medians 223% (no-ops), 153% (human starts); Prioritized DDQN 140% / 128%
Owner:  Hessel et al. 2018, Table 2, arXiv p. 5
Scope:  best snapshot, 57 games

Figure: Revisiting Rainbow seeds: 100 runs (classic control, 95% CI), 10 runs (MinAtar, 90% CI)
Owner:  Obando-Ceron & Castro 2021, Figures 1–2, p. 4
Scope:  4 + 5 environments
```

## Limits

- PER does not give α, β, ε, minibatch size, or whether IS weights were applied
  for the Cliffwalk stochastic variants (Figure 2 right). The writer chooses these
  and says so.
- PER gives the oracle in one sentence and no algorithm. A reimplementation
  (argmax over transitions of the global loss after a trial update) is the
  writer's construction.
- No Cliffwalk numbers are tabulated. Every update count from Figures 1–2 is a
  visual reading of a log-log plot. The x-axis range of the plotted runs could not
  be matched exactly to n.
- Rainbow tabulates no ablation scores. Every ablation percentage above is my pixel
  reading of Figure 3.
- Rainbow does not state its runs per game. "One run" rests on one secondary
  footnote (Agarwal et al. 2021) that cites nothing.
- Rainbow does not say whether the ablations kept every other hyperparameter fixed.
  In particular it does not say whether "no priority" kept the 80K-frame learning
  start that the authors tie to prioritized replay, or went back to 200K.
- Rainbow does not name the component in "all but one of the components provided
  clear performance benefits". Its text describes both dueling and double
  Q-learning as having little aggregate effect.
- Whether PER's max_i w_i runs over the minibatch or the whole memory is not
  stated.
- Revisiting Rainbow's PER settings come from its released code, not the paper.
  The paper does not discuss prioritized replay's ranking in its text; the finding
  is in Appendix F tables and Figures 1–2.
- Torch was tested as the CPU build from the PyTorch index (`2.15.0+cpu`), not the
  default PyPI Linux wheel, which pulls CUDA libraries. The API is the same.

## Source assets

```text
Asset: Schaul et al. 2016, Figure 1 left, p. 3: the Blind Cliffwalk chain diagram (states 1…n, solid right arrows, dashed red "wrong" arrows back to termination, green R=1 arrow)
Shows: the environment's structure in one picture
Crop:  diagram only; the lesson may prefer to redraw it as SVG with its own n
```

```text
Asset: Schaul et al. 2016, Figure 2, p. 4: two log-log panels of updates needed against memory size (left: tabular, oracle/greedy/uniform; right: linear, oracle/rank-based/proportional/uniform)
Shows: uniform's cost rising about one decade per decade of memory while the oracle stays nearly flat, with prioritization between them
Crop:  keep both panels with axis labels and legends; the caption must give the median-of-10-runs and min/max meaning of the faint lines
```

```text
Asset: Schaul et al. 2016, Algorithm 1, p. 5
Shows: where max-priority insertion (line 6), sampling (line 9), the normalized IS weight (line 10) and the priority update (line 12) sit in one loop
Crop:  the full algorithm box; better transcribed than captured, since the page will print its own code
```

```text
Asset: Schaul et al. 2016, Figure 12, p. 19: learning curves for full IS (β = 1), uncorrected (β = 0) and uniform on a few games
Shows: IS slowing early learning against uncorrected prioritization
Crop:  optional; Atari is mention only, so likely unused
```

```text
Asset: Hessel et al. 2018, Figure 3 (arXiv p. 6; AAAI p. 3220): median human-normalized score against millions of frames for Rainbow, DQN and six ablations
Shows: the ranking of removals, the early gap for no-priority and no-multi-step, distributional's late divergence, dueling and double near the full agent
Crop:  keep the legend, both axes and the DQN line; cite arXiv v1 or AAAI, since the smoothing stated in the caption differs (5 vs 10 points)
```

```text
Asset: Hessel et al. 2018, Figure 4 (arXiv p. 7; AAAI p. 3221): per-game bars of each ablation's area under the curve between Rainbow and DQN lines
Shows: no-priority losses on most games, with gains on six; how much per-game variation the median hides
Crop:  the no-priority and no-multi-step rows with game labels; the full figure is too dense for a phone
```

```text
Asset: Obando-Ceron & Castro 2021, Figures 1 and 2 bottom rows, p. 4: ablation curves on four classic-control tasks and five MinAtar games with confidence bands
Shows: No Prioritized close to Rainbow on small environments
Crop:  "No Prioritized" and "Rainbow" are hard to tell apart at small size; only usable with an annotation, so a sentence is probably better
```

PyPI and documentation pages: None found.

## Discarded

```text
https://research.google/blog/reducing-the-computational-cost-of-deep-reinforcement-learning-research/: Castro's July 2021 blog post restates the Revisiting Rainbow paper and says nothing specific about prioritized replay; the paper is the better citation.
https://raw.githubusercontent.com/JohanSamir/revisiting_rainbow/master/README.md: describes the repository only; the agent file at commit 7cd2bc6 is what carries the PER settings.
```
