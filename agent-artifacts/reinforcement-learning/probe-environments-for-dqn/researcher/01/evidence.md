# Evidence: reinforcement-learning/probe-environments-for-dqn (researcher 01)

The sources support the lesson's mechanism and its version facts, but not a
measured claim about how often DQN bugs happen. Andy Jones's post "Debugging RL,
Without the Agonizing Pain" (dated 2021/01/01) is the origin of "probe
environments" as a named ladder. Its first four probes are the commission's four
rungs in the same order. The site's own git history shows that the ladder took
that order on 2021-01-22, when Jones corrected a two-step discounting probe that
gave the same observation at both steps and so had no learnable answer. Jones wrote
the ladder for an actor-critic agent with separate value and policy networks.
No primary adapts it to DQN. The only DQN adaptation found is third-party (AgileRL
documentation, with hand-written Q tables). Earlier known-answer tests exist:
Schulman's 2016 "Use Small Test Problems" slide and OpenAI Baselines' 2018
identity test, which passes DQN if it picks the right action 90% of the time.
Neither one is a ladder that localizes a fault. Mnih et al. 2015 put the terminal
case only in Algorithm 1 of the Methods. Gymnasium 1.4.0, current today, defines
terminated and truncated and says to bootstrap at truncation, and `check_env`
still exists under that name. torch 2.15.0 and gymnasium 1.4.0 are current, the
same pins dqn.py uses. Evidence that bugs are common or silent is thin. It
consists of practitioner testimony (Jones, Irpan, Karpathy, Rahtz), OpenAI's
unlisted sample of ten reimplementations (two of its three linked examples are
not RL code), one confirmed DQN loss-clipping bug, and Pardo et al.'s tabular
Q-learning result for mishandled time limits. Henderson et al. and Engstrom et al.
measured implementation differences in policy-gradient and actor-critic code,
not bugs, and nothing for DQN.

## Sources

```text
URL:         https://andyljones.com/posts/rl-debugging.html
Kind:        primary. Jones wrote the post and the probe list. It is his own
             account of what he used "in a recent project".
Establishes: firsthand, the name "probe environments", the five probes and what
             he says each isolates. It also gives his claims that probes are
             fast and decisive and that classic-control environments do not
             localize errors. The post states no affiliation for Jones.
             Its claims about how common bugs are come from his experience and
             "several months of helping people out in the RL Discord". It
             reports no measurement.
Paraphrase:  Feedback in RL is poor because a numerical error spreads through
             the actor-learner loop, and because performance is noisy, a buggy
             implementation can seem to work and a fix can show no change.
             Classic Gym control tasks give at best a noisy signal and do not say
             why a run looks poor. Jones instead builds environments that each
             add "the smallest possible bit of functionality", so that when one
             passes and its successor fails, the failure points at the added
             part. A correct implementation learns them in "a second or two". He
             also recommends tabular agents on probe environments, unit tests
             for discounting around resets, and assuming a bug before tuning.
Locators:    "Practical Advice" > "Use probe environments." (numbered list 1-6
             and the two paragraphs after it); "Use probe agents." (Tabular
             paragraph); "Assume you have a bug"; "Loss curves are a red
             herring"; "Unit test the tricky bits"; "Theory" > "Feedback is
             poor"; "Debugging Strategies" > "Design reliable tests"; "Credit"
             at the foot; date stamp "2021/01/01" at the foot.
Quote:       The probe list, verbatim from the live page (2026-12-03):
             1. "One action, zero observation, one timestep long, +1 reward
             every timestep: This isolates the value network. If my agent can't
             learn that the value of the only observation it ever sees it 1,
             there's a problem with the value loss calculation or the
             optimizer." [sic, "it 1"]
             2. "One action, random +1/-1 observation, one timestep long,
             obs-dependent +1/-1 reward every time: If my agent can learn the
             value in (1.) but not this one - meaning it can learn a constant
             reward but not a predictable one! - it must be that
             backpropagation through my network is broken."
             3. "One action, zero-then-one observation, two timesteps long, +1
             reward at the end: If my agent can learn the value in (2.) but not
             this one, it must be that my reward discounting is broken."
             4. "Two actions, zero observation, one timestep long,
             action-dependent +1/-1 reward: The first env to exercise the
             policy! If my agent can't learn to pick the better action, there's
             something wrong with either my advantage calculations, my policy
             loss or my policy update."
             5. "Two actions, random +1/-1 observation, one timestep long,
             action-and-obs dependent +1/-1 reward: Now we've got a dependence on
             both obs and action. ... if - for example - the value network fails
             to learn here, it likely means your batching process is feeding the
             value network stale experience."
             6. "Etc."
             After the list: "(1.) is the simplest possible environment, and
             each new env adds the smallest possible bit of functionality. If the
             old env works but the successor doesn't, that gives you a lot of
             information about where the problem is." And: "they're decisive: if
             your value network in (1.) ends up more than an epsilon away from
             the correct value, it means you've got a bug."
             On classic control: "at best they give you a noisy indicator, and
             if the noisy indicator looks poor you don't know why it looks poor.
             They don't localise errors."
             On bugs: "Conversely, you could write a bug-laden implementation and
             it might seem to work!" and "it's very easy to fix - or introduce -
             a bug and then see no change in performance at all." ("Feedback is
             poor"). "When their RL implementation doesn't work, people are often
             keen to either (a) adjust their network architecture or (b) adjust
             their hyperparameters. ... Most often, it turns out they've got a
             bug." ("Assume you have a bug").
             On tabular agents: "replacing your NN with a far-easier-to-interpret
             lookup table of state values is a great way to figure out what
             you're missing ... it's a hard setup to fool."
             Note on attribution: the post's first paragraph links Karpathy's
             2017 Hacker News comment as "the head of Tesla AI". That was his
             role when Jones wrote in 2021, not when he commented (see Irpan).
```

