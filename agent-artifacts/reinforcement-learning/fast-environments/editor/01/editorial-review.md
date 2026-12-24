# Editorial review: reinforcement-learning/fast-environments (editor/01)

## Correct

Thesis, from the draft alone: on a CPU, a light environment such as CartPole spends almost all of a step on the calls around its arithmetic, so a step written once over arrays of N copies pays those calls once per call, and its ceiling rises about 100 times over SyncVectorEnv's.

The claims under it, and how each held:

1. One call costs t(N) = a + bN for all three forms, so steps per second rise toward 1/b and reach half of it at N = a/b. Held. The fitted curves pass near the measured points in the printed run and in all eight of my reruns.
2. SyncVectorEnv's b, about 5 µs, is a whole Python step per copy. The arithmetic in it costs about 0.04 µs, and the no-op leaves about 1 µs of call path, so CartPole's own scalar step is the other 3.9 µs. Held, after rounding (below).
3. BatchedCartPole moves the step's NumPy calls into a, about 25 µs. It is slower with one copy, faster by four, and matches SyncVectorEnv bit for bit. Held. `check_equivalence.py`, rerun from the listing pulled out of the page, prints the same two lines.
4. AsyncVectorEnv pays about 30 µs per copy, mostly for the pipe exchange, and a heavy compiled step gains far less from batching (EnvPool, 1.27 to 1.87 times). Held.

Breaks and fixes:

- **Numbers that did not repeat.** I reran `bench.py` and `bench.py --noop` four times each, exactly as printed (`uv run`, listings pulled out of the HTML). The writer's designated run was at the edge of the spread for every batched quantity. Its b was 0.0527 µs, against 0.040 to 0.043 in all four of my runs and in five of the writer's other six. Its a/b was 506, against 552 to 654. Its ceiling ratio was 94, against 121 to 125 in my runs without the slowdown described next. In two of my four CartPole runs and one no-op run, and in the writer's seed-2 run, every SyncVectorEnv point came out 1.5 to 1.6 times slower (b 7.85 to 8.14 µs, no-op b 1.85 µs), and the ceiling ratio rose to 189 to 194. A short throwaway check over 12 fresh processes (`fe-editor/checks/sync_mode.py`) showed the slowdown once. Nothing in the runs shows its cause. Fix: I replaced both printed outputs with my rerun 1 (`bench.py`) and rerun 2 (`--noop`), which sit near the median of all runs. I redrew Figs. 1 to 3 from them with a copy of the writer's `figs.py`, and rounded every prose number to what repeats: about 5 µs, about 0.04 µs, 20 to 25 million, about 100 times, 500 to 650 copies, five to six times, 0.5 to 0.9, about 1 µs, under 0.1 µs. I added two sentences saying that some runs were 1.5 times slower for SyncVectorEnv and that the printed run had no slowdown. Fig. 3's labels are rounded the same way, and Fig. 1 keeps the four measured values of the printed run.
- **The headline survives every rerun.** BatchedCartPole at 4,096 copies took 174 to 229 µs, against 319 to 325 µs for SyncVectorEnv at 64 copies, or 476 to 520 µs in slow runs. In the one process where both forms ran slow, the times were 270 µs against 476 µs. The smallest margin, 1.4 times, came from the writer's own designated run. No narrowing needed.
- **Docstring paraphrase.** The page said Gymnasium's CartPole documentation calls SyncVectorEnv and AsyncVectorEnv "vectorizers". Lines 94 to 96 of cartpole.py say "a custom vector environment or with an environment vectorizor" and name neither class. The term never appears again on the page, so I cut the clause.
- **EnvPool locator.** Table 2 is on page 16 of arXiv v2, the version the inline citation links. Appendix C's text starts on page 15. The evidence record says p. 15. I set the locator from the PDF and flag the disagreement to the orchestrator.
- **Why card misassigned the scripts.** It said `timing.py` would check a batched rewrite bit for bit. That check is `check_equivalence.py`, and the fit is `bench.py`. Fixed.
- **PassiveEnvChecker.** It checks only the first reset and the first step (wrappers/common.py, lines 291 to 292 and 319 to 320). The page said "first steps". Fixed in the measuring section and in the Background row.
- **No-op scope.** "All of its fixed cost is the few dozen NumPy calls of the physics" became "Nearly all ... in its step". BatchedNoOp removes the whole step body, flags and autoreset included, and 0.02 to 0.03 µs remains.

