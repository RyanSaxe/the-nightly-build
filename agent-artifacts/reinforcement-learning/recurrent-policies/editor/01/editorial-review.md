# Editorial review: reinforcement-learning/recurrent-policies (editor/01)

## Correct

Thesis, from the draft alone: a recurrent policy acts on a state it carries through the episode, and
PPO can train one only if the update replays each copy's column in row order from the state stored at
the rollout's start, zeroing the state after each reset row. Then every ratio is exactly 1 before the
first step, and the gradient stops at row 0.

The claims under it, and how each held:

1. A k-frame stack can act on a once-shown cue only while L < k. From L = k on it turns right with
   probability exactly 0.5, whatever it learned. The derivation on the page is sound. `runs.py`, rerun
   as printed, gives byte-identical output: 0.50 at every L ≥ 4 in seeds 0–4. On unused seeds 5–9 the
   stack scores 0.94–0.99 at L ≤ 3 and 0.50 at L ≥ 4, and the LSTM 0.99–1.00 at every L.
2. The ratio needs the stored state. `rppo.py` and `rppo.py --zero-state`, rerun as printed, match the
   page exactly: max |r − 1| is 0.00e+00 in all 60 updates from the stored state and reaches 173 from
   zeros, and both end at 0.99. A spot check on seed 1 gave 0 against 2,180, with both runs ending at
   1.00, which agrees with the handoff's check 2.
3. Under next-step autoreset the zero goes in after the reset row, and the reset row's value stays the
   bootstrap for a truncated move. Held against the vector-environments lesson's definition of the
   reset row and against `after` and the `values[1:]` bootstrap in `rppo.py`.
4. The gradient runs back to the episode's first row or row 0, whichever is later. A turn whose cue
   lies in the previous rollout gives no gradient for writing the cue, and about one episode in twenty
   is split. I recomputed the share: 78 of every 102 boundary positions fall between a cue and its
   turn, against about 15 episodes per column per rollout, which gives 5.1%. A simulation gave 5.05%.

The gradient-window paragraph does not overreach. It states what the recursion shows, says the stored
state still carries the cue to the turn, and claims nothing about learning past the window. That fits
the handoff's check 4, where some runs learned with no rollout holding both cue and turn.

Breaks, and the fix for each:

- "the hidden state of the frame-stacking lesson, the part of the environment an observation leaves
  out." That lesson defines the hidden state as the cell and the speed together, which is the full
  state. Rewritten to match.
- "Within an update h̄ stays what θ_old computed." In `rppo.py`, h̄ is the state left by the previous
  rollout's last row, so the previous rollout's weights computed it, not θ_old. Rewritten.
- "Each seed passes 0.9 at L = 2 to 12 within seven updates." The spread is 5–7 updates in the printed
  seeds and 5–9 in seeds 5–9, so seven doesn't hold at that precision. Rounded to "within ten updates".
  In all ten seeds the longest corridors pass first and L = 1 passes last.
- "since one cell applied at every corridor row carries the cue for all of them." This explains a run
  result by a cause the lesson never removes and cannot test here. It also doesn't explain the
  longest-first order it sits beside. Cut. This narrows the claim to what the record supports. The
  reporting is not thin, because the run itself still stands.
- "Longer waits still make the cue harder to learn." It followed the page's own runs, where the longest
  corridors were learned first, so it read as a contradiction. The sources show the cost at corridors of
  50 to 70 (Bakker) and memory lengths of 250 (Ni et al.). Narrowed to "Much longer waits do make the
  cue harder to learn." "Learned values online in place of PPO" became "learned advantage values online"
  (record: Bakker pp. 1477–1479).
- Go deeper, row 02 said the 37-details section links "the lines that do it in openai/baselines and
  CleanRL." I opened the section. It links openai/baselines lines and shows a diff of a single-file
  Atari PPO from the blog's own repository. It links no CleanRL lines. Rewritten to say what it has.

Citations. I opened every printed address. Bakker's PDF at #page=5 and #page=6 lands on pp. 1479–1480
with the T-maze setup, the four moves, Fig. 3, the 80% criterion and "perfect performance up to N = 50".
The AAAI DRQN PDF at #page=3 lands on p. 31, Flickering Pong, and on p. 32 the 10-frame DQN "still
struggles" while DRQN exceeds 10 of 21. The CleanRL blob URL at fe8d8a0 loads the file in Chrome. I
checked its line ranges against the raw file at the same commit: 51–63 are the four defaults, 140–158
are `get_states`, and 296–311 cut minibatches by environment. Ni et al. v4 at #page=8 lands on p. 8
with the quoted "start to falter at a memory length of 250". The OpenReview forum URL gives curl and
headless Chrome a browser-verification page, as the researcher recorded. It is the canonical address,
so it stays. Every Go deeper link loads.

`data-nb-kind`: all five sources are primary, since each is the authors' own experiment or the project's
own code describing itself. The page claims no independent secondary.

