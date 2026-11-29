# writer brief: reinforcement-learning/one-change-at-a-time (01)

Inputs:
- .nb-work/reinforcement-learning/one-change-at-a-time/agent-artifacts/reinforcement-learning/one-change-at-a-time/editorial-direction.md: standing direction
- .nb-work/reinforcement-learning/one-change-at-a-time/agent-artifacts/reinforcement-learning/one-change-at-a-time/commission.md: topic, revised one idea, case, boundaries, pattern notes
- .nb-work/reinforcement-learning/one-change-at-a-time/agent-artifacts/reinforcement-learning/one-change-at-a-time/writing-coach/01/voice-guide.md: pinned voice guide
- .nb-work/reinforcement-learning/one-change-at-a-time/agent-artifacts/reinforcement-learning/one-change-at-a-time/researcher/01/evidence.md: evidence record
- .nb-work/reinforcement-learning/one-change-at-a-time/.nb-context/: template contract and furniture catalogs
- The published lessons under .nb-work/library/library/reinforcement-learning/
  (read with `./nb history --show reinforcement-learning/<slug>`), as the series
  prompt directs, for what the course taught and which code can be reused
Output: .nb-work/reinforcement-learning/one-change-at-a-time/library/reinforcement-learning/one-change-at-a-time.html, with
  .nb-work/reinforcement-learning/one-change-at-a-time/agent-artifacts/reinforcement-learning/one-change-at-a-time/writer/01/draft-handoff.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/one-change-at-a-time/library/reinforcement-learning/one-change-at-a-time.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me.

The one idea was revised after research. Use the commission's wording, not
the researcher's first-pass description of it.

Run environment: Python scripts run with `uv run file.py`. Keep experiment
scripts and throwaway checks in
/tmp/claude-0/-home-user-the-nightly-build/a4d0b6a1-bef6-576a-a8cc-9d1fa0a535c5/scratchpad/rl-runs/
and only the page in the workspace. For rendered checks use `./nb preview` and
Playwright from `uv run --group figure-capture python` with
chromium.launch(executable_path='/opt/pw-browsers/chromium'). Do not run
scripts/install-figure-capture.sh or `playwright install`.

Recent shapes to break, beyond the commission's notes: the last four lessons
open "Why this matters" by naming the previous lesson's environment and the
fault it showed; their takeaways close on a one-sentence restatement of the
headline result. Their first body section is a single worked case at one state
or cell. Choose a different opening move and a different close.
