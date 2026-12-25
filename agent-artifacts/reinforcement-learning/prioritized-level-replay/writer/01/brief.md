# writer brief: reinforcement-learning/prioritized-level-replay (01)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/editorial-direction.md: the generated editorial direction
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/commission.md: topic, idea, case, and the decisions after research (read the last section closely)
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/writing-coach/01/voice-guide.md: the series' pinned voice guide
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/researcher/01/evidence.md: the evidence record
- Earlier lessons, only those this one links or reuses code from, at /home/user/the-nightly-build/.nb-work/library/library/reinforcement-learning/<slug>.html
  (held-out-levels for LevelGrid; training-an-off-the-shelf-agent and the PPO/GAE lessons for
  the agent setup and pinned versions). Read them for what they taught and their code, not their form.
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/writer/01/draft-handoff.md, and the article at
  /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/library/reinforcement-learning/prioritized-level-replay.html
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/library/reinforcement-learning/prioritized-level-replay.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me.

Run environment: Linux container, CPU only; uv is installed; Chromium and Playwright are
installed for the visual check (require('playwright') or python playwright, launch() with no
options). Put scratch runs under /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/writer/01/scratch/. Run every printed listing exactly as
printed with uv run. Keep experiments to a few minutes each.

Recent patterns to break (from the commission, plus): the last five lessons opened their
"Why this matters" card with a concrete agent behaviour stated as a fact, then "So ...". The
last several closers ended on a rule-of-thumb sentence about what to measure. Recent section
headings are mostly full sentences carrying a measured number; build at least half of yours
differently.

Fill nb-meta harness "Claude Code" and the writer model as your runtime reports it.
