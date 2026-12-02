# researcher brief: reinforcement-learning/multi-step-dqn-targets (01)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/multi-step-dqn-targets/agent-artifacts/reinforcement-learning/multi-step-dqn-targets/editorial-direction.md — the layered direction (series prompt included)
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/multi-step-dqn-targets/agent-artifacts/reinforcement-learning/multi-step-dqn-targets/commission.md — topic, one idea, case, required primaries
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/multi-step-dqn-targets/agent-artifacts/reinforcement-learning/multi-step-dqn-targets/writing-coach/01/voice-guide.md — the pinned voice guide (for register only)
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/multi-step-dqn-targets/agent-artifacts/reinforcement-learning/multi-step-dqn-targets/researcher/01/evidence.md

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me.

Ask only what the page will use. Needed: the n-step return and n-step SARSA /
off-policy n-step updates as printed in Sutton and Barto 2nd ed. ch. 7 (equation
numbers, pages), including the importance ratio product and the tree-backup
alternative; Rainbow's multi-step target/loss as printed and what the paper says
about it being uncorrected, plus its ablation line for multi-step (one sentence
for a pointer only); any primary that measures how n interacts with replay age or
behavior policy in DQN (Hernandez-Garcia and Sutton 2019; Fedus et al. 2020),
with exact locators and figures; Retrace's one-line definition for a pointer.
Confirm a minimal Gymnasium custom env plus PyTorch CPU via uv inline metadata
still runs (work in /tmp/claude-0/rl-researcher-msd/). Read the previous lessons
with /home/user/the-nightly-build/nb history --show reinforcement-learning/<slug>
for dqn-replay-and-target-networks, double-q-learning and n-step-returns, and
record which listings this lesson can import, their file names and the functions
they expose. Record in evidence.md any pilot you run so the writer can reuse it.
