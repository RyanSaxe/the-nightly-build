# Editorial review: feature/ecoli-doubling-time-limit (editor/01)

**No change is required of the writer.** Everything I found was fixable from the
preprint and this checkout, and I made the fixes directly. The article is
approved.

## Correct

Thesis from the draft alone: the vessel that was built to select for fast
division first selected for sticking to its walls, which cost growth, and
shortening the transfer interval removed that route and let the lineages pass
their ancestor.

Claims under it:

1. Over the first 19,000 generations adhesion rose in every lineage and
   planktonic growth fell by about 5 percent.
2. The transfer interval, not the dilution scheme, decides whether attachment
   pays, because a dilution spares an attached cell and a transfer leaves it
   behind.
3. Halving the interval to 2 hours ended the biofilms and adhesion, after which
   doubling time fell in all five tracked lineages, to 16.73 ± 0.10 min in the
   fastest.
4. The traits that degraded on the way are reported as the authors read them,
   and the experiment locates no limit.

I re-read the preprint (pp. 1–11 for the results and methods, pp. 28–33 for
Supplementary Note 2) rather than the evidence record, and checked each figure
against the page that owns it.

How each held:

- Claim 1. p. 2 gives 39±5-fold adhesion, the fimS inversion, fimH's 903 bp and
  9 mutations with parallel hits at one residue, and the growth decline with its
  binomial p = 0.031, measured "in the planktonic state in separate OD readers".
  The draft carries all of this, including the measurement point. Held.
- Claim 2. Supplementary Note 2 (eqs. 24–26, p. 31) gives the article's
  equation, its five terms, and the mean dilution counts, 8.7 per cycle at 4 h
  and 2.7 at 2 h, with 8 or 9 and 2 or 3 as the actual alternation. The ~12
  percent figure is the main text's, p. 3, and the "three times slower"
  statement is the main text's Δμ𝑎/μ ≳ 0.7. Held.
- Claim 3. p. 3 for 16.73±0.10 min, the 14 percent gain, the vanished biofilms
  and "no sign of reactor adhesion so far"; Fig. 1G, which I read in the
  captured asset, for the five lineages landing between about 16.7 and 18 min.
  Held.
- Claim 4. p. 6 for motility and the +15 to +70 percent volume increase, p. 7
  for the 17–52 percent starvation loss and its DF = 3 null, pp. 9–10 for
  replication at 34.5 to 38.1 min in F, unchanged in B, and the authors'
  conclusion that replication is not a bottleneck. Held.

Breaks and fixes:

- **The dek's "41,000 generations later" is a number no document states.** The
  preprint's own phrasing, p. 3, is that the experiment continued "for 40,000
  generations and counting" after the change. The dek now reads 40,000. The
  headline, the dek and every subhead were otherwise checked term by term
  against the preprint: affiliation (Harvard Medical School, title page), the
  posting date of 30 November, the 16.7-minute figure, the 19,000-generation
  change, the 2-to-3-hour biofilm, and Lenski's 25 years to the same count
  (p. 4).
- **The 2.53 to 3.50 log-fitness range was printed without its condition.**
  Supplementary Note 2, p. 33, gives that range for the best attaching
  phenotype under the 4 h schedule *without a growth penalty*; with
  Δμ𝑎/μ = 0.5 the same schedule gives 0.29–0.75. The at-most-0.40 figure for
  the 2 h schedule is the no-penalty case too, so the comparison was
  like-for-like but the reader could not see it. The sentence now says "with no
  growth penalty while attached".
- **Fig. 3's alt text said doubling time "holds near 19 minutes" before the
  change.** Panel G shows it drifting up toward 20, which is the article's own
  5-percent decline. The alt text now matches the panel and the prose.
- The trait table's wording holds against its sources. "Flagella cost about 10%
  of the energy budget, with no obvious use here" is the preprint's own sentence
  at p. 6, "flagella consume roughly 10% of the cell's energy budget and confer
  no obvious advantage in our well-mixed reactors", with the cost figure cited
  to Schavemaker and Lynch, which owns it. "As in the Lenski experiment" is p.
  6's "Like in the Lenski LTEE analyses of Grant et al."; the row is not framed
  as a cost, and the column says so. The Lenski sentence in the opening is the
  preprint's comparison at p. 4, not the Nature feature's.
- Fig. 1's arithmetic checks out against the protocol it cites: 0.01 to 0.1 is
  3.3 doublings, a dilution halves the culture, the minimum inter-dilution gap
  of 0.33 h puts 9 dilutions in a 4-hour cycle and 3 in a 2-hour one, and the
  labelled means are the preprint's.
- Every `href` was opened as printed. Nature and both PMC addresses resolve to
  the right documents; the two bioRxiv landing pages return 429 from this
  runtime, which is the rate limit the evidence record recorded, not a dead
  address. I confirmed Reuveni's given name through the Crossref record for
  10.1038/nature22998, since the evidence record gives initials only.
