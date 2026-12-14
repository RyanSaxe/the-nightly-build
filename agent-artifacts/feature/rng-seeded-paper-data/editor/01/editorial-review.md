# Editorial review: feature/rng-seeded-paper-data (editor/01)

## Correct

Thesis, from the draft alone: four columns of a PLOS One paper's data deposit are four consecutive
calls on one NumPy seed-42 stream, and the match leaves no room for chance. How far any generator
match identifies its source depends on how many values it covers and how many decimals they print.
That is the measure the untested false-positive question about Blacklight's 500 turns on.

Claims under it, and how each held:

1. **The V̇O₂ column is `3.58 + 0.25 * randn(15)` after seed 42.** Held. Blacklight's report says
   so ("to 14 decimal places") and the record reproduces it from the Zenodo file (max difference
   4.9e-15). The PLOS page prints 3.58 ± 0.25 L/min, and its Data Availability statement names
   Zenodo 17702665.
2. **The next 45 draws give the next three columns, and a free search recovers the (μ, σ) printed
   in the Results.** Held for the generator parameters. I checked the PLOS Results paragraph: 3.39
   ± 0.21, 226.1 ± 18.3 and 6.9 ± 3.7. The writer's handoff found that the deposited columns'
   own sample statistics differ from those figures for three of four variables. The draft never
   claims they agree. It says only that the Results print the pairs as measured means ± SD,
   which matches orchestrator decision 5. The closing line now says "mean ± SD" rather than
   "means", to keep it exact.
3. **Each printed decimal costs a factor of ten per value, and a generous search space is
   10^20.6.** Held. I recomputed log10(2^32 × 10^6 × 10^4 × 10) = 20.63, the margins 210 − 20.6 =
   189.4 ("more than 180 orders") and 30.0 − 20.6 = 9.4 ("nine orders"), and the Fig. 2 bar
   lengths at 2.25 px per order, dashed line included. Every value matches the record's Code 3
   output.
4. **Blacklight's Nature case.** Held, and it is attributed. The recipe page states "values
   1,159 through 1,236, counting from one" and a control of 0/78 for rng(1)–rng(200). The page's
   own table and script output count from zero (row 3 is "draw 1,158"). The article follows the
   prose statement, which is consistent with `z(1159:1236)`. No change needed.
5. **No false-positive rate has been estimated for either scan.** This claim breaks, in part.
   See the question below.

Breaks and fixes:

- **Fig. 3 misdrew the overlap.** The caption and aria-label call the diagram area-proportional.
  The circle areas were right (500 : 380), but at the drawn centre distance the lens was worth
  about 47 papers, not 147, so the overlap looked a third of its size. I solved for the distance
  that gives 147/500 of the Blacklight circle (63.7 units), moved both circles and the labels to
  match, and made the caption say that the overlap is proportional too.
- **"Different corpora … produced the two rates" contradicts Elton.** His sentence gives
  Blacklight's 0.45% as the rate "for Nature Communications papers in the Europe PMC corpus",
  which is the corpus he scanned. His own explanation of the gap is depth (fewer papers, more seeds
  and generators). I replaced the sentence with his explanation, attributed to him, and added
  that neither rate comes with its count of papers, which is in the record.
- **"Kept 500" implied a funnel the report does not describe.** After setting aside legitimate
  matches, Blacklight's report says it found "thousands of examples". The 500 are the papers it
  lists. The sentence now says it "lists 500 papers that present the values as data without
  saying they were simulated".
- **"The paper's next three columns."** The paper has no columns. The deposit does. Fixed.
- **Fig. 2 caption** said rows one to four were the same 15 values. Row five, the deposited
  precision, is the same 15 values too. Fixed.
- **Seed control for the PLOS case.** "Misses the V̇O₂ column by 0.24 L/min" read as an average.
  The figure is the largest error of the best fit, so the sentence now says "seed 5543, is still
  off by up to 0.24 L/min", from the record.
- **Crossref href.** It pointed at `api.crossref.org/works/…`, which gives a reader raw JSON. It
  now points at the Crossmark record for the same DOI, which shows "Document is current". The
  locator says the check covered all 500 DOIs. The citation is still for the same claim.
- **Citation kinds.** These hold. All three Blacklight links are one author and are marked
  primary for Blacklight's own claims. Elton is primary for his own scan. The article says in
  its own words that the 0.45% is second-hand. Neuroskeptic is marked secondary, as the record has
  it. That under-claims and does not invent independence. Every href resolves to the source.
  Zenodo returns 403 to a bare client but serves the record to a browser user agent.

**The open break (question for the orchestrator).** The Neuroskeptic post the article cites
(s4) has replies underneath from both scan authors, and the evidence record does not include
them. Derik Kauffman writes that Blacklight estimates the chance of an accidental match and tunes
its checks so that it is "negligible even across millions of papers. For a single paper this might
be 1 in 10^20 or even less", and that it runs other seeds as a null control. Dan Elton describes a
36-bit match threshold, an estimated 1-in-115 chance of at least one false positive over his whole
run, and a decoy run against unused seeds that gave 0 hits at that threshold. The post's own claim
still stands as Neuroskeptic's: neither has done the empirical estimate "as far as I can see".
The draft, however, said in its own voice that "nobody has estimated" the false positives, and
headed the section "Nobody has counted the false positives among the 500". A reader who clicks s4
finds both people disputing it. The standard requires the article to be fair to the view it
reports against.

