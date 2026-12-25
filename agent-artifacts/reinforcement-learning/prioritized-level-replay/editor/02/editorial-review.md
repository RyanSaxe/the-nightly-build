# Editorial review: reinforcement-learning/prioritized-level-replay (editor/02)

## Correct

The reader's restatement matches the handoff's main-idea sentence: PLR scores a level by its
latest mean |GAE|, draws by rank, is nearly greedy at β = 0.1, and needs staleness so that every
level is scored again. One slip in it came from the page. The reader wrote that "almost every
replay" goes to the top level and quoted 0.999 of P_S, which is the ρ = 0 figure. The page never
said which level that is or how long it keeps the top rank (reader item 3), so the reader could
not tell what "one level" in the headline meant. The fix is below. The main-idea sentence still
stands, so I left it unchanged in the handoff.

The thesis and its claims are the ones editor/01 listed. (1) The score is the critic's error
against its target, averaged over the latest episode. (2) At β = 0.1 the top-ranked level holds
more than 0.999 of P_S in a pool of any size. (3) Without staleness, a level that ranks low is
not scored again, and staleness gives the longest-waiting level at least ρ/N of every replay.
(4) The runs show the concentration and the starvation, and PLR reached the held-out target no
sooner than uniform draws. This round's breaks:

- **Claim 3, the starvation argument, was wrong in its numbers (reader items 3 and 4).** The
  page said the second-ranked level waits more than 1,000 draws and the tenth more than 10^10,
  "while the levels ranked above it keep their scores". In `train.py`, and in the authors' code
  (S2, train.py line 183), every level whose episode ended in a rollout gets its new score when
  the rollout ends. The top level is rescored every 2,048 steps, so that condition fails at
  every rollout and the wait figures don't describe a run. The argument that holds is: at ρ = 0
  the level ranked first when a rollout begins takes 0.999 of that rollout's replays, so a run
  of R rollouts replays about R levels. `compare.py`'s runs are 30 rollouts long and replayed
  36 levels on average (200 − 164), and 32 on seeds 5 to 9 (200 − 168). Both counts come from a
  column the existing runs already print. I replaced the wait figures with this argument and
  moved the "scores change when a rollout ends" sentence from the reset section into it, which
  states the consequence item 4 asked for. This is a correction to one step of the central
  explanation, not a new experiment.
- **Two sentences about the critic did not hold for this agent (reader item 1).** "On a level
  the agent always solves, the critic learns the return... On one it never solves, the critic
  learns to predict 0" was written as fact. `train.py`'s critic sees only the six-number view
  (`levels.py`), which many levels and cells share, so it cannot learn a separate value for
  each level. I cut both sentences and gave the reasoning to the paper. The Value Correction
  Hypothesis now covers both ends in the paper's words (S1 p. 4; I checked "stationary value
  targets signaling failure" in the v4 PDF).
