# Editorial review: reinforcement-learning/fast-environments (editor/02)

This review answers reader check 1. My changes alter the lesson's central explanation, and they rewrite most of the prose in the section now headed "CartPole's arithmetic is at most 1% of a SyncVectorEnv copy". A second reader check is due.

## Correct

The reader's restatement agrees with the main-idea sentence in `draft-handoff.md`: one call costs a + bN, SyncVectorEnv's b is a whole Python step per copy, and the batched step moves the step's NumPy calls into a. That only holds for light arithmetic. Nothing in the restatement contradicts the page, so the page needed no change on that ground.

The report still found a real break in what a and b were said to be made of. The page had set BatchedCartPole's whole b equal to CartPole's arithmetic (dek, Why card, Fig. 3, takeaway). That b also covers everything else the step does per copy: the stack, the comparisons, the float32 copy, and, at large N, the restart draws. The evidence record's contradiction 5 says the per-copy cost at large N is memory traffic for the temporaries. So b bounds the arithmetic from above and does not measure it. Every place now says "at most 0.04 µs", and the heading says "at most 1%". Across the runs without the slowdown, batched b over Sync b came to 0.78 to 0.84%, and the writer's discarded designated run gave 1.07%.

The page also never explained why the batched a, about 25 µs, is six times the 3.9 µs of CartPole's scalar step when both are "a few dozen" operations. I counted both from source: CartPole's step runs about 40 operations on its live path (cartpole.py L165 to 227), and BatchedCartPole's step makes about 45 NumPy calls plus four views. So the counts differ too little to account for six times. The only reading the runs support is that a NumPy call on an array has a larger fixed part than an operation on a NumPy scalar. No run here separates why, so the page says that and stops. I didn't add an explanation from NumPy internals, because the record doesn't hold one and the series asks a cause claim to carry its removal test.

Break in my first review: I had changed PassiveEnvChecker to "first reset and first step". On the second step it runs a data-reuse check, comparing the second step's observation and info with the first (gymnasium 1.4.0, wrappers/common.py L305 to 308). The checking lesson says "the first two steps", and it is right. Both places on the page now say first two steps.

New facts, each from a source the page already cites: CartPole's reset bounds of −0.05 and 0.05 (s2, cartpole.py L238 to 243), and OrderEnforcing's job of refusing a step before reset (s3, registration.py L80, the `order_enforce` field). I extended the two locators to match.

Checks I ran, all reruns of existing code or counts, no new experiment on the page:

- `check_equivalence.py`, edited (below) and pulled back out of the page, prints the printed line exactly.
- The writer's `block_check.py`, rerun on the current listings: with `block=1`, per-copy cost rose to 0.18 to 0.29 µs, against 0.04 to 0.07 µs for blocks of 16 to 64. The block matters under the timings' random actions. Its number stays off the page, and the page gives the reason from the cost model.
- A count under `bench.py`'s random actions (`fe-editor/checks/restarts.py`): about 172 of 4,096 copies end an episode per call, so a mean episode of about 24 steps. The page says "a few dozen steps".
- Equivalence through block refills (`fe-editor/checks/refill_eq.py`): random actions, 116 to 137 restarts per copy, identical on every call with block 32 and block 3. The page's check, with its leaning policy, may never refill a block. This check covers that case.
- Operation counts (`fe-editor/checks/count_ops.py`), for the numbers above.

The printed `bench.py` and `--noop` outputs, Figs. 1 to 3 geometry, and every timing number are unchanged. `batched_cartpole.py`, `timing.py` and `bench.py` are byte-identical to the files that produced the outputs.

## Reads well

How I acted on each place the reader got lost:

