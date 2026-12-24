# editor brief: reinforcement-learning/fast-environments (02)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/editorial-direction.md — the layered direction (series prompt governs code, results, and checks)
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/commission.md — topic, idea, boundaries, orchestrator decisions
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/writer/01/brief.md — the exact writer brief
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/writing-coach/01/voice-guide.md — the pinned series voice
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/researcher/01/evidence.md — claim set
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/writer/01/draft-handoff.md — writer's handoff and checks
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/editor/01/editorial-review.md — your first review
- press/templates/lesson/identity.md, section "Reader check" — how to answer the report below
- Article: /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/library/reinforcement-learning/fast-environments.html
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/editor/02/editorial-review.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/library/reinforcement-learning/fast-environments.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me. Your earlier scratch is in /tmp/claude-0/-home-user-the-nightly-build/ebd909d0-213b-54bc-975d-d4091590fd48/scratchpad/fe-editor/.

Reader check 1 (a fresh agent given only the rendered page's visible text with collapsed sections closed, page screenshots, the four linked earlier lessons, and the reader background). Compare its restatement with the main-idea sentence; for each place, first ask whether the passage can be cut; add explanation only where the main idea needs it; record the action on each place in your review. You can rerun the lesson's code but don't start new experiments. If your response changes the central explanation or rewrites a whole section, say so plainly in the review so I can run a second check.

---- reader report (verbatim) ----
**1. Main idea in my own words**

The time one vector `step` call takes is a fixed cost `a` plus a cost `b` for each copy. Steps per second therefore rise toward a ceiling of 1/b, and reach half of it at N = a/b. SyncVectorEnv runs a whole Python step for every copy, so its `b` is about 5 µs. Rewriting CartPole once over (4, N) arrays makes the few dozen NumPy calls a one-off cost per call (`a` ≈ 25 µs) and leaves a `b` of about 0.04 µs. That lifts the ceiling about 100-fold, but only because CartPole's arithmetic is light. When a step's arithmetic is heavy, removing the calls buys little.

**2. Where I got lost (worst first)**

1. **The cost per NumPy call doesn't add up.** The lesson says "almost all of the 3.9 µs goes to running a few dozen operations on one copy's numbers, each with a fixed cost of its own." So a few dozen scalar operations cost about 3.9 µs, roughly 0.1 µs each. Later it says "BatchedCartPole's a falls from about 25 µs to under 0.1 µs. Nearly all of its fixed cost is the few dozen NumPy calls in its step." That is the same few dozen operations costing about 25 µs, six times as much. Nothing explains why one array call costs so much more than one scalar call. Possible reasons would be array allocation, ufunc dispatch, or the extra `stack`, `where`, `astype`, comparisons and `.any()` in the batched step. The idea of "a fixed cost of its own" for each operation is also never introduced. It is the lesson's central mechanism, and the reader has to supply it.
2. **"The other 3.9 µs" doesn't follow from "everything else".** "bench.py --noop removes the physics and keeps everything else" fits SyncVectorEnv. It does not fit BatchedNoOp, which "returns stored arrays". That drops the `astype`/transpose, the reward array and the autoreset bookkeeping too, not just the physics. On top of that, the `--noop` output table labels its rows "BatchedCartPole", not BatchedNoOp, which doesn't match the text.
3. **"Its b, about 30 µs, is five to six times a whole SyncVectorEnv copy."** From the table, 31.9 / 4.96 ≈ 6.4, so the stated range is off.
4. **I can't say why the 32-start block is there.** "Drawing one start at a time would put a generator call back into every step that has a restart. So each copy draws 32 starts in one call and uses them in order." Restarts are rare: 128 endings in 40,000 copy-steps in check_equivalence. No timing shows the block matters. The lesson also never says why one `uniform(size=(32, 4))` draw gives the same numbers as SyncVectorEnv's one-at-a-time resets. Only the equivalence check vouches for it. The ±0.05 start range is likewise hard-coded without saying it is CartPole's reset rule.
5. **"Each point is weighted by its relative error, so the small N settle a and the large N settle b."** "Weighted by its relative error" is ambiguous. I assume it means minimising relative residuals. With bench.py collapsed, I can't check how a and b were fitted.
6. **Ranges with no visible source.** "its ceiling is 20 to 25 million steps per second" and "it needs 500 to 650 copies to reach half its ceiling". The output shown gives single values: 24.4 M and 603. I assume the ranges come from reruns, but the lesson doesn't say.
7. **OrderEnforcing is never explained.** "gym.make wraps the environment in TimeLimit, OrderEnforcing and PassiveEnvChecker". Neither the lesson nor the earlier lessons say what OrderEnforcing is.
8. **The subtitle's "around" contradicts the body.** "the few dozen calls that a Python step makes around it cost about 5 µs". The body splits that 5 µs into about 1 µs of loop, wrappers and call, plus 3.9 µs of CartPole's own operations. Those operations are the arithmetic's own calls, not calls "around" it.
9. **EnvPool is evidence about compiling, not batching.** "Batching removes only the calls … EnvPool's authors replaced the Python step of single Atari, MuJoCo and dm_control environments with a C++ one". Moving one environment's step to C++ is not batching, so this example only partly supports the sentence before it.
10. **"Reruns on other seeds gave the same conclusions."** The timing's only seed is the one for the sampled actions. It's unclear what changing it would vary, or which conclusions held.
11. **Minor mismatch with an earlier lesson.** The Background entry says PassiveEnvChecker checks "each copy's first reset and first step". The checking lesson says it checks the first reset and the first two steps.
12. **Takeaway: "CartPole's arithmetic costs about 0.04 µs per copy."** This treats BatchedCartPole's whole `b` as arithmetic. That `b` also covers `stack`, `astype` and transposes, so the equation is an assumption.

On the figures: all three were readable and match their numbers. Fig. 1's bars, Fig. 2's fitted curves, ceilings and crossing near N ≈ 4, and Fig. 3's split of 6.46 + 16 × 4.96 ≈ 86 µs and 24.7 + 0.66 ≈ 25 µs all check out. Two small points:
- Fig. 2 marks N = a/b only for BatchedCartPole, though the legend reads as general.
- Fig. 3's label "0.04 µs of it arithmetic" can't be seen in the bar at that scale.

**3. Sections I could skip and still explain the main idea**

- The check_equivalence part: the listing, the CartPoleVectorEnv comparison and its explanation. The only tie to timing is "they restart equally often".
- Most of "Measuring a and b by the wall clock": the timing.py listing, the warm-up and minimum-of-five rationale, and the two clocks. The `process_time` point matters only for AsyncVectorEnv.
- The AsyncVectorEnv paragraphs: its fitted numbers, the CPU/wall discussion and the LunarLander remark. They are a side comparison.
- The paragraph about rerun variability.

**4. Passages that report a result without saying what it means**

- "In some runs every SyncVectorEnv point came out about 1.5 times slower, for no reason these runs show, and the ratio of the ceilings rose toward 200. The output above is from a run without that slowdown." It doesn't say which run is representative, or whether "about 100 times" should be read as 100 to 200.
- "Gymnasium's maintainers … found AsyncVectorEnv faster than SyncVectorEnv on an M3 MacBook Pro and slower on Google Colab." It doesn't say why, for example core count, or what the reader should conclude.
- The `--noop` table's BatchedCartPole rows: steps per second up to 1,090,000,000,000, per-call times that fall from N = 1 to N = 16, and CPU/wall of 1.01. None of these is commented on, and the a/b of 5.22 for SyncVectorEnv's no-op isn't either.
- AsyncVectorEnv's CPU/wall falls from 0.92 at 8 copies to 0.78 at 16. The lesson gives a general reason for values below 1 but not for that drop.
- "Reruns on other seeds gave the same conclusions." It doesn't say which conclusions.
---- end reader report ----

Orchestrator notes: equivalence check and the measurement method are commission requirements and stay, though they may be tightened. Items 1, 2, 8 and 12 bear on the central explanation (what a and b are made of); settle them with the existing runs or narrow the claims.