- `data-nb-kind` audit: the Vigouroux preprint, the Duke preprint, Schavemaker
  and Lynch, and the Reuveni paper each own the claim they are cited for and are
  marked primary; the Nature feature is marked secondary and is cited only for
  the two years of running and the pandemic interruption, which is its
  reporter's own. No second website stands in for an author.
- Neither of the commission's two errors appears anywhere, including captions,
  alt text and the table. Growth falls during the 4-hour phase, and the article
  states plainly that doubling times come from free-floating cells in separate
  readers, so wall growth never entered the number.

## Reads well

One sentence went. "The vessel scored survival, and the cells found a way to
survive in it that made them slower at dividing" closed the biofilm section with
what the two sentences before it had already reported, the slowdown and the
authors' reading of it as adhesion's cost. It is the kind of line a writer puts
at a section edge when the section is already finished. Deleted, not replaced.

Two sentences were lifted where the draft was running flatter than the voice
guide's chain-of-causes register, and both gains were in clarity rather than
sound. "Nothing selected for traits that matter outside it" left "it" pointing
at nothing a reader could name, and now reads "the traits that matter when they
do", which hangs on the food the sentence already introduced. The closing
sentence began "What the vessel showed is that", a frame around the finding
rather than the finding; the piece now ends on two short sentences that state
what the five populations did.

"That threshold" at the start of the caution about the 2-hour fix sat three
paragraphs and a figure away from the 12 percent it referred to. Named it.

Nothing came from the briefing files. I read the commission's corrections
section for sentences a writer could lift whole, in particular its "the
selection the experimenters built rewarded a behaviour that made cells slower at
the trait they were selecting for", and the one sentence closest to it in clause
order was the section closer I deleted. Nothing came from the voice guide's
quoted passages: Greenwood's counted procedure and Zimmer's step-per-sentence
mechanism are followed as habits, not phrasings. Against the recent record, the
headline leads with a counted subject but is not "Most of the X"; the dek is two
clauses of cause and result rather than the named-instance appositive the
commission flagged; the headings are built five different ways and avoid the
"Where … / How much …" pair; the close is about the bacteria, not about a limit
of the system.

## The experience

I read the built page with `nb preview` and Playwright at 390 and 1280 CSS px,
light and dark, device scale 2. Horizontal page overflow is 0 in all four.

Fig. 3 is the preprint's four-row, five-lineage panel and it was rendering at
324 px on a phone, which put the doubling-time axis below reading size on the
one figure that carries the article's central claim. It is now inside the press
layer's `overflow-x: auto` wrapper with a 32 rem minimum, so a phone reader gets
it at 512 px and scrolls sideways through the lineages, with the caption outside
the scroll. Desktop is unchanged at 734 px. Fig. 1 holds its labels clear of its
traces at phone width, Fig. 2 is legible at both widths, and the trait table
keeps its third column behind the house table scroll.

The equation and its colour-keyed legend are the piece's densest moment and they
land where the reader needs them, between the mechanism and the consequence.
Nothing drags; the piece ends where its argument does.

What it gives beyond the sources: a reader can count the payments. Fig. 1 puts
one 4-hour cycle and one 2-hour cycle on the same clock, so the nine dilutions
that spare a wall-dwelling cell and the single transfer that punishes it are
visible as quantities, and halving the interval is visibly the removal of six
payments with the penalty untouched. The preprint states the means and the
algebra in two places and draws neither. That is the writer's own
original-work sentence in `draft-handoff.md`, and my answer before I opened it
was the same one.

## Edits

- Dek, in the article and in `nb-meta`: "41,000 generations later" to "40,000
  generations later".
- Two-hour section: added "with no growth penalty while attached" to the 2.53 to
  3.50 log-fitness sentence.
- Two-hour section: "That threshold" to "The 12 percent threshold".
- Fig. 3 alt text: "doubling time holds near 19 minutes" to "doubling time
  drifts up toward 20 minutes, then falls to between about 16.7 and 18".
- Fig. 3: wrapped the image in `<div style="overflow-x: auto">` with
  `min-width: 32rem`, caption outside the wrapper.
- Biofilm section: deleted "The vessel scored survival, and the cells found a
  way to survive in it that made them slower at dividing."
- Latent-traits section: "traits that matter outside it" to "the traits that
  matter when they do".
- Closing paragraph: "What the vessel showed is that five independent
  populations all converged … then shed it and passed their ancestor once a
  shorter timer stopped paying for adhesion." to "Five independent populations
  converged on sticking to the glass and grew slower for it. They shed it and
  passed their ancestor once a shorter timer stopped paying for adhesion."
- Re-ran `nb stamp`: 1,180 words, 5 sources, 5 min read.

## Decision

approve — the claims hold against the preprint page by page, the two commission
errors are absent throughout, and the fixes the review turned up were all mine
to make.