```text
URL:         https://github.com/andyljones/andyljones.github.io/commit/de603d7795f8676bb70f28594e59d3d10f725ca3
             (repository https://github.com/andyljones/andyljones.github.io,
             files source/rl-debugging/index.md and posts/rl-debugging.html)
Kind:        primary. This is the generated-site repository that serves
             andyljones.com, committed by Jones ("Andrew Jones" in 2021,
             "Andy Jones" in 2025). It records his own edits to the post.
Establishes: firsthand, the post's revision history. The first commit containing
             the post is ec956c9d5eb6613f25167c3d7e5a8a51994b9a76
             (2021-01-01 17:13 UTC). There the section was titled "5. Use simpler
             environments. No, even simpler than that." and probe 2 read "One
             action, zero observation, two timesteps long, +1 reward at the end"
             (the discounting probe), with the obs-dependent probe third. Commit
             de603d7 (2021-01-22 19:41 UTC) swapped them and changed the
             discounting probe to "zero-then-one observation". Commit 8a78db8
             (19:42 UTC) added the "kfir.b.y" credit for "spotting an error in my
             description of the probe environments". Commit 644c12d (19:44 UTC)
             changed probe 3's back-reference from "(1.)" to "(2.)". The wording
             of the probe list has not changed since. Other parts of the post
             have. The section took its title "Use probe environments." on
             2021-01-05 (d98d3f6), and the tabular-agents paragraph under "Use
             probe agents." was added on 2021-03-17 (f55b499). The latest commit
             touching the post is 746782b (2025-12-08).
Paraphrase:  For three weeks the discounting probe gave the same (zero)
             observation at both of its two steps. A value function of the
             observation cannot then output both values the two steps need
             (γ and 1). The correction made the two steps distinguishable and
             moved the probe after the observation-dependent probe it relies on.
             That a value function cannot fit the uncorrected probe is my
             reading. The commits do not explain the change, and the credit line
             calls it only "an error".
Locators:    git diff 0158d1f8167390843f677135cd72ef629ed81193 de603d7795f8676bb70f28594e59d3d10f725ca3
             -- source/rl-debugging/index.md (hunk at line 113); commit
             8a78db8f46a3f48e200525268fd09b0ccc1bc91d; commit
             644c12db81e64275f2c54cde2898f319cefd5d44. Read through a blobless
             git clone.
Quote:       Removed line: "2. **One action, zero observation, *two* timesteps
             long, +1 reward at the end**: If my agent can learn the value in
             (1.) but not this one, it must be that my reward discounting is
             broken."
```

```text
URL:         http://joschu.net/docs/nuts-and-bolts.pdf
Kind:        primary. John Schulman's own slides, "The Nuts and Bolts of Deep RL
             Research", dated December 9th, 2016. The slides state no
             affiliation.
Establishes: firsthand, an earlier recommendation of small test problems for a
             new algorithm. The reasons he gives are speed, hyperparameter
             search and visualizing learning. He does not offer them as
             pass/fail checks with known answers, and gives no ladder.
Paraphrase:  For a new algorithm, use small test problems so experiments run
             quickly and hyperparameters can be searched. Look at state
             visitation and the value function. The counterpoint is not to
             overfit the algorithm to a contrived problem, and medium-sized,
             familiar problems (Hopper, Pong) are also useful. A later slide
             says to benchmark code continually because regressions occur.
Locators:    slide 4 ("New Algorithm? Use Small Test Problems"); "Continually
             Benchmark Your Code" slide; "Q-Learning Strategies" slide.
Quote:       "New Algorithm? Use Small Test Problems ... Counterpoint: don't
             overfit algorithm to contrived problem"
```

```text
URL:         https://github.com/openai/baselines/commit/ea55240732964c3bcac708ddd8e01862fb6e9e0e
             (file baselines/deepq/test_identity.py at that commit; current
             form baselines/common/tests/test_identity.py and
             baselines/common/tests/envs/identity_env.py on master)
Kind:        primary. OpenAI's own test code in its Baselines library,
             committed by Peter Zhokhov on 2018-05-21 ("exported commit with
             identity test").
Establishes: firsthand, an earlier known-answer test environment for DQN. It is
             one environment with a reward threshold, not a ladder.
Paraphrase:  IdentityEnv(10) shows a random integer from 0 to 9 and pays 1 if
             the action equals it, else 0. The episode never ends in the 2018
             version (done is always False). The DQN test trains for 10,000
             steps, then plays 1,000 greedy steps and asserts that the reward
             sum exceeds 0.9 x 1,000. The current master version runs the same
             identity check for a2c, acktr, deepq, ppo2 and trpo_mpi with
             gamma 0.9, 30,000 steps and episode length 100. It checks the
             chosen action, not any learned value.
Locators:    baselines/deepq/test_identity.py at ea55240 (function
             test_identity, final assert); baselines/common/identity_env.py at
             ea55240 (class IdentityEnv). Read through a blobless git clone.
Quote:       "assert sum_rew > 0.9 * N_TRIALS"
```

```text
URL:         https://openai.com/index/openai-baselines-dqn/
Kind:        primary for OpenAI's own practices, its own DQN bug and its own
             survey. Its count of buggy reimplementations comes from an
             unlisted sample, so treat it as OpenAI's claim.
Establishes: firsthand, that OpenAI's DQN reimplementation had a preprocessing
             bug (miscalibrated grayscale coefficients removed the fish in
             Seaquest) that showed up only as poor performance, and that OpenAI
             recommends fixing bugs before tuning hyperparameters. Also that
             OpenAI looked at ten "popular reinforcement learning algorithm
             reimplementations" and found subtle bugs in six. The post neither
             lists the ten nor defines "popular".
Paraphrase:  RL results are hard to reproduce because performance is noisy and
             algorithms have many moving parts that allow subtle bugs. Best
             practices are to compare with a random baseline, be wary of bugs
             that do not break training, look at observations as the agent sees
             them, fix bugs before hyperparameters, and check readings of
             papers. On the Nature paper's error clipping, clipping the
             objective zeroes gradients on high-error transitions and "leads to
             suboptimal performance, as found in one DQN implementation". The
             correct reading is the Huber loss. The authors say they found most
             bugs by rereading code line by line.
Locators:    "Best practices" section, paragraphs "Be wary of non-breaking
             bugs", "See the world as your agent does", "Fix bugs, then
             hyperparameters", "Double check your interpretations of papers",
             and the closing paragraph of that section. Dated May 24, 2017.
Quote:       "Be wary of non-breaking bugs: when we looked through a sample of
             ten popular reinforcement learning algorithm reimplementations we
             noticed that six had subtle bugs found by a community member and
             confirmed by the author."
             "Fix bugs, then hyperparameters: ... If our implementation
             contained bugs, then it's likely we would come up with different
             hyperparameter settings to try to deal with faults we hadn't yet
             diagnosed."
             "Each bug seems obvious in hindsight, but even experienced
             researchers tend to underestimate how many passes over the code it
             can take to find all the bugs in an implementation."
```

