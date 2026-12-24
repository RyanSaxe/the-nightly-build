# Editorial review: reinforcement-learning/fast-environments (editor/03)

This review answers reader check 2, the last one. As the identity requires, I answered it by cutting and correcting text. I reran the lesson's own code and changed one listing's parameters. I started no new experiment.

## Correct

The reader's restatement matches the recorded main-idea sentence. It says a call costs a + bN, SyncVectorEnv's b is a whole Python step made mostly of fixed parts, and the batched step pays its fixed parts once per call, which works only because CartPole's arithmetic is light. One part of it was wrong: "moves those overheads into a." The batched step pays a larger, different set of fixed parts, and the page let that misreading stand (item 1 below). The evidence record's contradiction 4 already said so: "It replaces many scalar Python steps with one larger fixed cost."

How the claims held, and the four breaks:

1. **The refill was never tested (item 3).** The reader was right. I added counters to the printed check (`fe-editor/checks3/refills.py`). At 5,000 calls each copy draws exactly one block of 32 starts and ends 14 to 18 episodes, so `_next_starts` never refills. Next I wrote a mutant that draws every block after the first from the wrong generator (`checks3/mutant.py`). The printed 5,000-call check passed it as identical. Fix: `CALLS` is now 20,000, and the check counts episodes per copy and prints the smallest count. The run prints "identical on all 20000 calls x 8 copies, through 492 falls and 64 episodes cut at 500 steps, and every copy ended at least 67 episodes". Each copy draws three blocks. The mutant fails at call 8,318, and the run takes 2.7 s. The prose now says every copy uses more than two blocks. On the reader's other question in this item, the page now says one draw of 32 × 4 numbers gives the same numbers, in the same order, as 32 resets that draw four each. I confirmed that with NumPy 2.5.5, and the check now shows it through refills.
2. **The arithmetic bound rested on an unstated assumption (item 2).** "At most 0.04 µs of the 3.9 µs is arithmetic" assumed the scalar step's floating-point work costs what the batched step's does per copy. Nothing on the page shows that, and a scalar operation does not get the vector loop the batched one gets. I narrowed the claim to what the runs show. The page defines the arithmetic as the floating-point work that turns one copy's state and action into the next state and flags. BatchedCartPole does that same work within a b of about 0.04 µs, so the arithmetic needs at most 0.04 µs a copy. That is narrowing a claim to the evidence, not avoiding a thin record. The dek, Why card, heading, body and takeaway now all say "needs at most". Fig. 3's legend no longer makes the claim. In the body I wrote "at most 0.04 µs a copy, about 1% of the 3.9 µs", because 0.041/3.88 is 1.06% and "at most 1%" would be wrong by the printed numbers. The heading's "at most 1% of what SyncVectorEnv spends on a copy" is 0.83%.
3. **The 25 µs against 3.9 µs looked like a contradiction (item 1).** The model never says an operation on an array has the fixed part an operation on a scalar has, but the page let a reader assume it. The paragraph now states the comparison, keeps the open question to one clause ("for reasons these runs don't show"), and gives the consequence. Batching replaces CartPole's fixed parts, paid for every copy, with a larger set paid once per call, and that larger set is why BatchedCartPole is slower below about four copies. On the label: BatchedNoOp drops the whole body of the step, and the flags, the autoreset and the float32 copy are all operations in it. The removal paragraph now says it "drops every operation in the step". The Fig. 3 label became "a: the fixed parts of the step's operations", because "NumPy calls" left out the Python work in the body.
4. **A wrong ratio in the orientation, found on this read.** "Each copy that SyncVectorEnv adds costs it about as much as the first did." Fig. 1 gives (1,230 − 11.2)/255 ≈ 4.8 µs per added copy against 11.2 µs for one copy, so an added copy costs 43% of a one-copy call. It now reads "nearly half its time for one copy".

The headline holds. The page now states it in the measuring section: 179 µs at 4,096 copies against 322 µs for 64. It also held in today's rerun, which was one of the slow SyncVectorEnv runs: 177 µs against 498 µs.

Reruns, all of existing code:

- I rewrapped long lines in `batched_cartpole.py` and `bench.py` so they fit the desktop code box (item 9). One comment moved above its line, and the other changes only add line breaks inside brackets. `ast.dump` of each rewrapped file equals that of the file that produced the printed outputs, so the printed programs are unchanged and the printed outputs stand. I ran both modes from the rewrapped files (`fe-editor/r3/bench_new.txt`, `noop_new.txt`). The batched values came out as before (a 25.4 µs, b 0.0405 µs, a/b 627) and the no-op values were normal. The CartPole run was one of the slow SyncVectorEnv runs (b 7.78 µs, ceiling ratio about 191), which bears out the page's paragraph on variation. Across the three reviews, that makes about 4 or 5 slow runs of 12, so "a few" holds.
- `check_equivalence.py`, pulled out of the page, prints the printed output exactly.