Headline, dek and headings checked against their owners. The dek's "0.05 µs" became "about 0.04 µs". "1%" in the last heading is 0.8 to 1.1% across runs without the slowdown. "One Xeon core" is what the VM reports. Its CPUID model number, 167, is a virtualized value, so the page now says that the VM reports an Intel Xeon at 2.30 GHz with 4 logical CPUs.

Citations. I opened every printed href. The arXiv pages, both docs.python.org pages (both anchors exist, and the timeit note says what the page says), the NeurIPS abstract and the RLJ page return 200 and land on the source. Section 4.3 of the Gymnasium paper supports the LunarLander sentence. All fourteen github.com blob addresses return 403 in this session. The response body says GitHub access to that repository isn't enabled for the session, so the gate is local and the page isn't missing. raw.githubusercontent.com at tag v1.4.0 serves all five files byte-identical to the 1.4.0 wheel, and every line locator on the page matches those files. I couldn't load the blob view itself.

`data-nb-kind`. All eight are marked primary, and all eight are right. s1 to s4 and s6 are the library's own source, s5 is CPython documenting its own clocks, s7 is the maintainers' own measurement, and s8 is the EnvPool authors' own benchmark. Six sources come from Gymnasium and Farama. The page never presents their agreement as independent confirmation, so nothing needs to change.

Brief item 2 (series limit). The page reports two results. One is the `bench.py` sweep and its a + bN fit across the three forms. The N = 1 penalty, the crossing near four copies and Async's CPU/wall column are all read from that one run and fit, and the no-op removal test belongs to it. The other is the equivalence check the commission requires. EnvPool and Gymnasium's Fig. 3 are cited, not run. No cut.

Brief item 3. The page names the VM, the reported CPU and its 4 logical CPUs, Python 3.13.18, NumPy 2.5.5 and Gymnasium 1.4.0. It says the machine isn't a laptop and that a reader's rates will differ in scale.

Brief item 4. W-CITE-DENSITY on `cost-model` is confirmed and left: the section is the derivation of S(N) plus arithmetic on Fig. 1, and the series prompt exempts it. W-PLACEHOLDER is confirmed as a false positive. It flags the PEP 8 constant names on line 130 of `batched_cartpole.py`, and renaming them would change a listing and force every run again for no gain to the reader.

## Reads well

Cut:

- "The starts need one more piece." It said nothing: with placeholders in place of its nouns it still reads, and the next sentence already opens the point.
- "and calls SyncVectorEnv and AsyncVectorEnv vectorizers". A misreading of the source (above) that introduced a term the page never used.
- "about 107 times its time for one" and "1.4 times its time for one", with the two raw times before them. A rerun moved them to 99 to 115 and 1.7, and the paragraph carried five numbers where the template asks for one or none. They became two ratios that repeat: about 100 times, and less than twice.

Briefing leakage. The hardware paragraph follows the commission's decision ("ratios and the shape of the curve are the claim"), but it states it in the article's own words, as a disclosure the page owes, so it stays. I found no clause borrowed from the voice guide's quoted passages.

Recent record. The headline is not "<Method> does X because/by Y". The dek doesn't open on a conditional clause. The last experiment heading isn't "<Count> <things> for/against <thing>". The Why card's closing sentence was shaped like the vector-environments card's ("Given ..., you can ..."), and the rewrite also fixed the script assignment.

Lifted: the Why card now runs in the template's order. It names the problem first, then states the batched step with its Gymnasium name, then gives the lesson's plan and what the reader can do with each script. The draft had the measurement plan before the idea and "Then it writes" out of order. "So the calls are paid once per call" became "runs its few dozen NumPy operations once for the whole batch". Edges checked: every section's first and last sentence, and the takeaway's last sentence, say something specific.

## The experience