```text
URL:         https://github.com/devsisters/DQN-tensorflow/issues/16
Kind:        primary. The bug report itself and the maintainer's reply. The
             OpenAI post links it as its "ignored gradients" example and as
             "one DQN implementation".
Establishes: that a public DQN implementation clipped the TD error before
             squaring it, which zeroes the gradient outside the clip range, and
             that the maintainer acknowledged and fixed it.
Paraphrase:  Issue "A bug in the implementation", opened by karpathy on
             Dec 18, 2016. He argues that tf.clip_by_value on the TD error has
             zero local gradient outside the range and proposes clipping the
             gradient (Huber loss) instead. carpedm20, labelled "Contributor" on
             the page, replied on Dec 19, 2016, thanked him and said they had
             "kept repeating this mistake". A fix was committed the same day and
             the issue closed.
Locators:    issue body; first reply. Direct download was refused by this
             session's GitHub policy (403). Read through a fetch summary, so
             quote only the short excerpts above.
Quote:       none beyond the excerpt above
```

```text
URL:         https://www.alexirpan.com/2018/02/14/rl-hard.html
Kind:        primary for Alex Irpan's own reimplementation experience and
             judgment (he states he works at Google Brain on robotics).
             Secondary for the Karpathy comment it reproduces.
Establishes: firsthand, the sentence closest to the commission's one idea:
             that a deep RL failure cannot be told apart from a bug, bad
             hyperparameters or bad luck. Also his own NAF reimplementation,
             which took 6 weeks against a 2-3 week estimate "thanks to several
             software bugs". After the fixes, 7 of 10 seeds worked on Pendulum
             with the same hyperparameters.
Paraphrase:  Deep RL adds random chance as a failure dimension. A 30% seed
             failure rate in supervised learning would signal a bug, but in RL
             it cannot be read that way. Seed instability suggests how much an
             actual code difference could matter.
Locators:    section "Even Ignoring Generalization Issues, The Final Results Can
             be Unstable and Hard to Reproduce", paragraphs on NAF and Pendulum,
             the "random chance" paragraph, and the block quote captioned
             "Hacker News comment from Andrej Karpathy, back when he was at
             OpenAI". Post dated 2018-02-14.
Quote:       "If my supervised learning code failed to beat random chance 30% of
             the time, I'd have super high confidence there was a bug in data
             loading or training. If my reinforcement learning code does no
             better than random, I have no idea if it's a bug, if my
             hyperparameters are bad, or if I simply got unlucky."
             "Instability to random seed is like a canary in a coal mine. If
             pure randomness is enough to lead to this much variance between
             runs, imagine how much an actual difference in the code could
             make."
```

```text
URL:         https://news.ycombinator.com/item?id=13519044
Kind:        primary for Karpathy's own statement (comment by user karpathy,
             2017-01-30 06:06 UTC). The comment states no role. Irpan describes
             him as at OpenAI then. Jones's "head of Tesla AI" is his 2021 role.
Establishes: one practitioner's testimony. It took him about 6 weeks to get a
             from-scratch policy-gradient implementation to work 50% of the
             time. Mistakes in RL usually give a policy worse than random rather
             than something partly right.
Paraphrase:  Supervised learning still gives non-random output when something
             is wrong. RL must be forced to work, and even well tuned it gives a
             bad policy about 30% of the time.
Locators:    the comment text (read through the Hacker News API item 13519044).
Quote:       "SL wants to work. Even if you screw something up you'll usually get
             something non-random back. RL must be forced to work. If you screw
             something up or don't tune something well enough you're exceedingly
             likely to get a policy that is even worse than random."
```

```text
URL:         http://amid.fish/reproducing-deep-rl
Kind:        primary for Matthew Rahtz's own reproduction project ("Lessons
             Learned Reproducing a Deep Reinforcement Learning Paper", Apr 6,
             2018). The paper he reproduced is learning from human preferences,
             not DQN.
Establishes: firsthand, two silent bugs in one RL project. A reward
             normalization bug took "a couple of months" to find, while the
             reward predictor's accuracy looked fine. A dropout bug's fix
             "completely broke training, despite prediction accuracy of the
             network looking exactly the same". The project took about 8 months
             against a 3-month estimate, mostly debugging.
Paraphrase:  RL is sensitive to details, and a wrong detail is hard to trace.
             He advises writing end-to-end tests early and not implementing an
             RL algorithm yourself inside a larger system, because you will not
             know which part holds the bug.
Locators:    opening section, "Example 1" and "Example 2" paragraphs; the
             "Reinforcement learning" list near the end; the time-estimate
             paragraph ("It actually took around 8 months").
Quote:       "you'll never be sure whether your system doesn't work because of a
             bug in your RL implementation or because of a bug in your larger
             system."
```

