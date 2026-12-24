# Draft handoff: reinforcement-learning/fast-environments (writer 01)

## Main idea (lesson identity, 29 words)

A light environment's step costs mostly the calls it makes, not its arithmetic, so one step over arrays of N copies pays those calls once instead of N times.

## Original work

The lesson fits time per call = a + bN for SyncVectorEnv, AsyncVectorEnv and a batched NumPy CartPole on one CPU, then removes the physics (`bench.py --noop`) to assign each part of a and b to the call path or the arithmetic.

## Proof

`nb check ... --series reinforcement-learning --repo /home/user/the-nightly-build` (links checked): BLOCK 0, WARN 2, PUBLISHABLE. Both warnings stay on purpose:

- W-CITE-DENSITY, section `cost-model`: the section is the derivation of S(N) = N/(a + bN), its ceiling 1/b and half-ceiling a/b. The series prompt says a derivation section needs no action on this warning.
- W-PLACEHOLDER, `GRAVITY MASSCART MASSPOLE LENGTH`: these are the Python constant names on one line of `batched_cartpole.py`. They are code, not a placeholder. Renaming them would change a listing and force every timing to be rerun and every number to be updated.

Prose length by my count of the rendered page (the identity's definition: no code, output, equations, SVG text, reading bands or sources): about 2,165 words. The stamp's 4,225 includes code.

## Code and runs

All four listings are printed in full and run as printed with `uv run` (Python 3.13.18, Gymnasium 1.4.0, NumPy 2.5.5). I pulled each listing back out of the HTML, diffed it against the file that produced the printed output (identical), and reran `check_equivalence.py` from the extracted copy (output identical). `bench.py` takes 44 s and `bench.py --noop` 34 s here. The printed bench outputs come from one designated run made before any of the extra runs below. A rerun prints different digits. If the editor reruns and swaps the output in, the prose numbers and Figs. 1 to 3 have to follow. `fe-writer/figs/figs.py` redraws all three figures from the two output files.

Throwaway code is in `/tmp/claude-0/-home-user-the-nightly-build/ebd909d0-213b-54bc-975d-d4091590fd48/scratchpad/fe-writer/checks/` (plus `fe-writer/fe/t1.py`).

### Seed and cell checks

1. **Other seeds** (`bench_seed.py`, i.e. bench.py with the seed as an argument; seeds 1 and 2, both modes). Batched a 24.4 / 24.8 µs, b 0.0407 / 0.0412 µs. Sync b 5.23 / 7.85 µs. Async b 26.6 / 25.2 µs. No-op: Sync b 1.32 / 0.81 µs, Async b 30.6 / 29.8 µs, batched a 0.07 / 0.04 µs. The ratio of the ceilings ran 129× / 190×. The seed-2 CartPole run was slow for every SyncVectorEnv point (1,951 µs at N = 256 against about 1,270 elsewhere), which looks like a slow phase of the VM, not the seed. Conclusions unchanged.
2. **Repeats of the printed bench.py, same seed** (three runs from `checks/`, plus two earlier runs of the same code at block 64). Sync b 5.26, 6.46, 5.17, 5.10 µs (printed run 4.93). Batched b 0.0432, 0.051, 0.0417, 0.043 µs (printed 0.0527). Batched a 24.8 to 28.8 µs. Batched a/b 506 to 654. Async b 28.7 to 31 µs, a 75 to 81 µs. Ceiling ratio 94× to 129× (printed 94×, so the page says "about 100 times"). The prose rounds to this spread.
3. **Where the noise sits** (`noise.py`). Inside one process, 110 back-to-back measurements over 50 s held Sync at 5.0 to 5.2 µs per copy and batched N = 4,096 at 184 to 194 µs. The spread is between processes, which is why the page tells the reader to run bench.py more than once. Turning `gc` off changed nothing (`sync_var.py`).
4. **Equivalence over other seeds and sizes** (`eq_seeds.py`). Seeds 1, 2, 3, 7, 123 × N = 1, 3, 32 × block 1 and 32, 3,000 calls each: identical on every call, through falls and 500-step cuts.
5. **Floating point** (`fe/t1.py`). NumPy 2.5.5's `np.cos` and `np.sin` gave bit-identical results for scalars, 1-element arrays and long arrays over 200,000 values on this AVX-512 CPU. The exact `==` check depends on that. I did not test another NumPy build.

### Removal tests

6. **Physics removed** (on the page, `bench.py --noop`). Sync b 4.93 → 1.0 µs. Batched a 26.7 → 0.024 µs. Async a and b barely move (81 → 67 µs, 30.9 → 28.9 µs). This supports the cause claims: the per-copy call path costs about 1 µs, CartPole's step costs about 3.9 µs, batched a is the physics' NumPy calls, and Async's cost is the exchange.
7. **Block draws removed** (`block_check.py`). With `block=1` (one generator call per restart), batched b rises to 0.13 to 0.17 µs, against 0.038 to 0.043 µs for blocks of 16 to 64. The page states the design reason without a number ("would put one Python call per restart back into every step"), so the number stays here.

### Worst case for the explanation

8. **Heavy, compiled per-copy work** (`heavy.py`: a 48×48 `np.linalg.solve` per copy, scalar in SyncVectorEnv and batched over N). Sync 16.6 µs per copy against batched 10.4 to 10.9 µs, a gain of 1.5 to 1.6×. That fits the model (b is the Python path plus the compiled work) and EnvPool's 1.27 to 1.87× on heavy simulators. Problem 1 on the page works this case with the model.
9. **N = 1**, where batching has nothing to spread. The batched form is slower (27.8 µs against 11.6 µs), as a + b predicts. The fitted lines cross at about 4 copies. This is on the page.

## Evidence handling

- Gymnasium's "order of magnitude" and "thousands of times" claims are not cited, per the commission. The page reports its own ratio.
- Scope (contradiction 2): EnvPool's Table 2, 1.27 to 1.87× at N = 1 on the laptop.
- Async can beat Sync (contradiction 3): Gymnasium's Fig. 3 is cited for the qualitative point only (faster on the M3 MacBook Pro, slower on Colab).
- N = 1 penalty (contradiction 4): on the page, as part of the one sweep result.
- Fall at very large N (contradiction 5): the sweep stops at 65,536 copies, where the rate is flat (17.9M to 17.5M). The page says nothing about a fall.
- CartPoleVectorEnv's single generator (contradiction 6): on the page, as the second line of the equivalence check.
- `process_time` (contradiction 8): on the page, as the CPU/wall column (0.51 to 0.90 for Async).
- The "linear speed-up" docstring (contradiction 7): drafted, then cut for length.
- Mention-only items: PufferLib is a Go deeper row only. JAX and GPU speed claims are not mentioned.
- Hardware: the page names the cloud Xeon, its 4 logical CPUs and the versions, and says it isn't a laptop.

## Open questions

None that block the draft.

Note for the orchestrator: the session scratchpad is shared. At 07:03 my preview wrote into `scratchpad/site/` and my screenshots into `scratchpad/shots/`, which another agent was already using. Their images are untouched. `site/` and possibly `shots/visible.txt` were overwritten, and that agent may need to rebuild them. All my files are now under `scratchpad/fe-writer/`.
