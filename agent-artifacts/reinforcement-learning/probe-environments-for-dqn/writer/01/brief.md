# writer brief: reinforcement-learning/probe-environments-for-dqn (01)

Inputs:
- editorial-direction.md: the generated direction for this article
- commission.md: the topic, the one idea, the case, and the decisions after research
- writing-coach/01/voice-guide.md: the series' pinned voice guide
- researcher/01/evidence.md: the claim set; runs you print are evidence too
Output: agent-artifacts/reinforcement-learning/probe-environments-for-dqn/writer/01/draft-handoff.md
Article: library/reinforcement-learning/probe-environments-for-dqn.html
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/probe-environments-for-dqn/library/reinforcement-learning/probe-environments-for-dqn.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me.

The earlier lessons' code is reachable with
`/home/user/the-nightly-build/nb history --show reinforcement-learning/dqn-replay-and-target-networks`
(dqn.py) and `.../multi-step-dqn-targets` (chains.py); also read
`.../termination-and-truncation` and `.../finding-optimal-policies` for what the
course has taught. Use them for the code and the course's notation only.

Run code in a scratch directory outside the workspace's library folder, with
`uv run`. torch's CPU index and PyPI are reachable; the machine has 4 CPU cores.
Recent-pattern notes are in commission.md. Charts of the lesson's own runs are
inline SVG. Look at every visual rendered (nb preview plus Playwright; phone and
desktop width, light and dark) before handoff.