```text
URL:         https://www.nature.com/articles/nature14236
             (Mnih, Kavukcuoglu, Silver et al., "Human-level control through
             deep reinforcement learning", Nature 518, 529-533, 2015,
             doi:10.1038/nature14236. Full text on nature.com is gated behind a
             subscription. Read from the DeepMind-hosted copy of the same
             article, https://storage.googleapis.com/deepmind-media/dqn/DQNNaturePaper.pdf,
             13 pages including Methods and Extended Data.)
Kind:        primary. The authors' own algorithm. Affiliation as printed:
             Google DeepMind, 5 New Street Square, London.
Establishes: firsthand, that Algorithm 1 sets the target to the reward alone
             when the episode terminates at the next step. The main-text loss
             on p. 529 has no terminal case. The Methods define an episode's end
             as reaching a terminal state, and for games with a life counter the
             loss of a life is used "to mark the end of an episode during
             training". The Methods assume every emulator sequence terminates
             in a finite number of steps. There is no notion of truncation.
Paraphrase:  Transitions (φ_t, a_t, r_t, φ_t+1) go into replay. For each sampled
             transition, y_j = r_j if the episode terminates at step j+1, and
             otherwise r_j + γ max_a' Q̂(φ_j+1, a'; θ⁻). The gradient step on
             (y_j − Q(φ_j, a_j; θ))² is taken with respect to θ, and Q̂ is reset
             to Q every C steps.
Locators:    Methods (online-only pages, unnumbered), paragraph "Training
             algorithm for deep Q-networks" and the boxed "Algorithm 1: deep
             Q-learning with experience replay", line "Set y_j = ..." (PDF page
             7 of 13 in the DeepMind copy, the second Methods page). Life-loss
             rule: Methods, "Training details" paragraph (PDF page 6). Main-text
             loss: p. 529, equation for L_i(θ_i). The earlier course lesson's Go
             deeper row already points readers to "Algorithm 1 in the Methods".
Quote:       "Set y_j = r_j if episode terminates at step j+1;
             r_j + γ max_a' Q̂(φ_j+1, a'; θ⁻) otherwise" (Algorithm 1,
             transcribed from the two-case brace).
```

```text
URL:         https://arxiv.org/abs/1312.5602
Kind:        primary. Mnih et al., "Playing Atari with Deep Reinforcement
             Learning" (2013), v1.
Establishes: firsthand, that the terminal case was already in the 2013
             Algorithm 1, with the target computed from θ (no target network).
Paraphrase:  y_j = r_j for terminal φ_j+1, and r_j + γ max_a' Q(φ_j+1, a'; θ) for
             non-terminal φ_j+1.
Locators:    Algorithm 1 "Deep Q-learning with Experience Replay", p. 5.
Quote:       "r_j for terminal φ_j+1 ... r_j + γ max_a' Q(φ_j+1, a'; θ) for
             non-terminal φ_j+1"
```

```text
URL:         https://gymnasium.farama.org/v1.4.0/api/env/#gymnasium.Env.step
Kind:        primary. The Farama Foundation's documentation of its own API.
             The unversioned page (https://gymnasium.farama.org/api/env/) was
             identical to the v1.4.0 page on 2026-12-03. The /main/ docs differ
             slightly.
Establishes: firsthand, the current definitions of terminated and truncated
             returned by Env.step, and the reason for the split.
Paraphrase:  Since v0.26, step returns terminated and truncated instead of
             done, "to make it clearer to users when the environment had
             terminated or truncated which is critical for reinforcement
             learning bootstrapping algorithms". Either one requires reset().
Locators:    Env > Methods > Env.step, "Returns" list and the "Changed in
             version 0.26" note.
Quote:       "terminated (bool) – Whether the agent reaches the terminal state
             (as defined under the MDP of the task) which can be positive or
             negative."
             "truncated (bool) – Whether the truncation condition outside the
             scope of the MDP is satisfied. Typically, this is a timelimit, but
             could also be used to indicate an agent physically going out of
             bounds. Can be used to end the episode prematurely before a
             terminal state is reached."
```

```text
URL:         https://gymnasium.farama.org/v1.4.0/tutorials/gymnasium_basics/handling_time_limits/
Kind:        primary. Farama's own tutorial on using the two signals.
Establishes: firsthand, Gymnasium's instruction to bootstrap at truncation and
             not at termination, with the incorrect and correct one-line
             targets.
Paraphrase:  Termination is reaching a terminal state of the MDP. It includes
             a time limit inherent to a finite-horizon task, which then needs
             the remaining time in the observation. Truncation is an external
             condition outside the MDP, such as a practical time limit on an
             infinite-horizon task. The last state there is not terminal. The
             done flag of Gym before 0.26 did not separate the two, so code
             that masks by done fails to bootstrap at truncation. The tutorial
             cites Pardo et al. (arXiv 1712.00378) for the termination
             definition.
Locators:    sections "Termination", "Truncation", "Importance in learning
             code", "Solution".
Quote:       "When an episode ends due to termination we don't bootstrap, when
             it ends due to truncation, we bootstrap."
             "# INCORRECT
             vf_target = rew + gamma * (1 - done) * vf_next_state"
             "vf_target = rew + gamma * (1 - terminated) * vf_next_state"
```

```text
URL:         https://gymnasium.farama.org/v1.4.0/api/utils/#gymnasium.utils.env_checker.check_env
Kind:        primary. Farama's API documentation.
Establishes: firsthand, that gymnasium.utils.env_checker.check_env exists under
             that name in 1.4.0, with signature check_env(env: Env, warn: bool |
             None = None, skip_render_check: bool = False, skip_close_check:
             bool = False) -> None. The warn argument is documented as "Ignored,
             previously silenced particular warnings".
Paraphrase:  check_env checks that observation_space and action_space are
             correct and calls reset(), step() and render() with a variety of
             values. Farama recommends calling it after constructing an
             environment and in continuous integration.
Locators:    Utility functions > Environment Checking > check_env.
Quote:       none needed
Own check:   with `uv run --with gymnasium==1.4.0`, `from
             gymnasium.utils.env_checker import check_env` imports and the
             signature matches the docs. check_env passed on two hand-built
             probe environments (Box(1,) float32 observation, Discrete(1)
             action), each with one warning: "Not able to test alternative render
             modes due to the environment not having a spec. Try instantiating
             the environment through `gymnasium.make`". Throwaway script, not
             for the page.
```

```text
URL:         https://gymnasium.farama.org/v1.4.0/gymnasium_release_notes/
Kind:        primary. Farama's release notes.
Establishes: firsthand, that v1.4.0 was released on 2026-10-05, and that in
             1.4.0 check_env and make's passive checker began verifying that
             reset and step return distinct observation and info objects each
             step, "preventing buffers being silently overwritten in
             replay/rollout buffers". The change found two reused info buffers in
             Humanoid and HumanoidStandup (PR #1683). The v1.0.0 notes say
             that rollout code often skips the extra forward pass for the true
             final observation, "assuming that environments only terminate, not
             truncate".
Paraphrase:  as above.
Locators:    "v1.4.0" > "New Features", fifth bullet; "v1.0.0 release notes",
             vector autoreset paragraph.
Quote:       "(this is often not done as an optimization assuming that
             environments only terminate, not truncate)"
```

