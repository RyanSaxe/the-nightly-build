# Editorial review: reinforcement-learning/prioritized-level-replay (editor/01)

## Correct

Thesis, read from the draft alone: PLR scores each level by the mean |GAE| of its latest episode
and replays levels by the rank of that score. At the paper's β = 0.1 the ranking is nearly greedy,
so without staleness a low-ranked level is never scored again, and staleness puts a floor of ρ/N
under the level that has waited longest. The main-idea sentence in the handoff (28 words) still
states this, and the page teaches it. The held-out comparison sits outside that sentence, as the
commission's last decision requires.

The claims under it, and how each held:

1. The score is the critic's L1 error over the latest episode. I recomputed the worked example by
   hand. The advantages are 0.4326, 0.4653 and 0.5, so the mean is 0.466. The 40-move failure
   scores 0.054 once SB3's truncation bootstrap is included (evidence S3). Both match the page's
   rounding. The SB3 lines cited for "returns = advantages + values" are buffers.py 403–438. I
   checked them in the v2.9.2 tag and the installed wheel.
2. At β = 0.1 the top-ranked level holds more than 0.999 of P_S in a pool of any size. 1/ζ(10) is
   0.999006. Every cell of Table 1 recomputes, and `plr.py` reprints them byte for byte.
3. Staleness gives the longest-waiting level at least ρ/N, because the largest count is at least
   the mean. That level keeps the largest count until it is drawn, so the bound holds at every
   draw and the N/ρ = 2,000 wait follows. Holds.
4. The runs agree with 2 and 3, and PLR reached 0.95 held-out return no sooner than uniform
   draws. I extracted the four listings from the page into a fresh folder with the held-out
   lesson's `levels.py`. `barriers.py`, `plr.py` and `compare.py` reproduced the printed output
   byte for byte (`compare.py` took 1 min 51 s on 4 cores). `compare.py --seeds 5 6 7 8 9`
   reproduced the handoff's output byte for byte. The worst-fit check (writer's
   `checks/worst.py`, copied to scratch) reproduced `worst_out.txt` exactly. Fig. 1 matches
   `barriers.py`: walls, goals, routes, move counts and the cells where `toward_goal` stops.

Breaks, with the source that broke each one and the fix:

- **Headline quantity.** "Nine replays in ten" is P_replay of the top level at β = 0.1 and
  ρ = 0.1. That is Table 3's Procgen column. MiniGrid's ρ = 0.3 (Table 3, p. 13) gives about
  0.7, and β = 1 gives 0.17. The unscoped headline claimed it of PLR in general. Retitled "as tuned
  for Procgen", and the runs paragraph now calls β = 0.1, ρ = 0.1 the paper's Procgen settings
  with the Table 3 cite.
- **"At the end of every PLR run the top-ranked level held 0.900".** `compare.py` prints a mean
  over seeds, not a per-run value. The sentence now says "on average".
- **Precision of the null result.** "PLR saved no steps" was false for seed 0, where PLR was
  4,096 steps faster. "Seeds 5 to 9 give the same order" was loose, because seeds 0 to 4 tie on
  the median. Per seed, PLR beat uniform once, lost three times and tied once on seeds 0 to 4,
  and beat it twice and lost three times on seeds 5 to 9. The medians were 18,432 against
  18,432, then 12,288 against 10,240. The page now states the median result, shows all five
  printed seeds in Fig. 2, and says seeds 5 to 9 give the same conclusion. It stops at "no
  sooner". It claims neither that PLR is slower nor that it helps elsewhere. This narrows the
  claim to what the record supports, and the reporting itself is not thin.
- **The paper's results beside ours.** The commission asks for the paper's Procgen and MiniGrid
  results. The draft gave only Procgen. I added MiniGrid's 124.3 ± 4.7% (S1 Table 2, p. 7) and
  the 25M-step Procgen budget (S1 Section 4, p. 5). That budget is about 400 times
  `compare.py`'s 61,440 steps, so a reader can scale the null result.
- **Worst-fit case.** The draft said PLR gave the impossible levels "more once it had solved the
  rest". In `worst_out.txt`, PLR's share passed uniform's 5% in a later quarter in three of four
  runs. Seed 3 peaked at 5.2%, level with uniform, and seed 0 fell back to 0.4% in its last
  quarter. Narrowed to "in most runs ... for a stretch". The page now also says this runs against
  the hypothesis's prediction for levels beyond the agent's ability (S1 p. 4 quote, evidence
  S1).