Labels. Under the headline's claim, the code does exactly what it says. Fig. 1 matches the output of
`tmaze.py`. The heading "Twelve lengths for the LSTM, three for the stack" matches `runs.py`.

The two W-SENTENCE-DENSITY warnings are false positives, as the writer said. I ran the proof's own
sentence splitter over the page. The 41-word item is the KaTeX source of the ratio-with-replay equation
and the 43-word item is the gradient recursion. No prose sentence trips the check.

## Reads well

The dek repeated the recent record. "The LSTM it trains holds a cue for corridors of up to 12 moves, and
a four-frame stack is right only half the time once the corridor reaches four moves" is the measured
LSTM-against-stack contrast that four of the last six headlines carried, moved down into the dek. "Up to
12 moves" also read as a limit, though 12 is only the longest corridor trained. The new dek carries what
the headline leaves out, the reset-row rule and the exact match: "With the state zeroed after each reset
row, the replay matches every probability a T-maze rollout used until the update's first step."

The headline stays. For a lesson whose one idea is a method, the method is the finding. The derivation
shows the ratio needs it, the run checks it, and the headline puts subject and verb first. It carries no
measured contrast and no "where X needs Y", which breaks with the recent headlines.

What went:

- "since one cell applied at every corridor row…": an untested cause (see Correct).
- "The diagram is conceptual": vague. It now says the episodes are drawn for illustration, not taken
  from a run.
- "Longer waits still make the cue harder to learn": this sentence had taken the commission's own
  phrasing ("still gets harder with L"). The point belongs to the article and is sourced, so I rewrote
  it in narrower words.

What I lifted:

- The DRQN precedent now sits beside "the turn can depend on the cue at any L", which it illustrates.
  The description of `Agent` then runs straight into "Training is the hard part".
- The hidden-state distinction is split into two sentences.
- The R2D2 paragraph now opens on what h̄ is to the update before it gives the pointer.
- "As episodes get long against the rollout" became "get longer relative to the rollout".

Edges: I read the first and last sentence of every section, card and component out of order, and the
takeaway's last sentence. None filled a slot. The bookend openers don't reuse the recent ones. The
headings take five different shapes. No clause borrowed from the voice guide's quoted passages
survives.

## The experience

I built the page with `nb preview` and captured it with Playwright (system Chrome) at 390 and 1280 px,
light and dark. The page has no horizontal scroll and all eleven KaTeX blocks render. Every figure is
legible. Fig. 2's legend is small on a phone but readable. Fig. 3's markers sit on the means in the
output of `runs.py` (0.98, 0.98, 0.94, then 0.50; LSTM 0.98, then 1.00), which I checked against the
SVG coordinates. Its caption gives a label, and the interpretation stays in the prose.

Prose on the rendered page comes to 2,131 words. That counts the cards, body, captions, legends,
problems and details summaries. It leaves out the headline and dek, equations, code, printed output,
SVG text, the reading bands and the sources. It is under the 2,200 ceiling.

The replay section is the longest, because it prints `rppo.py` whole, and it needs to. No section
needs a new component.

What the piece gives beyond its sources: it works out where the zero belongs under Gymnasium's
next-step autoreset, after the reset row so the truncation bootstrap survives. It turns the stored state
into a check anyone can repeat, a ratio of exactly 1 against 174 from zeros. And it measures the
frame-stack limit that no source ran. That matches the handoff's original-work sentence.

## Edits

- Dek rewritten, in the header and in nb-meta.
- Recurrent-state section: hidden-state gloss corrected and split into two sentences.
- Recurrent-state section: DRQN sentences moved into the preceding paragraph; the `Agent` description
  joined to "Training is the hard part".
- Fig. 2 caption: "The diagram is conceptual" replaced with "The episodes are drawn for illustration, not
  taken from a run."
- Replay section: "get long against the rollout" became "get longer relative to the rollout".
- Gradient section: the R2D2 paragraph's opener now says h̄ is the one state the replay never
  recomputes, computed with the previous rollout's weights.
- Lengths section: "within seven updates" became "within ten updates".
- Lengths section: cut "since one cell applied at every corridor row carries the cue for all of them".
- Lengths section: "Longer waits still make" became "Much longer waits do make"; "learned values online
  in place of PPO" became "learned advantage values online".
- Go deeper 02: description corrected to what the 37-details section links and shows.
- `nb stamp` rerun: words 4,828, 21 minutes, 5 sources.
- No code changed. I reran `tmaze.py`, `rppo.py`, `rppo.py --zero-state` and `runs.py` as printed
  (identical output), plus seeds 5–9 of `runs.py` and seed 1 of both `rppo.py` modes off the page.

## Decision

Approve, after the direct edits above. No change needed a new argument. The proof gives BLOCK 0, WARN 2
(both KaTeX false positives), PUBLISHABLE.