```text
URL:         https://pypi.org/project/gymnasium/1.4.0/  and  https://pypi.org/project/torch/2.15.0/
             and https://download.pytorch.org/whl/cpu/torch/
Kind:        primary. The package indexes that serve the releases.
Establishes: firsthand, the versions current on 2026-12-03 and their Python
             floors.
Paraphrase:  PyPI's latest gymnasium is 1.4.0 (uploaded 2026-10-05,
             requires_python ">=3.10"). PyPI's latest torch is 2.15.0 (uploaded
             2026-10-28, requires_python ">=3.11"). The PyTorch CPU index lists
             torch-2.15.0+cpu wheels for Linux x86_64 and aarch64 and for
             Windows, cp311 to cp315 (cp314t and cp315t included), and
             torch-2.15.0 macOS arm64 wheels. The CPU index has no torch newer
             than 2.15.0. These are the pins dqn.py already prints
             (torch==2.15.0, gymnasium==1.4.0, requires-python ">=3.11", torch
             from https://download.pytorch.org/whl/cpu with explicit = true).
Locators:    PyPI JSON API "info.version", "info.requires_python" and release
             upload times; CPU index file listing for torch.
Quote:       none needed
```

```text
URL:         https://arxiv.org/abs/1712.00378
Kind:        primary. Pardo, Tavakoli, Levdik and Kormushev (Robot Intelligence
             Lab, Imperial College London), "Time Limits in Reinforcement
             Learning", ICML 2018 (PMLR 80). Read v4 (27 Jan 2022).
Establishes: firsthand, the most direct published measurement that treating
             time-limit truncations as terminations degrades value learning, and
             that it does so through replay. The experiment uses tabular
             Q-learning, not DQN. The deep experiments use PPO.
Paraphrase:  For a task without a natural time limit, ending the target at a
             timeout optimizes the time-limited return instead. Partial-episode
             bootstrapping (PEB) keeps bootstrapping at timeouts, so y = r only
             at environmental terminations and r + γv̂(s') otherwise, timeouts
             included. Section 3.4 reruns Zhang and Sutton's (2017) "Difficult
             Gridworld" (tabular Q-learning, −1 per step, γ = 1, T = 200, 10%
             ε-greedy, 30 seeds). Without PEB, performance drops quickly as the
             replay buffer grows. With PEB the buffer size has almost no effect.
             The authors argue that the timeout distribution changes with the
             agent's behavior, so stored transitions become obsolete when
             timeouts are treated as terminal. The Discussion grants that
             time-unaware agents "still often manage to perform relatively
             well", for example when timeouts are rare, as in Atari with
             5-minute limits.
Locators:    Section 3, opening paragraph and Equation 6 (p. 5); Section 3.4
             and Figure 7 (pp. 7-8); Figure 1 (p. 2, tabular Q-learning on the
             Two-Goal Gridworld); Section 4 Discussion (p. 8).
Quote:       "A common mistake, however, is to then consider the terminations
             due to such time limits as environmental ones."
             Figure 7 caption: "When timeout terminations are not properly
             considered, experience replay significantly hurts the performance,
             while by simply continuing to bootstrap whenever a timeout
             termination is encountered, the learning is much faster and varying
             the buffer size has almost no effect."
```

```text
URL:         https://arxiv.org/abs/1709.06560
Kind:        primary. Henderson, Islam, Bachman, Pineau, Precup and Meger
             (McGill University; Bachman at Microsoft Maluuba), "Deep
             Reinforcement Learning that Matters", AAAI 2018. Read v3
             (30 Jan 2019).
Establishes: firsthand, variance across seeds and across codebases for TRPO,
             PPO, DDPG and ACKTR on MuJoCo. It does not measure bugs and has no
             DQN experiment.
Paraphrase:  Ten TRPO runs on HalfCheetah-v1 with identical hyperparameters,
             split into two sets of five seeds, give learning curves that differ
             significantly. Implementations of the same algorithm from different
             codebases (OpenAI Baselines, rllab, rllab++, original TRPO code)
             reach very different returns under the same hyperparameters. The
             authors attribute this to "implementation differences which are
             often not reflected in publications", not to bugs.
Locators:    "Random Seeds and Trials" and Figure 5 (p. 5); "Codebases" (p. 5);
             Table 1 (p. 4); Figure 6 (p. 6).
Quote:       "We find that implementation differences which are often not
             reflected in publications can have dramatic impacts on
             performance."
```

```text
URL:         https://arxiv.org/abs/2005.12729
Kind:        primary. Engstrom, Ilyas, Santurkar, Tsipras, Janoos, Rudolph and
             Madry, "Implementation Matters in Deep Policy Gradients: A Case
             Study on PPO and TRPO", ICLR 2020. The abstract page states no
             affiliations. Read the abstract only, which is all the brief
             allows ("only as context").
Establishes: firsthand, that "code-level optimizations" found only in
             implementations account for most of PPO's reward gain over TRPO.
             These are deliberate implementation choices, not bugs, in policy
             methods.
Paraphrase:  as above.
Locators:    abstract.
Quote:       "Our results show that they (a) are responsible for most of PPO's
             gain in cumulative reward over TRPO, and (b) fundamentally change
             how RL methods function."
```

```text
URL:         https://arxiv.org/abs/2101.00135
Kind:        primary. Nikanjam, Morovati, Khomh and Ben Braiek (SWAT Lab.,
             Polytechnique Montréal), "Faults in Deep Reinforcement Learning
             Programs: A Taxonomy and A Detection Approach". Published in
             Automated Software Engineering, doi:10.1007/s10515-021-00313-x.
             Read arXiv v3.
Establishes: firsthand, a taxonomy of fault types reported on Stack Overflow
             and GitHub for DRL programs built on Gym, Dopamine, Keras-rl and
             Tensorforce, with counts per type. It does not estimate how often
             bugs occur in DRL code.
Paraphrase:  761 GitHub issues collected (151 Gym, 300 Tensorforce, 200
             Keras-rl, 110 Dopamine), filtered to 432 closed ones, plus 329
             Stack Overflow posts, for 761 artifacts analyzed. The DRL-specific
             branch of the taxonomy holds 27 faulty artifacts. "Missing terminal
             state" has 2 and "Wrong network update" (for example updating the
             wrong network, including the target network) has 5. The motivating
             example is a DQN CartPole post (SO #47750291) whose symptom was low
             reward and whose cause was missing exploration.
Locators:    Abstract (p. 1); Introduction, motivating example (pp. 2-3); data
             collection (p. 8); Fig. 4 taxonomy with counts (p. 12); "Type 2:
             Missing terminal state" and "Type 8: Wrong network update"
             (pp. 13-15).
Quote:       "Missing this state may lead to inefficient learning." (Type 2)
```

