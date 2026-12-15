# writer brief: reinforcement-learning/gaussian-policies (01)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/gaussian-policies/agent-artifacts/reinforcement-learning/gaussian-policies/editorial-direction.md — the standing directions (incl. the series prompt's per-lesson rules)
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/gaussian-policies/agent-artifacts/reinforcement-learning/gaussian-policies/commission.md — topic, one idea, case, decisions and recent-pattern notes
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/gaussian-policies/agent-artifacts/reinforcement-learning/gaussian-policies/writing-coach/01/voice-guide.md — the series' pinned voice guide
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/gaussian-policies/agent-artifacts/reinforcement-learning/gaussian-policies/researcher/01/evidence.md — the claims and sources available to you
- Article: /home/user/the-nightly-build/.nb-work/reinforcement-learning/gaussian-policies/library/reinforcement-learning/gaussian-policies.html
- Contract and furniture catalogs: /home/user/the-nightly-build/.nb-work/reinforcement-learning/gaussian-policies/.nb-context/
- Earlier lessons to link or import from: listed at the end of commission.md
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/gaussian-policies/agent-artifacts/reinforcement-learning/gaussian-policies/writer/01/draft-handoff.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/gaussian-policies/library/reinforcement-learning/gaussian-policies.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive for
background. Where something you need is missing, ask me.

Recent shapes to break are in commission.md's recent-pattern notes; the last four
lessons ran on CartPole and the last three opened their Why-this-matters bookend with a
statement about what a library or PPO does. Write and run every listing with
`uv run file.py` (inline script metadata); keep scripts under /home/user/the-nightly-build/.nb-work/reinforcement-learning/gaussian-policies/code/ or another
folder in the workspace, not inside library/. Pin gymnasium 1.4.0 as the evidence does.
Do the seed, cell and removal checks the series prompt requires and list them in the
handoff. For rendered checks, `nb preview` builds the site; launch Playwright's
Chromium with executable_path='/opt/pw-browsers/chromium' (the repo's pinned browser
build is not installed). Fill nb-meta harness "Claude Code" and the writer model from
your own identity.
