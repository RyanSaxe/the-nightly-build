# editor brief: reinforcement-learning/fast-environments (03)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/editorial-direction.md — the layered direction
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/commission.md — including decisions after editor/02 (recorded main-idea sentence; length accepted)
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/writer/01/brief.md — the exact writer brief
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/writing-coach/01/voice-guide.md — the pinned series voice
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/researcher/01/evidence.md — claim set
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/writer/01/draft-handoff.md — writer's handoff and checks
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/editor/01/editorial-review.md and /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/editor/02/editorial-review.md — your earlier reviews
- press/templates/lesson/identity.md, section "Reader check"
- Article: /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/library/reinforcement-learning/fast-environments.html
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/agent-artifacts/reinforcement-learning/fast-environments/editor/03/editorial-review.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/fast-environments/library/reinforcement-learning/fast-environments.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me. Scratch: /tmp/claude-0/-home-user-the-nightly-build/ebd909d0-213b-54bc-975d-d4091590fd48/scratchpad/fe-editor/.

Reader check 2 — the last one. Per the identity, answer it by cutting or correcting text. You may rerun the lesson's code and change a listing's parameters, but start no new experiment, and cut any explanation the existing runs can't support. Record the action on each place. The lesson settles on this review if it has no required change.

Orchestrator priorities:
- Item 3 is correctness: if check_equivalence never consumes a second block of 32 starts, the page's claim that the check confirms the starts is wider than the test. Either make the existing check cover a refill (e.g. more steps or a smaller block in the check, rerun, update the printed output) or narrow the claim.
- Item 1: the page must not let the a + bN mechanism appear contradicted by its own numbers. Correct Fig. 3's label if BatchedNoOp's removal includes more than the NumPy calls, and keep the unexplained gap to one plain sentence or less.
- Item 2: define "arithmetic" where the bound is stated, or narrow the bound.
- Item 4: fix Problem 2's wording against what step actually returns.
- Items 9–10: check the code boxes show a scroll cue or wrap; Fig. 2 splitting is only a screenshot artifact unless it breaks on the page.
- Take the reader's skip list as cut candidates only where the commission doesn't require the material (equivalence check and measurement method are required). No net length growth.

---- reader report 2 (verbatim) ----
**1. Main idea in my own words**

The cost of one call to a vector environment's step is a fixed per-call cost a plus a per-copy cost b. Steps per second therefore rise toward a ceiling of 1/b, and they reach half of it at N = a/b copies. SyncVectorEnv runs a whole Python CartPole step for every copy, so its b is about 5 µs, and almost none of that is the physics itself. Most of it is the fixed overhead of each small NumPy operation and wrapper call. Rewriting the step once over (4, N) arrays moves those overheads into a (about 25 µs, paid once per call) and leaves b at about 0.04 µs. That raises the ceiling about 100 times, but only once N is in the hundreds, and only because CartPole's arithmetic is light.

**2. Where I got lost (worst first)**

1. "Together they cost about six times CartPole's 3.9 µs, though the batched step makes only a few more operations. A NumPy call on an array therefore has a larger fixed part than an operation on one NumPy scalar, and these runs don't show what the difference is made of."
   - The lesson's own model says that the fixed parts of CartPole's few dozen operations add up to about 3.9 µs per scalar step. By that model, the same operations on arrays should give an a near 4 µs. The measured a is 25 µs.
   - The lesson notes the gap and drops it. The core mechanism, "batching moves the fixed parts out of b", stops adding up in numbers just when it is being confirmed.
   - The BatchedNoOp control also removes "the flags, the autoreset and the float32 copy". So part of the 25 µs may not be "the fixed parts of the step's NumPy calls", which is how Fig. 3 labels it.

2. "BatchedCartPole's b, about 0.04 µs, holds everything its step spends on each copy, the same arithmetic included. So at most 0.04 µs of the 3.9 µs is arithmetic."
   - This is the headline claim, and it rests on an unstated assumption: the per-element cost of a vectorised NumPy op equals the "arithmetic" inside a scalar Python/NumPy step.
   - "Arithmetic" is never defined. Does it mean floating-point work, or the per-value part of each op's cost? I can follow the bound, but I could not explain to someone else why the two forms' arithmetic should cost the same per copy.

3. "So each copy draws 32 starts in one call and uses them in order. The check below confirms that they are the starts SyncVectorEnv draws."
   - Two things are left out. First, the lesson never says why one draw of size (32, 4) gives the same numbers as SyncVectorEnv's separate four-number draws at each reset.
   - Second, the check may never test a refill. Its output shows 109 falls and 19 cuts over 8 copies, about 16 episodes per copy. That is fewer than 32 starts per copy, so the refill path in `_next_starts` (the second block of 32) probably never runs. The check seems to confirm only the first block.

