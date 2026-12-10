# Draft handoff: reinforcement-learning/vector-environments-and-autoreset (writer 01)

## Main idea (30 words)

A vector environment restarts each copy on its own, so the advantage pass must cut every column
at its endings and, under the default next-step mode, drop the reset rows.

## Original work

The lesson replays each copy of a three-hallway vector rollout in a single hallway and checks a
batched GAE against the published `gae()` move by move, under both autoreset modes, then plants
the two boundary mistakes and shows exactly which rows and episodes they corrupt.

## Proof

`nb stamp`, then the brief's `nb check` with links: BLOCK: 0, WARN: 2.

- W-CITE-DENSITY on `orientation` and `cross-check`, left on purpose. Both sections are built
  from runs printed on the page (the `vector_gae.py` and `cross_check.py` outputs), which the
  series prompt says needs no citation.

Prose is about 2,150 words by my count of the rendered page. That count includes the title, the
dek, both cards, captions and problems. It leaves out code, printed output, SVG text, the reading
bands and the sources.

## Runs and checks (all on gymnasium 1.4.0, numpy 2.5.5)

The code is in `writer/01/code/`. `hallway.py` and `gae.py` there are extracted unchanged from
the 12-08 and 12-09 listings.

- Both listings were extracted from the final HTML into an empty directory, next to the
  published `hallway.py` and `gae.py`, and run with `uv run`. Each output matches the printed
  output byte for byte.
- `checks/seed_sweep.py` (run from `code/` with
  `uv run --with gymnasium==1.4.0 --with numpy==2.5.5 python checks/seed_sweep.py`) covers 1,008
  runs: walker seeds 2–29, reset seeds 0/7/100, 3 and 5 copies, (γ, λ) of (1, 0.95), (1, 0.5) and
  (0.99, 0.95), and both modes. Results:
  - `batched_gae` equals the replayed `gae()` on every real move.
  - Under next-step, the reset rows are exactly the rows after endings, and reading `obs[t+1]`
    is never wrong.
  - Under same-step, reading `obs[t+1]` is wrong in exactly the episodes that end at the cap
    alone in a cell other than 0. A cap ending in cell 0 happens to be right (75 such endings).
    The page states this as the one exception, without numbers.
- `checks/async_check.py`:
  - `AsyncVectorEnv` gives the same buffer as `SyncVectorEnv` in both modes.
  - `make_vec` takes the mode through `vector_kwargs`. A top-level `autoreset_mode` raises
    `TypeError` from the hallway's constructor.
- `make_figures.py` draws Figs 1–3 from the same rollouts. Fig 3's endings and reset rows were
  checked against the `cross_check.py` output.
- The figures were looked at in the `nb preview` build with Playwright at 390 px and 1280 px, in
  light and dark. After enlarging the labels and moving Fig 3's axis label, nothing overlaps and
  no arrow stops short.
- The causal claim (a same-step pass goes wrong only by bootstrapping a cut move from
  `obs[t+1]`) has its removal test on the page: the `obs[t+1]` line of `cross_check.py`'s output.

## Decisions and questions for the orchestrator

- **Headline.** "The move that never happened in a vector rollout" is a noun phrase. I chose it
  to break the last four lessons' "<subject> <verb> <consequence>" shape. If the editor wants a
  verb, the fallback is "Gymnasium's default vector step records a move that never happened".
- **Critic.** The critic is the exact values of the 0.8-right walker from `solve`. I did not use
  the +50 critic, per the recent-pattern notes. The seeds are the researcher's (walker 1,
  reset 0), so the endings match `trace_random.py` in the evidence record.
- **Speed.** The page gives no speed figure. One sentence says what `AsyncVectorEnv` does
  (processes, pipes, shared memory, citing its docstring). One more says when it pays off: only
  when stepping a copy takes longer than sending its action and observation between processes.
  That second sentence rests on reasoning, not on a run. Cut it if the editor reads it as a
  speed claim.
- **Mention-only pointers.** gymnax is kept as one sentence, from the addendum: it restarts in
  the same call and uses `info["final_observation"]`, which fits the paragraph on library
  conventions. PufferLib is dropped. It trains only on a GPU and its environments reset
  themselves, so it changes nothing about reading a Gymnasium buffer.
- **Cut for length.** I cut the v1.0 release-notes sentence ("to match EnvPool and
  SampleFactory") and that source.
- **Fact checks.** The Farama post's "Conclusion" quote (curly apostrophe as published) and its
  Next-Step and Same-Step passages were checked against the live page. The Gymnasium line
  locators were checked against the installed 1.4.0 package. The CleanRL lines (ppo.py L162–164,
  L242; pyproject.toml L18) were checked against raw master.
- **No open evidence questions.**
