# researcher brief: reinforcement-learning/snake-project (01)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/editorial-direction.md: the generated editorial direction
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/commission.md: the assignment
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/researcher/01/evidence.md

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

A lesson cites little; gather only what the page will use:
1. sb3-contrib MaskablePPO as of December 2026: current release and version, how the action mask is supplied (ActionMasker wrapper or an action_masks method), how evaluation must pass masks, and any recent API change. Confirm from the docs and the package's release notes or PyPI page.
2. Gymnasium's current env checker (gymnasium.utils.env_checker.check_env) and the termination/truncation contract, from the current docs, with the Gymnasium version.
3. Snake as a reinforcement learning environment: whether any primary paper or widely used benchmark (for example a Gymnasium, PettingZoo, Jumanji or PufferLib Snake) defines it, with the observation, reward and step-limit choices it made. These are comparisons the writer may cite, not a spec to copy.
4. Practical advice on bringing up a new environment with a known-good algorithm: for example Andy Jones, "Debugging RL, Without the Agonizing Pain", or PufferLib's documentation. Record only passages a lesson could cite with a locator.
Check that every package name, class and argument still exists today, 2026-12-26.
