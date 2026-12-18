# writer brief: reinforcement-learning/soft-actor-critic (01)

Inputs:
- agent-artifacts/reinforcement-learning/soft-actor-critic/commission.md — read "Decisions after research"; they refine the one idea above them
- agent-artifacts/reinforcement-learning/soft-actor-critic/editorial-direction.md
- agent-artifacts/reinforcement-learning/soft-actor-critic/writing-coach/01/voice-guide.md — the series' pinned voice
- agent-artifacts/reinforcement-learning/soft-actor-critic/researcher/01/evidence.md — the cited claim set
- library/reinforcement-learning/soft-actor-critic.html — the initialized article
- Earlier lessons you may read for what the course taught and what code it printed (use `/home/user/the-nightly-build/nb history --show reinforcement-learning/<slug>`): maximum-entropy-rl, gaussian-policies, dqn-replay-and-target-networks, double-q-learning, one-step-actor-critic, reporting-results-across-seeds
Output: agent-artifacts/reinforcement-learning/soft-actor-critic/writer/01/draft-handoff.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/soft-actor-critic/library/reinforcement-learning/soft-actor-critic.html --series reinforcement-learning --repo /home/user/the-nightly-build

(All paths relative to /home/user/the-nightly-build/.nb-work/reinforcement-learning/soft-actor-critic/.)

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me.

Run environment: a 4-vCPU cloud container, no GPU (the researcher measured
18.4 s for 2,000 SB3 SAC steps here). Scale experiments so each finishes in a
few minutes here, and say on the page that runs were timed on this machine
only if you give a time. Every listing must run exactly as printed with
`uv run`; keep the scripts you ran (and any seed/cell/removal checks) under
agent-artifacts/reinforcement-learning/soft-actor-critic/writer/01/ and list
the checks in the handoff so the editor can rerun them. Draw charts of the
lesson's own runs as inline SVG.

Recent shapes to break are in the commission's recent-pattern notes.
