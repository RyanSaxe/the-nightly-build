# editor brief: reinforcement-learning/ppo-clipped-objective (01)

Inputs:
- agent-artifacts/reinforcement-learning/ppo-clipped-objective/editorial-direction.md
- agent-artifacts/reinforcement-learning/ppo-clipped-objective/commission.md
- agent-artifacts/reinforcement-learning/ppo-clipped-objective/writer/01/brief.md (the exact writer brief)
- agent-artifacts/reinforcement-learning/ppo-clipped-objective/writing-coach/01/voice-guide.md (pinned series voice)
- agent-artifacts/reinforcement-learning/ppo-clipped-objective/researcher/01/evidence.md
- agent-artifacts/reinforcement-learning/ppo-clipped-objective/writer/01/draft-handoff.md
Article: library/reinforcement-learning/ppo-clipped-objective.html
Code: /tmp/claude-0/-home-user-the-nightly-build/5fcd35f4-2dbb-5e74-a395-820dc42a615f/scratchpad/ppo/ (lesson files, imported earlier-lesson files, printed outputs); throwaway checks in .../scratchpad/checks/
Output: agent-artifacts/reinforcement-learning/ppo-clipped-objective/editor/01/editorial-review.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/ppo-clipped-objective/library/reinforcement-learning/ppo-clipped-objective.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. You may read the earlier lessons the page links with
`/home/user/the-nightly-build/nb history --show reinforcement-learning/<slug>`
(run from /home/user/the-nightly-build). Do not tour the rest of the
repository or the archive. Where something you need is missing, ask me.

Recent-pattern notes, from the last several lessons: headlines state a finding
about the lesson's small environment, often with a number; deks open with a
figure from the run; first sections open "We start on ..."; takeaways end on a
KL or figure from the corridor; "the surrogate's error grows with the square"
must not become a refrain.

This round's focus:
- Copy the listings exactly as printed on the page into a fresh directory and
  run them with `uv run`; every number on the page must appear in, or round, a
  printed output. Rerun the handoff's seed and removal checks you judge
  load-bearing.
- The writer left three proof warnings (W-SENTENCE-DENSITY as a claimed false
  positive on a TeX cases equation; W-CITE-DENSITY on two derivation-and-run
  sections). Confirm or fix.
- Prose runs about 2,270 words against the template's trim line; cut what
  does not teach the one idea.
- The headline is long; test it against spec/headlines.md.
- Check each inline SVG chart against the printed output and view the page at
  phone and desktop width in both themes (`nb preview`, Playwright
  preinstalled).
