# Editorial review: reinforcement-learning/vector-environments-and-autoreset (editor/01)

## Correct

Thesis, from the draft alone: under Gymnasium's default next-step autoreset, the row after each
episode ending is a restart that no move produced, so an advantage pass over a vector rollout has
to drop that row and cut each column at its endings. Under same-step autoreset the row is gone,
but the ended episode's last cell moves into `info["final_obs"]`.

Claims under it, and how each held:

1. Under next-step, the call after an ending skips the action and returns the new episode's first
   cell with reward 0 and both flags False, while `obs[t+1]` at the ending row is the episode's
   last cell. Held. I checked it against `SyncVectorEnv.step` in the installed 1.4.0 package (the
   NEXT_STEP branch, L293–307) and confirmed that the raw v1.4.0 file on GitHub is byte-identical,
   so every printed line locator lands on the right lines. Every number in Fig. 1 and the
   row 18–21 printout matches a fresh run.
2. Under same-step, the last cell lives only in `info["final_obs"]`, an object array with `None`
   for copies that did not end, and reading `obs[t+1]` corrupts every move of each episode that
   ended at the cap alone. Held: L318–334 and `_add_info` L304–309. The 100 of 192 moves are
   exactly five capped episodes of 20 moves.
3. A batched GAE that respects both rules equals `gae()` run on each copy's moves replayed in a
   single hallway, with a gap of exactly 0. Held. I extracted both listings from the HTML into an
   empty directory with the published `hallway.py` and `gae.py`, ran them with `uv run`, and both
   outputs match the page byte for byte. I reran the writer's `seed_sweep.py`: 1,008 runs and no
   failures, so "other seeds, five copies, and other values of γ and λ" stands.
4. CleanRL's `ppo.py` would train on reset rows under 1.4.0's default. Held against raw master:
   `SyncVectorEnv` with no mode at L162–164, `gymnasium==0.29.1` at pyproject L18, and the full
   index range at L242. Its GAE loop masks only with `dones[t+1]`, so a reset row bootstraps from
   `values[t+2]` and stays in the batch.

Breaks: none in the facts. One imprecision: row 20's TD error was printed without γ
(`0 + v̂(0) − v̂(6)`), although γ is only set to 1 later, in `cross_check.py`. I added the γ.

I opened every href as printed. Each GitHub blob link lands on the v1.4.0 file view through
WebFetch, though curl gets a 403 from github.com. The Farama post, the SB3 2.9.2 page, gymnax's
home and Concepts pages, the CleanRL file and Towers' blog post all load. The quoted passages
match: the Next-Step sentence, the "Conclusion" sentence with its curly apostrophe, SB3's
`terminal_observation` bullet, gymnax's same-call reset and `final_observation`. The Go deeper
claim that both `compute_gae` listings allocate with `np.zeros_like((rollout_length, num_envs))`
is correct. All eight sources are marked primary, and each is the document that owns its claim:
Gymnasium's source and its maintainer's post for Gymnasium, SB3's docs for SB3, gymnax's docs for
gymnax, CleanRL's source for CleanRL. No claim leans on independent corroboration.

The async sentence. The draft said `AsyncVectorEnv` "pays off only when stepping a copy takes
longer than sending its action and observation between processes", which rested on reasoning
alone. The commission asks for when async pays, and requires a run on this machine for any
speed claim. I timed it here (4 CPUs, three copies, 2,000 calls each, script at
`editor/01/checks/async_timing.py`). With nothing added to the hallway's step, sync took 27 µs
per call and async 214 µs. Async broke even when each step had about 100 µs of busy-wait added,
and at 1 ms per step it took half sync's time. That run bears out the condition. I kept the
condition, tied it to what each call does, and added one sentence applying it: a hallway move
takes far less than the exchange, so the listings use `SyncVectorEnv`. The page prints no timing
number, because a third result would break the two-result limit. The run backs the sentence the
way the seed sweep backs "other seeds".

## Reads well

Cut:
- "and a batch that kept them would train on all nine": says nothing. The paragraph had already
  said the rows have no counterpart, and the next sentence has the substance.
- "states the default in one sentence": the writer rating the quote's economy. It is now
  "describes the default".

Repeated the recent record:
- Section 1's heading "Copies 0 and 2 spend row 20 restarting" had the "<quantity> <verb>s"
  shape the commission flags. It is now "Copy 0's jump from cell 6 to the start", a noun phrase
  that names what the section shows.
