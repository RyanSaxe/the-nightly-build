# Evidence: reinforcement-learning/dqn-replay-and-target-networks (researcher 01)

The primaries support the commission's derivation and both of its parts. The 2015 Nature Methods derive the DQN loss from a sequence of Bellman regression problems, recover ordinary Q-learning as the special case θ⁻ = θ_{i−1} with single-sample updates, and state a reason for replay (data reuse, broken correlations, no on-policy feedback loop) and for the target network (an update that raises Q(s_t, a_t) also raises the target). Sutton and Barto write the same update as "the semi-gradient form of Q-learning" (eq. 16.3) and define semi-gradient in §9.3. The claim that replay makes training more off-policy, not less, is stated outright by van Hasselt et al. (2018, p. 2), is implied by Mnih et al.'s own sentence that replay makes off-policy learning "necessary", and is anticipated by Lin (1992, p. 299), who calls replaying old experience "equivalent to sampling policies in the past". I found nothing that contradicts it. Gymnasium 1.4.0 CartPole-v1 facts are confirmed in source and by a run, and `torch` 2.15.0 with `gymnasium` 1.4.0 installs and runs on a CPU through uv inline script metadata, either from PyPI (about 2.85 GiB of CUDA wheels on Linux) or from the PyTorch CPU index (a 199.8 MiB wheel). The evidence is thin in four places. The target network is absent from the 2013 paper and first appears in 2015. The paper's only removal test of replay and the target network (Extended Data Table 3) is on Atari, reports the best of three learning rates and the highest evaluation score, and gives no seed count or spread. No primary measures anything on CartPole. The same DQN papers present replay as the larger stabilizer, so the lesson cannot treat "more off-policy" as "less stable" without its own run.

## Sources

### S1. Mnih et al. 2013, "Playing Atari with Deep Reinforcement Learning"

```text
URL:         https://arxiv.org/abs/1312.5602 (v1, 19 Dec 2013; arXiv comment: "NIPS Deep Learning Workshop 2013"). Full text read from https://arxiv.org/pdf/1312.5602v1 (9 pages).
Kind:        primary. Its authors (DeepMind Technologies) introduced deep Q-learning with experience replay and report their own experiments.
Establishes: firsthand: the loss sequence L_i, its gradient, Algorithm 1 with replay, the three stated advantages of replay, the off-policy necessity, the replay capacity and minibatch size used, no observed divergence. It does NOT have a target network.
Paraphrase:  A Q-network is trained by minimising L_i(θ_i) = E_{s,a~ρ}[(y_i − Q(s,a;θ_i))²] with y_i = E[r + γ max_a' Q(s',a';θ_{i−1})]; the previous iteration's weights are held fixed while optimising L_i. Updating after every step with single samples gives "the familiar Q-learning algorithm". Transitions e_t = (s_t,a_t,r_t,s_{t+1}) are stored in a replay memory D of the last N tuples and minibatches are sampled uniformly at random. Algorithm 1 sets y_j = r_j for terminal φ_{j+1}, else r_j + γ max_a' Q(φ_{j+1},a';θ), i.e. the bootstrap uses the same current weights θ. Replay is credited with (1) reuse of each step in many updates, (2) breaking correlations between consecutive samples and so reducing update variance, (3) avoiding feedback loops when "the current parameters determine the next data sample". Training used RMSProp, minibatches of 32, ε annealed 1 → 0.1 over the first million frames, 10 million frames in total and "a replay memory of one million most recent frames". The authors "did not experience any divergence issues in any of our experiments" on seven games.
Locators:    §2 Background, eqs. (1)–(3), p. 3; §4 Deep Reinforcement Learning, pp. 4–5 (replay definition p. 4, advantages 1 on p. 4 and 2–3 on p. 5); Algorithm 1 "Deep Q-learning with Experience Replay", p. 5; uniform sampling of last N tuples, p. 5; §5 Experiments (RMSProp, minibatch 32, ε schedule, 10M frames, 1M-frame replay memory), p. 6; §5.1 Training and Stability (no divergence), p. 6. Reference [13] is Lin 1993 (technical report), not Lin 1992.
Quote:       "Note that when learning by experience replay, it is necessary to learn off-policy (because our current parameters are different to those used to generate the sample), which motivates the choice of Q-learning." (p. 5)
```

### S2. Mnih et al. 2015, "Human-level control through deep reinforcement learning", Nature 518, 529–533

