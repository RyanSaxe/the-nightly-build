# Editorial review: reinforcement-learning/prioritized-level-replay (editor/03)

## Correct

The reader's restatement matches the handoff's main-idea sentence on the score, the ranking, the
near-greedy share at β = 0.1 and the per-rollout starvation. It misses on one point: it says
staleness "guarantees every level at least ρ/N per replay". The floor belongs only to the
longest-waiting level. The page never took the step from that floor to the main idea's "every
level gets rescored", and the 2,000-replay bound in its place did not supply it (reader item 4).
The floor paragraph now takes that step: a level that is not drawn keeps waiting until it is the
longest-waiting, so every seen level is replayed in time. The takeaway says the same. The
main-idea sentence stands, so I left it unchanged in the handoff.

The thesis and claims are the ones editor/02 listed. (1) The score is the critic's error,
averaged over the level's latest episode. (2) At β = 0.1 the top-ranked level holds more than
0.999 of P_S in a pool of any size. (3) With scores fixed through a rollout, a run without
staleness replays about one level per rollout, and staleness floors the longest-waiting level at
ρ/N. (4) The runs show the concentration and the starvation, and PLR reached 0.95 held-out return
no sooner than uniform draws. This round's breaks:

- **Claim 3's per-rollout step had a missing premise (item 2).** "The level ranked first when a
  rollout begins takes 0.999 of that rollout's replays, so a run of R rollouts replays only about
  R levels" holds only if the top rank moves at every rollout's end, and the page never said why
  it would. Nothing measured gives a reason the top level's score falls. So I stated the step the
  page can support and narrowed the claim. Scores change only when a rollout ends, so the top
  level keeps its rank through the rollout. Then its score is replaced by its latest episode's,
  which can rank it lower, as the worked example's 0.47 and 0.05 show. A run of R rollouts
  therefore replays about R levels, or fewer if a level stays first for several rollouts. The
  runs line now says 36 levels, about one per rollout, and the runs section says 61,440 steps is
  30 rollouts. I did not explain the six levels above 30. No run counts replays per rollout or
  records which level ranked first. The 0.001 left to the lower ranks and the tied zero scores in
  the first rollout could each add a few, but that would be an explanation with no run behind it.
  This narrowing is an edit to what the record supports, and it is also a gap in the reporting:
  the page cannot say how often the top rank moved.
- **The score's timing was stated two ways (item 6).** The score section said a score is
  replaced "after each episode", and the staleness section said it arrives when the rollout ends.
  Both are true, of the paper's Algorithm 2 and of the authors' code (S2 train.py line 183). The
  score section now states both, with the train.py cite moved there, and the staleness section
  uses the rollout timing without repeating it.
- **The 2,000 bound did no work (item 4).** I cut it and replaced it with the step above. "With
  ρ = 0.1 every level was replayed" became "replayed at least once", which is all that a
  "levels played at most once" count of 0 shows.
- **The held-out comparison gave no resolution (section 4).** "The two samplers' five runs
  overlap" said nothing about what five seeds can detect. `compare.py` now prints, for PLR and for
  ρ = 0, the gap to uniform in mean steps and 3 standard errors of that gap, √(s_a² + s_b²)/√n,
  computed as the course's lessons on an off-the-shelf agent and on reporting results across
  seeds compute it. No run changed. On seeds 0 to 4 the gaps are +3,277 and +15,565 steps, and 3
  standard errors are 11,625 and 24,406. The page now says five seeds can't resolve gaps this
  small, gives the two thresholds and links the off-the-shelf lesson's 3-standard-error rule. On
  seeds 5 to 9 the thresholds are 14,898 and 20,726 against gaps of +3,277 and +5,325, so the
  conclusion repeats. This is a statement of the runs' resolution from printed output, as the
  brief allowed. It explains nothing about why PLR gained nothing.
- **The ρ = 0 runs in Fig. 2 had no reading.** One sentence now says the median came two rollouts
  later (22,528 against 18,432, and 14,336 against 10,240 on seeds 5 to 9). The threshold sentence
  covers it, so the page doesn't claim the paper's Procgen ablation repeated here.
- **The Rutherford sentence withdrew its own doubt (section 4, item 9).** The agent is now "an
  agent trained by PLR with a different score" (S6 Section 4.2: a PLR-MaxMC agent, per the
  evidence record). The paragraph ends on a verdict the record supports: a straight-line
  correlation can miss the peak at middling success rates that the hypothesis predicts, so the
  0.07 neither supports the hypothesis nor rules it out. The study's prose gives no verdict on the
  L1 score.
- **DummyVecEnv was used without saying what it is (item 8).** It is now "SB3's DummyVecEnv,
  which runs them in turn in one process", cited to its docstring (dummy_vec_env.py lines 17–18,
  "calling each environment in sequence on the current Python process"). The sentence says that
  is why the eight copies can share one sampler.