```text
URL:         https://docs.agilerl.com/en/stable/debugging_rl/index.html
             and https://docs.agilerl.com/en/stable/api/utils/probe_envs.html
Kind:        secondary. A third-party library's documentation that adapts
             Jones's probes ("Andy Jones provides a great blog post on debugging
             RL") to DQN and other algorithms. AgileRL is not a party to Jones's
             claims.
Establishes: that the ladder has been adapted to Q-learning with explicit
             correct Q tables. Its own wording also concedes that a failing probe
             can mean hyperparameters.
Paraphrase:  Five single-agent probes for DQN, in Jones's order:
             ConstantRewardEnv (Q = [[1.0]]), ObsDependentRewardEnv
             (Q = [[-1.0], [1.0]]), DiscountedRewardEnv (observation 0 then 1,
             reward 0 then 1, Q = [[0.99], [1.0]], so γ = 0.99 is assumed),
             FixedObsPolicyEnv (Q = [[-1.0, 1.0]]) and PolicyEnv
             (Q = [[1.0, -1.0], [-1.0, 1.0]]). Every probe sets terminated True
             on its final step and truncated False. The example DQN check uses
             lr 1e-2, a 1,000-transition buffer, 1,000 random-action steps, then
             1,000 learn steps (3,000 for DiscountedRewardEnv). The rendered
             source of check_q_learning_with_probe_env computes the network's
             outputs on the sample observations but contains no comparison with
             the Q table. I could not open the library source: the agilerl 3.0.0
             wheel on PyPI has no probe_envs module and the GitHub path returned
             404.
Locators:    debugging page, "Probe environments", "How to use Probe
             Environments" (Single-agent - Check Q-learning), "Single-agent Probe
             Environments" table; API page, class definitions and
             check_q_learning_with_probe_env.
Quote:       PolicyEnv row: "With Q-learning, the actor is doing both. Failure
             indicates a problem with the overall algorithm, batching, or even
             hyperparameters."
```

## Contradictions

1. **The sourced ladder is for actor-critic, not DQN.** Jones's probes 4 and 5
   diagnose "advantage calculations, my policy loss or my policy update" and
   stale batches for a value network. DQN has neither a policy loss nor
   advantages. Its policy is the argmax of Q, so probe 4 for DQN tests whether
   Q(s, a) depends on the action. The commission's four rungs match Jones's
   probes 1 to 4 read as Q values. That reading is an adaptation, with
   AgileRL's documentation the only published instance found.

2. **"Decisive" against hyperparameters.** Jones calls the probes decisive (more
   than an epsilon from the correct value means a bug). AgileRL's documentation
   says a failure on its last probe can come from "the overall algorithm,
   batching, or even hyperparameters". Jones himself says tests should be
   "overwhelmingly likely to pass or fail" and suggests a "massive batch size".
   A probe gives a pass/fail check only once the step count and learning rate
   make a correct learner pass reliably, and nobody publishes those settings for
   dqn.py. This bears on the commission's claim that probes turn "looks like a
   bad hyperparameter" into pass/fail.

3. **Probe order and probe design can themselves be wrong.** Jones's published
   list carried an unlearnable discounting probe (same observation at both
   steps) from 2021-01-01 until 2021-01-22. The fix reordered the list so the
   discounting probe follows the observation-dependent probe. This supports the
   commission's order. It also shows that a probe needs a hand-checkable correct
   answer that a function of the observation can actually represent.

4. **Several commission candidate bugs fall outside what the sourced probes
   exercise.** This is my reasoning from the update rule and is not in any
   source. The writer should test it by running.
   - Target read from θ instead of θ⁻. Probes 1, 2, 4 and 5 are one step long,
     so every target is y = r and no target network is read. On the two-step
     probe, a target from θ has the same fixed point (Q(obs 0) = γ). The ladder
     may pass this bug. The earlier lesson's CartPole runs suggest the bug shows
     in the size of the value estimates, not in the return.
   - Truncation handled as termination, or the reverse. None of Jones's or
     AgileRL's probes truncates (AgileRL sets truncated False throughout).
     Pardo et al. show the effect only appears where timeouts occur, and say it
     can be mild when they are rare.
   - Dropped terminal mask. Every one-step probe ends in termination, so this
     bug should already fail rung 1. With the mask dropped and the post-terminal
     observation equal to the start observation (zero), the rung-1 target is
     1 + γ max Q, whose fixed point is 1/(1 − γ) = 100 at γ = 0.99, not 1.
     Jones labels a rung-1 failure "the value loss calculation or the
     optimizer". His diagnostic labels need re-deriving for each DQN bug.

5. **OpenAI's "six of ten" is not documented as an RL sample.** The post says
   "ten popular reinforcement learning algorithm reimplementations", but two of
   its three linked examples are not RL code. One is ibab/tensorflow-wavenet
   issue #29 (a causal dilated convolution missing transposes, found with a toy
   input). The other is trigeorgis/mdm issue #6 (a face-landmark evaluation
   that overstated AUC). Only devsisters/DQN-tensorflow #16 is RL. The ten are
   not listed. The figure supports "OpenAI found subtle bugs in six of ten
   reimplementations it looked at", not a rate for RL code.

6. **Henderson et al. and Engstrom et al. do not measure bugs.** Henderson
   measured seed variance and codebase differences in TRPO, PPO, DDPG and ACKTR,
   and attributes them to unreported implementation details. Engstrom measured
   deliberate code-level optimizations in PPO and TRPO. Neither includes DQN.
   Neither supports "implementation bugs in DQN-family code are common".