```text
URL:         https://www.nature.com/articles/nature14236 (DOI 10.1038/nature14236). On nature.com the Methods are behind the access wall; Extended Data Table 1 is public at https://www.nature.com/articles/nature14236/tables/1 and Extended Data Table 3 at https://www.nature.com/articles/nature14236/tables/3. Full text including Methods and Extended Data was read from the DeepMind-hosted copy of the published article, https://storage.googleapis.com/deepmind-media/dqn/DQNNaturePaper.pdf (13 PDF pages; Methods on PDF pp. 6–7; Extended Data Tables 1 and 3 on PDF pp. 10 and 12).
Kind:        primary. Its authors (Google DeepMind) introduced the target network and report the replay/target ablation.
Establishes: firsthand: the loss with target parameters θ_i⁻, the gradient, how Q-learning is recovered, Algorithm 1 with target network, the reason for each modification, every hyperparameter, and the 2×2 ablation of replay and target network on five games.
Paraphrase:  Main text (p. 529): instability has three causes, "the correlations present in the sequence of observations, the fact that small updates to Q may significantly change the policy and therefore change the data distribution, and the correlations between the action-values (Q) and the target values r + γ max_a' Q(s',a')". Replay addresses the first two by randomising over the data; targets "only periodically updated" address the third. Loss: L_i(θ_i) = E_{(s,a,r,s')~U(D)}[(r + γ max_a' Q(s',a';θ_i⁻) − Q(s,a;θ_i))²], with θ_i⁻ "only updated with the Q-network parameters (θ_i) every C steps". Methods: the regression form L_i = E_{s,a,r,s'}[(y − Q(s,a;θ_i))²] + E_{s,a,r}[V_{s'}[y]], where the variance term does not depend on θ_i and is ignored; holding θ_i⁻ fixed gives "a sequence of well-defined optimization problems"; the gradient is E[(r + γ max_a' Q(s',a';θ_i⁻) − Q(s,a;θ_i)) ∇_{θ_i} Q(s,a;θ_i)]; Q-learning is recovered "by updating the weights after every time step, replacing the expectations using single samples, and setting θ_i⁻ = θ_{i−1}". Replay advantages repeated almost word for word from 2013. Target network: "every C updates we clone the network Q to obtain a target network Q̂ and use Q̂ for generating the Q-learning targets y_j for the following C updates to Q." Error term clipped to [−1, 1]. Algorithm 1 differs from the 2013 version in three lines: initialise Q̂ with θ⁻ = θ; compute y_j from Q̂(φ_{j+1}, a'; θ⁻); "Every C steps reset Q̂ = Q". Terminal case: y_j = r_j "if episode terminates at step j+1". During Atari training a lost life marked the end of an episode.
Locators:    Loss with U(D) and θ_i⁻, main text p. 529 (right column); three causes and two key ideas, p. 529; "importance of the individual core components ... by disabling them", p. 531; "critically dependent on our incorporation of a replay algorithm", p. 532; Methods, "Algorithm" paragraph (loss with variance term, gradient, recovery of Q-learning, off-policy note); Methods, "Training algorithm for deep Q-networks" (replay advantages, off-policy necessity, last N tuples and uniform sampling, target network reason, error clipping); Methods, "Algorithm 1: deep Q-learning with experience replay"; Methods, "Training details" (RMSProp, minibatch 32, ε schedule, 50M frames, 1M-frame replay memory, life counter as episode end); Extended Data Table 1 (hyperparameters); Extended Data Table 3 (ablation). Reference 23 is Lin 1993 (technical report).
Quote:       "This modification makes the algorithm more stable compared to standard online Q-learning, where an update that increases Q(s_t,a_t) often also increases Q(s_{t+1},a) for all a and hence also increases the target y_j, possibly leading to oscillations or divergence of the policy. Generating the targets using an older set of parameters adds a delay between the time an update to Q is made and the time the update affects the targets y_j, making divergence or oscillations much more unlikely." (Methods, "Training algorithm for deep Q-networks")
Quote:       "By using experience replay the behaviour distribution is averaged over many of its previous states, smoothing out learning and avoiding oscillations or divergence in the parameters. Note that when learning by experience replay, it is necessary to learn off-policy (because our current parameters are different to those used to generate the sample), which motivates the choice of Q-learning." (same paragraph)
```

### S3. Lin 1992, "Self-Improving Reactive Agents Based On Reinforcement Learning, Planning and Teaching", Machine Learning 8, 293–321

```text
URL:         https://doi.org/10.1007/BF00992699 (resolves to https://link.springer.com/article/10.1007/BF00992699; the article page served a bot challenge to a scripted request, so it is gated, not dead; the 29-page scan downloaded without a login). The same scan is hosted at http://incompleteideas.net/lin-92.pdf.
Kind:        primary. Long-Ji Lin (School of Computer Science, Carnegie Mellon University) names and defines experience replay and reports his own experiments.
Establishes: firsthand: the definition of experience replay, the experience quadruple, replay of whole lessons in backward order, the restriction to "policy actions", the recency-limited memory, and the finding that replay sped up learning.
Paraphrase:  An experience is a quadruple (x, a, y, r): action a in state x leads to state y and reinforcement r. A lesson is the sequence of experiences from an initial to a final state. With experience replay the agent remembers past experiences and presents them again to its learning algorithm; this speeds up credit propagation, on the condition that the environment's laws do not change quickly. Lin replays lessons in temporally backward order. He replays only experiences whose action still follows the current policy, because replaying past experience "is equivalent to sampling policies in the past". For connectionist Q-learning (QCON-R) he gives a different reason than for AHC: tabular Q-learning tolerates replayed bad actions, but a network trained on them many times can come to underestimate utilities, since a backpropagation update for one state changes the network for many states. A Q-agent treats an action as a non-policy action if its selection probability is below P_l; P_l = 0.1, 0.01 and 0.001 performed similarly and P_l = 0 performed badly. Only recent experience is stored: the last 100 lessons, sampled with recent lessons exponentially more likely, n = 12 down to 4 lessons replayed after each play. Replaying an experience too often over-trains the network. Replay significantly improved learning speed; asymptotic performance after 300 trials was not significantly different. QCON's target is r + γ·max_k util(y, k) from the same network that is being trained (Figure 4).
Locators:    §2.2 Framework QCON and Figure 4, p. 298; §2.3 "Experience replay: Frameworks AHCON-R and QCON-R" begins p. 298, definition p. 299, policy-action restriction pp. 299–300, recent-experience and over-training remarks p. 300; §4.7 "Prevention of over-training" (100 lessons, n from 12 to 4, P_l = 0.01 for Q agents), p. 309; §6.2 "Effects of experience replay", p. 314; note 4 (weighting the TD error by the action's probability worked worse than thresholding), p. 319; Appendix B (lesson-sampling algorithm), p. 321. Lin cites his own earlier replay work as Lin 1991c (AAAI-91, pp. 781–786), backward replay with λ > 0 on a mobile robot.
Quote:       "By experience replay, the learning agent simply remembers its past experiences and repeatedly presents the experiences to its learning algorithm as if the agent experienced again and again what it had experienced before." (p. 299)
Quote:       "Replaying past experiences, which is equivalent to sampling policies in the past, will disturb the sampling of the current policy, if the past policies are different from the current one." (p. 299; written about AHCON-R, with QCON-R given a separate reason on pp. 299–300)
```