I built the page with `nb preview` and captured it with Playwright at 390 and 1,200 px, in light and dark. The redrawn figures have no overlapping labels or clipped text. Fig. 2's half-ceiling marker now sits near 600 copies and the batched ceiling near 24 million, which matches the prose. Fig. 3's labels are rounded to values that repeat, and its bars are to scale from the printed fit.

Prose length by the identity's definition is about 2,213 words, or 2,261 counting the headline, dek and section labels. The writer's draft was 2,166. The increase is the slowdown disclosure, which a reader rerunning `bench.py` needs. That is about 2,200, so I made no further cut.

What it gives beyond its sources: a measured split of one CPU step into fixed and per-copy cost for SyncVectorEnv, AsyncVectorEnv and a batched CartPole. A removal test assigns each part to the call path or to the arithmetic, and the batched CartPole matches SyncVectorEnv bit for bit, which Gymnasium's own CartPoleVectorEnv does not. That agrees with the original-work sentence in `draft-handoff.md`.

## Edits

- Replaced the printed `bench.py` output with editor rerun 1 (`fe-editor/out/bench_1.txt`).
- Replaced the printed `bench.py --noop` output with editor rerun 2 (`fe-editor/out/noop_2.txt`).
- Redrew Figs. 1, 2 and 3 from those outputs (`fe-editor/figs/figs.py`), including the aria-labels.
- Fig. 3: rounded the labels ("about 1 µs", "0.04 µs", "25 µs", "0.7 µs"). "a: the NumPy calls of the physics" became "a: the NumPy calls in the step".
- Dek (meta and page): "0.05 µs" became "about 0.04 µs".
- Why card: reordered to put the idea and its name before the plan, shortened the plan sentence, and assigned the fit and the check to `bench.py` and `check_equivalence.py`.
- Background row 03: PassiveEnvChecker "checks each copy's first reset and first step".
- Orientation: replaced the four raw times and two ratios with "BatchedCartPole is the slower of the two", "about 100 times" and "less than twice".
- Orientation: the hardware sentence now says the VM reports its CPU as an Intel Xeon at 2.30 GHz with 4 logical CPUs.
- Cost model: recomputed the two-point estimates from the new Fig. 1 (≈ 4.8 µs and ≈ 0.06 µs, a near 23 µs) and called them rough values.
- Batched: cut the "vectorizers" clause.
- Batched: cut "The starts need one more piece."
- Batched: "Drawing one start at a time would put a generator call back into every step that has a restart."
- Measuring: "The first step of each `gym.make` copy runs PassiveEnvChecker's checks".
- Measuring: SyncVectorEnv b "about 5 µs", a/b "under 2 copies", "by two copies".
- Measuring: BatchedCartPole b "about 0.04 µs", ceiling "20 to 25 million", a "about 25 µs", "500 to 650 copies", crossing equation recomputed (24.7 + 0.041N = 6.46 + 4.96N, N ≈ 4).
- Measuring: Async "five to six times", CPU/wall "0.5 to 0.9".
- Measuring: added the SyncVectorEnv slowdown seen in some runs, with its effect on the ratio, and that the printed run had none.
- Physics removed: "about 5 µs to about 1 µs", arithmetic "about 0.04 µs", batched a "about 25 µs to under 0.1 µs", "Nearly all ... in its step", Async "change little".
- EnvPool locator: "(arXiv v2, p. 16)".
- Problem 1 answer: "5 + 40 = 45 µs".
- Problem 2 answer: "as `collect` in `vector_gae.py` does".
- Takeaway: "about 0.04 µs", "about 1 µs", "AsyncVectorEnv pays about 30 µs per copy, mostly for the pipe exchange", a "about 25 µs".
- Ran `nb stamp` (words 4,277, 19 minutes, 8 sources; model field "Claude" unchanged).

For the orchestrator: the evidence record gives EnvPool Table 2 as p. 15, and the PDF has it on p. 16. I changed the page to match the PDF.

## Decision

Approve. The argument holds on every rerun, the remaining fixes were edits I could make from the runs and the sources, and the proof shows BLOCK 0 with two warnings confirmed as no-action.
