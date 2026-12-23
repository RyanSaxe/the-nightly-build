# writer brief: feature/colgate-penstock-rupture (01)

Inputs:
- agent-artifacts/feature/colgate-penstock-rupture/editorial-direction.md
- agent-artifacts/feature/colgate-penstock-rupture/commission.md (read its "Decisions" section)
- agent-artifacts/feature/colgate-penstock-rupture/writing-coach/01/voice-guide.md
- agent-artifacts/feature/colgate-penstock-rupture/researcher/01/evidence.md
- library/feature/colgate-penstock-rupture.html (the initialized article you edit)
Output: agent-artifacts/feature/colgate-penstock-rupture/writer/01/draft-handoff.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/feature/colgate-penstock-rupture/library/feature/colgate-penstock-rupture.html --series feature --repo /home/user/the-nightly-build
(paths relative to /home/user/the-nightly-build/.nb-work/feature/colgate-penstock-rupture)

Work from these inputs. Do not tour the repository, the Git history or the archive for background.
Where something you need is missing, ask me.

Recent shapes to break (from the last features):
- A220 (12-21) and Shap (12-18) each walked a linear chain of causes with one figure per link and
  ended on a timeline or certification point. Build this piece's sections from its own argument
  (two stages, initiation then instability, and what each test shows), not a cause-by-cause list.
- Recent headlines: "A noise filter exposed the flaw that shut down both engines of an A220",
  "Debris lay at Shap for 90 minutes after a weather call ruled out a proving train",
  "LiteLLM's proxy checked an empty body and obeyed the real one". Avoid the
  "<agent> <past verb> ... that/after ..." mold and a heading that is a bare quoted figure.
- Recent deks open with "Because ..." or with "<Body> finds ...". Use neither.

Run environment: Playwright with Chromium is preinstalled; do not run `playwright install`. Use
`nb asset` for report figures (PDF page = printed page + 22, per the evidence record), draw at
least one inline-SVG mechanism diagram following press/editorial.md (in editorial-direction.md),
and look at rendered visuals at phone and desktop width, light and dark, via `nb preview`.
Fill nb-meta harness "Claude Code" and your model. Run commands from /home/user/the-nightly-build
with ./nb (export UV_SYSTEM_CERTS=1). Do not commit, push or open PRs.
