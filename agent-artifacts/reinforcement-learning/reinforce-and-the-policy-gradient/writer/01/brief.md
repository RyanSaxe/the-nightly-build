# writer brief: reinforcement-learning/reinforce-and-the-policy-gradient (01)

Inputs:
- `agent-artifacts/reinforcement-learning/reinforce-and-the-policy-gradient/editorial-direction.md`: series prompt and governing layers
- `agent-artifacts/reinforcement-learning/reinforce-and-the-policy-gradient/commission.md`: topic, idea, case, and decisions after research (these govern)
- `agent-artifacts/reinforcement-learning/reinforce-and-the-policy-gradient/writing-coach/01/voice-guide.md`: the pinned series voice
- `agent-artifacts/reinforcement-learning/reinforce-and-the-policy-gradient/researcher/01/evidence.md`: the evidence record
- `library/reinforcement-learning/reinforce-and-the-policy-gradient.html`: the initialized article to edit
- `.nb-context/`: template contract and furniture catalogs
- Published lessons you may link or import code from: `/home/user/the-nightly-build/.nb-work/library/library/reinforcement-learning/` (in particular learning-values-from-samples, action-values-from-samples, epsilon-greedy-exploration, sarsa-and-q-learning, semi-gradient-td, termination-and-truncation, checking-a-custom-environment, off-policy-importance-sampling)

Output: `agent-artifacts/reinforcement-learning/reinforce-and-the-policy-gradient/writer/01/draft-handoff.md`
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/reinforce-and-the-policy-gradient/library/reinforcement-learning/reinforce-and-the-policy-gradient.html --series reinforcement-learning --repo /home/user/the-nightly-build

All relative paths are under `/home/user/the-nightly-build/.nb-work/reinforcement-learning/reinforce-and-the-policy-gradient/`. Run `nb` as `/home/user/the-nightly-build/nb`.

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

Run environment: Python code runs with `uv run file.py` (inline script metadata). Keep your scripts in `agent-artifacts/reinforcement-learning/reinforce-and-the-policy-gradient/writer/01/code/`. For rendered checks, `nb preview` then capture with Playwright using the preinstalled Chromium (Node `require('playwright')` works; Python playwright needs `executablePath='/opt/pw-browsers/chromium'`). Do not run `playwright install`.

Recent shapes to break (last lessons):
- "Why this matters" bands opened by stating the previous lesson's mechanism or an object from it ("A replay memory can hold...", "DQN's target reads...") and closed with a preview of what "you can predict" or a citation to a famous result. Open from this lesson's own problem (a corridor where every greedy policy fails) and close differently.
- The phrasing "This is the X, called Y" / "named this X" recurs across lessons; avoid it.
- Headlines were number-laden findings on a named environment; section headings were clause-length declaratives, many with a number ("One paying transition in thirty", "The weight at full strength", "Three more seeds reverse the ranking"). Build headings differently from each other.
- Takeaway bands restated the main formula with its run's numbers in one dense paragraph. Close on what the reader can now do with the gradient estimate.
