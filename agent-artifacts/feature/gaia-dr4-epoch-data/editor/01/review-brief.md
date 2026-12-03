# editor brief: feature/gaia-dr4-epoch-data (01)

Inputs:
- editorial-direction.md: the generated direction for this article
- commission.md: the story, recent-pattern notes, decisions after research
- writer/01/brief.md: the exact writer brief
- writing-coach/01/voice-guide.md
- researcher/01/evidence.md (open only when a concern calls for it)
- writer/01/draft-handoff.md
Article: library/feature/gaia-dr4-epoch-data.html
Output: agent-artifacts/feature/gaia-dr4-epoch-data/editor/01/editorial-review.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/feature/gaia-dr4-epoch-data/library/feature/gaia-dr4-epoch-data.html --series feature --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me.

Recent-pattern notes are in commission.md. Points I want tested:
- Fig. 2 is a synthetic illustration fitted "with 5 and then 9 parameters";
  the commission says DR4's standard solution is six-parameter. Check that the
  figure and its prose do not misstate DR4's model, and that a synthetic figure
  earns its place in a five-minute read.
- The writer's own arithmetic (shares, 46 records per source, the ~20x orbit
  ratio, Jupiter's wobble at 10 and 100 pc) and the uncited textbook values.
- The dek's claim about which pipeline ran on which sources, against the
  documents that own those counts.
Look at the rendered visuals (nb preview plus Playwright; Chromium is
preinstalled) at phone and desktop width in both themes. After edits, run nb
stamp and the proof to BLOCK 0.