1. Per-operation cost undefined, and 3.9 against 25 µs unexplained. Added. The batched section now defines it once: each operation's cost has the same shape as a call to `step`, a fixed part plus a part per value. It then says BatchedCartPole pays the fixed parts once per call and SyncVectorEnv pays CartPole's once per copy. The removal section says the batched calls have the larger fixed part, and that these runs don't show why. The main idea needs this, so I added text here and cut nothing.
2. "Removes the physics and keeps everything else". Corrected. The paragraph now says what each no-op removes. NoOpCartPole keeps the wrappers and the loop. BatchedNoOp drops the physics, the flags, the autoreset and the float32 copy. A sentence says the output's BatchedCartPole rows time BatchedNoOp. I didn't rename the rows in `bench.py`: that would mean rerunning and swapping both printed outputs for a label.
3. "Five to six times". Corrected to "about six times". The printed run gives 6.4, and runs without the slowdown give 5.1 to 6.4.
4. The 32-start block. Kept, and the reason is now given: the timings use random actions, episodes last a few dozen steps, so thousands of copies mean many restarts every call, and one generator call each would put a fixed part back into b. The page also gives CartPole's ±0.05 reset rule with its citation, and says the check confirms the drawn starts match.
5. "Weighted by its relative error". Rewritten. The fit brings (a + bN)/t as close to 1 as it can for each measured t, so each point counts the same.
6. Ranges with no visible source. Replaced with the printed values, rounded: "about 24 million" (24.4M) and "about 600 copies" (603). Reruns fall at 23 to 25M and 552 to 654.
7. OrderEnforcing. Added a clause saying what it does, cited to registration.py.
8. Dek's "around". Rewritten. The new dek says each SyncVectorEnv copy costs about 5 µs, and at most 0.04 µs of that is arithmetic. It makes no claim about calls "around" the arithmetic.
9. EnvPool as evidence about compiling. Rewritten so the logic is explicit. Batching moves only the Python part out of b. EnvPool's single-environment C++ step shows how large that part is for heavy simulators, so batching them could gain no more than 1.27 to 1.87 times.
10. "Reruns on other seeds gave the same conclusions". Cut. The series lets seed checks stay off the page, and the sentence didn't say what varied.
11. PassiveEnvChecker "first step". Corrected to "first two steps" in the Background row and in the measuring section (see Correct).
12. Takeaway treats b as arithmetic. Corrected to "at most 0.04 µs". The takeaway now says the rest of a SyncVectorEnv copy is the fixed parts of the step's operations and of the calls that reach it.

Figures. Fig. 2's marker now reads "N = a/b: half its ceiling", and the caption says the dotted line marks BatchedCartPole's a/b. In Fig. 3 the legend now reads "at most 0.04 µs arithmetic". The batched label became "the per-copy work of 16 copies", where it had said "arithmetic". The a label became "the fixed parts of the step's NumPy calls", and I moved it down 5 units so it clears the line above. The aria-label matches.

Sections the reader could skip:

- The equivalence check stays, as the commission requires. I cut the CartPoleVectorEnv comparison from it: the import, the second loop pass, the second output line and the two sentences explaining it. That was a whole side idea, and the Go deeper row on CartPoleVectorEnv still points to it. The tie to timing now says what the match buys: the two forms compute the same episodes, so the timings compare the same work.
- The measuring section stays, as the commission requires. Only its fit sentence and rerun paragraph changed.
- The AsyncVectorEnv paragraphs stay, because the commission asks where each form's time goes and for wall clock against process time. I cut the LunarLander timing. The citation to Gymnasium's paper moved to the sentence on when AsyncVectorEnv wins, which Section 4.3 supports ("depends on many factors, notably the complexity of the environment itself and the hardware used").
- The rerun paragraph is now three sentences: run it more than once, a few runs were 1.5 times slower for SyncVectorEnv and pushed the ratio toward 200, and the printed run, like most, had none.

Results reported without saying what they mean:

- The slowdown: answered by "The run above, like most, had no slowdown". Most holds: about 3 to 4 slow runs of 11 full `bench.py` runs, 1 of 7 no-op runs, 1 of 12 processes in my mode check.
- Gymnasium's LunarLander result: cut (above).
- The no-op BatchedCartPole rows: one sentence says BatchedNoOp takes 0.02 to 0.06 µs per call at every N, so its steps per second grow only because N does. I left SyncVectorEnv's no-op a/b of 5.22 without comment. The prose uses no-op b only.
- AsyncVectorEnv's CPU/wall falling from 0.92 to 0.78: no change. The page's point is that the column stays below 1. Explaining the dip would be a cause claim with no removal test.
- The seed sentence: cut (item 10).

Other cuts. In the orientation, "Given the same seed and actions, the two return identical arrays, as a check further down shows." It only pointed forward to the check, which now says the same in its own place.

Lifted: three sentences that ended on "is the fixed parts" now put the subject first ("The fixed parts ... make up nearly all the rest"). "NumPy number" became "NumPy scalar", to match the term the batched section introduces.

Edges. I read every new first and last sentence on its own. The removal section's third paragraph now ends on what each form pays per call, not on the admission. The takeaway ends on "the fixed parts are a small share of b".

The new dek isn't built like the recent record's. It is a single sentence with a measured number in each clause, and it has no conditional opener.

## The experience

I rebuilt with `nb preview` and captured with Playwright at 390 and 1,200 px, light and dark (`fe-editor/shots2/`). No label overlaps or clips. Fig. 3's lower label now clears the line above it on the phone. Fig. 2's marker label fits at both widths.