Citations. I changed no href, locator or `data-nb-kind`. The EnvPool sentence is still cited to Table 2's laptop rows for the same 1.27 to 1.87 times. editor/01 opened every href and checked every kind, and nothing has changed since. Headline, dek and subheads were checked against the outputs above.

## Reads well

My action on each place the reader got lost:

1. The 25 µs against 3.9 µs, and the label. Corrected (Correct, item 3). The open question is one clause, and the paragraph ends on what the larger fixed parts cause.
2. "Arithmetic" undefined. Defined at the bound, and the bound narrowed (Correct, item 2).
3. The block of 32 starts. Corrected. The check now covers refills and its output shows it. One sentence says why a block draw matches separate resets. The cut sentence "The check below confirms that they are the starts SyncVectorEnv draws" claimed more than the old check tested.
4. Problem 2. The question now asks "which of the arrays `step` returns let the training loop find it?" The answer, row 40's terminated and truncated, already said that.
5. EnvPool. Corrected. The page now gives the missing step: batching can take at most the Python part of a step out of b. "Single ... environments" became "stepped one ... environment at a time", which is what Table 2 measures (N = 1). I cut "Batching moves the fixed parts of a step's Python operations out of b and leaves the arithmetic there" and "EnvPool's authors measured how large the Python part is". The new first sentence carries the first, and the result itself carries the second.
6. AsyncVectorEnv stopping at 16 copies. Cut. The sentence gave a reason that didn't explain the limit, and the main idea doesn't need the sweep's range justified. The table shows it.
7. SyncVectorEnv's a never explained. Cut the passage that raised it: the two-point estimate from Fig. 1, which also produced the unexplained 0.06 against 0.041 µs (section 4 of the report). One sentence keeps the link from the case to the model: "In Fig. 1, SyncVectorEnv has a large b and BatchedCartPole a large a." I added no account of what SyncVectorEnv's a is made of. The no-op shows only that it barely moves without CartPole's step (6.46 to 5.66 µs), not what it contains.
8. "`machine` names what the timings came from." Corrected so it says why: it names the CPU and versions that head each output, since rates differ between machines. The commission puts reporting the CPU in the method, so the sentence stays.
9. Clipped code. At 1,200 px the box shows 90 characters. Every listing and the equivalence output now fit (checked by measuring each `pre` in the built page). The two bench outputs' first line, the machine line, still runs 4 to 5 characters past, hiding " | CartPole-v1" and " | no-op step". The box heading names the mode, and changing that line would mean a new run and new figures. On a phone every listing scrolls sideways inside its box (`overflow-x: auto`). The engine has no wrap option. Systems with overlay scrollbars show no cue until the reader scrolls, and Playwright hides scrollbars in headless captures, which is why the screenshots show none. A visible scroll cue would be an engine change. I flag it to the orchestrator and leave the engine alone.
10. Fig. 2 split. It's one SVG and doesn't split on the page. The break was in the reader's page images. On this pass I found the dotted a/b line ran through the "SyncVectorEnv" and "AsyncVectorEnv" labels, so I moved both labels right, clear of it.
11. The headline's comparison not in the body. Added one sentence with the two printed times.
12. Why the lesson writes its own class. No change. The commission leaves naming CartPoleVectorEnv's shared generator optional, Go deeper 03 says it, and the main idea doesn't need it.

Results reported without saying what they mean:

- The SyncVectorEnv slowdown. Kept at two sentences ending on its consequence, the ratio of the ceilings rising toward 200. I cut "The run above, like most, had no slowdown". The printed fit shows that run's ratio.
- The gap behind item 1: now says what follows from it.
- The no-op table's other numbers (SyncVectorEnv's a/b of 5.22, AsyncVectorEnv's CPU/wall of 0.78 at 16 copies, BatchedNoOp's 0.0212 against 0.0335 µs). No change. The page uses none of them, and the sentence "0.02 to 0.06 µs per call at every N" already covers BatchedNoOp's spread.
- The falls and cuts: the prose before the check says why both endings matter, and the new sentence after it says what the per-copy count shows.
- 0.06 against 0.041 µs: gone with the two-point estimate.

Skip list. The equivalence check, the measurement method, the AsyncVectorEnv material and the EnvPool scope are commission requirements, so they stay. From the skip list I cut only the Async sweep sentence and the last sentence of the slowdown paragraph, and I tightened the EnvPool paragraph.

Other cuts, to hold the length: "The ceiling depends on b alone" (the next sentences say it), "and reaches 90% of it by 16", "Episodes end both ways", and "given the same seed and actions" in the timing tie-in.