- **"The runs agree with both derivations" claimed more than the runs showed (item 2).** The
  0.900 follows from the arithmetic Table 1 already shows. The 77% of a rollout's episodes was
  well short of 0.9, and nothing checked why. The N/ρ = 2,000 wait was never measured. The
  paragraph now says the 0.900 matches A in Table 1, and the check of the starvation argument
  is 36 levels in 30 rollouts. The 77% and its column are gone from the page and from
  `compare.py`. I reworded the 2,000 as a bound on the average wait ("on average... at most
  N/ρ"), which is what the floor gives, and the page no longer says the runs test it.
- **"Without staleness the median rose to 22,528 steps" (item 8).** That is two evaluations
  behind PLR's median at five seeds. On seeds 5 to 9 the gap is one evaluation. The lesson
  draws no conclusion from it, so I cut it. Fig. 2 still shows those runs.
- **Fig. 2's dot at 61,440 (item 8).** `compare.py` prints "never" for a run that misses 0.95,
  and it printed 61,440 for that run, so it reached 0.95 at its last evaluation. The caption
  now says that every run reached 0.95 and that the return is measured once per rollout.
- **The paper's normalized return (item 9).** I read Table 2's caption (v4 p. 7). Each run's
  test return on an environment is divided by uniform's average over runs, and the ± is a
  standard deviation over runs, 10 for Procgen and 3 for MiniGrid. The evidence record has the
  normalization but not what the ± means. I took that from the cited table and changed nothing
  the citation is cited for. "Grid worlds" for MiniGrid comes from Appendix A.2, p. 12, which
  I added to the locator.
- **Rutherford (section 4 of the report).** Section 4.2 (p. 5) confirms the 2,500 levels and
  rollouts of a trained PLR-MaxMC agent. Figure 13a (p. 21) gives r = 0.07, p = 0.0002, for a
  straight-line fit against success rate. "An agent trained by a PLR variant" names that agent.
  I dropped the name JaxNav, which the page never defined and never used again.
- **Which level a done step's info names (item 5).** In the installed SB3 2.9.2,
  `dummy_vec_env.py` lines 68–71 keep the step's own info in the returned infos and store the
  reset's info apart. `LevelGrid.step` writes `{"level": self.level}`, and `callback.on_step`
  runs before `rollout_buffer.add` (on_policy_algorithm.py lines 224 and 247). The new sentence
  says only what those lines show.

Reruns. I extracted the four edited listings from the page into
`editor/02/scratch/run/`, with the held-out lesson's `levels.py` (it matches that lesson's
listing). `barriers.py` and `plr.py` reprint their output byte for byte. The edited
`compare.py` reprints the step table byte for byte, and its remaining columns give 0, 0, 164 and
0.005, 0.900, 0.999 as before (1 min 45 s on 4 cores). `--seeds 5 6 7 8 9` reprints the
handoff's step table and gives 168 and 0.899. The `train.py` edits change only comments.

Citations. The arXiv hrefs I touched return 200 (v4 pp. 4, 7, 14; v3 p. 21). GitHub returns
403 from this container's proxy, as in editor/01. The one GitHub href new to a sentence,
`dummy_vec_env.py#L68-L71`, was already printed on the page, and I checked those lines in the
2.9.2 wheel. `train.py#L183` is the cite editor/01 checked in a clone, moved with its sentence.
I removed `level_sampler.py` lines 202–205 and `ppo.py` lines 215–219 from the sources list
along with the sentences that used them. All four sources are still primary for what they are
cited for. The removal tests haven't changed: uniform draws remove the score, and ρ = 0 removes
staleness. The new per-rollout claim is checked on the ρ = 0 row.

## Reads well

What went, and why:

- The worst-fit paragraph (impossible levels). The page never said how the ten levels were
  built, since `barriers.py` can't make them, and it never said why the result went against the
  page's own sentences about the critic. Explaining that would take a causal claim no run here
  tests. The main idea doesn't need the paragraph, and the brief allowed the cut. The check
  stays in the handoff's Checks list, and I added an editor/02 note there.
- "and it normalizes advantages only on minibatch copies, so the buffer still holds the raw
  values then" (item 6). It uses a term no earlier lesson taught, and the main idea doesn't need
  it. I changed `train.py`'s comment "GAE is computed, and not yet normalized" to match.
- "and staleness alone, at ρ = 1". It raises a question that neither the lesson nor the paper
  answers (why near round-robin replay does worse than uniform), and the argument here needs
  only the ρ = 0 half. That half moved up to close the starvation paragraph, which is the claim
  it supports.
- "Its `__main__` block computes Table 1." Table 1's caption already says where its numbers
  come from.
- "however much the agent has changed since". The barrier example after it makes the point.
- The 77%, the ρ = 0 median and the wait figures went for the correctness reasons above.

