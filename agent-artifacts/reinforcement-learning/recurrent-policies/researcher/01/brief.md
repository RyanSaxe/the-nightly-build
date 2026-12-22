# researcher brief: reinforcement-learning/recurrent-policies (01)

Inputs:
- ../../commission.md: topic, idea, case, boundaries, likely sources
- ../../editorial-direction.md: the generated editorial direction for this article
Output: researcher/01/evidence.md (beside this brief)

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me.

The page will use only a few citations. Confirm, with section or page, what each
likely source actually says that the lesson would cite: Bakker's T-maze setup and
result; DRQN's flickering-Pong result and its sequential-update scheme; how
sb3-contrib RecurrentPPO stores and resets LSTM states and how it builds
sequences in its rollout buffer (current release, December 2026); and the R2D2
stored-state/burn-in finding as a one-line pointer. Also record anything that
contradicts the commission's claim that a k-frame stack fails once the cue is
more than k steps back.