Reruns. I extracted every listing from the edited page into `editor/03/scratch/run/`, beside the
held-out lesson's `levels.py`. `barriers.py` and `plr.py` reprint their output byte for byte. The
final `compare.py` reprints the step table and the levels and P_replay table byte for byte, and
the page's output block now shows its new gap table (1 min 34 s on 4 cores). `--seeds 5 6 7 8 9`
reprints the handoff's step table, 168 and 0.899. The one `train.py` edit is a comment. I added
an editor/03 note to the handoff's checks.

Citations. I checked dummy_vec_env.py lines 17–18 and 68–71 in the installed 2.9.2 wheel and
in the raw file at tag v2.9.2, and level-replay `train.py` line 183 in the raw file at commit
ccecf45. GitHub's blob pages return 403 from this container's proxy, as in both earlier rounds.
The arXiv hrefs I touched return 200 (2010.03934v4 pp. 3 and 7, 2408.15099v3 p. 21). I removed
three S2 cites along with their sentences (level_sampler.py lines 36–39 and 211 for the NumPy
aside, lines 295–299 for the tie-breaking aside) and updated S2's locator. The Procgen cite drops
Appendix B.1 with the two-games sentence, and S1 still cites B.1 for the ρ = 0 ablation. S3's
locator adds the docstring lines. All four sources are still primary for what they are cited
for. The headline holds: P_replay gives the top level at least 0.9 × 0.999 = 0.899, the runs
ended at 0.900, and "replay" is now defined before the body uses it. The dek's "about four levels
in five" is 164 of 200.

## Reads well

What went, and why:

- "Each barrier length comes up for a sixth of the seeds, so uniform draws give open levels a
  sixth of the episodes and 3- to 5-cell barriers half." It set up a comparison by level kind
  that no result returns to (item 1).
- The two sentences on which info a done step carries. They are implementation detail the main
  idea doesn't use. The point is now a comment on `train.py`'s `_on_step`.
- "On average that level waits at most N/ρ replays, 2,000 for 200 levels at ρ = 0.1." It did no
  work.
- "The second-ranked level gets about 2⁻¹⁰, or 0.001." Nothing on the page uses it now.
- The two-games sentence after the Procgen figures. The reader couldn't place it, and nothing on
  the page builds on it.
- "These runs don't show why PLR gained nothing here." It left the reader nothing to reason from.
  In its place the page says what went unmeasured: `compare.py` doesn't count replays by barrier
  length, so these runs can't say whether PLR favored the levels the agent solved some of the
  time.
