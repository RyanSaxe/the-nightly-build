# researcher brief: reinforcement-learning/double-q-learning (01)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/double-q-learning/agent-artifacts/reinforcement-learning/double-q-learning/editorial-direction.md — the layered direction (series prompt included)
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/double-q-learning/agent-artifacts/reinforcement-learning/double-q-learning/commission.md — topic, one idea, case, required primaries
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/double-q-learning/agent-artifacts/reinforcement-learning/double-q-learning/writing-coach/01/voice-guide.md — the pinned voice guide (for register only)
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/double-q-learning/agent-artifacts/reinforcement-learning/double-q-learning/researcher/01/evidence.md

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me.

Ask only what the page will use. Needed: van Hasselt 2010's statement of the
single-estimator bias and the double estimator's (possibly negative) bias, with
the theorem/lemma number and the update rule as printed; van Hasselt, Guez and
Silver 2016's Double DQN target equation and their overestimation finding with
locators; Sutton and Barto 2nd ed. section 6.7 Example 6.7's exact setup
(actions, reward distribution, epsilon, step size, what the figure plots) with
page numbers; the original source for E[max] >= max E if a primary owns it.
Confirm current Gymnasium CartPole-v1 behaviour and the PyTorch CPU index header
still work with uv (run it in /tmp/claude-0/rl-researcher/). Read the previous
lesson with: /home/user/the-nightly-build/nb history --show reinforcement-learning/dqn-replay-and-target-networks
to record which of its listings this lesson can import and their file names.
