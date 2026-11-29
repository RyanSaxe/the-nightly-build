# Editorial review: reinforcement-learning/one-change-at-a-time (editor/01)

## Correct

Thesis, from the draft alone: a design change has a measured effect only when
its runs move the mean further from the baseline's than two groups of the
baseline's own runs, on other seeds, move apart. Under it:

1. Eight groups of ten baseline seeds have means from 6.6 to 10.8, so the
   yardstick is 4.2 starts. One run's standard deviation is 3.1 and a mean of
   ten has a standard error of about 1.0, so larger groups could show smaller
   gaps.
2. Measured alone on seeds 0 to 9, the key bit (+10.6) and shaping (−9.4)
   clear 4.2. Removing wait (+1.1) does not.
3. Shaping and the key bit interact. Shaping's credit is −9.4 first and +1.2
   after the key bit, and the key bit's moves from 10.6 to 21.2. Shaped
   Q-learning is Q-learning started from Φ only when each table row fixes Φ.
   Training from the upper room alone, where it does, removes shaping's loss
   (11.7 against 12.0).

How they held:

- Both listings, copied from the page into an empty folder and run with
  `uv run`, print output identical to the page's, before and after my edits.
  `project.py` takes about 15 s.
- I reran the handoff's seed check over seeds 10 to 79 for every design. Every
  range it reports came back the same: key bit +8.4 to +12.3, shaping −5.5 to
  −10.3, no wait −1.0 to +4.0, shaping after the key bit +1.3 to +3.0, the key
  bit after shaping +19.2 to +21.6. Claims 1 and 2 hold on new seeds.
- The ceiling of 12 follows from the map. Cell 13 is the only lower-room
  neighbour of cell 12, so every lower-room route crosses it once without the
  key and once with it.
- I checked Figs. 4 and 5 against seed 4's trained tables. Every greedy arrow,
  the route from cell 17 (17, 16, 15, 14, 13, 12, 13, …, 18, 19) and the solved
  counts of 12, 22 and 0 match. I checked Figs. 2 and 3 dot by dot against the
  printed scores for three groups each.
- Φ = γ^(moves left) is γ times the optimal value, because the exit reward
  arrives on the last move. Cell 17's potentials of 0.28 and 0.81 match 0.9^12
  and 0.9^2. The arithmetic in both problem answers is right (8.8, 10.6, 1.8;
  2.0 against 1.4; about 71, then about 140).

Breaks and fixes:

- **Shaping's +1.2 after the key bit was reported as a gain** ("shaping raises
  the mean", a table column headed "Shaping's gain", and a takeaway ending "with
  the key bit it gained 1.2"). The lesson's own rule does not support that. The
  key-bit design's groups of ten on seeds 0 to 79 have means from 18.9 to 20.3,
  a 1.4 gap that is larger than 1.2 (throwaway run of `project.runs`, recorded
  here). The page also calls wait's +1.1 noise two sections earlier, so treating
  +1.2 as a gain used two standards. I narrowed the claim to what the runs
  support: once the key bit is in, shaping stops costing starts. I added the
  reason in a sentence without its number, as the series prompt directs for
  checks, and noted that key-bit runs already solve 20.3 of 22. That squares
  "start close to the optimal values" with the small gap. The heading, the table
  column and the takeaway now match. This narrowing follows the evidence; it
  does not paper over thin reporting. The interaction claim, that credit depends
  on order, is unchanged and lies far outside any split. Whether shaping adds a
  start or two after the key bit stays open, because groups of ten can't show
  it.
- **Fig. 3's band** spanned the range of the eight baseline means (6.6 to
  10.8). That implied a test the text never states, a mean falling inside that
  range, and put no-wait's 10.8 exactly on the band's edge. I redrew it as the
  baseline's mean ±4.2, which is the rule the text applies, and updated the
  caption and aria-label.
- **Andrychowicz et al.** were said to "make the case against studying choices
  one at a time". The passage (arXiv v1 §2, p. 3, read in the PDF) warns
  against it only for choices that interact. The sentence now says they sample
  interacting choices together for that reason.

Citations: I opened all six `href`s as printed. The two arXiv pages, the JMLR
page and the Gymnasium 1.4.0 docs (the `TransformAction` anchor id is present)
land on their sources. The AAAI article page and the PyPI release page serve
bot challenges to curl and headless Chromium. The journal's OAI record and the
PDF confirm that AAAI id 11694 is Henderson et al. PyPI's JSON API confirms
gymnasium 1.4.0, uploaded 2026-10-05 and still the latest release. A reader's
browser should get through, so I left both addresses as they were. I reread the
quoted passages past the quote in the PDFs: Henderson pp. 3208 and 3211,
Kanervisto §II-C(a), Andrychowicz §2 and Patterson §4.4 p. 31. All six sources
are rightly `primary`, since each is the document that made its claim, and none
is offered as independent confirmation of another. All eight internal links and
their anchors exist. The off-the-shelf lesson has the n ≥ (3σ/d)² rule and the
both-means-estimated step that problem 2 uses.

## Reads well

Cut or rewritten, and why:

