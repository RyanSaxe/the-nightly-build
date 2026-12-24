# editor brief: reinforcement-learning/fast-environments (01)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/editorial-direction.md — the layered direction (series prompt governs code, results, and checks)
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/commission.md — topic, idea, boundaries, orchestrator decisions
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/writer/01/brief.md — the exact writer brief
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/writing-coach/01/voice-guide.md — the pinned series voice
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/researcher/01/evidence.md — claim set (open when a concern calls for it)
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/writer/01/draft-handoff.md — writer's handoff, including every seed/cell/removal check and its throwaway script
- Article: /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/library/reinforcement-learning/fast-environments.html
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/editor/01/editorial-review.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/library/reinforcement-learning/fast-environments.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me. The writer's scratch (figure redraw script figs/figs.py and the checks) is under the session scratchpad's fe-writer/ directory: /tmp/claude-0/-home-user-the-nightly-build/ebd909d0-213b-54bc-975d-d4091590fd48/scratchpad/fe-writer. Use your own scratch subdirectory for previews and screenshots.

Recent-pattern notes: last three lessons used headlines of the form "<Method> does X because/by Y", deks opening on a conditional clause ("With the state zeroed...", "Leave that move out..."), and final experiment headings built as "<Count> <things> for/against <thing>". Check this draft against those and nb history --structure for masking-in-policy-gradients, recurrent-policies, vector-environments-and-autoreset.

This round's focus:
1. Rerun every listing exactly as printed (uv run). Timings on this VM vary between runs (writer saw the ceiling ratio range 94–129×); make sure every number on the page and in the figures rounds to what repeats, and that the headline's "4,096 copies in less time than SyncVectorEnv needs for 64" holds across reruns. If it is marginal, narrow it.
2. Series limit: at most two experimental results outside removal tests. The page reports Sync, Batched and Async decompositions plus the equivalence check and an EnvPool bound; judge whether that is one result (the cost-model fit across three forms) plus removal tests, or too many, and cut if needed.
3. The page must state the actual CPU, Python and NumPy versions, and that a laptop's numbers will differ in scale (commission decision).
4. The two warnings left (W-CITE-DENSITY on the derivation section; W-PLACEHOLDER on Python constant names): confirm or fix.
After direct edits, run nb stamp and the proof until BLOCK: 0. nb-meta model field stays "Claude" by session policy.