### S4. Sutton and Barto, Reinforcement Learning: An Introduction, 2nd ed. (MIT Press, 2018; online 2020 PDF)

```text
URL:         http://incompleteideas.net/book/the-book-2nd.html (book page); full text http://incompleteideas.net/book/RLbook2020.pdf (548 pages). Page numbers below are the printed page numbers; PDF page = printed page + 22.
Kind:        primary for its own definitions (semi-gradient, deadly triad, off-policy training, the Q-learning/Expected Sarsa relation). Secondary for §16.5, which reports DQN from outside DeepMind.
Establishes: firsthand: why bootstrapping updates are only semi-gradient; the deadly triad and its definition of off-policy training; that Q-learning with an ε-greedy behaviour policy close to the target policy has not been observed to diverge. Repeats: the DQN description in §16.5.
Paraphrase:  §9.3: replacing the true value in the SGD update with a bootstrapping target that depends on w_t gives an update that accounts for the effect of w on the estimate but ignores its effect on the target; "they include only a part of the gradient and, accordingly, we call them semi-gradient methods" (general update eq. 9.7). §10.1: the action-value form w_{t+1} = w_t + α[U_t − q̂(S_t,A_t,w_t)]∇q̂(S_t,A_t,w_t) (eq. 10.1). §11.1: the off-policy one-step action-value algorithm is semi-gradient Expected Sarsa (eq. 11.5), and §6.6 states that Expected Sarsa with a greedy target policy "is exactly Q-learning". There is no section titled semi-gradient Q-learning; the book writes it out as eq. (16.3) in §16.5 and names it in Exercise 11.3. §11.2: "it may be possible to guarantee convergence of Q-learning as long as the behavior policy is sufficiently close to the target policy, for example, when it is the ε-greedy policy. To the best of our knowledge, Q-learning has never been found to diverge in this case, but there has been no theoretical analysis." §11.3: the deadly triad is function approximation, bootstrapping and off-policy training; any two without the third avoid the instability. §16.5: DQN "used the semi-gradient form of Q-learning" (eq. 16.3); Q-learning was chosen partly because experience replay "requires an off-policy algorithm"; with replay "a new unconnected experience was drawn from the replay memory" for each update and "because Q-learning is an off-policy algorithm, it does not need to be applied along connected trajectories"; replay "eliminated one source of instability" by removing the dependence of successive experiences on the current weights; the duplicate network brought Q-learning "closer to the simpler supervised-learning case while still allowing it to bootstrap"; experience replay was "first studied by Lin (1992)".
Locators:    tabular Q-learning eq. (6.8), §6.5, p. 131; Expected Sarsa is exactly Q-learning, §6.6, p. 134; semi-gradient definition and eq. (9.7), §9.3, p. 202 (section pp. 200–204); eqs. (10.1)–(10.2), §10.1, p. 244; eq. (11.5), §11.1, p. 259; Q-learning with ε-greedy behaviour never found to diverge, §11.2, p. 263; Exercise 11.3 "Apply one-step semi-gradient Q-learning to Baird's counterexample", p. 264; §11.3 The Deadly Triad, pp. 264–265; bibliographic note (triad first identified by Sutton 1995b, analysed by Tsitsiklis and Van Roy 1997, named by Sutton 2015a), §11.10, p. 285; §16.5 Human-level Video Game Play, pp. 436–441 (eq. 16.3 p. 439; replay and target network p. 440; ablation summary p. 441).
Quote:       "Off-policy training: Training on a distribution of transitions other than that produced by the target policy." (§11.3, p. 264)
```

### S5. van Hasselt et al. 2018, "Deep Reinforcement Learning and the Deadly Triad"

```text
URL:         https://arxiv.org/abs/1812.02648 (v1, 6 Dec 2018). Authors: Hado van Hasselt, Yotam Doron, Florian Strub, Matteo Hessel, Nicolas Sonnerat, Joseph Modayil (DeepMind; Strub also University of Lille).
Kind:        primary. The authors make the off-policy argument themselves and run their own DQN-variant experiments on 57 Atari games.
Establishes: firsthand: the statement that replay makes DQN's updates more off-policy; that target networks slow but do not prevent divergence on the Tsitsiklis and Van Roy example; soft-divergence rates by bootstrap target; that heavier prioritised replay (more off-policy sampling) raises soft-divergence rates.
Paraphrase:  DQN combines all three triad elements; replay samples transitions "according to a mixture of past policies rather than the current policy", which makes the updates "even more off-policy". Applying target networks to the Tsitsiklis and Van Roy example with linear function approximation still diverges, "though the divergence is slowed down by the copying period". Over 336 settings × 57 games × 3 seeds, soft divergence (|Q| > 100 with rewards clipped to [−1,1] and γ = 0.99) occurred in 61% of runs bootstrapping on the online network ("Q") and 14% with a target network ("Target Q"); 33% for inverse double Q and 10% for double Q. Values never became unbounded (no NaNs). Stronger prioritisation raised Q-learning's soft-divergence rate from 52% to 77%. Their target network was updated every 2,500 agent steps (10,000 frames).
Locators:    §1 intro, p. 2 ("even more off-policy"); §3 Hypothesis 2, p. 4 (target networks on the Tsitsiklis and Van Roy example); §4.1, p. 5 (no unbounded divergence); §4.2 and Figure 2 left panel, p. 6 (61%, 14%, 33%, 10%); §4.3 and Figure 3c, pp. 6–7 (52% → 77%); Appendix A (2,500-agent-step target update, 1M-transition buffer).
Quote:       "Moreover, DQN uses experience replay (Lin, 1992) to sample transitions, thus the updates are computed from transitions sampled according to a mixture of past policies rather than the current policy. This causes the updates to be even more off-policy." (p. 2)
```

