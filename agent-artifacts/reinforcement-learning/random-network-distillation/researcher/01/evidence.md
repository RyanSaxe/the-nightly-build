# Evidence: random network distillation (researcher 01)

The method, its error sources, the normalizations, the two-head return
combination and the Montezuma's Revenge numbers are all on the page in Burda et
al. (arXiv v1, textually identical to the ICLR 2019 peer-reviewed deposit), and
the released code confirms each piece with line numbers. The noisy-TV problem is
named and demonstrated in the Large-Scale Study of Curiosity (Section 5, Figure
6), and the image goes back through Pathak et al. 2017 to Schmidhuber's
white-noise screen. The record is thin, and in places contrary, on the
commission's central quantitative claim. No source I found shows that RND error
falls like 1/√N. The RND paper claims only that error is lower on inputs
similar to those trained on (MNIST, Figure 2). Lobel et al. 2023 say the decay
rate is unknown and depends on SGD dynamics, and in their measurement against
true counts RND's bonus falls faster than 1/√N at high counts with large
scatter. Lobel et al.'s RND-like ablation (a trainable network plus a frozen
random prior, fitted to zero) gives almost no bonus after the first visit.
Zanger et al. 2026 show that in the converged infinite-width limit the error
vanishes at training points, which (my inference) leaves no trace of how often
a point was seen. Yang et al. 2024 report that RND cannot tell apart
states visited different numbers of times late in training. The count that
1/√N belongs to is recovered exactly only when the target is made stochastic
(Lobel et al.'s coin flips), which is the opposite of RND's design. The
noisy-TV half of the idea has empirical support (Mavor-Parker et al. 2022: RND
explores poorly in MiniGrid when half of the observation is uniform noise), and
the OpenAI blog's "immune to the noisy-TV problem" is the claim it contradicts.
RND's own MNIST experiment also shows error falling on never-repeated inputs
from a familiar distribution, so "an observation that never repeats keeps the
error up forever" holds only when the fresh observations are too varied for the
predictor to generalize across. The lesson's run has to settle that.

## Sources

### 1. Burda, Edwards, Storkey, Klimov, "Exploration by Random Network Distillation"

```text
URL:         https://arxiv.org/abs/1810.12894 (only version: v1, 30 Oct 2018; PDF https://arxiv.org/pdf/1810.12894v1)
             ICLR 2019 record: https://openreview.net/forum?id=H1lJJnR5Ym (gated by a bot challenge; not opened)
             Peer-reviewed deposit: https://www.pure.ed.ac.uk/ws/files/181350841/Exploration_by_Random_BURDA_DoA211218_AFV.pdf
Kind:        primary. The authors own the method, the ablations and every Montezuma's Revenge number.
Establishes: firsthand: the method definition, the error-source taxonomy, the normalizations, the two-value-head
             combination with non-episodic intrinsic returns, all Atari results and hyperparameters.
Locators:    printed page numbers equal arXiv PDF pages (the Edinburgh deposit adds one cover page; I diffed the
             two texts sentence by sentence and found no difference beyond that cover).
```

Authors and affiliations as printed: Yuri Burda (OpenAI), Harrison Edwards
(OpenAI), Amos Storkey (Univ. of Edinburgh), Oleg Klimov (OpenAI); "Alphabetical
ordering; the first two authors contributed equally" (p. 1 footnote). The
Edinburgh deposit cites it as 7th International Conference on Learning
Representations (ICLR 2019), pp. 1-17, and labels it "Peer reviewed version".

Passages, with locators:

- **Method definition.** §2.2, p. 3. A fixed, randomly initialized target
  network f : O → R^k sets the prediction problem; a predictor f̂ : O → R^k is
  trained by gradient descent to minimize the expected MSE ‖f̂(x; θ) − f(x)‖²
  on data the agent collects. "The prediction error is expected to be higher
  for novel states dissimilar to the ones the predictor has been trained on."
  The intrinsic reward is i_t = ‖f̂(s_{t+1}) − f(s_{t+1})‖², computed on the
  next observation (Algorithm 1, Appendix A.2, p. 14). The bonus is added as
  r_t = e_t + i_t (§2.1, p. 2).
- **Why prediction error is a novelty signal (MNIST toy).** §2.2, p. 3, and
  Figure 2, p. 5. A predictor mimics a random target on training sets mixing
  class-0 images with a varying number of images of one target class, total
  size fixed. Test MSE on held-out target-class images falls as the number of
  target-class training examples grows (x-axis 0, 1, 3, 10, 30, 100, 300, 1000,
  3000, 5444; log scale). The held-out images were never trained on, so this
  measures error on similar inputs, not repeated ones. 10 seeds (Table 6,
  p. 17). Same paragraph: "standard gradient-based methods don't
  overgeneralize" to a predictor that copies the target on every input.
- **Count bonuses as the reference point.** §2.1, p. 3: in a tabular setting
  "i_t = 1/n_t(s) and i_t = 1/√n_t(s) have been used in prior work (Bellemare
  et al., 2016; Ostrovski et al., 2018)"; "In non-tabular cases it is not
  straightforward to produce counts, as most states will be visited at most
  once." The paper never claims its error equals or approximates either form.
- **Sources of prediction error.** §2.2.1 "Sources of prediction errors",
  pp. 3-4. (The brief says Section 2.2; the numbered list is subsection 2.2.1.)
  Four factors: (1) amount of training data, epistemic uncertainty; (2)
  stochasticity, "the target function is stochastic (aleatoric uncertainty)";
  (3) model misspecification, "necessary information is missing, or the model
  class is too limited to fit the complexity of the target function"; (4)
  learning dynamics, "the optimization process fails to find a predictor in the
  model class that best approximates the target function". p. 4: "Factor 1 is
  what allows one to use prediction error as an exploration bonus." "RND
  obviates factors 2 and 3 since the target network can be chosen to be
  deterministic and inside the model-class of the predictor network." Factor 4
  is not claimed to be removed.
- **Noisy-TV discussion.** p. 2 (introduction): agents maximizing
  forward-dynamics error "will tend to seek out stochastic transitions, like
  those involving randomly changing static noise on a TV, or outcomes of random
  events such as coin tosses"; RND's alternative is "a prediction problem where
  the answer is a deterministic function of its inputs". §2.2.1, p. 4: factor 2
  "results in the 'noisy-TV' problem. This is the thought experiment where an
  agent that is rewarded for errors in the prediction of its forward dynamics
  model gets attracted to local sources of entropy in the environment. A TV
  showing white noise would be such an attractor, as would a coin flip." §3.6,
  p. 9: the forward-dynamics baseline in Montezuma's Revenge "oscillates
  between two rooms", because sticky actions make it unpredictable whether one
  more step crosses the boundary; "This is a manifestation of the 'noisy TV'
  problem". §4, p. 9, repeats that dynamics-error methods suffer it "in
  stochastic or partially-observable environments". The paper discusses
  stochastic transitions only; it does not test RND on an observation that is
  itself fresh noise.