My assumption while waiting: the replies are not in the record, so I did not add them. I
narrowed every absolute to Neuroskeptic's attributed claim, and I renamed the section after the
article's own reasoning, which holds whatever the replies say. I ask the researcher to record
both comments (author, date, locator, and the exact sentences above) so that two sentences can go
after the Neuroskeptic paragraph. For example: "Both scan authors answered under the post.
Kauffman wrote that Blacklight tunes its checks so a chance match would be negligible across
millions of papers, perhaps 1 in 10^20 for a single paper; Elton reported a decoy run against
unused seeds with no hits at his threshold." Kauffman's 10^20 sits beside the article's own
10^20.6 search space, which helps the piece. The article is at 1,199 words, so the addition needs
an equal cut. The orientation's Neuroskeptic sentence (20 words) is the one to take out, since
section four makes the same point.

## Reads well

What went:

- "A match shows that values came from a generator. It does not show why." It came from the
  briefing: orchestrator decision 4 and the record's Contradictions section ("A match establishes
  that the published values came from a generator. It does not establish why"). It also made the
  same move as the closing paragraph two paragraphs later. The closer keeps the point, in the
  article's own nouns.
- The dek. It repeated the recent mold of a leading statistic plus a trailing clause, and its
  clause ("which is how to weigh each of Blacklight's 500 flagged papers") claimed more than the
  piece shows, since printed precision is half of the measure and the per-paper thresholds are
  not public. It also restated heading three. The new dek gives what the headline leaves out: who
  (PLOS One, Blacklight's list) and the detail no other paper has (the Results print the four
  generator calls' parameters as the runners' mean ± SD).
- Orientation heading "A running study's oxygen readings come from seed 42" restated the headline.
  It is now "Seed 42 matches a PLOS One deposit to 15 significant figures", which states the
  precision the argument depends on.
- Section four's heading was an absolute the record does not support (see above). It is now "False
  positives would sit in the short, coarse matches", the article's own step.
- "Fig. 1 traces the four calls on one stream…" lost "on one stream", which the heading already
  says. "Measurement" went too, to keep the piece inside the band.

Standalone fixes: Neuroskeptic is now introduced ("the blogger Neuroskeptic"), and the
orientation no longer says "neither scan" before a second scan has appeared.

I checked the borrowings. No Data Colada phrase or finding appears ("It should not look like
this", "driving twins", the fraud verdict), and neither do O'Neill's or Bik's clauses. The register
is the guide's practitioner register throughout: first person, the shortcut stated, the check
reported ("A simulation agreed"). I found no flat stretch that needed lifting. The last sentence
passes the placeholder test because the Results-versus-generator fact carries it.

## The experience

The figures do the work. Fig. 1 shows the mechanism, the code listing lets a reader rerun it,
and Fig. 2 is the article's own argument in one picture. Fig. 3 was the one visual that misled,
and it now shows the overlap at its true size. I previewed the page at 390 px and 1280 px in light
and dark themes and found no horizontal scroll and no overlapping labels. The new Fig. 3 bottom
labels clear each other on a phone.

What it gives beyond its sources: Blacklight flagged one column. The piece shows that four
columns come from one stream, that a blind search returns the paper's printed figures, and how to
tell a long, precise match from a short, coarse one, where any false positives on the list would
have to be. That agrees with the writer's original-work sentence. The headline is defensible from
the reproduction.

## Edits

- Dek (meta and header) rewritten: "The PLOS One paper, one of 500 on Blacklight's list, prints the parameters of all four generator calls as its runners' mean ± SD."
- Orientation heading: "Seed 42 matches a PLOS One deposit to 15 significant figures".
- Orientation: "the paper's next three columns" changed to "its next three columns" (the deposit's), with the sentence merged.
- Orientation: "Nobody has estimated how many of the 500 fall short of it" changed to the attributed "The blogger Neuroskeptic finds that neither Blacklight nor a rival scan has measured how many of their matches could be chance."
- Section two: "on one stream" and "measurement" cut from the Fig. 1 handoff sentence.
- Section two: seed control now reads "The best fit, seed 5543, is still off by up to 0.24 L/min".
- Fig. 2 caption: "Rows one to five print the same 15 V̇O₂ values at rising precision, the fifth as deposited."
- Section three: "In its control," added before "seeds 1 to 200 match none of them".
- Section four heading: "False positives would sit in the short, coarse matches".
- Section four: "kept 500 presented as data without disclosure" changed to "lists 500 papers that present the values as data without saying they were simulated".
- Section four: "released 380" changed to "released 380 papers".
- Fig. 3: circles re-spaced so the overlap area is 147/500 of Blacklight's circle; labels re-centred; caption now "Areas, the overlap included, are proportional to the counts."
- Section four: "Different corpora and search depths produced the two rates…" replaced with "Elton puts the gap down to depth: Blacklight scanned fewer papers with more seeds and generators. Neither rate comes with its count of papers."
- Section four: "Neuroskeptic notes" changed to "Neuroskeptic argues".
- Section four: "A match shows that values came from a generator. It does not show why." deleted.
- Closer: "as the means of 15 runners" changed to "as the mean ± SD of 15 runners".
- Source 8: href changed from the Crossref API JSON to the Crossmark record; locator updated to match.
- Restamped: 1,199 words, 8 sources, 5 min. Proof: BLOCK 0, WARN 0, PUBLISHABLE, with link checks on.

## Decision

Not approved yet, and no redraft: the argument stands. One change still blocks publication. Both
scan authors' replies under the Neuroskeptic post have to go into the record and then into section
four, with an equal cut, before the piece is fair to the scanners it reports against.
