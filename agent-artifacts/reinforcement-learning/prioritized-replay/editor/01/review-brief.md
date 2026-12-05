# editor brief: reinforcement-learning/prioritized-replay (01)

Inputs:
- `agent-artifacts/reinforcement-learning/prioritized-replay/editorial-direction.md` — series prompt and governing layers
- `agent-artifacts/reinforcement-learning/prioritized-replay/commission.md` — assignment and all decisions
- `agent-artifacts/reinforcement-learning/prioritized-replay/writer/01/brief.md` — the exact writer brief
- `agent-artifacts/reinforcement-learning/prioritized-replay/writing-coach/01/voice-guide.md` — the pinned series voice
- `agent-artifacts/reinforcement-learning/prioritized-replay/researcher/01/evidence.md` — the evidence record
- `agent-artifacts/reinforcement-learning/prioritized-replay/writer/01/draft-handoff.md` — handoff, with the seed and cause checks to rerun
- `agent-artifacts/reinforcement-learning/prioritized-replay/writer/01/code/` — the lesson's code
- `library/reinforcement-learning/prioritized-replay.html` — the article
- Published lessons: `/home/user/the-nightly-build/.nb-work/library/library/reinforcement-learning/`
Output: `agent-artifacts/reinforcement-learning/prioritized-replay/editor/01/editorial-review.md`
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-replay/library/reinforcement-learning/prioritized-replay.html --series reinforcement-learning --repo /home/user/the-nightly-build

All relative paths are under `/home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-replay/`. Run `nb` as `/home/user/the-nightly-build/nb`. Preview captures: preinstalled Chromium via Node `require('playwright')`; do not run `playwright install`.

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

Recent-pattern notes: the last three lessons' "Why this matters" bands each opened by restating the previous lesson's mechanism and ended on a number or a "You will..." preview; the phrase "This is the X, called Y" recurs; headlines were number-laden findings on a named environment; section headings were clause-length declaratives with numbers. Compare with `nb history --structure reinforcement-learning/<slug>` for reporting-results-across-seeds, probe-environments-for-dqn, multi-step-dqn-targets.

This round's focus: rerun every printed listing exactly as printed and check every number and every SVG against the printed output; rerun the handoff's seed and removal checks. Check the derivation that the settled estimate depends only on α(1 − β), and the β = 1 claim, line by line. Judge the headline: it states a property of the expected update, and the body has a counter-observation from the paper's Figure 12. Judge the Rainbow section against the commission's decisions (plot readings, KL priority, Agarwal attribution, Revisiting Rainbow). Rerun `nb stamp` and the proof to BLOCK: 0 after edits.