- **Relation to uncertainty.** §2.2.2, p. 4: with regression targets set to
  zero, Osband et al.'s randomized-prior objective "is equivalent to distilling
  a randomly drawn function from the prior"; "the MSE would be an estimate of
  the predictive variance of the ensemble (assuming the ensemble is unbiased)".
- **Combining intrinsic and extrinsic returns.** §2.3, pp. 4-5. Intrinsic
  return treated as non-episodic ("the return is not truncated at 'game
  over'"), because "the agent's intrinsic return should be related to all the
  novel states that it could find in the future, regardless of whether they all
  occur in one episode or are spread over several"; also cites Burda et al.
  2018 for episodic intrinsic rewards leaking task information. Extrinsic
  return stays episodic because a non-episodic extrinsic return "could be
  exploited by a strategy that finds a reward close to the beginning of the
  game, deliberately restarts the game by getting a game over, and repeats this
  in an endless cycle." p. 5: the return is linear in rewards, R = R_E + R_I,
  so two value heads V_E and V_I are fit to their own returns and V = V_E +
  V_I; "This same idea can also be used to combine reward streams with
  different discount factors." Algorithm 1 (p. 14) combines advantages as A =
  A_I + A_E; Table 5 (p. 15) gives coefficients 2 (extrinsic) and 1
  (intrinsic), which Algorithm 1 omits. §3.2, p. 6: "Contrary to our
  expectations ... using two value heads did not show any benefit over a single
  head in the episodic setting", yet two heads are "necessary for combining
  reward streams with different characteristics". §3.1, p. 6 and Figure 3,
  p. 5: with intrinsic reward only, the non-episodic agent explores more rooms
  than the episodic one.
- **Normalization.** §2.4, p. 5. Intrinsic reward: "we normalized the intrinsic
  reward by dividing it by a running estimate of the standard deviations of the
  intrinsic returns" (returns, not rewards). Observations: normalization "is
  crucial when using a random neural network as a target, since the parameters
  are frozen and hence cannot adjust to the scale of different datasets. Lack of
  normalization can result in the variance of the embedding being extremely low
  and carrying little information about the inputs." Each dimension is whitened
  with a running mean and standard deviation, clipped to [−5, 5], initialized
  by stepping a random agent "for a small number of steps", and applied to
  predictor and target but not the policy. Table 4, p. 15: target and predictor
  see 1 frame, x ↦ CLIP((x − µ)/σ, [−5, 5]); Table 3: policy sees 4 stacked
  frames, x ↦ x/255.
- **Headline Montezuma's Revenge result.** Abstract and p. 2: first method
  "better than average human performance on this game without using
  demonstrations or having access to the underlying state of the game, and
  occasionally completes the first level"; best agent "often finds 22 out of
  the 24 rooms on the first level". Table 1, p. 9: final mean return RND 8,152,
  PPO 2,497, dynamics baseline 400, previous state of the art 3,700 (Bellemare
  et al. 2016), average human 4,753. Table 1 summarizes the RNN-policy runs of
  Figure 7 (§3.6, p. 8), which used 3 seeds (Table 6, p. 17). Compute: §3,
  p. 5, "Most experiments are run for 30K rollouts of length 128 per
  environment with 128 parallel environments, for a total of 1.97 billion
  frames of experience." Scaling, §3.4, p. 7: the RNN run with 32 environments,
  run longer, reached mean return 7,570 after 1.6 billion frames over 1.6
  million parameter updates; one run visited all 24 rooms and passed the first
  level once, best return 17,500. The RNN run with 1,024 environments ended
  with mean return 10,070, and one run had mean return 14,415. Figure 6 caption
  (p. 7): "The runs have processed 0.5, 2, and 16B frames." The paper gives no
  GPU count or wall-clock time.
- **Reproducibility caveat.** Footnote 1, p. 8: rerunning the best CNN setting
  with 10 seeds showed "a large discrepancy in performance", attributed to
  discrete choices dominating outcomes and possibly an earlier code version;
  Figure 6 was reproduced with the public code "and so we suggest that future
  work compares against these results."
- **Other limits the paper states.** §3.7, p. 9 ("Dancing with skulls"): once
  extrinsic rewards are exhausted the agent keeps interacting with dangerous
  objects, possibly because such states "are rarely represented in agent's past
  experience". §5, p. 10: RND handles local exploration, but "global
  exploration that involves coordinated decisions over long time horizons is
  beyond the reach of our method" (the key-saving problem on level 1).
- **Autoencoder ablation.** Appendix A.6, p. 16, Figure 8: a reconstruction-error
  bonus "also obviates the second (though not necessarily the third) sources of
  prediction error"; it does worse than RND and better than PPO.
- **Defaults.** Table 5, p. 15 (copied in Numbers). Appendix A.4, p. 15:
  predictor batch kept at the 32-environment size by dropping experience with
  keep probability 0.25 at 128 environments, 0.125 at 256 and 0.03125 at 1,024.
  Table 2, p. 15: sticky action probability 0.25, frame skip 4, max 18K frames
  per episode, extrinsic reward clipped to [−1, 1], intrinsic reward not
  clipped, no terminal on life loss.

### 2. Burda, Edwards, Pathak, Storkey, Darrell, Efros, "Large-Scale Study of Curiosity-Driven Learning"

```text
URL:         https://arxiv.org/abs/1808.04355 (v1, 13 Aug 2018; only arXiv version)
Kind:        primary for the noisy-TV demonstration (the authors built and ran it); secondary for the
             thought experiment itself, which they call "a common thought experiment".
Establishes: firsthand: the Unity-maze noisy-TV experiment; the reward and observation normalization and the
             no-'done' convention RND inherits.
Paraphrase:  An agent rewarded by forward-dynamics prediction error seeks the highest-entropy transitions; a TV
             whose channel changes at random when the agent takes a "change channel" action drastically slows
             learning of a sparse maze reward for both random-feature (RF) and inverse-dynamics (IDF) curiosity.
Locators:    §5 "Discussion", paragraph "Limitation of prediction error based curiosity", and Figure 6, PDF p. 10.
             Maze setup §3.3, pp. 8-9 (9 rooms, sparse terminal reward, actions: forward, look left/right 15
             degrees, no-op). §2.1, p. 3 ("Stable" criterion; random features "fixed after random
             initialization"). §2.2, p. 4 (normalizations). §2.3, p. 4 ("Death is not the end").
```

Authors as printed: Yuri Burda (OpenAI), Harri Edwards (OpenAI), Deepak Pathak
(UC Berkeley), Amos Storkey (Univ. of Edinburgh), Trevor Darrell (UC Berkeley),
Alexei A. Efros (UC Berkeley); first three equal, alphabetical.

Quote (§5, p. 10), because the wording fixes what the demonstration is: "If the
transitions in the environment are random, then even with a perfect dynamics
model, the expected reward will be the entropy of the transition, and the agent
will seek out transitions with the highest entropy. Even if the environment is
not truly random, unpredictability caused by a poor learning algorithm, an
impoverished model class or partial observability can lead to exactly the same
problem. We did not observe this effect in our experiments on games so we
designed an environment to illustrate the point." And: "We return to the maze
of Section 3.3 to empirically validate a common thought experiment called the
noisy-TV problem ... We take this thought experiment literally and add a TV to
the maze along with an action to change the channel." Result: "the presence of
the TV drastically slows down learning, but we note that if you run the
experiment for long enough the agents do sometimes converge to getting the
extrinsic reward consistently."

The TV here is action-controlled and stochastic per transition. It tests
forward-dynamics curiosity, not RND.

Supporting passages RND builds on. §2.1, p. 3, criterion "Stable": exploration
bonuses are already non-stationary because the predictor trains, so feature
change "should be minimized where possible"; random features are stable
"because the network is fixed". §2.2, p. 4: rewards divided "by a running
estimate of the standard deviation of the sum of discounted rewards";
observations normalized from 10,000 random-agent steps "to ensure that the
features do not have very small variance at initialization". §2.3, p. 4: the
'done' signal "can often leak information about the true reward function".

### 3. Schmidhuber, "Driven by Compression Progress" (2008/2009), and Pathak et al., "Curiosity-driven Exploration by Self-supervised Prediction" (2017): the origin of the image

```text
URL:         https://arxiv.org/abs/0812.4360 (v2, 15 Apr 2009)
Kind:        primary for Schmidhuber's own statement of the idea; secondary for what his 1991 papers said
             (a retrospective by the author; I could not open the 1991 papers).
Establishes: firsthand: the white-noise-screen example; his account that 1991 follow-up work flagged
             prediction-error curiosity as getting stuck on noise.
Paraphrase:  A vision agent in front of a screen of white noise receives maximally unpredictable,
             incompressible data that is nonetheless boring because it allows no compression progress. His 1991
             follow-up work argued that rewarding predictor errors makes a system "concentrate its search on those
             parts of the environment where it can always get high prediction errors due to noise or randomness",
             and proposed rewarding predictor improvement.
Locators:    §2.6 "True Novelty & Surprise vs Traditional Information Theory", PDF p. 8 (white-noise screen);
             §3.2 "Reward for Compression Progress Through Predictor Improvements (1991)", PDF p. 13 (refs [59]
             FKI-149-91 and [60] IJCNN 1991, pp. 1458-1463).
```

```text
URL:         https://arxiv.org/abs/1705.05363 (v1, 15 May 2017)
Kind:        secondary for the TV example (attributed to Schmidhuber 2010); primary for its own white-noise
             distractor experiment.
Establishes: the "television screen displaying white noise" sentence that connects Schmidhuber's image to the
             RL exploration literature; an action-independent noise channel as an experiment design.
Paraphrase:  "To give the example from (Schmidhuber, 2010), if the agent receiving images as state inputs is
             observing a television screen displaying white noise, every state will be novel and it would be
             impossible to predict the value of any pixel in the future." In VizDoom, 40% of the image was
             replaced by a fixed region of white noise; pixel-prediction curiosity suffered, ICM did not.
Locators:    §1, PDF p. 2 (TV sentence); §4.1 "Robustness to uncontrollable dynamics" and Figure 6, PDF p. 7.
```

Pathak, Agrawal, Efros, Darrell (UC Berkeley). ICM is mention-only in the
curriculum; its 40% noise region is the closest published design to the
commission's "observation channel drawn fresh each visit", but it was not run
with RND.

On origin, the two documents support this chain: Schmidhuber's
prediction-error-on-noise problem (1991, per his retrospective) and
white-noise-screen image (2008/2010) → Pathak et al. 2017 "television screen
displaying white noise" → Burda et al. 2018 "noisy-TV problem", called "a
common thought experiment", and the first literal demonstration. Mavor-Parker et
al. (source 9, §1, PDF p. 1) give the same lineage: "the noisy TV problem (e.g.
Burda et al. (2019b); Schmidhuber (1991a))". I found no document that clearly
coins the phrase "noisy TV" before Burda et al. 2018.

