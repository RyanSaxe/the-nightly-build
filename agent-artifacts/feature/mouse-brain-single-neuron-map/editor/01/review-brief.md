# editor brief: feature/mouse-brain-single-neuron-map (01)

Inputs:
- ../../commission.md: the assignment, decisions after research, recent-pattern notes
- ../../writer/01/brief.md: the exact writer brief
- ../../editorial-direction.md: the generated editorial direction for this article
- ../../writing-coach/01/voice-guide.md: how it should sound
- ../../researcher/01/evidence.md: the claim set
- ../../writer/01/draft-handoff.md: the writer's handoff
- Article: /home/user/the-nightly-build/.nb-work/feature/mouse-brain-single-neuron-map/library/feature/mouse-brain-single-neuron-map.html
Output: editor/01/editorial-review.md (beside this brief)
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/feature/mouse-brain-single-neuron-map/library/feature/mouse-brain-single-neuron-map.html --series feature --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me.

Points to test: the headline has no verb and no actor ("Some 200,000 mouse
neurons imaged, 10,000 proofread by hand") against spec/headlines.md; whether
"injections remain the primary method in larger vertebrates" is what the paper
says; whether the 15,441 figure (Liu et al.) is used as the evidence supports;
chart text size on a phone (charts export at 1200×675). Render with `nb preview`
and capture with Playwright (preinstalled; do not run `playwright install`).
Where you approve after direct cuts, say so; run `nb stamp` then the proof.
