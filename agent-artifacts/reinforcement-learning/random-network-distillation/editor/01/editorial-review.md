# Editorial review: reinforcement-learning/random-network-distillation (editor/01)

## Correct

Thesis, from the draft alone: RND pays the error of a predictor trained to copy a
fixed random network; that error ranks observations by familiarity where no count
is kept, but its size and rate come from the predictor's training, and fresh noise
keeps it up only when the predictor cannot generalize over the noise. Under it:

1. A fixed, deterministic target removes the noise floor that traps a
   forward-dynamics bonus, so all of RND's expected error is error training can
   remove. Held. The split is correct, and the noisy-target run is its removal
   test. The paper's §2.2.1 (pp. 3–4) says RND "obviates factors 2 and 3"; I
   reopened the PDF to check this and the four-item list.
2. The 1/N of a count comes from averaging noisy labels, so nothing ties RND's
   error to N, and on a grid with known counts the error falls at a rate the
   training sets. Held on the page's seeds and on seeds 3–5 (`counts.py 3 4 5`
   reproduces the handoff's file byte for byte). Two magnitudes did not repeat at
   the precision printed. The fall from 1–3 visits to 1,000+ is 100-fold on seeds
   0–2 but 54-fold on seeds 3–5. The never-entered cells' drop is 15-fold against
   10.5-fold. I rounded both to what repeats ("more than fiftyfold", "more than
   tenfold"), rounded the slopes to about −0.7 and −0.8, and widened the
   16-epochs gap to 2 to 6 times. Lobel et al. §4.1 and Figure 2 (p. 6) find
   RND's bonus falling faster than 1/√N at high counts, so I cite them as
   independent agreement with the slope.
3. RND's "immunity" holds for a TV of a few fixed pictures, and noise in 16
   channels holds the agent. Held. I reran six seeds per show: 16 channels holds
   the agent for 94.7–96.0% of moves in rollouts 201–300 on every seed, and four
   pictures and 1 channel stay low. Over 600 rollouts on seeds 0–2, 1 channel
   peaks at 5.1% in rollouts 201–300 and stays at or below 1.6% in every block
   after, so its low share is not the slow start of a trap.

The break: noise in 4 channels. The page said the agent turned back to the TV
for 48% of its moves on seeds 0–2 and that "on three new seeds it turns back
later, to a fifth of its moves". Per seed, the agent returns for 52%, 55%, 38%
and 59% of its moves on seeds 0–3, and on seeds 4 and 5 it never steps onto the
TV in rollouts 201–300. The 19.7% was the mean of 59%, 0 and 0, so "turns back
later" described none of the runs. The causal clause after it ("once the rest
of the grid pays less") had no removal test either. I removed the show from
`tv.py`'s defaults and from Table 1, reran `tv.py` (the other four shows'
numbers are identical, since each run seeds itself), and replaced the paragraph
with one sentence. That sentence says 4-channel noise draws the agent back on
some seeds and not others and prints the command that runs it. This narrows the
page for seed instability and length, not to hide thin reporting. The page
still says the runs do not settle where the line falls. Working assumption: the
orchestrator accepts the cut. If it wants the row back, the per-seed pattern
above is how to report it, and something else of about 60 words has to go.

Other fixes:
- The authors' blog argument covers factors 2 and 3 ("Factors 2 and 3 cause the
  noisy-TV problem"). The page said only the second reason.
- The commission required one sentence on what the paper uses and these runs
  leave out: the task reward, a second value head and observation whitening,
  with the reason. It was missing, so I added it, cited to §2.3–2.4.
- The 1-channel ratio "about 20 times" above the rest ranges from 6 to 70 across
  seeds. It went with the 4-channel paragraph.
- "About a third of the grid" was 39% on new seeds. It now reads "under two
  fifths".
- Item 3 of the four reasons now includes missing information, as the paper
  words it.

Display text: the headline's two figures (four pictures ignored, 16 channels 95%)
hold on all six seeds. The dek's "a hundredfold" did not hold, and "at a pace the
predictor's training set" reads as the noun "training set". I rewrote the dek.

Citations: all six external hrefs return 200 and land on the named document. The
authors are as printed. The quote "These choices make RND immune to the noisy-TV
problem" is in the blog's Random Network Distillation section. Table 5 (p. 15)
gives 4 epochs, 4 minibatches, learning rate 10⁻⁴, entropy 0.001, clip
[0.9, 1.1], γI 0.99 and λ 0.95, as the code uses. All three sources are
correctly `primary`. The blog is the authors' own statement and is cited only
for it, so the page claims no independent source. Internal links resolve to
published lessons with the titles shown.

Reruns, from the listings extracted from the rendered page into an empty folder.
`counts.py` and `tv.py` reproduce the printed output byte for byte, and
`counts.py` takes 91 s. The handoff's checks 3, 4, 5, 6 and 8 reproduce; check 8
(entropy weight 0.01) matches its recorded output line for line. Check 7's
conclusion holds, but its "0.3–0.4%" misses the 201–300 window, where seeds 0 and
2 reach 5.1% and 3.1%.

## Reads well

What went:
- "The error map is the visit map turned inside out". The figure said nothing a
  literal sentence couldn't, so it now reads "lowest where the agent went most".
  Fig. 2's alt text changed to match.
- "The counts grade the bonus" was a metaphor and became a literal sentence.
- Fig. 1's caption carried an interpretation ("so the bonus falls wherever it
  has learned the target"). The interpretation is in the prose, so the caption
  is now a label.
- "As much as the median falls over a tenfold range of visits" said what the
  next sentence says.