### 4. Bellemare, Srinivasan, Ostrovski, Schaul, Saxton, Munos, "Unifying Count-Based Exploration and Intrinsic Motivation" (NIPS 2016)

```text
URL:         https://arxiv.org/abs/1606.01868 (v2, 7 Nov 2016)
Kind:        primary. The authors own the pseudo-count definition, its theorems and the DQN results.
Establishes: firsthand: pseudo-counts from a density model; their link to prediction gain; the condition under
             which a learned model's pseudo-count is commensurable with the true count; the 1/√N bonus used.
Paraphrase:  The pseudo-count N̂ solves ρ_n(x) = N̂/n̂ and ρ'_n(x) = (N̂+1)/(n̂+1), where ρ'_n is the model's
             probability of x after one more observation of x, giving N̂ = ρ_n(1 − ρ'_n)/(ρ'_n − ρ_n) (Eq. 2). It
             equals the empirical count when the model is the empirical distribution. Prediction gain
             PG = log ρ' − log ρ satisfies N̂ ≈ (e^PG − 1)^(−1), and IG ≤ PG ≤ N̂^(−1), PG ≤ N̂^(−1/2) (Theorem 1).
             Bonus used: β(N̂ + 0.01)^(−1/2), β = 0.05 (Eq. 4).
Locators:    §3.1, Eqs. 1-2, p. 3; §3.2 and Figure 1, pp. 3-4 (Freeway: pseudo-counts "grow linearly (on
             average) with real counts" but are "a fraction of the real visit counts"); §4, Theorem 1, p. 5;
             §5, Assumption 1 and Theorem 2, pp. 5-6; §6.1, Eq. 4, p. 6; Montezuma's Revenge, p. 7.
```

Two passages bear on whether a trained network's error can be read as a count.
§5, p. 6: a density model updated with step sizes α_n = n^(−2/3) converges to
the right distribution, yet the ratio of its pseudo-count to the true count
diverges; "we may think of Assumption 1(b) as also requiring ρ to converge at a
rate of Θ(1/n) for a comparison with the empirical count N_n to be meaningful.
Note, however, that a density model that does not satisfy Assumption 1(b) may
still yield useful (but incommensurable) pseudo-counts." §4, p. 5: "Kolter and
Ng (2009) showed that no algorithm based on a bonus upper bounded by βN_n(x)^(−1)
for any β > 0 can guarantee PAC-MDP optimality", so bonuses decaying like 1/N
"explore too little in comparison to pseudo-count bonuses".

