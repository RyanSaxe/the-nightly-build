# researcher brief: reinforcement-learning/vector-environments-and-autoreset (01)

Inputs:
- ../../editorial-direction.md — standing directions
- ../../commission.md — topic, one idea, boundaries
- writing-coach/01/voice-guide.md — the series voice, for register only
Output: researcher/01/evidence.md (paths relative to the artifact root
/home/user/the-nightly-build/.nb-work/reinforcement-learning/vector-environments-and-autoreset/agent-artifacts/reinforcement-learning/vector-environments-and-autoreset)

Work from these inputs. Do not tour the repository, the Git history or the archive for
background. Where something you need is missing, ask me.

Ask only for what the page will use. A lesson on a contract cites little, but every
version fact must be right on 2026-12-10. Confirm, with the passage and its URL:

1. The current Gymnasium release (check PyPI) and that `gymnasium.vector` still provides
   SyncVectorEnv, AsyncVectorEnv and `gym.make_vec`, with their current signatures for
   `vectorization_mode` and `autoreset_mode`.
2. The autoreset modes (names, the default) and, for each, exactly what `step` returns on
   the step an episode ends and on the following step: observation, reward, terminated,
   truncated, and where the ended episode's final observation and info go. Use the
   Gymnasium docs and the Farama Foundation's own write-up of the autoreset change if one
   exists.
3. The vector info dict layout (per-key arrays and the "_key" boolean masks).
4. How Stable-Baselines3's VecEnv reports the terminal observation (one sentence's worth),
   and how CleanRL's PPO script handles the default mode's boundary step, if it does. Read
   the code, not posts about it.
5. Anything that breaks the commission's angle, for example if the current default mode
   no longer produces the extra step.

Install and run what you need locally with `uv run --with gymnasium==<version>` to confirm
behaviour on the hallway-sized case; record the commands and outputs. Record findings in
evidence.md per the researcher skill.