- "Under next-step autoreset, the batch leaves out each reset row" copied 12-09's
  "<modifier>, the X verbs" heading shape ("Run backward, the sum starts...", "With γ = 1, an
  error..."). It is now "Next-step autoreset adds a row the batch must drop", which parallels the
  next heading, "Same-step autoreset moves the last cell into info". The two modes are parallel
  items and should read that way.
- The dek was another long "X, so Y only once Z" sentence carrying a result, close to the three
  deks the commission flags. The new dek is a short imperative followed by its result.

Fixed for a reader from a link:
- The card's "Each copy's column of the buffer" used "the buffer" before anything defined it. It
  now reads "The moves then form a table with one column per copy". The card also named
  "next-step" without saying it was the default mode, so the default sentence now names it.
- The first body mention of `gae.py` now links the GAE lesson. The later sentence that carried
  the link no longer does.
- "the walker's policy" named a code identifier the prose never introduced. It is now "the
  agent's policy", the word the rest of the page uses.
- "The agent moves right with probability 0.8" could be read as the net drift. In the hallway's
  terms a move can slip, so the line now says "picks right", which matches "picks an action" two
  paragraphs later.
- "three calls of make(cap=20)" is now "three functions that each call make(cap=20)", since the
  list holds functions.

The voice is close to the guide: plain sentences, the purpose of each step stated first, one
worked case returned to throughout. I found nothing lifted from the briefing or from the
voice-guide passages, and no edge sentence failed the placeholder test after the cuts above. The
takeaway's last sentence names the check and its result.

## The experience

The three figures match the printed output row for row. Fig. 3's bars agree with every ending and
reset row in `cross_check.py`'s output. I checked each figure at 390 and 1280 px in light and
dark. Nothing overlaps, no arrow stops short, and the page does not scroll sideways at 390 px.
Fig. 3's labels were 8–9 units in a 400-unit viewBox, about 7 px on a phone. I raised each by one
unit, and the legend still fits. Its aria-label called the reset-row mark "black" and the outline
"red". Neither holds in dark mode, so the label now describes shape. A reader comparing Fig. 3's
two panels would wonder why the episodes stop lining up. The caption now says that a copy's two
rollouts agree up to that copy's first ending, which the output shows.

Prose is about 2,230 words by my count of the rendered page, excluding the title, dek, code,
output, SVG text, the reading bands and sources. That sits at the template's 2,200 line, with
about 30 words added by this review. I found no whole idea that could go without losing the
commission's async sentence, its SB3 pointer, or the CleanRL case.

What the piece gives beyond its sources: Towers' posts and the 1.4.0 source state the rules for
each mode. The lesson replays every copy in a single hallway, shows a batched GAE matching the
published `gae()` exactly under both modes, then plants the two boundary mistakes and names the
rows and episodes each one corrupts. That matches the writer's original-work sentence.

Headline. The writer's "The move that never happened in a vector rollout" has no verb and
overreaches: same-step and SB3 rollouts contain no such move. I chose "Gymnasium's default
autoreset records a move that never happened", which names who, the mode and the surprise in 9
words. It is shorter than the last four 10–15-word headlines. It shares a possessive opening with
12-09's headline, which I accept because its verb and length differ.

## Edits

- Headline (title, nb-meta, h1): "Gymnasium's default autoreset records a move that never happened".
- Dek (nb-meta, dekline): "Leave that move out of the batch, and advantages from three hallway copies stepped together match the single-hallway pass exactly."
- Why this matters: "Each copy's column of the buffer then holds..." became "The moves then form a table with one column per copy, and each column holds...".
- Why this matters: "Gymnasium's default mode restarts" became "Gymnasium's default mode, next-step autoreset, restarts".
- Heading 1: "Copies 0 and 2 spend row 20 restarting" became "Copy 0's jump from cell 6 to the start".
- Orientation: "The agent moves right with probability 0.8" became "picks right".
- Orientation: the GAE-lesson link now sits on the first mention of `gae.py`. Removed it from the next-step section's `gae()` sentence.
- Vector step: "three calls of make(cap=20)" became "three functions that each call make(cap=20)".
- Vector step: the async sentence now reads "Every call still sends each copy its action and waits for its reply, so AsyncVectorEnv pays off only when stepping a copy takes longer than that exchange." Added: "A hallway move takes far less, so the listings here use SyncVectorEnv." Backed by `editor/01/checks/async_timing.py`.
- Heading 3: "Under next-step autoreset, the batch leaves out each reset row" became "Next-step autoreset adds a row the batch must drop".
- Next-step: "states the default in one sentence:" became "describes the default:".
- Next-step: the TD error is now "0 + γv̂(0) − v̂(6)".
- Cross-check: "runs in about a second" became "runs in under a second". A fresh run took 0.24 s.
- Cross-check: "the walker's policy" became "the agent's policy".
- Cross-check: cut "and a batch that kept them would train on all nine". Joined the sentence before it to the range.
- Fig. 3: SVG text sizes up one unit (9→10, 9.5→10.5, 8.5→9.5, 8→9).
- Fig. 3: the aria-label no longer names colors and says "cap alone".
- Fig. 3: added the caption sentence "A copy's two rollouts agree up to that copy's first ending."
- Takeaway: "reads each move's own last cell" became "reads the cell each move reached".
- Reran `nb stamp`: words=4041, reading_minutes=18, sources=8. The proof with links gave BLOCK: 0, WARN: 2 (W-CITE-DENSITY on `orientation` and `cross-check`, both run-only sections the series prompt exempts).

## Decision

approve: every claim held against its source and a fresh run, and the fixes were edits to labels,
headings and phrasing, with no change to the argument.