### S6. Fedus et al. 2020, "Revisiting Fundamentals of Experience Replay" (ICML 2020, PMLR 119)

```text
URL:         https://arxiv.org/abs/2007.06700
Kind:        primary. The authors (Google Brain; MILA, Université de Montréal; DeepMind) define the replay quantities and run their own Atari experiments.
Establishes: firsthand: a larger buffer holds more off-policy data; the age of the oldest policy in the buffer as a proxy for off-policyness; DQN's performance did not change when capacity rose from 1M to 10M transitions.
Paraphrase:  "a larger replay buffer also typically contains more off-policy data, since data from older policies remain in the buffer for longer." The age of a transition is the number of gradient steps since it was generated, and the age of the oldest policy in the buffer measures off-policyness. With capacity fixed, Rainbow's performance tends to improve as the oldest policy gets younger, suggesting "learning from more on-policy data may improve performance". Raising DQN's capacity from 1M to 10M changed performance by +0.1% (replay ratio fixed) and −0.4% (oldest policy fixed); Rainbow gained 28.7% and 18.3%. The authors say this disagrees with Zhang and Sutton (2017).
Locators:    §3 and Definitions 1–2, p. 3; "Reducing the oldest policy improves performance", §3.1, p. 4 (Figure 2 is Rainbow); Table 1, p. 5.
Quote:       none needed
```

### S7. Zhang and Sutton 2017, "A Deeper Look at Experience Replay"

```text
URL:         https://arxiv.org/abs/1712.01275 (v3; arXiv comment: "NIPS 2017 Deep Reinforcement Learning Symposium")
Kind:        primary for its own experiments (University of Alberta authors).
Establishes: firsthand: replay-buffer size is a sensitive, task-dependent hyperparameter; both a small and a large buffer can hurt.
Paraphrase:  On a grid world (tabular), Lunar Lander and Pong, the authors find that "a large replay buffer can significantly hurt the performance" and that both small and large buffers can heavily hurt learning; they propose adding the latest transition to each sampled minibatch (combined experience replay). Not tested on CartPole.
Locators:    Abstract and §1 Introduction, p. 1; §4 Testbeds (grid world, Lunar Lander, Pong).
Quote:       none needed
```

### S8. Gymnasium CartPole-v1: documentation page and v1.4.0 source

```text
URL:         https://gymnasium.farama.org/environments/classic_control/cart_pole/ ; source at tag v1.4.0: https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/envs/classic_control/cartpole.py , registration https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/envs/__init__.py , TimeLimit https://github.com/Farama-Foundation/Gymnasium/blob/v1.4.0/gymnasium/wrappers/common.py (github.com pages returned 403 to curl through this session's proxy but loaded through a browser-style fetch; raw files fetched from raw.githubusercontent.com at the same tag).
Kind:        primary. The Farama Foundation maintains the environment; the docstring and the docs page carry the same text.
Establishes: firsthand: termination and truncation conditions, the 500-step limit, the reward per step, and the registered reward threshold.
Paraphrase:  Two actions: 0 pushes the cart left, 1 right. Observation: cart position (bounds ±4.8), cart velocity, pole angle (bounds ±0.418 rad), pole angular velocity. Start state: each component uniform in (−0.05, 0.05). Reward +1 for every step, "including the termination step"; with sutton_barto_reward=True, 0 per step and −1 on the terminating step (added in Gymnasium 1.0.0a2). Termination: pole angle beyond ±12° (theta_threshold_radians = 12·2π/360) or cart position beyond ±2.4. Truncation: episode length 500 for v1 (200 for v0), applied by the TimeLimit wrapper that make() adds; TimeLimit sets truncated = True when elapsed steps ≥ max_episode_steps; the env's own step() always returns truncated=False. Registration: CartPole-v1 max_episode_steps=500, reward_threshold=475.0. Stepping after termination warns and returns reward 0.
Locators:    cartpole.py v1.4.0 docstring "## Rewards", "## Episode End", "## Version History" (lines 60–112); thresholds lines 135–137; termination test lines 199–204; rewards lines 206–221; truncation comment line 226; envs/__init__.py lines 26–32; wrappers/common.py class TimeLimit, step() (elapsed_steps >= max_episode_steps).
Quote:       "Truncation: Episode length is greater than 500 (200 for v0)" (docs page and docstring, "Episode End"). In practice the 500th step returns truncated=True (run R2), so the maximum return is 500.
```

### S9. Package versions and install paths: PyPI, PyTorch CPU index, uv documentation