- "With the start corner at the bottom left" repeats the figure's own label.
- The reminder clause after "second and third reasons" restated the list a
  screen above.
- Background rows 02 and 03 named `tv.py` before the reader has met it.
- Paragraph 5 of the first section carried four medians in one sentence, and
  two did not repeat across seeds. It now gives the start, the never-entered
  cells and the 1,000+ cells, rounded.

Why this matters gave the name before the idea and ended on what the lesson
shows. The template asks for the idea, then its name, then what the reader will
be able to do. I reordered it, and the last sentence now says what the reader
will do: split the error and use the split to sort kinds of randomness.

The takeaway's last sentence said the 16-channel TV "could not" be learned, but
its error fell 7-fold. It now sets 1 channel against 16 with the robust shares.

"Across noise in 16 channels the predictor does not generalize" overstated the
run, so it now says "generalizes little".

Recent record: the body opens on a measurement, not on a failure of the previous
method. No section derives Hoeffding, and none closes on attributing a theorem.
The headline has a count but no scaling law. The headings are built differently
from each other and from the last two lessons'. Nothing repeats the recent
deks. The prose was already close to the guide's register: short sentences, the
purpose stated before each step, Weng-style setup of the split. I lifted only
the edges named above.

## The experience

I viewed the page at 390 px and 1,200 px in light and dark. Nothing scrolls
sideways on the page itself; the table scrolls in its own wrapper on a phone, as
designed. The console shows no errors and nothing overlaps. Fig. 3 checks against
`out_counts.txt` and Fig. 4 against seed 0's 95.7%. Fig. 3's text runs about 8 px
on a phone, which is within the press's 400-unit guidance. Table 1 lost a row
whose 48.2% did not repeat, and the prose beneath it is shorter. The rest of the
page is unchanged in shape. No component needed adding or cutting. The
derivation sits next to Fig. 1 and Fig. 3 shows all three removal tests at once.

Prose count on the rendered page covers bookends, captions, table cells,
problems and details text. It leaves out display and inline equations, code,
output, SVG text, reading bands and sources. The count is 2,235 words, against
2,234 before my edits. The added commission sentence, the Lobel clause and the
reordered card cost about what the 4-channel cut saved. The writer's script,
which counts each inline equation as a word, gives 2,296. The count sits at the
template's "about 2,200", so I made no further whole cut.

What it gives beyond its sources: a derivation of why RND's noise-free target
removes both the noise floor and the averaging that makes a count, then a
measurement of RND's error against true visit counts with three removal tests,
then a variety test that puts RND in front of TVs it should and should not learn.
No cited source runs that test. This matches the handoff's original-work
sentence. The headline, reread last, claims only what six seeds show.

## Edits

- build.py dek: rewritten ("The bonus RND pays is a predictor's error on what the agent sees, and on a 41 × 41 grid that error fell more than fiftyfold with visits, at a rate set by the predictor's training.").
- Why this matters: idea before name; last sentence now says what the reader will do.
- Background rows 02, 03: `tv.py` replaced by "this lesson's agent".
- Section 1, paragraph 1: "the counts grade the bonus" made literal.
- Fig. 1 caption: interpretation removed.
- Section 1, last paragraph: "inside out" sentence replaced. Medians cut to three and rounded to what repeats across seed sets.
- Fig. 2 caption: redundant start-corner clause cut. Alt text (make_svgs.py and fig2.svg): "turned inside out" replaced.
- Reasons list, item 3: adds missing information, as in §2.2.1.
- Section 3: "16 epochs" sentence merged so no sentence opens on a numeral.
- Noisy-target paragraph: the band of medians replaced by the point the run makes (within a factor of four of a never-entered cell).
- RND paragraph: "a hundredfold" became "more than fiftyfold". Redundant clause cut.
- Slope paragraph: −0.69 and −0.79 rounded to about −0.7 and −0.8. "3 to 6" widened to "2 to 6". Lobel et al. §4.1/Figure 2 cited for the steeper-than-1/√N fall.
- Table paragraph: "fifteenfold" became "more than tenfold". The 6.2 × 10⁻⁴ figure and its "because" clause were recast.
- Section 4, paragraph 1: the authors' argument covers the second and third reasons.
- Section 4, agent paragraph: the commission sentence on task reward, second value head and whitening, with reasons, cited §2.3–2.4. "16 copies" became "Sixteen copies".
- tv.py: "noise in 4 channels" dropped from the default shows. Reran `uv run tv.py` and out_tv.txt was regenerated, so Table 1 now has four rows.
- TV setup paragraph: "1, 4 or all 16 channels" became "1 or all 16 channels".
- "About a third of the grid" became "under two fifths".
- 16-channel sentence: "does not generalize" became "generalizes little".
- 4-channel paragraph: replaced by one sentence with its reproduction command and the unsettled boundary. The 1-channel "about 20 times" clause cut.
- Problem 1 answer: "1.4 × 10⁻³" became "about what RND leaves".
- Takeaway: "more than fiftyfold"; closing sentences now contrast 1 and 16 channels.
- "41 × 41" kept on one line with non-breaking spaces.
- Stamped and proofed. BLOCK 0, WARN 0, PUBLISHABLE. The editor's per-seed and 600-rollout checks are in work/checks/editor-01/ (`uv run perseed.py ../../lesson`, `uv run long1ch.py ../../lesson`, outputs beside them). Both import the printed tv.py unchanged.

## Decision

approve: the argument holds on every seed I ran, and every correction was an
edit the evidence and the reruns support.