- For length, to pay for what the reader's places needed: the NumPy reason in the reset section,
  the authors' tie-breaking in Problem 2's answer, Problem 1's second question on how many levels
  hold 90% of P_S (the problem still asks about a case the lesson didn't work through), part of
  Table 1's caption, and "with the sampler inside a Stable-Baselines3 reset" in the card.

What I added, each for one of the reader's places: the draw, seen and replay definitions moved
to the start of the rank section, the rollout timing in the score section, the stated premise in
the per-rollout step, the step from the floor to every level being replayed, the resolution
sentence, one ρ = 0 sentence, the Rutherford verdict, "the paper's case for this score" to tie the
hypothesis to the score, and what DummyVecEnv is. Each new sentence is plain and short, as the
voice guide asks. None of them borrows phrasing from the commission or the voice guide's quoted
passages. The headline, dek and headings are unchanged, so there is nothing new to compare with
the recent record.

## The experience

Prose word count of the rendered page: 2,239 words, counted as editor/02 counted (cards, body
paragraphs, captions, legends, table cells, problems and answers; no code, output, equations,
drawing text, reading bands, sources, headings, headline or dek). The same count gave 2,206 for
editor/02's page, so the net change is +33. Headings add 42, and the headline and dek 47.
`nb stamp` gives 4,842 words and a 21-minute read.

I built the page with `nb preview` and captured it with Playwright at 1280 px and 390 px, in
light and dark, with the `compare.py` details opened as well. There were no console errors.
Table 1 and the `compare.py` output scroll sideways inside their panels on a phone, as before,
and the new gap table lines up under its headers. The site's sticky header overlaps a few
element captures, which is the capture method and not the page.

The reader's places, with the action taken on each:

1. Level kinds never pay off: cut the promise in the barrier section, and stated that the runs
   don't count replays by barrier length. I added no breakdown, because it would be a third result
   (the series limit, and the commission's decision after editor/01 on a similar measurement).
   The reader's explanation that uniform leaves little room is not on the page, because no run
   tests it.
2. "About R levels": corrected and narrowed, as under Correct. "30 rollouts" is now on the page.
3. Draw, replay and seen: defined at the body's first use. The card now says PLR ranks levels
   "whenever it replays a level it has played before". When the whole pool became seen is not on
   the page, because no run prints it.
4. The 2,000 bound: cut, and replaced with the step that answers the reader's question.
5. "As the staleness derivation predicts": now "as scores that change only between rollouts
   predict".
6. Two statements of when a score updates: both now sit in the score section.
7. The worked example's consequence: kept, and now used in the per-rollout step. The page doesn't
   judge whether latest-episode scoring is a weakness, because nothing in the record shows that.
8. "In one process": DummyVecEnv defined, and the shared sampler tied to the shared process.
9. "A PLR variant": named as PLR with a different score. I didn't name MaxMC, which would need
   its own definition.

Sections the reader could skip: the barrier section stays, because it is the lesson's case and
`barriers.py` must be printed for `compare.py` to run. Only its uniform-share sentence went. The
hypothesis and Rutherford paragraph stays, because the commission requires both. It is now tied
to the score and ends on a verdict. The DummyVecEnv info sentences are cut. The Procgen paragraph
stays, because the commission requires the paper's Procgen and MiniGrid results beside the null
result, and the sentence the reader couldn't place is cut. Background item 04 stays for the
autoreset sentence.

Results reported without meaning: Rutherford now has a verdict. The Procgen figures stay as
context with the budget for scale, and no explanation of the difference, since no run gives one.
The ρ = 0 runs have one sentence. The five-seed comparison now has its threshold. The 0.900 now
states its consequence, "so even with staleness nine replays in ten go to the level ranked first",
with no claim that this explains the null result. "Every level was replayed" now says "at least
once" and stops there, since no run prints how often.

What the page gives beyond its sources: from the paper's Eqs. 3 and 4 it derives what the paper
never states. β = 0.1 gives one level more than 0.999 of P_S in any pool, so with scores updated
once per rollout a run without staleness replays about one level per rollout. Staleness floors
the longest-waiting level at ρ/N, so every level is scored again. The page then checks the
concentration and the starvation in its own SB3 runs and reports the held-out comparison at the
resolution five seeds allow. This matches the handoff's original-work sentence. The headline,
read last, holds.

## Edits

- Why card: PLR ranks levels "whenever it replays a level it has played before". Cut "with the sampler inside a Stable-Baselines3 reset".
- Barrier section: cut the sentence on uniform draws' shares by barrier length.
- Score: "After each episode on level i, it replaces" became "Each new episode on level i replaces". Added the rollout-end timing in the authors' code and `train.py`, with the S2 train.py line 183 cite moved here.
- Score: the hypothesis now opens as "the paper's case for this score". The agent is "trained by PLR with a different score". The last sentence now gives the verdict on 0.07.
- Ranks: new opening paragraph defining draw, seen and the replay decision (moved from the end of the staleness section, with its S1 cite). "PLR turns scores" became "To pick the level to replay, PLR turns scores".
- Ranks: cut "The second-ranked level gets about 2⁻¹⁰, or 0.001."
- Staleness: rewrote the per-rollout step (fixed rank through a rollout, rescore at its end, tie to the worked example, "about R levels, or fewer if a level stays first for several rollouts"), and split the paragraph before "The rest of the pool keeps the scores of its first episodes."
- Staleness: "floor under the level drawn longest ago" became "floor under the longest-waiting level, the one drawn longest ago".
- Staleness: replaced the N/ρ = 2,000 sentence with "A level that is not drawn keeps waiting until it is the longest-waiting, so every seen level is replayed in time, whatever its score."
- Table 1 caption: shortened. P_replay now at β = 0.1 and ρ = 0.1.
- Reset: cut the NumPy reason and its S2 cite. Named DummyVecEnv as running the copies in turn in one process (new S3 cite, docstring lines 17–18), and tied the shared sampler to the shared process. Cut the two sentences on a done step's info.
- `train.py`: one comment line on `_on_step` about a done step's info. No code changed.
- `compare.py`: prints the gap to uniform in mean steps and 3 standard errors of the gap for PLR and ρ = 0. Reran on seeds 0–4 and replaced the output block with the rerun's. Reran on seeds 5–9.
- Runs: "61,440 steps, 30 rollouts". Added the 0.900's consequence. "As the staleness derivation predicts" became "as scores that change only between rollouts predict". "Every level was replayed" became "at least once".
- Runs: added the ρ = 0 median sentence and the resolution sentences with the link to the off-the-shelf lesson's seeds section. Replaced "the two samplers' five runs overlap" and "These runs don't show why PLR gained nothing here" with those sentences and the statement that the runs don't count replays by barrier length.
- Runs: cut the two-games sentence. The Procgen cite drops Appendix B.1.
- Problem 1: cut the 90%-of-P_S question and its answer. Problem 2: cut the authors' tie-breaking sentence and its S2 cite.
- Takeaway: added "so every seen level is replayed in time".
- Background row 03: adds the 3 standard errors a gap should span.
- Sources: S2 locator now level_sampler.py lines 120–126 and train.py line 183. S3 locator adds dummy_vec_env.py lines 17–18.
- Handoff record: appended "Editor/03 notes on the checks".
- Ran `nb stamp`: 4,842 words, 21-minute read, 4 sources.
- Final proof, with and without `--check-links`: BLOCK 0, WARN 1 (W-CITE-DENSITY on the orientation section, which holds only a printed run and a linked lesson, so the series prompt asks for no action), PUBLISHABLE.

## Decision

approve. Every place in the second reader report is cut or corrected, every number on the page
matches a rerun, and no required change remains.
