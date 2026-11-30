# researcher brief: reinforcement-learning/dqn-replay-and-target-networks (01)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/dqn-replay-and-target-networks/agent-artifacts/reinforcement-learning/dqn-replay-and-target-networks/editorial-direction.md — the layered direction for this lesson
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/dqn-replay-and-target-networks/agent-artifacts/reinforcement-learning/dqn-replay-and-target-networks/commission.md — topic, one idea, case, sources, scope

Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/dqn-replay-and-target-networks/agent-artifacts/reinforcement-learning/dqn-replay-and-target-networks/researcher/01/evidence.md

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me.

The lesson cites little; ask only what the page will use: exact locators in the
DQN papers for the loss, Algorithm 1, replay capacity and minibatch sampling, the
target-network update period and the paper's stated reason for each part; Lin
1992's definition of replay; Sutton and Barto's section numbers for semi-gradient
Q-learning and the deadly triad; current Gymnasium CartPole-v1 termination,
truncation and reward facts; and whether `torch` and `gymnasium` install today
through uv inline script metadata on CPU (check the current versions on PyPI and
run a five-line smoke test). Record anything that contradicts the commission's
claim that replay makes training more off-policy.
