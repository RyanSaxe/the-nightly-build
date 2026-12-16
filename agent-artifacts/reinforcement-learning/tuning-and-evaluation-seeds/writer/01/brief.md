# writer brief: reinforcement-learning/tuning-and-evaluation-seeds (01)

Inputs:
- ../../editorial-direction.md — standing directions (house, press, template, series)
- ../../commission.md — topic, one idea, case, boundaries, decisions, recent-pattern notes
- ../../writing-coach/01/voice-guide.md — the pinned series voice
- ../../researcher/01/evidence.md — the complete claim set and reusable course facts
- `nb history --show reinforcement-learning/<slug>` for the lessons whose code you
  reuse (one-change-at-a-time, reporting-results-across-seeds), run from
  /home/user/the-nightly-build — to copy keydoor.py/project.py/runs.py exactly
Output: writer/01/draft-handoff.md, and the article at
  /home/user/the-nightly-build/.nb-work/reinforcement-learning/tuning-and-evaluation-seeds/library/reinforcement-learning/tuning-and-evaluation-seeds.html
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/tuning-and-evaluation-seeds/library/reinforcement-learning/tuning-and-evaluation-seeds.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me.

Run environment: Linux cloud container, laptop-class CPU, `uv` available.
Write experiment scripts in a scratch directory inside the article workspace
(e.g. .nb-work/reinforcement-learning/tuning-and-evaluation-seeds/code/) and
run every printed listing exactly as printed with `uv run`. Keep each
experiment within a few minutes. The recent-pattern notes in the commission
list the shapes to break (headline/dek construction, numeric-sentence
headings, "We return to" openings, forward pointers). Charts of the lesson's
own runs are inline SVG and must match the printed output. Look at the
rendered page with `nb preview` and Playwright at phone and desktop width in
light and dark themes. Harness: Claude Code; writer model: as reported by your
runtime.
