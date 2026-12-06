# editor brief: reinforcement-learning/reinforce-and-the-policy-gradient (01)

Inputs:
- `agent-artifacts/reinforcement-learning/reinforce-and-the-policy-gradient/editorial-direction.md`: series prompt and governing layers
- `agent-artifacts/reinforcement-learning/reinforce-and-the-policy-gradient/commission.md`: topic, idea, case and every decision so far
- `agent-artifacts/reinforcement-learning/reinforce-and-the-policy-gradient/writer/01/brief.md`: the exact writer brief, including the recent-pattern notes
- `agent-artifacts/reinforcement-learning/reinforce-and-the-policy-gradient/writing-coach/01/voice-guide.md`: the pinned series voice
- `agent-artifacts/reinforcement-learning/reinforce-and-the-policy-gradient/researcher/01/evidence.md`: the evidence record (open when a concern calls for it)
- `agent-artifacts/reinforcement-learning/reinforce-and-the-policy-gradient/writer/01/draft-handoff.md`: handoff with the throwaway checks to rerun
- `agent-artifacts/reinforcement-learning/reinforce-and-the-policy-gradient/writer/01/code/`: the writer's scripts
- `library/reinforcement-learning/reinforce-and-the-policy-gradient.html`: the article
- Published lessons it links: `/home/user/the-nightly-build/.nb-work/library/library/reinforcement-learning/`

Output: `agent-artifacts/reinforcement-learning/reinforce-and-the-policy-gradient/editor/01/editorial-review.md`
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/reinforce-and-the-policy-gradient/library/reinforcement-learning/reinforce-and-the-policy-gradient.html --series reinforcement-learning --repo /home/user/the-nightly-build

All relative paths are under `/home/user/the-nightly-build/.nb-work/reinforcement-learning/reinforce-and-the-policy-gradient/`. Run `nb` as `/home/user/the-nightly-build/nb`.

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

This round's focus: check the derivation line by line (equality for γ = 1, the step from G_0 to G_t, the softmax-linear score). Copy every listing exactly as printed into a scratch directory and run it with `uv run`; every number on the page must appear in that output or round one, and the inline SVG charts must match the printed output. Rerun the handoff's seed checks. Check that the run results teach the idea and that the headline and dek state what the page shows (the dek's "can point REINFORCE away from the best policy" claim must be what the worked case establishes). Check that the lesson teaches every RL term it uses or links where the course taught it. Rendered checks: `nb preview` and Playwright with the preinstalled Chromium (Node `require('playwright')`), at phone and desktop width, light and dark; do not run `playwright install`. After any edit, run `nb stamp` and the proof above, links included, to BLOCK: 0. Report the review path and decision.