This is not an analysis of RND, which postdates it. It is the theory of
generalized counts that the RND paper cites as the reference point (RND §2.1).

### 5. Lobel, Bagaria, Konidaris, "Flipping Coins to Estimate Pseudocounts for Exploration in Reinforcement Learning" (ICML 2023)

```text
URL:         https://arxiv.org/abs/2306.03186 (v1, 5 Jun 2023); proceedings page
             https://proceedings.mlr.press/v202/lobel23a.html (PMLR 202)
Kind:        primary for its own measurements of RND's bonus against true counts and its own derivation;
             independent of the RND authors (Brown University), with a stake in a competing method.
Establishes: firsthand: (a) an RND-bonus-versus-true-count measurement in a visual gridworld; (b) that a
             regression onto random coin-flip targets recovers exactly 1/N; (c) an RND-like ablation whose
             bonus collapses after one visit.
Locators:    §2.2, PDF p. 3; §3.1-3.3, Eqs. 3-5, pp. 3-4; §4.1 and Figure 2, p. 6; §4.3 and Figure 4, pp. 6-7;
             §4.5 and Figure 7, pp. 7, 9; Appendix B, p. 14; Appendix C, p. 15; Appendix E.2 and Figure 10,
             p. 19; Appendix D.5, p. 17 (RND hyperparameters).
```

- §2.2, p. 3: RND's bonus "is an unnormalized distance in a neural network
  latent space. Furthermore, it is unclear at what rate the RND bonus falls with
  visitation count: this depends on the learning dynamics of neural networks and
  stochastic gradient descent."
- §3.1-3.3, pp. 3-4: if each visit to s draws a fresh vector c ∈ {−1, 1}^d and
  a network is regressed onto these labels, the least-squares fit at s is the
  mean of its N coin-flip vectors, and E[z_N²] = 1/N (Eq. 3), so
  √(‖f(s)‖²/d) ≈ 1/√N(s) (Eq. 5). The target is stochastic by construction.
  Appendix B, p. 14: with a linear model and one-hot states, the solution
  "recovers tabular counts".
- §4.1 and Figure 2, p. 6: Visual Gridworld, a 42×42 grid rendered as 84×84
  images (2×2 pixels per cell, Appendix C, p. 15), start bottom-left, reward 1
  at top-right within 150 steps, bonuses after 100,000 interactions, compared
  with tracked true counts. "RND's trendline is better than PixelCNN, although
  it has much higher variance than CFN. It is notable that for states with high
  count, its bonus falls off more sharply than 1/√N(s)."
- Appendix E.2 and Figure 10, p. 19: with coin flips replaced by zeros, the
  network is a trainable part plus a frozen random prior fitted to zero, which
  is the RND objective in the form RND §2.2.2 describes. "States seen for the
  first time get a high exploration bonus ... On the other hand, states visited
  more than once get almost no exploration bonus". This run differs from RND as
  published: it uses CFN's replay buffer with prioritized sampling (§3.5.1) and
  an optimistic-prior normalization, so it is RND-like, not RND.
