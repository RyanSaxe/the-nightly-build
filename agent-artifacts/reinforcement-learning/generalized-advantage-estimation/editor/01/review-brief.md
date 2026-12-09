# editor brief: reinforcement-learning/generalized-advantage-estimation (01)

Inputs:
- `editorial-direction.md`: standing directions, including the series rules for code, runs and checks
- `commission.md`: assignment, the decisions recorded after research and after the writer, and the recent patterns to break (your recent-pattern notes)
- `writer/01/brief.md`: the exact writer brief
- `writing-coach/01/voice-guide.md`: the pinned series voice
- `researcher/01/evidence.md`: the evidence record
- `writer/01/draft-handoff.md`: the writer's handoff, with the seed and cell checks to rerun
Output: `editor/01/editorial-review.md`; edit the article directly at /home/user/the-nightly-build/.nb-work/reinforcement-learning/generalized-advantage-estimation/library/reinforcement-learning/generalized-advantage-estimation.html
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/generalized-advantage-estimation/library/reinforcement-learning/generalized-advantage-estimation.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

The commission's last decision restores a short truncation paragraph the writer cut; add it from the evidence record if the draft lacks it, and make the cuts that bring the prose near the template's target. The writer left two warnings on purpose (W-SENTENCE-DENSITY on TeX source; W-CITE-DENSITY on the lesson's own run); confirm or fix. Rerun every printed listing with `uv run` and check every number and chart on the page against the printed output. The commission's first version stated a wrong weight for critic errors; make sure no trace of it survived into the draft. After edits, `nb stamp` then the proof until BLOCK 0, and look at the rendered page at phone and desktop widths in light and dark. Editor model: the orchestrator's model at effort xhigh.