7. **Nikanjam et al. classify faults and do not count how often they occur.** The
   DRL-specific branch holds 27 artifacts out of 761 examined, with 2 for
   missing terminal states. That sample cannot support "common". It does
   document that terminal-state and target-network faults occur in DQN-style
   programs, and that their symptom is poor reward.

8. **Truncation errors can be silent because they are often mild.** Pardo et
   al.'s Discussion says time-unaware agents "still often manage to perform
   relatively well". This supports "silently" but argues against any claim that
   the truncation bug always shows clearly. Their replay evidence is tabular
   Q-learning, not DQN.

9. **"Terminal" in Mnih et al. is the training loop's episode end.** Algorithm 1
   applies y_j = r_j when "episode terminates at step j+1", and the Methods mark
   a lost life as the end of an episode during training. The paper assumes every
   sequence terminates and has no truncation concept. The main-text loss on
   p. 529 omits the terminal case entirely. The terminated/truncated split is
   Gymnasium's (v0.26 onward), not the paper's.

10. **The commission says "usually".** "A DQN bug usually shows up as an agent
    that learns slowly or not at all" rests on testimony: Jones ("Most often, it
    turns out they've got a bug"), Irpan, Karpathy, OpenAI ("Fix bugs, then
    hyperparameters") and Rahtz. No source measures how often. Irpan's sentence
    supports the weaker, checkable form: from a failing run alone you cannot tell
    a bug from bad hyperparameters or bad luck.

11. **Karpathy's role.** Jones's post calls the 2017 commenter "the head of
    Tesla AI". Irpan says the comment came "back when he was at OpenAI". The
    comment states no role. Do not carry Jones's label onto the 2017 comment.

## Numbers

```text
Figure: Probe environments learn in "a second or two" with a correct implementation
Owner:  Jones, "Use probe environments." (andyljones.com, 2021/01/01)
Scope:  his own implementation and hardware, unmeasured; a claim, not a benchmark

Figure: discounting probe wrong for 21 days (2021-01-01 17:13 UTC to 2021-01-22 19:41 UTC)
Owner:  andyljones/andyljones.github.io commits ec956c9 and de603d7
Scope:  the live post's probe list; git author dates of the auto-generated site commits

Figure: 6 of 10 "popular reinforcement learning algorithm reimplementations" had subtle bugs
Owner:  OpenAI, "OpenAI Baselines: DQN", May 24, 2017, "Best practices"
Scope:  an unlisted sample; two of three linked examples are not RL code

Figure: DQN identity test passes at more than 900 rewards in 1,000 greedy steps after 10,000 training steps
Owner:  openai/baselines commit ea55240 (2018-05-21), baselines/deepq/test_identity.py
Scope:  IdentityEnv(10), reward 1 for matching the observation

Figure: NAF reimplementation took 6 weeks against a 2-3 week estimate; after bug fixes 7 of 10 seeds worked on Pendulum
Owner:  Irpan, "Deep Reinforcement Learning Doesn't Work Yet", 2018-02-14
Scope:  one practitioner, one algorithm, 10 seeds, same hyperparameters

Figure: about 6 weeks to get a from-scratch policy-gradient implementation working 50% of the time
Owner:  karpathy, Hacker News item 13519044, 2017-01-30
Scope:  one practitioner's testimony, "on a bunch of RL problems"

Figure: reward normalization bug took "a couple of months" to find; project took about 8 months against a 3-month estimate
Owner:  Rahtz, "Lessons Learned Reproducing a Deep Reinforcement Learning Paper", Apr 6, 2018
Scope:  one project (learning from human preferences)

Figure: two sets of 5 TRPO seeds on HalfCheetah-v1, same hyperparameters: t = −9.0916, p = 0.0016
Owner:  Henderson et al. 2018, Figure 5 caption (p. 5)
Scope:  2-sample t-test across the whole training distribution, 2M timesteps

Figure: DDPG on HalfCheetah-v1, (64, 64) policy, final return by codebase: 4198 ± 606 (Plappert et al. 2017, OpenAI Baselines), 2771 ± 535 (Gu et al. 2016), 1573 ± 385 (Duan et al. 2016)
Owner:  Henderson et al. 2018, Table 1 (p. 4)
Scope:  mean ± standard error over 5 trials, last 100 trajectories after 2M samples

Figure: 761 artifacts analyzed (329 Stack Overflow posts + 432 closed GitHub issues); 27 DRL-specific faulty artifacts; 2 "missing terminal state"; 5 "wrong network update"; 4 "wrong calculation of gradients"; 3 "missing reset/close environment"
Owner:  Nikanjam et al., arXiv 2101.00135v3, pp. 8 and 12 (Fig. 4)
Scope:  Gym, Dopamine, Keras-rl, Tensorforce artifacts, as collected by the authors

Figure: Difficult Gridworld, tabular Q-learning, γ = 1, T = 200, −1 per step, 10% ε-greedy, 30 seeds (0-29); buffer sizes 40, 60, 100, 1M; returns plotted from about −200 to −100 over 2 × 10^6 steps
Owner:  Pardo et al. 2018, Section 3.4 and Figure 7 (pp. 7-8)
Scope:  plot only; no table of values in the paper

Figure: AgileRL DQN probe Q tables: constant [[1.0]]; obs-dependent [[-1.0], [1.0]]; discounted [[0.99], [1.0]]; fixed-obs policy [[-1.0, 1.0]]; obs-dependent policy [[1.0, -1.0], [-1.0, 1.0]]
Owner:  AgileRL documentation, probe_envs API page
Scope:  γ = 0.99 implied by the discounted table; rows are observations, columns actions

Figure: torch 2.15.0, latest on PyPI (uploaded 2026-10-28) and on https://download.pytorch.org/whl/cpu (2.15.0+cpu); requires Python >= 3.11
Owner:  PyPI torch JSON; PyTorch CPU index listing
Scope:  checked 2026-12-03

Figure: gymnasium 1.4.0, latest on PyPI (released 2026-10-05); requires Python >= 3.10
Owner:  PyPI gymnasium JSON; Gymnasium release notes v1.4.0
Scope:  checked 2026-12-03

Figure: DQN discount factor γ = 0.99 "throughout"
Owner:  Mnih et al. 2015, Methods (PDF p. 6)
Scope:  all 49 Atari games
```

