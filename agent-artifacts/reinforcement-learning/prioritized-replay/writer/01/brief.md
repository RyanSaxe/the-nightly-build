# writer brief: reinforcement-learning/prioritized-replay (01)

Inputs:
- `agent-artifacts/reinforcement-learning/prioritized-replay/editorial-direction.md` — series prompt and governing layers
- `agent-artifacts/reinforcement-learning/prioritized-replay/commission.md` — topic, idea, case, and decisions after research
- `agent-artifacts/reinforcement-learning/prioritized-replay/writing-coach/01/voice-guide.md` — the pinned series voice
- `agent-artifacts/reinforcement-learning/prioritized-replay/researcher/01/evidence.md` — the evidence record
- `library/reinforcement-learning/prioritized-replay.html` — the initialized article to edit
- `.nb-context/` — template contract and furniture catalogs
- Published lessons you may link or import code from: `/home/user/the-nightly-build/.nb-work/library/library/reinforcement-learning/` (dqn-replay-and-target-networks, double-q-learning, multi-step-dqn-targets, probe-environments-for-dqn, reporting-results-across-seeds, off-policy-importance-sampling)
Output: `agent-artifacts/reinforcement-learning/prioritized-replay/writer/01/draft-handoff.md`
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-replay/library/reinforcement-learning/prioritized-replay.html --series reinforcement-learning --repo /home/user/the-nightly-build

All relative paths are under `/home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-replay/`. Run `nb` as `/home/user/the-nightly-build/nb`.

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

Run environment: Python code runs with `uv run file.py` (inline script metadata). Keep your scripts in `agent-artifacts/reinforcement-learning/prioritized-replay/writer/01/code/`. For rendered checks, `nb preview` then capture with Playwright using the preinstalled Chromium (Node `require('playwright')` works; Python playwright needs `executablePath='/opt/pw-browsers/chromium'`). Do not run `playwright install`.

Recent shapes to break (from the last three lessons):
- Every "Why this matters" band opened by stating the previous lesson's mechanism ("DQN's target reads...", "A DQN that learns slowly...", "A claim that one design beats another...") and ended with a number or a "You will..." preview. Open from this lesson's own problem (an informative transition that uniform replay almost never samples) and end differently.
- The phrasing "This is the X, called Y" recurs across lessons; avoid it.
- Headlines were number-laden findings on a named environment; section headings were clause-length declaratives, many with a number. Build headings differently from each other.
