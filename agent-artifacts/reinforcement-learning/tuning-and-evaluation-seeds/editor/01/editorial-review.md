# Editorial review: reinforcement-learning/tuning-and-evaluation-seeds (editor/01)

**Nothing more is required of the writer.** I made every change below directly.
The proof after `nb stamp` reads BLOCK: 0, WARN: 3, PUBLISHABLE.

## Correct

Thesis, taken from the draft alone: if a search keeps the best of k settings by
their mean over n tuning seeds, the winner's tuning mean overstates it by about
σ/√n·e_k. A mean over evaluation seeds the search never used is unbiased for the
setting the search picked. Three claims sit under it:

1. The overshoot is σ/√n·e_k when the k settings have equal true means and
   independent normal means. Shared seeds scale it by √(1 − ρ), and unequal
   means shrink it.
2. On Key and Door, identical copies of the course's learner match the formula
   at n = 30. At small n the formula runs high, because scores stop at 12.
3. In a real 3 × 3 grid over ε and the step-size power, the winner scores 10.94
   on its five tuning seeds and 9.87 on 50 fresh seeds. The fresh-seed mean
   equals the true mean of the picked setting, which is below the best setting's
   10.61.

**Derivation.** The equal-means, independent-normal case is correct. Its
assumptions are stated where it starts, and the e_k integral is correct. In the
equicorrelated case, Z_i = √ρ·W + √(1 − ρ)·Z′_i gives
E[max] = √(1 − ρ)·e_k, because the shared term doesn't depend on i. That is
right, but the sentence didn't repeat that it still needs equal true means. I
added "with equal true means". The evaluation-mean identity
E[Ȳ_i*] = Σ P(i* = j)·μ_j ≤ max μ_j is correct, and the page says it is unbiased
for the picked setting and not for the best one, as the commission requires.

**Reruns.** I extracted `copies.py` and `search.py` from the page's HTML into an
empty folder next to the code directory's `keydoor.py` and `runs.py`, and ran
all four printed commands with `uv run`. The folder had no cache, so `runs.npz`
and `grid.npz` were retrained (6.5 min on 4 cores). All four outputs match the
printed outputs byte for byte, and both caches match the writer's. I also reran
the handoff's off-page checks (`newseeds.py`, `shape.py`), and every figure
listed there reproduced. On new seeds 600-1199 the shared/separate gaps are
1.11 and 1.45, so the conclusion holds.

**Figures.** I recomputed every coordinate in Figs 1, 3 and 4 from the printed
output: dot positions, mean bars, the 9.55 and 10.61 lines, all 24 points of
Fig 3 on its log axis, and the 2.45 ceiling. All of them are right. Table 1
matches the output. The prose figures check: 1.20 = 3.17/√5 × 0.846, gaps of
1.07 and 1.40, 1.63 from the k = 9, n = 5 row, 37%, within 0.13 at n = 30, and
within 0.02 under `--normal`. Problem 1 (1.03 and 43 seeds) and problem 2 (0.25)
check.

**Breaks and fixes.**

- Patterson et al. p. 22 call the two-stage procedure "a reasonable place to
  start", and their own recommendation goes further, to a bootstrapped version.
  The draft said they "recommend" it. I changed it to their wording and kept
  "likely to underestimate" in their terms. The citation still points at the
  same passage.
- The draft credited the smaller real-grid gap (1.07, or 1.40 separate, against
  1.63 for copies) to "real merit". That is only part of it. The settings that
  tend to win, power 0.9, have per-run spreads near 1.7 against the copies'
  3.17 (Table 1), and the formula scales with σ. I narrowed the sentence to the
  two things the table shows. This change narrows the claim to the record and
  does not hide a gap: the shared-seed part keeps its removal test
  (`--separate`).
- Problem 2 made scoring the runner-up depend on the winner "disappointing".
  The answer, an unconditional max of two, then didn't match the question. I
  restated the problem so both settings are always scored. The answer stands.
- Harter's locator read "Table 1, row k = 1". In Harter's notation k is the
  order statistic, but on this page k counts settings, so a reader would land on
  the wrong idea. The locator now says which column it is and which sample
  sizes. The source note says "expected-maximum values".
- Patterson's §3.2 sentence calling the effect maximization bias was cited as
  primary, but the evidence record marks the Q-learning analogy as secondary in
  that source. I cut the sentence for length (see below). The paragraph already
  draws the parallel from the course's own derivation. After the cut, sources 3
  and 4 were renumbered so they number in order of first citation.

**Citations.** I opened every href. The two DOIs (Harter, Smith and Winkler)
resolve to the publisher's article page, which is gated (403 to a script). The
notes say so, and those pages are the documents that own the claims. JMLR (×2),
the Dartmouth correction PDF and arXiv return 200 on the right document. I
reopened the Patterson PDF (§3.2 pp. 21-22, the p. 33 key insight, HARK'ing on
p. 43), the Smith and Winkler correction, and Bergstra and Bengio §1. Each
passage says what the page cites it for. All five `data-nb-kind="primary"`
labels hold: each author owns the table, proposition or recommendation cited.