- §4.3 and Figure 4 (right), pp. 6-7, and §4.5 and Figure 7 (right), pp. 7, 9:
  with more transition noise (random-action replacement in Gridworld,
  sticky-action probability in Montezuma's Revenge), RND's return degrades
  faster than CFN's. The authors attribute this to count bonuses' guarantees
  under stochasticity. They do not measure RND's error under these conditions.

### 6. Zanger, Wu, Van der Vaart, Boehmer, Spaan, "On the Equivalence of Random Network Distillation, Deep Ensembles, and Bayesian Inference" (UAI 2026)

```text
URL:         https://arxiv.org/abs/2602.19964 (v2, 26 Feb 2026); proceedings page
             https://proceedings.mlr.press/v337/zanger26a.html (Conference on Uncertainty in Artificial
             Intelligence, pp. 7952-7976, dated 2026/08/06)
Kind:        primary for its theorems; independent of the RND authors (Delft University of Technology).
Establishes: firsthand: in the infinite-width NTK limit, RND's expected squared error equals deep-ensemble
             predictive variance; it repeats RND's description of the method.
Paraphrase:  For infinitely wide networks trained to convergence by full-batch gradient flow on a fixed
             dataset, the post-convergence RND error is a zero-mean Gaussian process whose expected square
             equals the variance of an ensemble of converged networks (Theorem 3.1, Corollary 3.2); multi-head
             RND matches a finite ensemble in distribution (Theorem 3.4). A modified target makes the error match
             the exact Bayesian posterior predictive (§4).
Locators:    §3, p. 3 ("Intuitively, the expected errors ought to vanish for training points in X and remain
             non-zero elsewhere"); Corollary 3.2, Eq. 8, pp. 3-4; Theorem 3.4, p. 4; §3.1 closing paragraph,
             p. 5; Appendix A "Limitations and Assumptions", PDF p. 12.
```

Appendix A, p. 12, states the limits: infinite width and lazy (NTK) training,
full-batch gradient flow rather than minibatch optimizers, and "a fixed training
dataset X. This contrasts with prominent applications of RND, particularly in
online reinforcement learning ... Characterizing how these equivalences ...
evolve under such distribution shifts remains an important open question." The
paper analyses noise-free regression (footnote 2, p. 5). It says nothing about
visit counts. My inference, which the paper does not state: at convergence in
this limit the error is zero at every training point, so it carries no count
once an input has been seen. Any dependence on how often an input was seen
comes from finite training, and so from optimizer, learning rate and schedule.

### 7. Yang, Tao, Lyu, Li, "Exploration and Anti-Exploration with Distributional Random Network Distillation" (ICML 2024)

```text
URL:         https://arxiv.org/abs/2401.09750 (v4, 20 May 2024; arXiv comment "ICML 2024 accepted")
Kind:        primary for its own toy measurements; independent of the RND authors (Tsinghua Shenzhen
             International Graduate School), with a stake in a competing method.
Establishes: firsthand: a named failure of RND's bonus as a count ("bonus inconsistency") on a toy dataset.
Paraphrase:  RND's bonus is uneven across states before training ("initial bonus inconsistency"), and after
             substantial predictor training it no longer separates frequently from rarely visited states ("final
             bonus inconsistency"). Distilling a distribution of random targets yields a statistic that is an
             unbiased, consistent estimator of 1/n (Lemma 4.3).
Locators:    Abstract, p. 1; §4.1 and Figure 1, p. 3; §4.2 last paragraph, PDF p. 5 ("the network fitting loss
             determines this bonus. Consequently, it cannot distinguish between states visited multiple times");
             §4.3, p. 5; Table 1, PDF p. 6.
```

Table 1, p. 6, over 100 random initial dataset distributions: KL from the
uniform distribution before training, RND 0.0377±0.0248 versus DRND
0.0070±0.0063; KL from the 1/√n distribution after training, RND 0.0946±0.0409
versus DRND 0.0476±0.0389. The paper describes Figure 1 as qualitative.

### 8. Mavor-Parker, Young, Barry, Griffin, "How to Stay Curious while Avoiding Noisy TVs using Aleatoric Uncertainty Estimation" (ICML 2022)

```text
URL:         https://arxiv.org/abs/2102.04399 (v3, 5 Jul 2024, "ICML 2022 format. Thesis version");
             proceedings page https://proceedings.mlr.press/v162/mavor-parker22a.html (PMLR 162)
Kind:        primary for its MiniGrid experiment; independent of the RND authors, with a stake in a competing
             method (AMA).
Establishes: firsthand: RND explores poorly when an observation-level noise source is present.
Paraphrase:  In MiniGrid multi-room environments (four and six rooms), an action-dependent noisy TV replaces
             roughly half of the next observation with uniformly sampled integers in MiniGrid's value range
             whenever the agent takes 'done'. RND explores well without the TV and poorly with it; ensemble
             disagreement is robust in this setting.
Locators:    §1, PDF p. 1 ("random network distillation—a dynamics-free exploration technique usually assumed to
             be robust to stochasticity—is also susceptible to noisy TVs"); §4.2 and Figure 2, PDF pp. 5-6;
             RND adapted from Raileanu & Rocktäschel (2020)'s implementation, p. 6.
```

Quote (§4.2, p. 6): "RND (Burda et al., 2019b) shows good performance without a
noisy TV but performs poorly when a noisy TV is present." The measure is unique
states visited by the zeroth actor (§4.2, p. 5), not RND's error. The run
lengths are finite, so "forever" is not what it shows.

### 9. OpenAI, "Reinforcement learning with prediction-based rewards" (blog post)

```text
URL:         https://openai.com/index/reinforcement-learning-with-prediction-based-rewards/
Kind:        primary for the authors' own public framing (byline "Yura Burda, Harri Edwards", dated October 31,
             2018); secondary for the paper's numbers, which it restates.
Establishes: firsthand: the authors' claim that RND is "immune to the noisy-TV problem", and the factor list
             in their own words.
Paraphrase:  Factors 2 and 3 cause the noisy-TV problem. A synthetic target can be deterministic (bypassing
             factor 2) and inside the predictor's function class "by choosing the predictor to be of the same
             architecture as the target network" (bypassing factor 3). "These choices make RND immune to the
             noisy-TV problem." Large-scale run: 1,024 rollout workers, "mean return of 10K over 9 runs", best
             mean return 14.5K, each run 20-22 rooms; smaller longer run: one run out of 10 reached 17.5K,
             passing level 1 and finding all 24 rooms.
Locators:    sections "Progress in Montezuma's Revenge", "The noisy-TV Problem", "Random Network Distillation".
```

The blog's "immune" means immune to stochastic prediction targets. It does not
address an observation that is itself fresh noise. Its "same architecture"
statement does not match the released code, where the predictor is deeper than
the target (source 10).

### 10. Original code: openai/random-network-distillation

```text
URL:         https://github.com/openai/random-network-distillation (default branch master; HEAD
             f75c0f1efa473d5109d487062fd8ed49ddce6634, "Merge pull request #8 from christopherhesse/update-readme",
             21 Nov 2018). Permalink form:
             https://github.com/openai/random-network-distillation/blob/f75c0f1efa473d5109d487062fd8ed49ddce6634/<file>#L<n>
Kind:        primary. The paper's authors released it as "the code accompanying this paper" (Appendix A.2).
Establishes: firsthand: the defaults and implementation details the paper defers to the code.
Locators:    file and line numbers below, at commit f75c0f1.
```

The repository still exists: a shallow `git clone` succeeded on 21 Dec 2026.
The github.com web page returned HTTP 403 through this session's proxy, which
means gated rather than gone; the GitHub REST API was not available for this
unattached repository. `README.md` line 1: "**Status:** Archive (code is
provided as-is, no updates expected)". The code is TensorFlow 1 (`tf.placeholder`,
`ppo_agent.py`), `gym` (not gymnasium), OpenAI `baselines` and `mpi4py`, so it
does not run on the course's torch/gymnasium stack. I did not attempt to run it.

Key defaults and mechanics:

- `README.md`: training command `python run_atari.py --gamma_ext 0.999`; with
  MPI, `mpiexec -n 8 python run_atari.py --num_env 128 --gamma_ext 0.999`
  "should use 1024 parallel environments to collect experience on an 8 gpu
  machine".
- `run_atari.py` L94-L108 (argparse defaults): `--num_env` 32, `--gamma` 0.99
  (intrinsic discount), `--gamma_ext` 0.99 (the README passes 0.999, the paper's
  value), `--lam` 0.95, `--proportion_of_exp_used_for_predictor_update` 1.0,
  `--policy` rnn, `--int_coeff` 1.0, `--ext_coeff` 2.0, `--use_news` 0,
  `--update_ob_stats_from_random_agent` 1; L88 `--max_episode_steps` 4500.
  L57-L59: `cliprange=0.1`, `nsteps=128`, `ent_coef=0.001`. L123-L128:
  `frame_stack=4`, `nminibatches=4`, `nepochs=4`, `lr=0.0001`,
  `max_grad_norm=0.0`. L69: observation statistics from a random agent for
  `128*50` steps per environment.
- Differences from Table 5 that are not errors: the code defaults to 32
  environments with predictor proportion 1.0, which Appendix A.4 says is the
  effective predictor batch the paper holds constant (128 environments × 0.25);
  the code defaults to the RNN policy where Table 5 lists CNN (Table 1's numbers
  are RNN runs); 4,500 agent steps × frame skip 4 = 18,000 frames
  (`atari_wrappers.py` L202 sets `max_episode_steps*4`), matching Table 2's 18K.
- `atari_wrappers.py` L200-L211 and L227-L239: sticky actions with p = 0.25,
  then `MaxAndSkipEnv(skip=4)`.