## Limits

- No source measures how often DQN-family implementations contain bugs, or how
  often a bug is mistaken for a hyperparameter problem. The commission's
  "usually" rests on practitioner testimony and OpenAI's unlisted sample.
- No primary source adapts the probe ladder to DQN. Jones wrote it for actor-critic.
  The DQN Q tables come only from AgileRL's documentation (secondary), and I
  could not open its library source to check what its checker asserts.
- No source offers a probe for truncation handling or for reading the target
  from θ instead of θ⁻. Whether the ladder catches those two commission
  candidates is untested (Contradictions 4).
- No source earlier than Jones (first committed 2021-01-01) uses the name "probe
  environments" or a ladder that localizes by elimination. Earlier known-answer
  tests found: Schulman's December 2016 slide and OpenAI Baselines' May 2018
  identity test. I could not reach the RL Discord wiki Jones links
  (403 to this session) or the Wayback Machine (connection reset). Jones's own
  repository history covers his post's dates.
- Pardo et al.'s replay evidence for the truncation bug uses tabular Q-learning,
  and their deep-network evidence uses PPO. No DQN measurement of that bug was
  found.
- Henderson et al. and Engstrom et al. measured implementation differences in
  policy-gradient and actor-critic methods only. Neither measured bugs, and
  neither includes DQN.
- The Nature full text is gated on nature.com. Algorithm 1 sits on the
  unnumbered online Methods pages, so the locator is a section and box name plus
  the page of the DeepMind-hosted PDF, not a printed page number.
- The devsisters issue was read only through a fetch summary, because this
  session's GitHub policy refused a direct download. Quote no more than the
  excerpts recorded.
- Karpathy's role at the time of his 2017 comment comes only from Irpan.

## Source assets

```text
Asset: Algorithm 1 box "deep Q-learning with experience replay", Methods, PDF page 7
       of the DeepMind-hosted copy of Mnih et al. 2015 (right column)
Shows: the two-case target, y_j = r_j when the episode terminates at step j+1,
       beside the line that stores transitions and the C-step target reset
Crop:  keep the box title and the "Set y_j" two-case brace with its
       "if episode terminates at step j+1" condition; the reference list and
       left-column text must be omitted
```

```text
Asset: Figure 7, Pardo et al. 2018 (p. 8): two panels, "replay without PEB" and
       "replay with PEB", returns for buffer sizes 40, 60, 100 and 1M
Shows: tabular Q-learning with replay degrades as the buffer grows when
       timeouts are treated as terminal, and barely depends on buffer size when
       it bootstraps at timeouts
Crop:  keep both panels, their legend and axes, and the caption's γ = 1 and
       T = 200; the figure is about tabular Q-learning, so a caption must not
       call it DQN
```

```text
Asset: Figure 1, Pardo et al. 2018 (p. 2): value heat maps and policies on the
       Two-Goal Gridworld for standard, time-aware and partial-episode
       bootstrapping agents
Shows: how treating a timeout as terminal changes learned values and the chosen
       goal
Crop:  keep panels (b) and (d) with their labels if only the truncation contrast
       is used; (c) belongs to time-awareness, which this lesson does not teach
```

```text
Asset: Fig. 4, Nikanjam et al. (p. 12): taxonomy tree of DRL faults with counts
Shows: where terminal-state and network-update faults sit among reported DRL faults,
       with their small counts
Crop:  keep the "DRL-specific faults (27)" branch with its counts; omit the
       grey DNN-specific and generic branches
```

```text
Asset: Irpan 2018, the Pendulum plot of 10 runs (same hyperparameters, different
       seeds), in "Even Ignoring Generalization Issues..."
Shows: 3 of 10 correct-code runs fail, so a failing curve alone does not show a bug
Crop:  keep all 10 curves and the axes; this edges toward the next lesson's
       seed-reporting topic, so use it only if the page needs a published
       example
```

```text
Asset: OpenAI Baselines DQN post, the Seaquest grayscale image showing the fish
       missing after preprocessing ("See the world as your agent does")
Shows: a real DQN bug that appeared only as poor performance
Crop:  keep the before/after frames; the bug is in observation preprocessing,
       not value learning, so it is off the lesson's main idea
```

Jones's post (probe list): None found. The evidence is text, so typeset the list
or a table rather than capture it.

Jones's site repository (probe correction): None found. The diff is text, so show
it as a two-row comparison if used.

Gymnasium step docs and time-limits tutorial: None found. The two target lines
are code, so typeset them.

Schulman slides, OpenAI identity test, Henderson et al., Engstrom et al., Karpathy
comment, Rahtz post, AgileRL docs, PyPI and CPU index: None found that carries the
lesson's argument. Henderson Fig. 5 (seed split) belongs to the seed-reporting
lesson.

## Discarded

```text
https://pypi.org/project/probing-environments/: a derivative library for actor-critic agents only (0.4.0 to 0.5.1, 2023-2026); adds nothing to Jones on origin or DQN
https://github.com/andyljones/reinforcement-learning-discord-wiki/wiki: refused (403) by this session's GitHub policy; not read, so not usable for earlier sources
https://web.archive.org/ (captures of andyljones.com/posts/rl-debugging.html): connection reset twice through the proxy; replaced by Jones's own site repository history
https://github.com/ibab/tensorflow-wavenet/issues/29: read through a fetch summary to check OpenAI's example; a WaveNet convolution bug, not RL; recorded only in Contradictions 5
https://github.com/trigeorgis/mdm/issues/6: read through a fetch summary to check OpenAI's example; a face-landmark evaluation bug, not RL; recorded only in Contradictions 5
https://www.nature.com/articles/nature14236 (HTML full text): gated behind a subscription; the same article was read from the DeepMind-hosted PDF and the Nature URL is kept as the citation
https://link.springer.com/article/10.1007/s10515-021-00313-x: returned only a cookie stub; volume and article number not confirmed, so the record gives the DOI and reads arXiv v3
https://gymnasium.farama.org/main/api/env/: development docs, which differ slightly from the v1.4.0 release docs; the versioned v1.4.0 pages are cited instead
```