```text
URL:         https://pypi.org/project/torch/2.15.0/ ; https://pypi.org/project/gymnasium/1.4.0/ ; https://download.pytorch.org/whl/cpu/torch/ (the index listing is itself the artifact: it shows which wheels exist) ; https://docs.astral.sh/uv/guides/integration/pytorch/ ; https://docs.astral.sh/uv/guides/scripts/
Kind:        primary. PyPI and the PyTorch index publish the wheels; Astral documents uv.
Establishes: firsthand: current versions and Python requirements; which platforms get CPU-only wheels from PyPI; the uv configuration for a CPU index; that inline script metadata accepts [[tool.uv.index]] and [tool.uv] settings.
Paraphrase:  As of 30 Nov 2026 the latest torch is 2.15.0 (first upload 28 Oct 2026, requires Python ≥ 3.11) and the latest gymnasium is 1.4.0 (5 Oct 2026, requires Python ≥ 3.10). torch 2.15.0 on PyPI declares Linux-only dependencies on cuda-toolkit 13.2.2, nvidia-cudnn-cu13, nvidia-nccl-cu13, nvidia-cusparselt-cu13, nvidia-nvshmem-cu13 and triton. uv's PyTorch guide: PyPI "hosts CPU-only wheels for Windows and macOS, and GPU-accelerated wheels on Linux"; a CPU-only build points torch at an index named pytorch-cpu, url https://download.pytorch.org/whl/cpu, with explicit = true, through [tool.uv.sources]. The guide does not mention scripts. uv's scripts guide: `uv add --index ... --script` records [[tool.uv.index]] in the script's metadata, and [tool.uv] settings such as exclude-newer are read from inline metadata. The CPU index carries torch 2.15.0 wheels for Linux x86_64, aarch64, s390x and Windows as "+cpu" builds, and macOS arm64 (macosx_14_0) wheels without the local tag; there is no macOS x86_64 wheel for 2.15.0 on PyPI or on the CPU index.
Locators:    PyPI JSON API for torch and gymnasium (info.version, info.requires_python, info.requires_dist, release upload times); uv PyTorch guide, CPU-only example and the paragraph on PyPI wheel platforms; uv scripts guide, sections on alternative indexes and on exclude-newer.
Quote:       none needed
```

### S10. Smoke tests run for this record (uv 0.11.32, Linux x86_64, 4 CPUs, no GPU, 30 Nov 2026)

```text
URL:         none; run in /tmp/claude-0/rl-smoke with a fresh uv cache. The editor can rerun the scripts below with `uv run <file>`.
Kind:        primary. My own runs.
Establishes: firsthand: both install paths work on a CPU-only Linux machine today; Gymnasium 1.4.0 truncates CartPole-v1 at step 500 with terminated=False.
Paraphrase:  R1 (CPU index, script below): uv selected Python 3.11.18, downloaded a 199.8 MiB torch wheel, installed 14 packages, and printed "3.11.18 2.15.0+cpu 1.4.0 False 500 475.0" and a two-element Q-vector; wall time 8.2 s with a cold cache. `uv lock --script` on the same file resolved for every platform: torch 2.15.0 from the CPU index on macOS (arm64 wheels) and 2.15.0+cpu elsewhere. R1b (same five lines, dependencies ["torch", "gymnasium"] and no index): installed 33 packages including 17 torch/CUDA/triton wheels totalling about 2,851 MiB (torch 514.2, nvidia-cudnn-cu13 495.1, nvidia-cublas 386.1, triton 272.5, among others), printed torch 2.15.0+cu132 with torch.cuda.is_available() False, and ran correctly on CPU; wall time 40.2 s. R2 (gymnasium==1.4.0 only): env repr TimeLimit<OrderEnforcing<PassiveEnvChecker<CartPoleEnv<CartPole-v1>>>>; three random-policy episodes terminated after 18, 14 and 12 steps with reward 1.0 on the terminating step and |θ| > 0.2095; a hand policy, push right iff θ + 0.5·θ̇ > 0, reached step 500 on seeds 0, 1, 2 with return 500.0, terminated=False, truncated=True.
Locators:    scripts and printed output reproduced here.
Quote:       R1 script, run exactly as written:
               # /// script
               # requires-python = ">=3.11"
               # dependencies = ["torch", "gymnasium"]
               #
               # [tool.uv.sources]
               # torch = { index = "pytorch-cpu" }
               #
               # [[tool.uv.index]]
               # name = "pytorch-cpu"
               # url = "https://download.pytorch.org/whl/cpu"
               # explicit = true
               # ///
               import sys, torch, gymnasium as gym
               env = gym.make("CartPole-v1"); obs, _ = env.reset(seed=0)
               q = torch.nn.Sequential(torch.nn.Linear(4, 64), torch.nn.ReLU(), torch.nn.Linear(64, 2))
               print(sys.version.split()[0], torch.__version__, gym.__version__, torch.cuda.is_available(), env.spec.max_episode_steps, env.spec.reward_threshold)
               print(q(torch.as_tensor(obs)).detach().numpy())
             Output: "3.11.18 2.15.0+cpu 1.4.0 False 500 475.0" then "[ 0.1591866  -0.02351238]" (the vector changes between runs because no torch seed is set).
```

### S11. CleanRL `dqn.py` and its documentation