- Target and predictor, `policies/cnn_policy_param_matched.py` (the GRU policy
  file has the same RND block): L40 output size 512. Target L132-L145: three
  leaky-ReLU convolutions (16·2, 32·2, 32·2 filters at the default "normal"
  size) and one linear layer to 512. Predictor L147-L163: the same three
  convolutions, then two ReLU layers of 512 and a linear layer to 512, so the
  predictor is deeper than the target. Both see only the last frame
  (`[:, :, :, -1:]`, L138, L153), normalized and clipped to [−5, 5] (L139,
  L154).
- Intrinsic reward, L167: mean over the 512 outputs of the squared difference
  between target (under `stop_gradient`) and predictor, computed on the next
  observation (`ph[:,1:]`, L136, L151). Predictor loss L170-L175: the same
  squared error, averaged over a random mask that keeps each sample with
  probability equal to the predictor proportion.
- The target never trains: it enters the loss only through `stop_gradient`,
  and `mpi_util.py` L130 drops every variable whose gradient is `None` before
  the Adam step.
- One optimizer for everything: `ppo_agent.py` L170 `loss = pg_loss + ent_loss
  + vf_loss + self.stochpol.aux_loss`, L175 a single `MpiAdamOptimizer`. The
  predictor therefore trains at the PPO learning rate (1e-4), for 4 epochs × 4
  minibatches per rollout. Algorithm 1 writes the two optimizations as separate
  lines.
- Intrinsic rewards for a rollout are computed after the rollout with the
  current predictor (`ppo_agent.py` L483-L489), then observation statistics are
  updated from that rollout (L491-L494).
- Intrinsic-reward normalization, `ppo_agent.py` L257-L260 with
  `RewardForwardFilter` L543-L552: a running discounted sum of intrinsic
  rewards (never reset at episode ends) feeds a running variance, and rewards
  are divided by its square root. Extrinsic rewards are not normalized (L264-L265).
- Two returns, `ppo_agent.py` L269-L280: intrinsic GAE with `nextnew = 0.0`
  ("No dones for intrinsic reward") and discount `gamma`; L282-L291: extrinsic
  GAE with episode ends and `gamma_ext`; L294: `buf_advs = int_coeff*buf_advs_int
  + ext_coeff*buf_advs_ext`; separate value heads `vf_int` and `vf_ext` in the
  policy (`cnn_policy_param_matched.py` L119-L120), each with its own squared
  loss (`ppo_agent.py` L158-L160).

## Contradictions

1. **"Error stands in for 1/√N" against the record.** The commission's one idea
   says the error "falls as an observation is seen more often, so the error
   stands in for 1/√N". The record supports "falls as similar observations are
   trained on more", and does not support any specific rate:
   - RND paper: only the qualitative claim plus MNIST Figure 2, measured on
     held-out (never-seen) examples (§2.2, p. 3; Figure 2, p. 5). §2.1 lists
     1/n and 1/√n as count bonuses without claiming RND matches either.
   - Lobel et al.: "it is unclear at what rate the RND bonus falls with
     visitation count" (§2.2, p. 3); measured against true counts in a 42×42
     visual grid, RND's bonus has "much higher variance" than a count-based fit
     and "falls off more sharply than 1/√N(s)" at high counts (§4.1, p. 6).
     Their RND-like zero-target ablation gives "almost no exploration bonus" to
     states visited more than once (Appendix E.2, p. 19).
   - Yang et al.: RND "cannot distinguish between states visited multiple times"
     after substantial training (§4.2, p. 5).
   - Zanger et al.: in the converged infinite-width limit the error vanishes at
     training points (§3, p. 3), which leaves no count once a point is seen.
   - Bellemare et al.: a learned model's pseudo-count is commensurable with the
     true count only if the model converges at rate Θ(1/n) (§5, p. 6); a
     network trained by Adam at a fixed learning rate has no such tie.
   - The count does come back exactly when the target is stochastic: regressing
     onto a fresh coin-flip vector per visit makes the fit the sample mean, with
     E[squared norm/d] = 1/N (Lobel et al., Eqs. 3-5, pp. 3-4). That is the
     design RND rejects to avoid the noisy-TV problem.

   Unsourced analytic note for the writer to check by run, not to cite: a
   lookup-table predictor trained by plain SGD with step α on a fixed target
   loses a factor (1 − α) of its error per update, so the squared error after N
   visits is (1 − α)^(2N) times its initial value. That is geometric decay, not
   a power law. With a shared network the error at one cell also moves when
   neighbouring cells train, and with Adam the step is roughly constant in size.
   The run against true counts that the commission asks for will show the
   actual shape. If the page states 1/√N as derived, the derivation will not
   match.

   One more scale point from the RND paper and code: the reward is a squared
   error (§2.2; code L167), and §2.2.2 reads it as a variance. Bellemare et al.
   (§4, p. 5) note that bonuses bounded by β/N cannot guarantee PAC-MDP
   optimality (Kolter and Ng). The RND paper does not discuss which power of N
   its reward resembles.

2. **"Immune to the noisy-TV problem" (blog) against "susceptible to noisy
   TVs" (Mavor-Parker et al.).** The blog's claim covers stochastic prediction
   targets: factor 2 in §2.2.1 and the blog's own factor list. Mavor-Parker et
   al. (§1, p. 1; §4.2, p. 6) test an observation that is half uniform noise and
   find RND explores poorly. The two are compatible once the two noisy TVs are
   told apart: a random transition whose next observation comes from a finite
   set (a TV with a finite set of channels) repeats observations, so RND's error
   on them falls; an observation drawn fresh from a high-entropy distribution
   is new every time. Burda et al.'s own Unity TV "randomly changes channels"
   (Large-Scale Study §5, p. 10) and was run only against forward-dynamics
   curiosity, so no published run puts RND in front of that TV.

3. **Fresh observations do not always keep RND's error up.** The commission
   says an observation that "itself never repeats ... keeps it up forever". RND
   Figure 2 (p. 5) shows error on never-seen images falling as more images of
   the same class are trained on. That is generalization across fresh draws
   from one distribution. A noise channel drawn from a narrow or
   low-dimensional distribution (for example, one uniform scalar) is the kind
   of input the predictor can learn the target over, after which its error
   falls on new draws. The record supports the noisy-TV claim for
   high-entropy noise (Mavor-Parker et al.: about half the observation;
   Pathak et al.: 40% of the image, run with ICM, not RND), and has no
   long-horizon run showing "forever". This bounds the commission's case
   design: the noisy-TV channel must carry enough entropy relative to the
   predictor's capacity and training budget, and the lesson's removal test
   should show it.

4. **Stochastic transitions.** The commission says "nothing about stochastic
   transitions keeps the error up". RND §2.2.1 (p. 4) and §3.6 (p. 9) support
   this: the target is a deterministic function of the observation, and the
   oscillation trap under sticky actions appears in the dynamics baseline, not
   in RND. Lobel et al. (Figures 4 and 7, right) find RND's return falls faster
   than a count bonus as transition noise grows. They measure return only, and
   offer a theoretical explanation (count bonuses are built for stochastic
   MDPs), not a claim that RND's error stays high. This qualifies how strongly
   the page can say RND copes with stochastic dynamics. It does not contradict
   the error claim.

