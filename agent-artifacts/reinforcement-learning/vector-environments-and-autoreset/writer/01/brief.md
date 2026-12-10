# writer brief: reinforcement-learning/vector-environments-and-autoreset (01)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/vector-environments-and-autoreset/agent-artifacts/reinforcement-learning/vector-environments-and-autoreset/editorial-direction.md — standing directions, including the series prompt
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/vector-environments-and-autoreset/agent-artifacts/reinforcement-learning/vector-environments-and-autoreset/commission.md — topic, one idea, boundaries, recent-pattern notes, decisions log
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/vector-environments-and-autoreset/agent-artifacts/reinforcement-learning/vector-environments-and-autoreset/writing-coach/01/voice-guide.md — the pinned series voice
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/vector-environments-and-autoreset/agent-artifacts/reinforcement-learning/vector-environments-and-autoreset/researcher/01/evidence.md — the claim set, with runnable checks in researcher/01/checks/
  (an "Addendum: pointers" section may land while you draft; read it before finishing)
- Published lessons to link and reuse code from: reinforcement-learning/one-step-actor-critic
  (hallway.py), reinforcement-learning/generalized-advantage-estimation (gae.py),
  reinforcement-learning/termination-and-truncation. Read them with
  `/home/user/the-nightly-build/nb history --show reinforcement-learning/<slug>`; the HTML is
  in /home/user/the-nightly-build/.nb-work/library/library/reinforcement-learning/ if you
  need exact code listings.
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/vector-environments-and-autoreset/agent-artifacts/reinforcement-learning/vector-environments-and-autoreset/writer/01/draft-handoff.md; the article is
/home/user/the-nightly-build/.nb-work/reinforcement-learning/vector-environments-and-autoreset/library/reinforcement-learning/vector-environments-and-autoreset.html
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/vector-environments-and-autoreset/library/reinforcement-learning/vector-environments-and-autoreset.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive for
background. Where something you need is missing, ask me.

Recent openers, deks, headings and phrases to avoid are in the commission's recent-pattern
notes. Run every listing exactly as printed with `uv run`, pinning gymnasium==1.4.0 in the
inline script metadata. Any sync-versus-async speed claim must come from your own run, or be
cut. Harness for nb-meta: Claude Code; writer model: claude-opus-5-5. To look at the page,
`nb preview` and Python Playwright work with
chromium.launch(executable_path='/opt/pw-browsers/chromium'); do not run playwright install.
