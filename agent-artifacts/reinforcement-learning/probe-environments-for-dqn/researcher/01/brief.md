# researcher brief: reinforcement-learning/probe-environments-for-dqn (01)

Inputs:
- editorial-direction.md: the generated direction for this article
- commission.md: topic, the one idea, the case to start from
Output: agent-artifacts/reinforcement-learning/probe-environments-for-dqn/researcher/01/evidence.md

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me.

The lesson cites little; ask only what the page will use:
1. The origin and exact form of "probe environments" for debugging RL (Andy
   Jones, "Debugging RL, Without the Agonizing Pain", and any earlier source),
   with the list of probes and what each isolates, quoted where the wording is
   evidence.
2. Mnih et al. 2015 (Nature) Algorithm 1 locator for the terminal case of the
   target (y = r for terminal steps).
3. Gymnasium's current documentation of terminated versus truncated and of
   bootstrapping at truncation (current version and URL), and whether
   `gymnasium.utils.env_checker.check_env` still exists with that name.
4. Any published practitioner or paper evidence that implementation bugs in
   DQN-family code are common or silently degrade results (e.g. Henderson et
   al. 2018, "Deep RL that Matters"; Engstrom et al. 2020 for policy methods
   only as context), recorded with what each actually measured.
5. Current versions of torch (CPU wheel index) and gymnasium as of today, for
   inline script metadata.
For reading the course's own earlier lesson code (dqn.py, chains.py) you may
use `./nb history --show reinforcement-learning/<slug>` from
/home/user/the-nightly-build; that is input, not a source to cite.