- Orientation: the sentence stating the rule was the commission's one-idea
  sentence word for word (it came from the briefing). I replaced it with the
  article's own sentence, built on its 4.2.
- Why this matters: two sentences followed the commission's clauses in
  their original order ("each … alone from the baseline before any are
  combined"; "the gain credited to each depends on the order"). They also came
  from the briefing, so I rewrote them in the article's words. The closing
  sentence had the seeds producing "fixes", so I rewrote it.
- Interaction: "the gain credited to shaping depends on the order the two
  changes go in" was the commission's clause again. I rewrote it.
- "Seven of the eight means lie within one of 10": a number the paragraph
  never used. Cut, because it said nothing.
- "Every change is measured against that gap": after the Henderson sentence,
  "that gap" pointed at the wrong thing, and the next sentence says the same.
  Cut.
- Removal: "…which doesn't show that it does nothing" left "which" without a
  clear referent. Recast as two sentences.
- The takeaway's first sentence repeated the Why's main-idea sentence word for
  word. I restated it, so the two bookends no longer read as stamped.

The voice-guide passages left no borrowed clauses.

Against the recent record, the headline's subject is not an environment
object, the dek does not open on a method name, and no heading takes the "Only
the runs that…" or "With N…" shape. Why this matters does not open on the last
lesson's environment, and the first body section is not a one-cell worked case.
The takeaway now closes on the shaping mechanism, not on a restatement of the
headline's seeds-against-wait result. Both bookends break the shapes in the
notes.

Lifted: the draft reported shaping's −9.4 and then said nothing about it for two
sections, though a reader of the shaping lesson expects this reward to leave the
optimal policy alone. Two sentences now name that apparent contradiction and say
where it is resolved.

Cut for length, as whole ideas: Henderson's one-at-a-time precedent in the
"solo" section, which the main idea doesn't need; Kanervisto's mixed-results
sentence in the removal section; a Fig. 1 caption that repeated the paragraph
above it; and "the number of seeds a claim needs" in the closing pointer, which
the course has already partly taught.

## The experience

Prose on the rendered page, counting the cards, headings, captions, table,
problems with answers and details summaries, and leaving out code, output, SVG
text, bands, sources and header: 2,215 words before, 2,161 after, with each
inline math span counted as one word. That is under the 2,200 cap.

I built the page with `nb preview` and captured it with Playwright at 1280 and
390 px, light and dark. There is no horizontal scroll and no console error.
Fig. 3's new band reads plainly: no wait sits inside it, and the other three
designs sit well outside. In Fig. 4's right panel the route line ran through
the "key" label in cell 12. I moved the label and lowered the route's turn, and
it now reads clearly at both widths.

What the piece gives beyond its sources: it turns Henderson's seed split into a
yardstick for environment-design changes and applies it on a new grid. That
separates two real fixes from one that reseeding matches. It then shows with its
own runs, which no RL source does, that one change's credit flips sign with the
order, and it traces the flip to whether each table row fixes the shaping
potential, with a removal run. This matches the handoff's original-work
sentence. Read last, the headline holds: reseeded group means differ by up to
4.2, and removing wait moves the mean by 1.1.

The proof now carries W-CITE-DENSITY on "solo", because Henderson's citation
went with the cut. That section consists of runs and a derivation, and the
series prompt says the warning needs no action there.

## Edits

- Why this matters: rewrote the two commission-ordered sentences on interaction and the closing sentence on what the reader will do.
- Orientation: "for a reason the section on the key bit derives" became "for a reason derived below", because the key bit is not yet defined there.
- Orientation: replaced the commission's one-idea sentence and "Every change is measured against that gap" with one sentence built on 4.2.
- Orientation: cut "Seven of the eight means lie within one of 10"; recast the standard-error sentence and removed "just".
- Fig. 1 caption: cut to its label.
- Fig. 3: band redrawn as the baseline mean ±4.2 (y 115.1, height 77.9); caption and aria-label updated.
- Solo: cut Henderson's one-at-a-time sentence and its citation.
- Solo: added two sentences naming the apparent conflict with the shaping lesson.
- Fig. 4: moved the "key" label to (32, 119) and the route's turn in cell 12 from y 125 to y 130.
- Removal: recast the close into two sentences and cut Kanervisto's mixed-results sentence.
- Interaction heading: "…whether shaping helps" became "…whether shaping costs starts".
- Interaction: rewrote the first paragraph so shaping's credit after the key bit is reported as no cost, not a gain, with the key-bit split as the reason.
- Table 1: the column "Shaping's gain" became "Shaping's credit".
- Interaction: the Andrychowicz sentence is narrowed to choices that interact.
- Interaction: added that key-bit runs already solve 20.3 of 22.
- Interaction: cut "in enough detail to say" from the line on what the runs show.
- Interaction: cut "and the number of seeds a claim needs" from the closing pointer.
- Takeaway: restated the first sentence; the last now ends "with the key bit it stopped costing starts".
- Restamped with `nb stamp` (4,306 words, 19 min). Proof: BLOCK 0, WARN 1 (W-CITE-DENSITY on "solo", no action per the series prompt), PUBLISHABLE.

## Decision

approve: the argument stands, and the one claim the runs didn't support is
now narrowed to what they show.