Prose length by the identity's definition is about 2,345 words, not counting headings, or about 2,400 counting them, against 2,161 by the same count before this review. That is over the template's 2,200. I cut two whole side ideas (the CartPoleVectorEnv comparison and the LunarLander timing), the seed sentence and the forward pointer. What remains over the line is the explanation of what a and b contain, which the reader check showed the main idea needs. The template says not to shorten that. Every remaining idea is either a commission requirement (Async and its CPU/wall column, the measurement method, the hardware, the equivalence check, the EnvPool scope) or a teaching step (the two-point estimate from Fig. 1, the crossing near four copies, the two problems). So I stopped there. If the orchestrator wants the page under 2,200, the next whole idea to cut is the two-point estimate in the cost-model section, about 55 words.

What the page gives beyond its sources is unchanged from my first review. It measures the split of one CPU step into fixed and per-copy cost for three forms, checks the split by removal, and gives a batched CartPole that matches SyncVectorEnv bit for bit. It is now stated as a bound on the arithmetic, with the larger fixed part of an array call named and left unexplained.

Main-idea sentence. "Pays those calls once instead of N times" overstates the case. The batched step pays a different and larger set of fixed parts once per call, which is the evidence record's contradiction 4. I suggest the orchestrator record this 29-word correction: "A light step's cost is mostly each operation's fixed part, not arithmetic, so a step over arrays of N copies pays those fixed parts once per call, not per copy."

## Edits

- Dek (meta and page): "Each copy that SyncVectorEnv steps costs about 5 µs on one Xeon core, and at most 0.04 µs of that is CartPole's arithmetic."
- Why card: "at most 1% of that Python step is arithmetic"; "measures both, for CartPole and for a step that does nothing".
- Background row 03: "first reset and first two steps".
- Orientation: cut the forward pointer to the equivalence check.
- Cost model: "finds how much of each comes from CartPole's step".
- Batched, paragraph 1: defined an operation's cost as a fixed part plus a part per value. Wrappers listed as TimeLimit, PassiveEnvChecker and OrderEnforcing, with OrderEnforcing's job; s3 locator extended with "order_enforce at L80".
- Batched, paragraph 2: "BatchedCartPole pays each operation's fixed part once per call to `step`, and SyncVectorEnv pays the fixed parts of CartPole's operations once per copy."
- Batched, paragraph 3: added CartPole's reset bounds with a new s2 citation (L238–243); the block reason rewritten from the timings' random actions; "can draw the same starts"; a sentence saying the check confirms the starts.
- `check_equivalence.py`: removed the CartPoleVectorEnv import and pass; main prints the BatchedCartPole line only. Rerun from the page; output identical to the printed first line.
- Equivalence output: removed the CartPoleVectorEnv line.
- Equivalence prose: cut the CartPoleVectorEnv sentence and its explanation with its s2 citation; the tie to timing rewritten.
- Measuring: "The first two steps of each `gym.make` copy run PassiveEnvChecker's checks".
- Measuring: fit sentence rewritten as least squares on (a + bN)/t against 1.
- Measuring: "about 24 million", "about 600 copies", "about six times".
- Measuring: rerun paragraph cut to three sentences; seed sentence removed.
- Section label `physics-removed` became `step-removed`; heading "CartPole's arithmetic is at most 1% of a SyncVectorEnv copy".
- Removal, paragraph 1: rewritten to say what each no-op removes, that the output's BatchedCartPole rows time BatchedNoOp, and what its rows show.
- Removal, paragraph 2: arithmetic bounded at 0.04 µs by BatchedCartPole's b; the rest is the operations' fixed parts.
- Removal, paragraph 3: rewritten. The batched a is its calls' fixed parts, those parts are larger than a scalar operation's and the runs don't show why, and what each form pays per call.
- Removal, Async paragraph: "because CartPole's step runs in the worker processes"; LunarLander sentence cut; s7 moved to the sentence on when AsyncVectorEnv wins.
- Removal, EnvPool paragraph: rewritten so the C++ result bounds what batching a heavy simulator could gain.
- Problem 1 answer: "because the 5 µs it moves out of b is now about a ninth of b".
- Takeaway: at most 0.04 µs arithmetic; the rest is fixed parts; the batched step pays them once per call.
- Fig. 2: marker "N = a/b: half its ceiling"; caption adds the dotted line.
- Fig. 3: legend "at most 0.04 µs arithmetic"; "the per-copy work of 16 copies"; "a: the fixed parts of the step's NumPy calls", moved to y = 167 with the viewBox at 175; aria-label to match.
- Ran `nb stamp` (words 4,448, 19 minutes, 8 sources).

Proof: `nb check ... --series reinforcement-learning --repo /home/user/the-nightly-build` returns BLOCK 0, WARN 2, PUBLISHABLE. Both warnings are the ones my first review confirmed as needing no action: W-CITE-DENSITY on the cost-model derivation, and W-PLACEHOLDER on the PEP 8 constants in `batched_cartpole.py`.

## Decision

Approve. Each place in the report is now cut, corrected or explained from the existing runs, and no claim goes past what they show. Because the central explanation changed, the page needs the second reader check before it settles.
