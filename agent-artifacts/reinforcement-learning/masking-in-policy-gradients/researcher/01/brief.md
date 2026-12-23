# researcher brief: reinforcement-learning/masking-in-policy-gradients (01)

Inputs:
- agent-artifacts/reinforcement-learning/masking-in-policy-gradients/editorial-direction.md
- agent-artifacts/reinforcement-learning/masking-in-policy-gradients/commission.md
- agent-artifacts/reinforcement-learning/masking-in-policy-gradients/writing-coach/01/voice-guide.md
Output: agent-artifacts/reinforcement-learning/masking-in-policy-gradients/researcher/01/evidence.md
(paths relative to /home/user/the-nightly-build/.nb-work/reinforcement-learning/masking-in-policy-gradients)

Work from these inputs. Do not tour the repository, the Git history or the archive for background.
Where something you need is missing, ask me.

A lesson on a classic method cites little: gather only what the page will use. Priorities:
1. Huang and Ontañón (2020), arXiv 2006.14171: the section/page of the masked-gradient argument,
   what they prove and what their experiments show (with page/table numbers).
2. How sb3-contrib's MaskablePPO stores and reapplies masks at update time (current source, file and
   line or function), and whether CleanRL's invalid-action-masking variant exists today; confirm
   both still work as described as of December 2026.
3. Use `nb history --show reinforcement-learning/action-masking-in-maskable-ppo` (and the policy
   gradient lessons if needed) only to record what the course already taught and which numbers and
   code a comparison could reuse.
Record anything that contradicts the commission's angle.