- **Why card.** "Uniform draws give each kind the same share" holds only for equal-sized kinds.
  It now reads "every level".
- **Orientation.** "Walk five cells away from the goal's column" is true only when the goal sits
  in column 0. It now reads "along the barrier to its open end". `around_barrier` "adds one
  line", but the code adds a two-line branch, so it now reads "one rule".
- **Score caption.** The code's plain mean over T steps was cited to the paper. I added the
  authors' code, `level_sampler.py` lines 120–126, and checked the lines in a clone at ccecf45.
- **Locators.** SB3's advantage normalization is on ppo.py lines 215–219, not 214–218, in both
  the tag and the wheel. Fixed inline and in the sources list. The Rutherford cite opened the
  abstract page. It now opens arXiv v3 p. 21, where Appendix F's Figure 13a prints r = 0.07,
  p = 0.0002. Its locator adds Section 4.2 p. 5 for the 2,500-level setup. I checked both pages.
- **Autoreset sentence.** "SB3 resets ... like Gymnasium's next-step autoreset" reads as if SB3
  resets on the next step, but it resets in the same step. The sentence now compares only the
  reset call's arguments, which is what S3 and S4 support.

Citations: every arXiv href returns 200. I checked each `#page=` anchor against the v4 text (pp.
3, 4, 5, 6, 7, 12, 13, 14) and the v3 text (pp. 5, 21). github.com returns 403 from this
container's proxy, so I could not open those hrefs as printed. Instead I cloned
facebookresearch/level-replay at ccecf45 and DLR-RM/stable-baselines3 at tag v2.9.2 (0cdcd20).
Every cited file and line range lands on its passage. Kind audit: all four sources are primary
for what they are cited for. The paper and its code share authors, and the page never treats
them as independent. The four Background titles match the linked lessons' headlines, and their
anchors exist.

Removal tests for causal claims: uniform draws remove the score, and ρ = 0 removes staleness.
Both are rows of the printed `compare.py` output. The starvation claim has 164 against 0 levels
played at most once on the page. The page makes no other causal claim about a run. The null
result is left unexplained ("these runs don't show why"), as the series prompt allows.

Assumption for the orchestrator. The commission asks for "the weak score-to-learnability
correlation as a measurement on these levels". No such measurement exists for the final barrier
levels. The writer's `diag.py` ran on prototype variants. The page keeps S6's r = 0.07 and frames
it as a JaxNav measurement. Measuring it on the barrier levels would be a new experiment and a
third reported result. Say if you want it.

## Reads well

What went, and why:

- "The PLR paper means the same by a level: the environment instance a generator builds from a
  seed." It said nothing the lesson uses and mostly held a citation. The orientation section now
  draws W-CITE-DENSITY. It holds only a printed run and a linked lesson, so the series prompt
  says to take no action.
- "The Scores callback in train.py labels each step ..., splits ..., and scores ...", and "An
  episode cut by the rollout's end carries its sum into the next rollout, as the paper's appendix
  does." Both repeated the callback's docstring. I folded the first into one clause and cut the
  second, which also removed Appendix C from the source's locators. These cuts paid for the
  commission's MiniGrid context.
- "Its slowest seed needed 30,720 steps against uniform's 20,480." One tail number stood in for
  the spread, and Fig. 2 now shows the whole spread.