What I added, each because the main idea or an unexplained sentence needed it: the per-rollout
starvation argument and its check, the λ-return as the critic's target, one sentence on which
level a done step names, what r = 0.07 does and does not show, the normalization and the ±,
the Fig. 2 caption's resolution, and "set by hand" for `plr.py`'s example values. The new
sentences are plain and short, as the voice guide asks. I added no personal remark, because
none came from the reporting. The headline, dek and headings are unchanged, so there is nothing
new to compare with the recent record. The new takeaway sentence states a finding and doesn't
follow the rule-of-thumb closer pattern the commission names.

## The experience

Prose word count of the rendered page: 2,206 words, counting the two cards, body paragraphs,
captions, equation legends, table cells, problems and answers, and leaving out code, output,
equations, drawing text, reading bands, sources, headings, headline and dek. The same count
gives 2,199 for editor/01's page (editor/01 reported 2,187 with its own count), so the net
change is +7. Headings add 42, and the headline and dek 47. `nb stamp` gives 4,738 words and a
21-minute read.

I built the page with `nb preview` and captured it with Playwright at 1280 px and 390 px in
light and dark. There were no console errors. Nothing overflows except Table 1, which scrolls
sideways inside its panel on a phone, as before. The inline G^λ_t sets its superscript and
subscript side by side, and it reads clearly.

The reader's places, with the action taken on each:

1. Unsolvable-levels paragraph and the critic sentences: paragraph cut and check moved to the
   handoff record. The two critic sentences were cut, and the hypothesis is now in the paper's
   words.
2. "Agree with both derivations": corrected. 0.900 is tied to Table 1, the 77% is cut, and the
   starvation check is 36 levels in 30 rollouts. The 2,000 wait is worded as a bound and no
   longer claimed as checked.
3. "One level": corrected. It is the level ranked first when a rollout begins, and it holds the
   rank for that rollout. The starvation argument is rebuilt on this.
4. Scores fixed through a rollout: moved into the staleness section, and its consequence is now
   stated there.
5. Which level a done step names: one sentence added, and the `_on_step` comment now says what
   the index alignment is for.
6. Advantage normalization: cut.
7. Critic target: now the λ-return G^λ_t = Â_t + v̂(S_t), linked to the GAE lesson. "L1 value
   loss" stays. L1 loss is part of the press's assumed background, and the sentence now shows
   the absolute error it names.
8. Precision of the timings: the ρ = 0 median sentence is cut. The caption gives the
   once-per-rollout resolution and says every run reached 0.95. The prose gives 18,432 as nine
   rollouts and says the two samplers' runs overlap.
9. Outside terms: normalization, ± and "grid worlds" added, and JaxNav dropped. The
   400-times-budget question gets no answer, because the runs can't give one. The page already
   says these runs don't show why PLR gained nothing.
10. Minor: "train.py's eight copies", and Table 1's caption and the ranks paragraph now say the
    scores and draw counts are set by hand.

Sections the reader could skip: the barrier section stays, because it is the lesson's case and
the runs' environment. The reset section stays, shorter, because its listings must be printed
for `compare.py` to run. `plr.py`'s output stays as the run output behind Table 1. The paper's
Procgen and MiniGrid results stay, because the commission requires them, and they are now
explained. The unsolvable-levels paragraph is cut. The Rutherford sentence stays, because the
commission requires it, and it now says what the number shows.

Results reported without meaning: Rutherford now has the straight-line reading and the peak the
hypothesis predicts. The ρ = 1 ablation is cut. 128.3% now says what it is normalized by and
what the ± is. The 77% is cut. The 22,528 median is cut. "Seeds 5 to 9 give the same conclusion"
now names the conclusion. "These runs don't show why" stays. The candidate explanations the
reader offered (the view-only critic, weak score tracking) would be causal claims with no
removal test here, so the page doesn't make them.