5. **"Inside the model class".** RND §2.2.1 (p. 4) says the target "can be
   chosen to be ... inside the model-class of the predictor network", and the
   blog says predictor and target share an architecture. In the released code
   the predictor has two extra ReLU layers (source 10). Whether a ReLU stack of
   width 512 can represent the target's final linear layer exactly is not shown
   anywhere I read. The paper's wording ("can be chosen") is a design intent,
   not a verified property of the code.

6. **Two value heads.** §2.3 argues separate heads may help even for two
   episodic streams; §3.2 (p. 6) found "two value heads did not show any
   benefit over a single head in the episodic setting". Heads are kept because
   streams with different discounts or episodicity need them.

7. **Coefficients.** Algorithm 1 (p. 14) combines advantages as A_I + A_E;
   Table 5 (p. 15) and `ppo_agent.py` L294 weight them 1 and 2.

## Numbers

```text
Figure: 8,152 mean episodic return, RND on Montezuma's Revenge
Owner:  Burda et al., Table 1, p. 9
Scope:  final training performance, RNN policy, Figure 7 runs (3 seeds, Table 6); default 128 envs,
        30K rollouts of 128 steps (1.97 billion frames, §3 p. 5); sticky actions 0.25
```

```text
Figure: 2,497 (PPO, no bonus); 400 (forward-dynamics bonus, same pipeline); 3,700 (previous SOTA, Bellemare et
        al. 2016); 4,753 (average human), mean episodic return, Montezuma's Revenge
Owner:  Burda et al., Table 1, p. 9
Scope:  same table and runs as above; SOTA and human figures as cited by Burda et al.
```

```text
Figure: 1.97 billion frames = 30,000 rollouts × 128 steps × 128 environments × frame skip 4
Owner:  Burda et al., §3 p. 5; Table 5 p. 15; Table 2 p. 15 (frame skip 4)
Scope:  "most experiments"; the product of the four factors is 1.966 billion
```

```text
Figure: 10,070 mean return at end of training; one run with mean return 14,415
Owner:  Burda et al., §3.4, p. 7
Scope:  RNN policy, 1,024 parallel environments (Figure 6 runs processed up to 16B frames)
Blog:   "mean return of 10K over 9 runs", best mean 14.5K, 20-22 rooms per run
```

```text
Figure: 7,570 mean return after 1.6 billion frames and 1.6 million parameter updates; one run visited all 24
        rooms, passed level 1 once, best return 17,500
Owner:  Burda et al., §3.4, p. 7 (blog: "one run (out of 10)")
Scope:  RNN policy, 32 parallel environments, run longer than default
```

```text
Figure: 22 of 24 rooms "often" found by the best agent; 21 rooms by one pure-exploration run (γI = 0.999);
        best return 6,700 reached by 4 of 5 pure-exploration runs
Owner:  Burda et al., p. 2 (introduction) and §3.1, p. 6
Scope:  level 1 of Montezuma's Revenge; pure exploration means no extrinsic reward in training
```

```text
Figure: 15 rooms, best return 6,600 (DQN + pseudo-count bonus)
Owner:  Bellemare et al., §6.1, p. 7 ("one run consistently achieving 6600 points by 100 million frames")
Scope:  50 million frames for the 15 rooms; the count-based predecessor the RND paper compares against (§4 p. 10)
```

```text
Figure: Table 5 defaults: rollout 128; 30K rollouts per env; 4 minibatches; 4 epochs; extrinsic coefficient 2;
        intrinsic coefficient 1; 128 envs; learning rate 0.0001; Adam; λ 0.95; entropy coefficient 0.001;
        predictor proportion 0.25; γE 0.999; γI 0.99; clip range [0.9, 1.1]; CNN policy
Owner:  Burda et al., Table 5, p. 15
Scope:  "Any differences to these defaults are detailed in the main text"
```

```text
Figure: observation normalization clip [−5, 5]; target/predictor input 1 frame; output size 512
Owner:  Burda et al., §2.4 p. 5 and Table 4 p. 15; code cnn_policy_param_matched.py L40, L139, L154
Scope:  predictor and target only; the policy sees x/255 of 4 stacked frames (Table 3)
```

```text
Figure: predictor keep probability 0.25 (128 envs), 0.125 (256), 0.03125 (1,024)
Owner:  Burda et al., Appendix A.4, p. 15
Scope:  holds the predictor's effective batch at the 32-environment size
```

```text
Figure: MNIST novelty test, x-axis counts 0, 1, 3, 10, 30, 100, 300, 1000, 3000, 5444 target-class examples
Owner:  Burda et al., Figure 2, p. 5; 10 seeds (Table 6, p. 17)
Scope:  fixed total training-set size; MSE on held-out target-class images
```

```text
Figure: E[z_N²] = 1/N for the mean z_N of N fair ±1 coin flips; bonus √(‖f(s)‖²/d) ≈ 1/√N(s)
Owner:  Lobel et al., Eq. 3 and Eq. 5, pp. 3-4
Scope:  least-squares fixed point with a fresh coin-flip label per visit
```

```text
Figure: Visual Gridworld 42×42 cells, 84×84 images, 150-step episodes; RND-vs-count scatter after 100,000
        interactions
Owner:  Lobel et al., §4.1 p. 6 and Appendix C p. 15
Scope:  one deterministic environment; RND learning rate 1e-4 (Appendix D.5, p. 17)
```

```text
Figure: KL(RND bonus ‖ 1/√n) after training 0.0946±0.0409 versus DRND 0.0476±0.0389; KL(bonus ‖ uniform)
        before training 0.0377±0.0248 versus 0.0070±0.0063
Owner:  Yang et al., Table 1, PDF p. 6
Scope:  100 random initial dataset distributions; states in [0,1]×[0,1]; predictor 3 linear layers, target 2,
        width 16, ReLU (Appendix C, PDF p. 16)
```

```text
Figure: about half of the observation replaced by uniform random integers when the noisy TV is on
Owner:  Mavor-Parker et al., §4.2, p. 5
Scope:  MiniGrid MultiRoom N4-S5 and N6, TV triggered by the 'done' action
```

```text
Figure: 40% of the image replaced by a fixed region of white noise
Owner:  Pathak et al. 2017, §4.1, PDF p. 7
Scope:  VizDoom, run with ICM and pixel-prediction curiosity, not RND
```

