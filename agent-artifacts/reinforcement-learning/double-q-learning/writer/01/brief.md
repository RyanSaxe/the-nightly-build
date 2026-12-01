# writer brief: reinforcement-learning/double-q-learning (01)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/double-q-learning/agent-artifacts/reinforcement-learning/double-q-learning/editorial-direction.md — the layered direction (series prompt included)
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/double-q-learning/agent-artifacts/reinforcement-learning/double-q-learning/commission.md — topic, one idea, case, scope, decisions after research (these govern)
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/double-q-learning/agent-artifacts/reinforcement-learning/double-q-learning/writing-coach/01/voice-guide.md — the series' pinned voice guide
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/double-q-learning/agent-artifacts/reinforcement-learning/double-q-learning/researcher/01/evidence.md — the evidence record
- The researcher's pilot scripts and output, if still present: /tmp/claude-0/rl-researcher/ (pilot_double.py)
- Earlier lessons you link or reuse, read with
  `/home/user/the-nightly-build/nb history --show reinforcement-learning/<slug>`:
  dqn-replay-and-target-networks, sarsa-and-q-learning, epsilon-greedy-exploration
Article: /home/user/the-nightly-build/.nb-work/reinforcement-learning/double-q-learning/library/reinforcement-learning/double-q-learning.html
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/double-q-learning/agent-artifacts/reinforcement-learning/double-q-learning/writer/01/draft-handoff.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/double-q-learning/library/reinforcement-learning/double-q-learning.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me.

Recent record to break (last six lessons): headlines put a network, a cell or a
method in subject position with one numeric comparison; deks open "Stripped of",
"Changed one at a time on", "On <env>, ..."; headings are mostly full-sentence
numeric claims, plus "<X>, derived from <Y>"; recurring phrases "across seeds" as a
closer, "the same-design split", headings beginning "Without ...", threshold
headings like "past 1,000". Do not reuse those molds.

Run environment: laptop-CPU budget per experiment of a few minutes; no GPU. Run
code in a scratch directory under /tmp/claude-0/rl-writer/ and print the final
listings in full on the page. Export UV_SYSTEM_CERTS=1 and unset UV_NATIVE_TLS
before running nb. Render with nb preview and capture with Playwright (Chromium
is pre-installed; require('playwright') works) at phone and desktop width, light
and dark, before handing off. Do not commit or push.