4. Problem 2: "Which row must the batch leave out, and which array tells the training loop so?"
   - BatchedCartPole's `restarting` array is internal state, and step never returns it. The earlier lesson rebuilt reset rows from the previous row's flags.
   - The wording suggests some array is handed to the training loop, and I cannot tell which one the answer means.

5. "Replacing the whole Python step of single Atari, MuJoCo and dm_control environments with C++ made them only 1.27 to 1.87 times faster on a laptop, so batching them could gain no more."
   - The "so" needs one more step: batching removes only part of the Python overhead, so it cannot beat removing all of it. The reader has to supply that.
   - "Single Atari … environments" is ambiguous. Does it mean one environment at a time?

6. "AsyncVectorEnv runs one process per copy, so it stops at 16 copies, four per logical CPU."
   - Running one process per copy does not by itself explain why 16 is the limit. The reason for four per CPU is not given.

7. SyncVectorEnv's fixed cost is never explained.
   - Its a is fitted at 6.46 µs, or 5.66 µs in the no-op run, but the lesson never says what it is made of.
   - Fig. 1's rough reading says "its a is small", which then gets no follow-up.

8. "`machine` names what the timings came from." This sentence sits alone at the end of the clock paragraph. I could not say why it is there beyond pointing at a function in the listing.

9. The code is clipped in the screenshots.
   - On page-02, lines are cut at the right edge: "# rows x, x_dot, theta, theta" and "(theta > THETA_L".
   - On page-03, the check_equivalence output ends at "…19 episodes cut".
   - The visible-text file has the full lines, so this is probably a horizontal-scroll box, but the screenshots don't show a scroll cue.

10. Fig. 2 is split across page-04 and page-05.
    - The AsyncVectorEnv curve, its label and the 10k gridline sit right at the break, so I could read that part only by joining the two images.
    - Otherwise Fig. 2 matches the tables: the circles fall at the measured N values, the crossover is near N ≈ 4, and the a/b marker is near 600.
    - Fig. 1 and Fig. 3 are readable and match the text (85.8 ≈ 86 µs; 1.08 + 3.88 per copy; 16 × 0.041 ≈ 0.7 µs).

11. The title says 4,096 copies take less time than SyncVectorEnv's 64. The body never says this outright. I had to find 179 µs against 322 µs in the bench.py table myself.

12. A smaller point: the lesson never says why it writes its own class when Gymnasium already ships CartPoleVectorEnv. The answer, that Gymnasium's version uses a single generator and so cannot match SyncVectorEnv bit for bit, appears only in Go Deeper item 03.

**3. Sections I could skip and still explain the main idea**

- **The `timing.py` half of "Measuring a and b by the wall clock":** the warm-up, the minimum of five runs, perf_counter against process_time, and `machine()`.
- **All the AsyncVectorEnv material:** its rows, the CPU/wall paragraph, and the pipe-exchange paragraph.
- **In "Writing CartPole once for every copy":** the seeding and 32-start-block paragraph, and `check_equivalence.py` with its output. These make the timings trustworthy but are not needed for the a + bN argument.
- **The run-to-run variance paragraph**, "Whole runs of bench.py differ more…".
- **The EnvPool paragraph.** The takeaway's last two sentences already carry its point.

**4. Results reported without saying what they mean**

- "A few runs put every SyncVectorEnv point about 1.5 times slower, for no reason these runs show, which raised the ratio of the ceilings toward 200." This is a result with no interpretation or consequence.
- "A NumPy call on an array therefore has a larger fixed part than an operation on one NumPy scalar, and these runs don't show what the difference is made of." This is item 1 above: a finding that cuts against the model, left unexplained.
- In the no-op table, SyncVectorEnv's a falls from 6.46 to 5.66 and its a/b rises to 5.22. AsyncVectorEnv's CPU/wall drops from 0.92 at N = 8 to 0.78 at N = 16. The BatchedNoOp time per call is lower at N = 16 (0.0212) than at N = 1 (0.0335). None of these is discussed.
- The check_equivalence output's "109 falls and 19 episodes cut" is printed without saying why the counts matter. I take them to show that both kinds of ending were exercised.
- The rough Fig. 1 estimate of BatchedCartPole's b is 0.06 µs, and the fitted value is 0.041 µs. The lesson does not explain the gap.
---- end reader report 2 ----
