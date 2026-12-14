# Editorial review: feature/rng-seeded-paper-data (editor/02)

## Correct

Thesis, from the draft alone: four columns of a PLOS One paper's data deposit are four consecutive
calls on one NumPy seed-42 stream, and chance cannot produce that match. How far any generator match
identifies its source depends on how many values it covers and how many decimals they print. Any
false positives on the scan lists would have to sit among the short, coarsely printed matches.

Claims under it, and how each held on a fresh read:

1. **The V̇O₂ column is 3.58 + 0.25 × randn(15) after seed 42, and the next 45 draws give columns
   C–E.** Held. Unchanged since round 01. The Fig. 1 caption no longer gives the largest
   difference, and the code listing still prints each column's maximum (4.9e-15 to 4.5e-13),
   matching Code 2 in the 01 record. The four (μ, σ) pairs have left the prose. Fig. 1 and the
   listing carry them, so the Results claim still has its numbers on the page.
2. **Each printed decimal costs a factor of ten per value, against a generous 10^20.6 search
   space.** Held. No figures changed. The Monte Carlo check (3.017 × 10⁻³ against 2.967 × 10⁻³)
   matches Code 3.
3. **Blacklight's Nature case.** Held, attributed, and unchanged.
4. **The scan authors' controls (new this round).** I checked each sentence against researcher/02's
   exact quotes and against the live comment API for post 229119568, which matches the record word
   for word. Both permalinks return 200. Three breaks:
   - **"Neither control" had nothing on the page to refer to for Kauffman.** The draft quoted his
     analytical estimate but left out the seed null control he describes in the same paragraph
     ("We also check how well other random seeds would predict the data in question as a null
     control"). The handoff says that control is cited, but no sentence stated it. Without it, the
     closing "Neither control" had only Elton's decoy run to point to, and the piece skipped the
     one thing Kauffman offered against Neuroskeptic's charge. The control is now in his sentence.
   - **"Neither author gives an expected number of false positives among the 500 or the 380" was
     unfair to Elton.** It is true to the letter of researcher/02's Limits. But the comment it cites
     (s9) gives the chance of at least one false positive across his whole run, 1 in 115, which a
     reader who clicks will see. A sentence saying he gives no expected count, beside a source that
     gives run-wide odds, repeats the round-01 fault in narrower form. I narrowed it to what both
     comments plainly lack: "Neither control is documented beyond those comments, and Kauffman
     shows no method." Both halves are in researcher/02's Limits. That is an edit to what the record
     supports, not a way around a gap. The gap is still stated, in its accurate form.
   - **"Both scan authors replied in its comments"** pointed back at Neuroskeptic, a person. It now
     reads "under the post".
   Kauffman's per-paper 10^20 and the article's 10^20.6 search space are still kept apart in two
   short sentences. "Quoting Claude's reading of his code" is accurate: Elton labels both the
   formula and the decoy paragraph as Claude's ("from Fable").
5. **"The 380."** This was undefined. "Released 380 papers" did not say what the 380 were. I opened
   Elton's post: "releasing information about 380 papers where I've found problematic unreported
   RNG usage". The sentence now says his scan "lists 380 with unreported generator use", cited to s6.
   This parallels Blacklight's "lists 500".

Headline, dek and subheads: unchanged from round 01 and still correct. Citation kinds hold. s8
(Kauffman, writing as "we" about his own scan) and s9 (Elton on his own scan) are primary for their
own controls. Neuroskeptic stays secondary. Every href resolves under the proof's link checks.

## Reads well

What went:

- "We did not supply the parameters." The next clause, "with μ and σ fitted freely", says the same
  thing. "A blind search" keeps the point in one word. Cut for length.
- "A simulation agreed:" became a plain statement of the two numbers. The check stays visible.
  Cut for length.
- "Papers" after "lists 500" (it repeated the noun), "for his figure" (implied), and "ordinary"
  before "corrections". All three cut for length.

Writer cuts checked: all hold. The Fig. 1 maximum-difference sentence repeated the listing. The (μ, σ)
values repeat Fig. 1. The removed rhetorical question was a slop form. Blacklight's
bulk-source-data explanation for the ranking is a loss, but "Neither rate comes with its count of
papers" still says the ranking has no denominators. The legitimate-match examples are covered by
"set aside matches the papers explain". One cut did not hold, Fig. 2's "The bottom two bars are
broken." The house standard asks for a non-linear scale to be noted, and on a phone the hatch marks
are small. A reader without the note takes the 210 bar for about 80 orders. I restored the sentence
and added the break to the figure's aria-label, which had none.

Section four's new paragraph reads in the guide's register: named people, exact quantities, each
claim at the strength its author gave it. The edges pass the placeholder test. The section's last
sentence ties the false positives back to Fig. 2 in the article's nouns. One sentence ran to 43
words with two joins (the proof warned), so Kauffman's claim is now two sentences, with the quote
attributed. No phrasing comes from the commission or the voice-guide exemplars. Nothing new copies
the recent record's openers, closers or dek.

## The experience

I rebuilt the preview and captured Fig. 2 and section four at 390 px in light and dark and at
1280 px. No horizontal scroll. The restored caption line wraps cleanly, and the SVG geometry is
unchanged. Section four is now the longest stretch of prose between figures. It stays readable
because each sentence carries one attributed fact, and Fig. 3 sits between the counts and the
controls. Captures are in `editor/02/captures/`, and the preview is in `editor/02/preview/`.

What it gives beyond its sources: Blacklight flagged one column. The piece shows that four columns
come from one stream, that a blind search returns the paper's printed figures, and how to price a
match by length and printed precision. That locates where any false positives on either list would
have to be, a point neither scan author's reply makes. This agrees with the writer's original-work
sentence. The headline still stands on the reproduction.

## Edits

- Section two: "We did not supply the parameters. A search over…" changed to "A blind search over…".
- Section three: "A simulation agreed: for three values at one decimal the formula gives … and simulation …" changed to "For three values at one decimal, the formula gives 3.017 × 10⁻³ and a simulation 2.967 × 10⁻³."
- Fig. 2 caption: restored "The bottom two bars are broken."
- Fig. 2 aria-label: added "The bottom two bars are broken and not drawn to scale."
- Section four: "lists 500 papers that present" changed to "lists 500 that present".
- Section four: "released 380 papers" changed to "lists 380 with unreported generator use" (Elton's post, intro).
- Section four: "Both scan authors replied in its comments." changed to "Both scan authors replied under the post."
- Section four: Kauffman sentence rewritten as two sentences, adding his seed null control: "Kauffman wrote that Blacklight tests other seeds as a null control and tunes its checks so a chance match is "negligible even across millions of papers". For a single paper, "this might be 1 in 10^20 or even less"."
- Section four: "…and neither author gives an expected number of false positives among the 500 or the 380." changed to "…and Kauffman shows no method."
- Section four: "Fig. 2 shows where they would sit" changed to "Fig. 2 shows where any false positives would sit".
- Section four: "nine ordinary corrections" changed to "nine corrections".
- Restamped: 1,197 words, 10 sources, 5 min. Proof with link checks: BLOCK 0, WARN 0, PUBLISHABLE.

## Decision

approve. The scan authors' replies are now in section four, fairly stated and sourced, and nothing
publication-blocking remains.
