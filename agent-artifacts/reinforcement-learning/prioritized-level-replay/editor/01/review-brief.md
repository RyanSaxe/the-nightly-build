# editor brief: reinforcement-learning/prioritized-level-replay (01)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/editorial-direction.md: the generated editorial direction
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/commission.md: the commission; read the two "Decision" sections at the end
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/writer/01/brief.md: the exact writer brief
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/writing-coach/01/voice-guide.md: the series' pinned voice guide
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/researcher/01/evidence.md: the evidence record (open on first concern)
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/writer/01/draft-handoff.md: the writer's handoff, with rerun commands and seed checks
- The article: /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/library/reinforcement-learning/prioritized-level-replay.html
- Linked earlier lessons as needed, at /home/user/the-nightly-build/.nb-work/library/library/reinforcement-learning/<slug>.html
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/agent-artifacts/reinforcement-learning/prioritized-level-replay/editor/01/editorial-review.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-level-replay/library/reinforcement-learning/prioritized-level-replay.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me.

Recent-pattern notes are in the commission and writer brief. Orchestrator concerns:
- The main claim changed to a null held-out result. Check that the page states it at the
  precision its seeds support, does not overreach in either direction, and that the one idea
  still fits 30 words.
- Rerun the printed listings exactly as printed (extract from the page into a fresh directory;
  compare.py takes about 2 minutes on 4 cores) and check every number on the page and every
  inline-SVG chart against printed output.
- Prose sits at about 2,220 words by the writer's count against the template's ~2,200; count it
  on the rendered page yourself and report it under The experience.
- Check every removal test the page uses for a causal claim is on the page with its number.
After your edits, run nb stamp and the proof until BLOCK: 0, and look at the rendered page with
nb preview at phone and desktop width in both themes.