What the page gives beyond its sources: from the paper's Eqs. 3 and 4 it derives what the paper
never states. β = 0.1 hands one level more than 0.999 of P_S in a pool of any size, so with
scores updated once per rollout a run without staleness replays about one level per rollout,
and staleness floors the longest-waiting level at ρ/N. Its own SB3 runs then show that
concentration and starvation (36 levels in 30 rollouts), and find no speedup over uniform draws.
This matches the handoff's original-work sentence, which now has a checked count behind its
second derivation. The headline, read last, holds: within a rollout, nine replays in ten go to
the level ranked first, and the body now says which level that is.

## Edits

- Why card: "how soon staleness reaches the longest-waiting level" became "how few levels a run replays without staleness".
- Score: "trains the critic toward advantage plus value" became "toward the λ-return G^λ_t = Â_t + v̂(S_t)", with a link to the GAE lesson's λ-return.
- Score: cut the two sentences on what the critic learns on always-solved and never-solved levels. Added the hypothesis's low-error case in the paper's words.
- Score: the Rutherford sentence was split. "JaxNav" was dropped, the agent named as one trained by a PLR variant, and the result stated as almost no straight-line relation. Added a sentence on the peak the hypothesis predicts.
- Ranks: `plr.py`'s example scores are now described as set by hand.
- Staleness: rewrote the first paragraph around per-rollout scoring (S2 train.py line 183 cite moved here). It replaces the r^−10 waits of 1,000 and 10^10 draws with "a run of R rollouts replays only about R levels".
- Staleness: the Procgen ablation sentence moved to close that paragraph, cut to the ρ = 0 half.
- Staleness: "drawn within N/ρ replays on average" became "on average that level waits at most N/ρ replays".
- Table 1 caption: scores and draws since last drawn marked as set by hand.
- Reset: cut "Its `__main__` block computes Table 1."
- Reset: "the eight copies" became "`train.py`'s eight copies".
- Reset: cut the advantage-normalization clause and the duplicate per-rollout sentence. Added that the callback takes each step's level from that step's info, and that `DummyVecEnv` keeps the reset's info apart (dummy_vec_env.py lines 68–71).
- `train.py`: comments on `_on_step` and `_on_rollout_end` rewritten. No code changed.
- `compare.py`: removed the "episodes of a rollout on its commonest level" computation and column. Reran it, and the output block was replaced with the rerun's.
- Runs: rewrote the derivation-check paragraph (0.900 as A in Table 1, 0.999, 36 levels replayed in 30 rollouts, 164 never replayed). Cut "The runs agree with both derivations" and the 77%.
- Runs: cut the ρ = 0 median sentence. Added "nine rollouts" and the overlap of the two samplers' runs. "Seeds 5 to 9 give the same conclusion" became "On seeds 5 to 9, PLR's median again came no sooner than uniform's."
- Fig. 2 caption: added the once-per-rollout evaluation and that every run reached 0.95.
- Runs: the paper's results now give the normalization, the ± as a standard deviation over runs, and "grid worlds" for MiniGrid. Appendix A.2, p. 12 added to the inline locator.
- Runs: cut the worst-fit paragraph.
- Takeaway: "so without staleness a level whose old score ranks low may never be scored again" became "When scores update once per rollout, as in the authors' code, a run without staleness replays about one level per rollout."
- Sources: s1 locator adds Appendix A.2. s2 drops level_sampler.py lines 202–205. s3 drops ppo.py lines 215–219.
- Handoff record: appended "Editor/02 notes on the checks" (worst-fit check now off the page, compare.py column removed, seeds 5–9 rerun values).
- Ran `nb stamp`: 4,738 words, 21-minute read, 4 sources.
- Final proof with `--check-links`: BLOCK 0, WARN 1 (W-CITE-DENSITY on the orientation section, which holds only a printed run and a linked lesson, so the series prompt asks for no action), PUBLISHABLE.

## Decision

approve. The argument stands, every number on the page matches a rerun, and each of the reader's
places has been cut or corrected. The starvation step of the central explanation was rewritten
(the first paragraph of "Why the ranking needs staleness"), so under the template's rule this page
gets the one remaining reader check.
