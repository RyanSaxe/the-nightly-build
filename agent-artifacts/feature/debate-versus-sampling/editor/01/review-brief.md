# editor brief: feature/debate-versus-sampling (01)

Inputs:
- `agent-artifacts/feature/debate-versus-sampling/editorial-direction.md`: governing layers and series prompt
- `agent-artifacts/feature/debate-versus-sampling/commission.md`: story, angle and decisions after research
- `agent-artifacts/feature/debate-versus-sampling/writer/01/brief.md`: the exact writer brief, including the recent-pattern notes
- `agent-artifacts/feature/debate-versus-sampling/writing-coach/01/voice-guide.md`: voice
- `agent-artifacts/feature/debate-versus-sampling/researcher/01/evidence.md`: the evidence record (open when a concern calls for it)
- `agent-artifacts/feature/debate-versus-sampling/writer/01/draft-handoff.md`: the writer's handoff
- `library/feature/debate-versus-sampling.html`: the article

Output: `agent-artifacts/feature/debate-versus-sampling/editor/01/editorial-review.md`
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/feature/debate-versus-sampling/library/feature/debate-versus-sampling.html --series feature --repo /home/user/the-nightly-build

All relative paths are under `/home/user/the-nightly-build/.nb-work/feature/debate-versus-sampling/`. Run `nb` as `/home/user/the-nightly-build/nb`.

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

This round's focus: the draft is at 1,185 of a strict 1,200 words, so any addition needs a cut. The handoff flags inferred section locators on the preprint (check them against the arXiv HTML), an uncited "no independent response by 6 December", and a conceptual figure with invented answers (judge whether its caption makes that plain and whether it earns its place). Check that the headline names who did the work (it says "Agents revising alone"; the paper's revision control is the same model revising its own answer) and that it can be defended. Rendered checks: `nb preview` and Playwright with the preinstalled Chromium (Node `require('playwright')`), at phone and desktop width, light and dark; do not run `playwright install`. After any edit, run `nb stamp` and the proof above, links included, to BLOCK: 0. Report the review path and decision.