```text
Figure: pseudo-count bonus β(N̂ + 0.01)^(−1/2), β = 0.05
Owner:  Bellemare et al., Eq. 4, p. 6
Scope:  chosen "from a coarse parameter sweep"
```

## Limits

- No source shows RND's error scaling as 1/√N, or as any stated power of N.
  The closest measurement (Lobel et al., Figure 2) shows a monotone, very noisy
  trend that falls faster than 1/√N at high counts in one environment. The
  page's run against true counts is the only evidence for the shape it will
  show.
- No published run measures RND's error, as opposed to its exploration, on an
  observation channel drawn fresh each step. Mavor-Parker et al. measure states
  visited, not error, and their TV is action-triggered.
- No source tests RND on a low-entropy fresh-noise channel. Whether its error
  falls there (as generalization in RND Figure 2 suggests) is inference.
- Compute for the headline result exists only as frames, environments and
  parameter updates. The paper gives no GPU count or wall-clock time. The README
  says 1,024 environments run on "an 8 gpu machine" via MPI; the blog says
  "1024 rollout workers".
- I could not open the ICLR 2019 OpenReview page (bot challenge). The Edinburgh
  peer-reviewed deposit, which cites that OpenReview record, is textually
  identical to arXiv v1, so locators hold for both.
- I could not open Schmidhuber's 1991 papers (TUM repository behind bot
  protection; IDSIA URLs 404). What they said rests on Schmidhuber's 2008/2009
  retrospective.
- I did not open Ciosek et al. 2020 ("Conservative Uncertainty Estimation By
  Fitting Prior Networks", ICLR 2020; the Microsoft Research page returned 403)
  or "Exploration by Random Distribution Distillation" (arXiv 2505.11044). Both
  bear on RND-style uncertainty or counts and are unread.
- I did not run the original code. It needs TensorFlow 1, gym, baselines and
  MPI, none of which is the course's stack.
- The Large-Scale Study is arXiv v1 only; I did not compare it against its
  ICLR 2019 version.

## Source assets

```text
Asset: Burda et al., Figure 2 (MNIST novelty detection), p. 5
Shows: test MSE on held-out target-class images falling as target-class training examples go from 0 to 5,444, one
       curve per class; error falls on images never trained on.
Crop:  keep both axis labels, the log-scale tick labels and the class legend; keep the caption's "log scale".
```

```text
Asset: Burda et al., Figure 1 (intrinsic reward over the first episode that reaches the torch), p. 1
Shows: spikes in RND's bonus at numbered events (losing a life, escaping an enemy, picking up objects), with the
       largest at the novel torch interaction.
Crop:  keep the numbered thumbnails with their matching spike numbers; the caption's event key is needed to read it.
```

```text
Asset: Burda et al., Figure 3 (pure exploration, episodic versus non-episodic), p. 5
Shows: the non-episodic intrinsic return finds more rooms than the episodic one with no extrinsic reward.
Crop:  keep the rooms panel and the legend distinguishing episodic, non-episodic γ = 0.99 and γ = 0.999.
```

```text
Asset: Burda et al., Table 1, p. 9
Shows: RND against PPO, the dynamics bonus, previous SOTA and average human on six games.
Crop:  the Montezuma's Revenge column with row labels; keep the footnote markers on SOTA.
```

```text
Asset: Large-Scale Study of Curiosity, Figure 6 (Unity maze with and without the noisy TV), p. 10
Shows: extrinsic reward per episode against frames (millions) for RF and IDF curiosity with TV off and on; the
       TV-on curves stay near the bottom while TV-off curves climb.
Crop:  keep the legend (four series) and both axes; it shows forward-dynamics curiosity, not RND, and a caption
       must say so.
```

```text
Asset: Lobel et al., Figure 2, RND panel beside the CFN panel, p. 6
Shows: predicted bonus against true 1/√N(s) in the 42×42 Visual Gridworld; CFN on the diagonal, RND a noisy
       monotone cloud.
Crop:  keep the RND and CFN panels with their axis labels; RND's y-axis is unnormalized (roughly −150 to 650), so
       the two panels share an x-axis only.
```

```text
Asset: Lobel et al., Figure 10 ("CFN ZeroFlips"), p. 19
Shows: an RND-like random-prior fit to zero gives high bonus to once-visited cells and near zero to everything
       visited more than once.
Crop:  keep the dashed diagonal and axis labels; the caption must say this is CFN's network with zero targets and
       prioritized replay, not RND as published.
```

```text
Asset: Mavor-Parker et al., Figure 2 panels (a)-(d), p. 5
Shows: novel states visited in MiniGrid with and without the noisy TV; the RND curve drops when the TV is on.
Crop:  keep the panel titles ("with Noisy TV" / "without Noisy TV") and the legend; panel (e) is decorative.
```

```text
Asset: Yang et al., Figure 1 (dataset distribution, RND bonus before and after training), p. 3
Shows: RND's bonus heatmap does not invert the data distribution after training.
Crop:  keep all three panels and their titles; the paper calls it qualitative.
```

```text
Asset: Bellemare et al., Figure 1 (pseudo-counts in Freeway), p. 4
Shows: a learned model's pseudo-count growing roughly linearly with real visits of a salient event.
Crop:  keep the salient-event and start-position curves and the shaded observation periods.
```

None found for the RND code repository, Zanger et al. (figure not examined),
the OpenAI blog (its videos and animations are not static
evidence), Schmidhuber 2008 or Pathak et al. 2017 for this lesson.

## Discarded

```text
https://openreview.net/forum?id=H1lJJnR5Ym: bot challenge, not opened; replaced by the Edinburgh peer-reviewed deposit
https://mediatum.ub.tum.de/doc/814953/file.pdf (Schmidhuber 1991, IJCNN): bot-protection page, not opened
https://people.idsia.ch/~juergen/curioussingapore.pdf: 404
https://www.microsoft.com/en-us/research/?p=630108 (Ciosek et al. 2020): 403, not opened
https://github.com/openai/random-network-distillation (web view): 403 through the proxy; repository read via git clone instead
```

## Decisions this brief did not settle

- I located the brief's "Section 2.2 sources of prediction error" at §2.2.1,
  the subsection that holds the numbered list.
- I treated arXiv v1 as the canonical RND text after checking that the
  Edinburgh "Peer reviewed version" (ICLR 2019) matches it sentence for
  sentence.
- I went beyond the four named items to Lobel et al., Yang et al., Zanger et
  al., Mavor-Parker et al., Pathak et al., Schmidhuber 2008 and the OpenAI blog,
  because item 3 asked for anything contradicting "error stands in for 1/√N"
  and item 2 asked for the noisy-TV origin.
- I recorded one unsourced derivation (geometric decay for a lookup-table
  predictor) only as a note for the writer to check by run, labelled as not
  citable.
