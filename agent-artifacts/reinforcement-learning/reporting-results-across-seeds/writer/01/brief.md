# writer brief: reinforcement-learning/reporting-results-across-seeds (01)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/reporting-results-across-seeds/agent-artifacts/reinforcement-learning/reporting-results-across-seeds/editorial-direction.md — standing directions, including the series prompt and lesson template identity
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/reporting-results-across-seeds/agent-artifacts/reinforcement-learning/reporting-results-across-seeds/commission.md — topic, idea, case, boundaries, decisions after research, and recent patterns to avoid
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/reporting-results-across-seeds/agent-artifacts/reinforcement-learning/reporting-results-across-seeds/writing-coach/01/voice-guide.md — the series' pinned voice guide
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/reporting-results-across-seeds/agent-artifacts/reinforcement-learning/reporting-results-across-seeds/researcher/01/evidence.md — the evidence record
- Article: /home/user/the-nightly-build/.nb-work/reinforcement-learning/reporting-results-across-seeds/library/reinforcement-learning/reporting-results-across-seeds.html
- Context: /home/user/the-nightly-build/.nb-work/reinforcement-learning/reporting-results-across-seeds/.nb-context/ (template contract, furniture catalogs, runtime assets)
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/reporting-results-across-seeds/agent-artifacts/reinforcement-learning/reporting-results-across-seeds/writer/01/draft-handoff.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/reporting-results-across-seeds/library/reinforcement-learning/reporting-results-across-seeds.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

Exception to the no-touring rule, required by the series prompt: read the published lessons this one builds on and reuses code from, with `/home/user/the-nightly-build/nb history --show reinforcement-learning/<slug>` (or the HTML under /home/user/the-nightly-build/.nb-work/library/library/reinforcement-learning/): one-change-at-a-time, multi-step-dqn-targets, dqn-replay-and-target-networks, probe-environments-for-dqn. Reuse their printed files by linking those lessons; print in full any new file a listing needs.

Run every listing exactly as printed with `uv run` (keep scratch runs under /tmp/claude-0/-home-user-the-nightly-build/c8e8c725-8542-5842-b5b9-b59b91f58c65/scratchpad/rl/). Each experiment must finish in a few minutes on CPU; if the course's DQN is too slow for the many runs the coverage check needs, pick a cheaper learner/environment from earlier lessons and say why in the handoff. Do the seed/cell/removal checks the series prompt lists and record them in the handoff. Fill nb-meta harness "Claude Code" and your model. Look at every inline SVG rendered with `nb preview` + Playwright (Chromium is preinstalled; require('playwright') works) at phone and desktop width, light and dark. Then `nb stamp` and the proof until BLOCK: 0. Do not commit or push.
