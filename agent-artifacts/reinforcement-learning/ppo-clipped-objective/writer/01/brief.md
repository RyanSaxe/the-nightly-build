# writer brief: reinforcement-learning/ppo-clipped-objective (01)

Inputs:
- agent-artifacts/reinforcement-learning/ppo-clipped-objective/editorial-direction.md
- agent-artifacts/reinforcement-learning/ppo-clipped-objective/commission.md (read both decision sections)
- agent-artifacts/reinforcement-learning/ppo-clipped-objective/writing-coach/01/voice-guide.md (pinned series voice)
- agent-artifacts/reinforcement-learning/ppo-clipped-objective/researcher/01/evidence.md
Output: agent-artifacts/reinforcement-learning/ppo-clipped-objective/writer/01/draft-handoff.md
Article: library/reinforcement-learning/ppo-clipped-objective.html
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/ppo-clipped-objective/library/reinforcement-learning/ppo-clipped-objective.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. You may also read the earlier lessons whose files this
lesson imports or whose terms it relies on, with
`/home/user/the-nightly-build/nb history --show reinforcement-learning/<slug>`
from /home/user/the-nightly-build: the-surrogate-objective,
vector-environments-and-autoreset, generalized-advantage-estimation,
reinforce-and-the-policy-gradient, dqn-replay-and-target-networks (CartPole),
training-an-off-the-shelf-agent (SB3). Copy their printed files exactly when you
import them, and run everything with `uv run`. Do not tour the rest of the
repository or the archive. Where something you need is missing, ask me.

Recent shapes to break, from the last several lessons: headlines stating a
finding about the lesson's small environment with a number; deks opening with
a figure from the run; the first section opening "We start on ..."; takeaways
ending on a KL or figure from the corridor. "The surrogate's error grows with
the square" must not recur as a refrain.

Scale experiments to a few minutes on this machine's CPU. Draw charts of the
lesson's own runs as inline SVG and check each against the printed output.
Look at every visual at phone and desktop width in both themes with
`nb preview` and Playwright (preinstalled; require('playwright') works).
List every seed/cell/removal check in draft-handoff.md so the editor can rerun it.