**Headline, dek, subheads.** I checked every number in them against the output
(10.9, "a full start" = 1.07, fifty seeds, five tuning seeds). None of them
names a person or an institution.

## Reads well

**Focus question: is the three-copy illustration a third result?** No. Fig 1
is the template's required small case. It shows one search on seeds 0-14 and
reports no averaged finding, so it doesn't count. It is also already folded into
result 1: the same script prints it, in the same output block, and the
derivation's 1.20 is checked against it. The page reports two results, the
copies-versus-formula table with its `--normal` removal test and the grid search
with its `--separate` removal test. That is within the series limit. Nothing
was cut for this reason.

What went:

- "On Key and Door, then, the formula overstates the bias of a search on a few
  seeds." This closed the copies section by restating its first paragraph. It
  said nothing.
- "Nothing here depends on the learner." It fits any lesson (placeholder test).
  It went with the PPO and Bergstra paragraph it opened. That paragraph held two
  side points the commission allowed but did not require. Bergstra keeps his
  Go-deeper row, and I cut the paragraph as a whole idea under the length rule.
- "Double Q-learning removed the bias by letting one table pick the action and
  another table value it." This repeated the Why this matters card and the
  Background row. I merged it into the next sentence.
- The max(x, y) identity in the k = 2 sentence. It retold how an earlier lesson
  worked its problem, which the template rules out. The link and the credit
  stay.
- Fig 2's caption repeated the paragraph above it. It is now one line.

I checked the briefing for leaks. No sentence follows the commission's or the
voice guide's clause order. The opener ("Let's give the course's Q-learner …
three names") opens on a demonstration, which is the voice guide's Olah move in
the article's own nouns. The prose throughout reads at the register the guide
describes, so I lifted nothing.

**Recent-pattern notes.** The headline has no number and no mechanism clause.
The dek is one subject-verb sentence with no "X, and Y" join and no contrast.
The five headings vary: two are argument steps without a number ("How far the
best of k means overshoots", "A second look turns evaluation seeds into tuning
seeds"), and none is a full numeric finding. The opener isn't a re-entry. After
my edits, two of four figure captions end on "From the output of X". I rewrote
Fig 1's tag and dropped Table 1's, since the paragraph above it names
`search.py`. The page now has no forward pointer to a later lesson.

## The experience

**Rendered page.** I built it with `nb preview` and captured it with Playwright
at 390 and 1280 px, in light and dark. Nothing scrolls the page sideways. On a
phone, Table 1's power-0.9 column, which holds the best setting, sat off-screen
inside the card's scroll area. I moved each standard deviation onto a second
line in its cell and said so in the caption. The table now fits at 390 px. In
Fig 4's caption, `--separate` broke across lines at the hyphens, and now it
stays on one line. Figs 1-4 and the three equations read cleanly in both themes,
with no overlapping labels and no short arrows.

**Length.** By the template's definition, the prose on the rendered page is
2,205 words, down from 2,297 (headline and dek add about 35). That sits at the
cut line. The cuts took a side paragraph and repetition, and every explanation
was left whole.

**What it gives beyond its sources.** The sources state the optimizer's curse
for idealized normal estimates. This lesson measures it on a real learner with
a bounded, skewed score. It shows where that score shape breaks the formula,
and it splits a real search's overstatement into what shared seeds and unequal
settings remove. That matches the handoff's original-work sentence. The
headline, "The seeds that pick a setting can't also score it", is the page's
largest claim, and the derivation and the fresh-seed run support it.

## Edits

- `copies.py`: the e_k line prints k = 2, 3, 4, 9, 27, the values the page
  uses, instead of 2, 3, 9, 10. Both outputs were rerun, and only that line
  changed (the search RNG is untouched).
- Fig 1 caption: the tag phrase is replaced by the seed range and its source.
- Harter: "for k up to 400" is cut, and the locator and source note now say
  which column was read.
- Cut the Patterson "call the tuning version maximization bias" sentence and
  its citation.
- Merged the Double Q-learning recap into "A search can remove the bias the way
  Double Q-learning did, with seeds in place of tables".
- Cut the max(x, y) identity from the k = 2 sentence.
- Fig 2 caption shortened.
- Patterson: "recommend" becomes "call … a reasonable place to start", and
  "tends to" becomes "is likely to".
- Correlation paragraph: added "with equal true means".
- Copies section: cut the closing restatement.
- Grid: "real merit" is replaced by the two factors Table 1 shows (high true
  means, and spreads of about 1.7 against 3.17).
- Table 1: the "From the output" tag is gone, the header reads "Exploration",
  each standard deviation sits on its own line, and the caption says so.
- Fig 4 caption: `--separate` no longer wraps.
- Leaks section: cut the PPO and Bergstra paragraph.
- Problem 2: restated as an unconditional best of two.
- Sources 3 and 4 swapped to keep citation order.
- The article was regenerated from `code/article.tmpl.html` with
  `scratch/fill.py` and stamped.

## Decision

approve. The page is correct and reads well. No change remains for the writer.
Every fix above was made from the record, the reruns and the reopened sources.