```text
URL:         https://github.com/vwxyzjn/cleanrl/blob/fe8d8a03c41a7ef5b523e2e354bd01c363e786bb/cleanrl/dqn.py (master at 30 Nov 2026); pins at https://github.com/vwxyzjn/cleanrl/blob/fe8d8a03c41a7ef5b523e2e354bd01c363e786bb/pyproject.toml ; documentation https://docs.cleanrl.dev/rl-algorithms/dqn/
Kind:        primary for its own code and its own reported CartPole result; secondary where its docs describe Mnih et al.
Establishes: firsthand: a reference DQN for CartPole-v1 with its defaults, its truncation handling, and a published CartPole score. It repeats claims about the Nature paper, one of them wrongly (see Contradictions).
Paraphrase:  Defaults: env CartPole-v1, 500,000 total steps, Adam lr 2.5e-4, buffer 10,000, γ 0.99, batch 128, ε 1 → 0.05 over the first 50% of steps, learning starts at step 10,000, one gradient step every 10 env steps, hard target copy (tau = 1.0) every 500 env steps, i.e. every 50 gradient steps. Network 4 → 120 → 84 → 2 with ReLU. Loss is plain MSE: td_target = r + γ·max_a Q_target(s')·(1 − done), where done is the stored `terminations` flag and, at truncation, the real final observation replaces the reset observation (lines 184–188, 197–201). The docs report CartPole-v1 488.69 ± 16.11 for dqn.py without stating the seed count for that column (the neighbouring dqn_jax.py table says 3 seeds). The project pins gymnasium==0.29.1, torch==2.4.1 and Python ">=3.8,<3.11".
Locators:    dqn.py lines 44–72 (Args), 91–103 (QNetwork), 152–158 (ReplayBuffer, handle_timeout_termination=False), 184–188 (final observation at truncation), 194–219 (training and target update); docs, "dqn.py" section, "Experiment results" table.
Quote:       none needed
```

## Contradictions

1. **The target network is not in the 2013 paper.** S1's Algorithm 1 (p. 5) bootstraps from Q(φ_{j+1}, a'; θ), the weights being trained, and its θ_{i−1} in eqs. (2)–(3) is the previous SGD iterate. The separate network Q̂ with θ⁻ and "every C steps reset Q̂ = Q" first appears in S2 (2015). The commission's "Mnih et al. 2013 ... as the paper that introduced the method" is true for deep Q-learning with replay; any sentence crediting the target network to 2013 would be wrong.

2. **Replay alone was enough to avoid divergence in 2013.** S1 §5.1 (p. 6) reports no divergence in any experiment on seven games with replay and no target network. S2 says the target network makes "divergence or oscillations much more unlikely" but does not report divergence without it; Extended Data Table 3 reports lower scores, not divergence. S5 (p. 6) measures the effect at scale as soft divergence: 61% of runs without a target network against 14% with one, values never unbounded. The lesson can say the target network reduces value blow-ups; it should not say DQN diverges without one unless its own run shows it.

3. **Replay makes training more off-policy and, in DQN's own evidence, more stable. Both hold.** The commission's claim is supported by S5 p. 2 (explicit), by S1 p. 5 and S2 Methods ("necessary to learn off-policy"), by S4 p. 438 (replay "requires an off-policy algorithm"), by S3 p. 299 ("equivalent to sampling policies in the past") and by S6 p. 3 (larger buffers hold more off-policy data). S5 §4.3 (pp. 6–7) adds that making replay sampling more off-policy through prioritisation raises soft divergence (52% → 77% for Q-learning). Against the inference "more off-policy, therefore less stable": S1/S2 say replay averages the behaviour distribution and avoids "oscillations or divergence", S4 p. 440 says replay "eliminated one source of instability", and S2 Extended Data Table 3 shows that removing replay costs more than removing the target network in four of five games (Breakout, Enduro, River Raid, Space Invaders); Seaquest is the exception (822.6 without the target network, 1003.0 without replay). The mechanisms differ: replay removes the dependence of the next training sample on the current weights and the correlation between consecutive samples, while it moves the training distribution further from the current greedy policy. Nothing I read says replay makes training less off-policy.

4. **"On-policy" means different things in S1/S2 and S4.** S1/S2's third advantage says "when learning on-policy the current parameters determine the next data sample", which describes the online data stream. Under S4's definition (§11.3, p. 264), online Q-learning with an ε-greedy behaviour policy is already off-policy, since the target policy is greedy. So "replay makes Q-learning off-policy" is wrong and "replay makes it more off-policy" is right. S4 §11.2 (p. 263) notes that Q-learning with a behaviour policy close to its target, such as ε-greedy, has never been observed to diverge; replay moves the data away from that case.

5. **Lin's replay differs from DQN's, and Lin limited its off-policyness.** S3 replays whole lessons backward, keeps the last 100 lessons with recency-weighted sampling, and skips experiences whose action has probability below P_l under the current policy (pp. 299–300, 309). DQN samples single transitions uniformly from the last N and applies no filter. A sentence saying DQN "uses Lin's replay" needs this qualification.

6. **Which Lin paper is the origin.** S4 (p. 440) and S5 (p. 2) cite Lin (1992). S1 (ref. 13) and S2 (ref. 23) cite Lin's 1993 technical report "Reinforcement learning for robots using neural networks". S3 itself cites Lin 1991c for backward replay on a robot and introduces the term as "what I call experience replay" (p. 299). Citing Lin 1992 as the paper that named and defined replay is supported; calling it the first use is not established.

7. **C counts steps or updates.** S2's main text (p. 529) and Algorithm 1 say "every C steps"; the Methods say "every C updates"; Extended Data Table 1 gives 10,000 "measured in the number of parameter updates". Algorithm 1 also takes a gradient step every time step, while Extended Data Table 1 sets update frequency 4 (four actions between SGD updates). With update frequency 4, 10,000 updates is 40,000 agent steps. CleanRL counts its period in environment steps (500 steps = 50 updates); S5 used 2,500 agent steps. The lesson should state its own period in one unit.

8. **Error clipping wording.** S2 Methods says it clips "the error term" to [−1, 1], then that "clipping the squared error to be between −1 and 1 corresponds to using an absolute value loss function for errors outside of the (−1,1) interval". The behaviour described is a squared loss inside (−1, 1) and an absolute loss outside, which is the Huber loss with threshold 1; the phrase "squared error" contradicts that. CleanRL uses plain MSE.