Edges. I read the first and last sentence of every changed paragraph on its own. Each one says something specific to the lesson. The article's last sentence is unchanged. The new heading is unlike the recent record's three patterns, and the dek is still one sentence with a measured number in each clause.

## The experience

I rebuilt with `nb preview` and captured with Playwright at 390 and 1,200 px, in light and dark (`fe-editor/shots3/`). Fig. 3 reads cleanly at both widths, and its shorter legend no longer carries the claim the body narrowed. Fig. 2's labels clear the dotted line. On a desktop the main listings no longer hide any code past the right edge.

Prose by the identity's definition: 2,344 words, against 2,345 on the editor/02 page. The brief's "no net length growth" holds. The added sentences (the headline's times, the refill count, the block-draw reason, the arithmetic definition, the EnvPool step) were paid for by the cuts above.

What it gives beyond its sources is unchanged. It measures the split of one CPU step into fixed and per-copy cost for three forms and checks the split by removal. It also gives a batched CartPole that matches SyncVectorEnv bit for bit, now shown through block refills. The difference is that the page now says what the arithmetic needs, not what SyncVectorEnv spends on it, and it says plainly that batching pays a larger fixed cost once instead of CartPole's per copy. That still agrees with the original-work sentence in `draft-handoff.md`.

Optional, for the orchestrator: the recorded main-idea sentence's "pays those fixed parts once per call" can be read as the same fixed parts. "Pays its operations' fixed parts once per call" would match the page. Nothing on the page depends on it.

## Edits

- Dek (meta and page): "and CartPole's arithmetic needs at most 0.04 µs of it."
- Why card: "the arithmetic needs at most 1% of that Python step's time."
- Orientation: "costs it nearly half its time for one copy" replaces "about as much as the first did".
- Cost model: cut "The ceiling depends on b alone."
- Cost model: two-point estimate replaced by "In Fig. 1, SyncVectorEnv has a large b and BatchedCartPole a large a"; "fits a and b for each form".
- Batched, paragraph 2: "Following Gymnasium's `VectorEnv` contract, the class sets ...".
- Batched, paragraph 3: the confirmation sentence replaced by "One draw of 32 × 4 numbers gives the same numbers, in the same order, as 32 resets that draw four each."
- `batched_cartpole.py`: three lines rewrapped, one comment moved above its line; same AST.
- Equivalence prose: "for 20,000 calls".
- `check_equivalence.py`: `CALLS` 20,000; `RETURNS` constant; per-copy episode count `ends`; three-line report with the smallest count. Rerun from the page.
- Equivalence output: replaced with the new three lines.
- After the output: "Every copy ends at least 67 episodes, so it uses more than two blocks of 32 starts"; "since the two forms compute the same episodes".
- Measuring: `machine` sentence rewritten with its reason.
- Measuring: cut the AsyncVectorEnv 16-copy sentence.
- `bench.py`: seven lines rewrapped; same AST.
- Measuring: cut "and reaches 90% of it by 16".
- Measuring: added "At 4,096 copies it takes 179 µs a call, less than SyncVectorEnv's 322 µs for 64."
- Measuring: slowdown paragraph rewritten to two sentences ending on the ratio.
- Fig. 2: SyncVectorEnv and AsyncVectorEnv labels moved from x = 271.9 to 305.
- Heading: "CartPole's arithmetic needs at most 1% of what SyncVectorEnv spends on a copy".
- Removal, paragraph 1: BatchedNoOp "drops every operation in the step".
- Removal, paragraph 2: arithmetic defined; bound narrowed to what the arithmetic needs; "Nearly all the rest is the fixed parts of the step's few dozen operations, paid one copy at a time."
- Fig. 3: legend "CartPole's step: 3.9 µs per copy"; label "a: the fixed parts of the step's operations"; aria-label to match.
- Removal, paragraph 3: the gap cut to one clause; batching replaces per-copy fixed parts with a larger set per call, which is why it is slower below about four copies.
- EnvPool paragraph: rewritten around "Batching can take at most the Python part of a step out of b", with "stepped one ... at a time".
- Problem 2: "which of the arrays `step` returns let the training loop find it?"
- Takeaway: "needs at most 0.04 µs of it"; "nearly all the rest"; "pays a larger set of fixed parts once per call".
- Ran `nb stamp` (words 4,487, 20 minutes, 8 sources).

Proof: `nb check ... --series reinforcement-learning --repo /home/user/the-nightly-build` returns BLOCK 0, WARN 2, PUBLISHABLE. The two warnings are the ones earlier reviews confirmed as needing no action: W-CITE-DENSITY on the cost-model derivation, and W-PLACEHOLDER on the PEP 8 constants in `batched_cartpole.py`.

## Decision

Approve. Every place in the second report is now cut or corrected from the existing runs, the check now covers the refill the page claimed for it, and no required change remains, so the lesson can settle on this review.
