# writer brief: reinforcement-learning/generalized-advantage-estimation (01)

Inputs:
- `editorial-direction.md`: standing directions, including the series prompt's rules for code, runs, checks and problems
- `commission.md`: topic, one idea, case, the recorded decision after research, boundaries, and recent patterns to break
- `writing-coach/01/voice-guide.md`: the pinned series voice
- `researcher/01/evidence.md`: the evidence record
Output: `writer/01/draft-handoff.md`, and the article at /home/user/the-nightly-build/.nb-work/reinforcement-learning/generalized-advantage-estimation/library/reinforcement-learning/generalized-advantage-estimation.html
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/generalized-advantage-estimation/library/reinforcement-learning/generalized-advantage-estimation.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

- Read the "Decision recorded" bullet in the commission before outlining. The researcher's bias numbers for the +50 critic are computed, not yet printed by lesson code; your own script must reproduce or correct them.
- You may read the six earlier lessons the commission names with `nb history --show reinforcement-learning/<slug>` (run from /home/user/the-nightly-build) for the code to import and the numbers to match. Import `hallway.py` from `one-step-actor-critic` rather than reprinting it, and link that lesson; print in full any new file the listings need.
- Put scripts and their outputs in the article workspace (e.g. a `code/` directory beside the HTML under .nb-work, not in the library directory unless the template contract says chart/script files go there). Run every printed listing exactly as printed with `uv run`.
- Writer model: the harness's orchestrator model at effort xhigh; harness: Claude Code. Fill `nb-meta` accordingly.