9. **Buffer size.** S7 finds a large buffer can significantly hurt; S6 Table 1 finds no material change for DQN from 1M to 10M and says it disagrees with S7. Neither tested CartPole.

10. **CartPole reward threshold.** The Gymnasium docstring and docs page say "The default reward threshold is 500 for v1"; the v1.4.0 registration sets reward_threshold=475.0, which is what env.spec.reward_threshold returns (R1).

11. **CleanRL docs against the Nature paper and against the code.** The docs say Mnih et al. evaluated with ε = 0.01; S2 Methods, "Evaluation procedure", says ε = 0.05. The docs' CartPole command passes --max-grad-norm 0.5, which is not an argument of dqn.py at fe8d8a0. The docs say dqn_atari.py uses handle_timeout_termination=True; dqn.py passes False but stores only `terminations` as the done flag, so it still bootstraps through truncations. From reading the source, not from a run: dqn.py reads infos["final_observation"] and infos["final_info"], keys from the pinned gymnasium 0.29.1; Gymnasium 1.4.0's SyncVectorEnv defaults to AutoresetMode.NEXT_STEP and emits "final_obs"/"final_info" only in SAME_STEP mode (gymnasium/vector/sync_vector_env.py at v1.4.0, lines 84 and 293–330). CleanRL's pins (Python < 3.11, torch 2.4.1) also exclude torch 2.15.0, which needs Python ≥ 3.11. So dqn.py at master is reading material and a published score, not a script that runs against the current versions without changes.

## Numbers

```text
Figure: replay memory 1,000,000 most recent frames; minibatch 32; RMSProp; ε 1 → 0.1 over first 1,000,000 frames; 10,000,000 training frames; 7 games
Owner:  S1 §5, p. 6
Scope:  2013 Atari experiments; no target network

Figure: minibatch size 32
Owner:  S2 Extended Data Table 1
Scope:  all 49 games, 2015

Figure: replay memory size 1,000,000 ("SGD updates are sampled from this number of most recent frames")
Owner:  S2 Extended Data Table 1; Methods "Training details"
Scope:  2015; the paper says frames and does not say whether a stored transition spans the 4 repeated frames

Figure: target network update frequency C = 10,000 parameter updates
Owner:  S2 Extended Data Table 1 (text says "every C steps" elsewhere; see Contradiction 7)
Scope:  2015

Figure: update frequency 4 actions between SGD updates; action repeat 4; agent history length 4 frames
Owner:  S2 Extended Data Table 1
Scope:  2015

Figure: replay start size 50,000 frames of a uniform random policy before learning
Owner:  S2 Extended Data Table 1
Scope:  2015

Figure: discount 0.99; learning rate 0.00025; gradient momentum 0.95; squared gradient momentum 0.95; min squared gradient 0.01; ε 1 → 0.1 over 1,000,000 frames; no-op max 30
Owner:  S2 Extended Data Table 1
Scope:  2015; chosen by informal search on Pong, Breakout, Seaquest, Space Invaders, Beam Rider

Figure: 50 million training frames (about 38 days of game experience); 49 games
Owner:  S2 Methods "Training details"
Scope:  2015 main results

Figure: Extended Data Table 3, full series (score; columns: replay+target / replay, no target / no replay, target / no replay, no target)
        Breakout        316.8 / 240.7 / 10.2 / 3.2
        Enduro          1006.3 / 831.4 / 141.9 / 29.1
        River Raid      7446.6 / 4102.8 / 2867.7 / 1453.0
        Seaquest        2894.4 / 822.6 / 1003.0 / 275.8
        Space Invaders  1088.9 / 826.3 / 373.2 / 302.0
Owner:  S2 Extended Data Table 3
Scope:  10M training frames (not 50M); each agent evaluated every 250,000 frames for 135,000 validation frames; highest average episode score reported; best of three learning rates; evaluation episodes not capped at 5 min; seed count and spread not given

Figure: last 100 lessons stored; 12 down to 4 lessons replayed after each play; P_l = 0.01 for Q agents (0.1, 0.01, 0.001 similar; 0 bad)
Owner:  S3 §2.3 p. 300, §4.7 p. 309
Scope:  Lin's simulated foraging task

Figure: soft divergence 61% (online-network bootstrap, "Q"), 14% (target network), 33% (inverse double Q), 10% (double Q)
Owner:  S5 Figure 2 left and §4.2, p. 6
Scope:  share of runs with max |Q| > 100; 336 settings × 57 Atari games × 3 seeds; about 20M frames each; all with replay

Figure: Q-learning soft-divergence rate 52% (uniform replay) → 77% (strongest prioritisation)
Owner:  S5 §4.3, p. 7
Scope:  same runs, split by prioritisation exponent

Figure: DQN relative change from 1M to 10M replay capacity: +0.1% (replay ratio fixed), −0.4% (oldest policy fixed); Rainbow +28.7%, +18.3%
Owner:  S6 Table 1, p. 5
Scope:  Atari subset, relative to each agent at 1M capacity

Figure: CartPole-v1 episode limit 500 steps; reward +1 per step including the termination step; maximum return 500
Owner:  S8 (docstring; envs/__init__.py max_episode_steps=500); confirmed by S10 R2
Scope:  Gymnasium 1.4.0, default reward

Figure: termination when |pole angle| > 12° (0.2094 rad; docs give ±0.2095) or |cart position| > 2.4
Owner:  S8 cartpole.py lines 135–137, 199–204
Scope:  Gymnasium 1.4.0

Figure: registered reward_threshold 475.0 (docstring says 500)
Owner:  S8 envs/__init__.py lines 26–32
Scope:  Gymnasium 1.4.0

Figure: torch 2.15.0 (uploaded 2026-10-28, Python ≥ 3.11); gymnasium 1.4.0 (uploaded 2026-10-05, Python ≥ 3.10)
Owner:  S9 PyPI
Scope:  latest releases on 30 Nov 2026

Figure: torch 2.15.0 wheel sizes: Linux x86_64 PyPI 514.2 MiB (+ about 2,337 MiB of CUDA and triton wheels); Linux x86_64 CPU index 199.8 MiB; macOS arm64 PyPI 132.1 MiB; Windows amd64 PyPI 120.8 MiB
Owner:  S9 PyPI JSON; S10 R1 and R1b download logs
Scope:  cp311/cp312 wheels

Figure: CleanRL dqn.py CartPole-v1 return 488.69 ± 16.11
Owner:  S11 docs, "dqn.py" experiment results
Scope:  500,000 steps; seed count and meaning of ± not stated for this column
```