- "Both derivations hold." The derivations hold by proof, and the runs agree with them. Reworded.
- The Why card's third part listed the lesson's own steps ("derives ..., runs ..., and tests
  ...") when it should say what the reader can do. It now names the two predictions a reader can
  make. It avoids the "You will ..." opening used in four of the last five Why cards.
- Smaller trims: "writes these pieces" became "puts these pieces", "a policy of the view" became
  "a policy that sees only the view", and "across a run, on average, 77% of a rollout's episodes
  went to its single commonest level" became "the average rollout gave 77% of its episodes to one
  level". In the Table 1 headers, "temperature" became β, so one idea keeps one word.

Against the recent record: the headline keeps the "subject verbs object" shape of the last five
but has no "because", which is the mold the commission banned. The dek opens on its subject, not
on "With X". One of six headings carries a number. The closer states a finding, not a rule about
what to measure. The prose is plainer than the guide's register, which allows small personal
remarks. I added none, because none came from the reporting.

## The experience

Table 1 sat in the ranking section and showed P_C and P_replay one section before they are
defined. It now sits in the staleness section under the paragraph that reads it. On a phone its
headers clipped ("TEMPERATURI"). The site's uppercase headers also turned β into a capital beta,
which reads as B. Shorter headers and a span that keeps β lowercase fix both.

Fig. 2 is new: steps to a held-out return of 0.95 for each of seeds 0 to 4 under the three
samplers, with each median marked. It is drawn as inline SVG from the printed `compare.py`
output and uses theme variables. It sits beside the sentence that states the null result and
shows the overlap a median alone hides. The two hue slots pass the palette validator in both
themes, uniform uses the neutral ink, and the rows are labelled directly. I looked at every
figure, equation and table at 390 px and 1280 px in light and dark. Nothing overlaps or
overflows. Table 1 keeps its sideways scroll on a phone.

Word count of the rendered page: 2,187 words of prose, counting cards, captions, table cells,
problems and answers, and excluding code, output, equations, drawing text, reading bands and
sources. That is 2,229 with the six section headings, plus 47 for the headline and dek. The same
count gives 2,153 (2,195) for the writer's draft. The net 34 words went to the commission's
MiniGrid context, the narrowed worst-fit sentence and the Fig. 2 caption, after three cuts. That
is within the identity's "about 2,200".

What the page gives beyond its sources, in one sentence: it derives from Eqs. 3 and 4 what the
paper never states, that its β = 0.1 hands one level more than 0.999 of P_S in a pool of any size
and that staleness floors the longest-waiting level at ρ/N, then checks both in its own SB3 runs,
where PLR reached the held-out target no sooner than uniform draws. This matches the handoff's
original-work sentence. The piece used to drag in the reset section, which is lighter now, and it
ends on the takeaway's finding.

## Edits

- Headline, `<title>` and meta title: "Prioritized Level Replay as tuned for Procgen gives nine replays in ten to one level".
- Why card: "each kind the same share" became "every level the same share". Third part rewritten as the reader's two predictions plus the runs.
- Orientation: cut the sentence about the paper's definition of a level and its Section 2 cite.
- Orientation: "adds one line" became "adds one rule", and "a policy of the view" became "a policy that sees only the view".
- Orientation: "walk five cells away from the goal's column" became "walk along the barrier to its open end, away from the goal's column".
- Score caption: split the citation, and added the code cite for the plain mean (level_sampler.py lines 120–126).
- Rutherford cite: href is now arXiv v3 PDF p. 21, with locator "Section 4.2, p. 5; Appendix F, Figure 13a, p. 21". The sources-list locator matches.
- Ranks: removed the "(Table 1)" pointer. Table 1 moved into the staleness section, after the paragraph that reads it.
- Table 1: headers are now "P_S, β = 0.1" and "P_S, β = 1", with β kept lowercase. The caption now names P_replay instead of "the last column".
- Staleness: "the largest of the N counts" became "the largest of the N seen levels' counts".
- Reset: "plr.py writes" became "plr.py puts".
- Reset: the autoreset sentence now compares only the reset call's arguments, and "the eight copies of a DummyVecEnv" became "the eight copies".
- Reset: the Scores sentence is folded into "Scores come from the rollout buffer, which the Scores callback in train.py reads when a rollout ends". Cut the partial-episode sentence and its Appendix C cite.
- SB3 ppo.py locator: 214–218 became 215–219, inline and in the sources list.
- Runs: PLR is now described with "the paper's Procgen settings", and a Table 3 cite was added.
- Runs: "Both derivations hold" became "The runs agree with both derivations". 0.900 is now stated "on average", and the commonest-level sentence is rewritten.
- Runs: rewrote the null-result paragraph around the median, and removed the slowest-seed comparison.
- Runs: added Fig. 2 (inline SVG dot plot of steps to 0.95 by seed and sampler, from the printed output).
- Runs: new paragraph with the paper's 25M-step Procgen budget, PLR's 128.3 ± 5.8% and MiniGrid's 124.3 ± 4.7%, and the two Procgen games.
- Runs: worst-fit sentence narrowed to "in most runs ... for a stretch", set against the hypothesis's prediction.
- Sources: renumbered in order of first citation (code 2, SB3 3, No Regrets 4). Locators updated (Sections 4 and 5.1, Figure 3; dropped Section 2, Section 5.2 and Figure 4, and Appendix C).
- Ran `nb stamp`: 4,759 words, 21-minute read, 4 sources.
- Final proof: BLOCK 0, WARN 1 (W-CITE-DENSITY on orientation, deliberate as above), PUBLISHABLE, with links.

## Decision

approve. The argument holds and every number on the page matches a rerun. The breaks were
labels, precision and sourcing, and they are fixed on the page. The template's reader check
comes next.