## Limits

- No primary reports any DQN, replay or target-network result on CartPole. Every ablation number is Atari (S2, S5, S6). The lesson's own runs are the only CartPole evidence.
- Extended Data Table 3 has no seed count or spread and reports a maximum over evaluation points and learning rates, so it supports direction, not effect size.
- S2 does not say whether "1,000,000 frames" of replay means one million agent transitions or one million raw frames; I did not resolve this.
- I did not open Lin's 1993 technical report, which both DQN papers cite (the DTIC address returned "The request is blocked"), or Lin 1991c.
- I did not run CleanRL's dqn.py. The statement that it would fail under Gymnasium 1.4.0 comes from reading its source and Gymnasium's vector-env source.
- Installs were run only on Linux x86_64 without a GPU. macOS arm64, Windows and Linux aarch64 were checked by resolution (`uv lock --script`) and by wheel listings, not by running. torch 2.15.0 has no wheel for Intel (x86_64) macOS on PyPI or on the CPU index.
- Install timings (8.2 s and 40.2 s) are from this container's network and say nothing about a laptop's; the download sizes are what carries over.
- No primary contradicts "replay makes training more off-policy". What I found is the tension in Contradiction 3 (more off-policy, yet stabilising).
- Everything else the brief asked for is established above with locators.

## Source assets

### S1 (Mnih et al. 2013)

```text
Asset: Algorithm 1 "Deep Q-learning with Experience Replay", p. 5 (text algorithm, 13 lines)
Shows: the full loop with replay and no target network; set beside S2's Algorithm 1 it shows that the 2015 change is three lines (initialise Q̂ with θ⁻ = θ; target from Q̂(φ_{j+1}, a'; θ⁻); every C steps reset Q̂ = Q)
Crop:  keep the whole algorithm, including the two-case definition of y_j; better retyped as a listing than captured, since the PDF typesetting garbles symbols (it prints "max_a Q*(φ(s_t),a;θ)" where argmax is meant)
```

### S2 (Mnih et al. 2015)

```text
Asset: Extended Data Table 3 "The effects of replay and separating the target Q-network", public at https://www.nature.com/articles/nature14236/tables/3 (PDF p. 12)
Shows: the 2×2 removal test of replay and target network on five games, the only published ablation of the two parts by their authors
Crop:  keep all five rows, all four column headers and the caption's 10M-frame, best-of-three-learning-rates, highest-score conditions; a retyped table with the caption facts is clearer than an image

Asset: Algorithm 1 "deep Q-learning with experience replay", Methods (PDF p. 7)
Shows: where the target network enters the loop
Crop:  keep the initialisation lines, the y_j definition with "if episode terminates at step j+1", and "Every C steps reset Q̂ = Q"

Asset: Extended Data Table 1 "List of hyperparameters and their values", public at https://www.nature.com/articles/nature14236/tables/1 (PDF p. 10)
Shows: replay memory size, minibatch size, target update frequency (in parameter updates), update frequency and replay start size in one place
Crop:  keep those five rows with their descriptions; the RMSProp rows can go
```

### S3 (Lin 1992)

None found. Figure 4 (QCON algorithm, p. 298) and Appendix B are short text algorithms; prose carries them.

### S4 (Sutton and Barto)

None found for this lesson. Figure 11.2 (Baird's counterexample, p. 263) belongs to the deadly-triad lesson already published.

### S5 (van Hasselt et al. 2018)

```text
Asset: Figure 2, left panel (violin plot of max |Q| by bootstrap type with soft-divergence percentages 61%, 14%, 33%, 10%), p. 6
Shows: bootstrapping on the online network blows values past the realisable range far more often than bootstrapping on a target network
Crop:  keep the four labels, the four percentages and the dashed line at |Q| = 100; omit the right-hand percentile panels
```

### S6 (Fedus et al. 2020)

None found that fits this lesson. Figure 2 is a Rainbow grid over capacity and oldest-policy age; Rainbow is out of scope.

### S7 (Zhang and Sutton 2017)

None found.

### S8 (Gymnasium)

None found. The docs page animation shows the cart and pole but no facts the lesson needs beyond the text.

### S9, S10, S11

None found.

## Discarded

```text
http://incompleteideas.net/lin-92.pdf: a readable copy of the same Machine Learning scan as S3; kept only as a convenience copy, since the article lives at the DOI
https://apps.dtic.mil/sti/pdfs/ADA261434.pdf: returned an HTML page "The request is blocked" instead of Lin's 1993 report; not read (gated)
WebFetch summary of the Gymnasium CartPole docs page claiming the page "documents version 1.0.0a2": wrong; 1.0.0a2 is only the version that added sutton_barto_reward. Version facts taken from PyPI and the v1.4.0 source instead
```
