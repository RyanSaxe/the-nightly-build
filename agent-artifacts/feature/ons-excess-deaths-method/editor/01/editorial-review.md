# Editorial review: feature/ons-excess-deaths-method (editor/01)

## Correct

Thesis, from the draft alone: the ONS's Working Days model raises UK 2022 excess
deaths by 4,306 (10%), almost all of it in the Jubilee and funeral months, and
moves every year's total with that year's bank-holiday count. The ONS's December
article does not report any annual effect. Claims under it:

1. 2022 rises from 42,700 to 47,007, and June and September carry 6,275 of the
   change. Held. Recomputed from Table_3 row 7 and Table_2 rows 11, 12 and 15:
   Diff +4,306.2, June +3,987.3 (8.4%), September +2,287.7 (4.6%), May -2,079.7.
   May, June and September net to 97% of the year.
2. The year does not net out because Working Days fills the holiday-week dip and
   has no term for the catch-up that follows. Held. Table_1 rows 28/29 and 44/45:
   the Jubilee week goes from -1,394 to -591 while the next week stays near
   +1,900, and the funeral week goes from -1,058 to +52 while the next barely
   moves (+1,324 to +1,309).
3. In the 2025 Easter window the new model moves the deficit and does not remove
   it. Held. Weeks 16 to 19 match the blog (-4,823 to -2,265). Weeks 13 to 20 in
   Table_1 rows 3191 to 3198 sum to -4,187 (current) and -4,700 (Working Days).
4. The case for Working Days is consistency, not best fit. Held. I recomputed the
   BIC counts from the Figures 6 to 11 CSVs: weekly 365/365 in every nation,
   monthly 64, 4 and 50 of 84. The best-model counts match Table 1. I also
   recomputed the volatility figures from Table_1: UK 929 to 582 (-37%),
   Scotland 95 to 86 (-9%).

One break, in the area the brief flagged. The dek ("which the ONS built its 2024
holiday test to prevent") and the closer ("the calendar the ONS's own Easter
test was built to keep out of annual figures") claim more intent than the record
supports. EAP216 pp.13 to 15 shows two things. The trial adjustment's
working-day correction netted to zero across neighbouring months, "as required".
Separately, the paper named preserving annual estimates as "an advantage" of
OHID's offset. Neither says the test was built to stop annual totals moving.
Supplementary Table 6 and the Impact section, both in the evidence record, show
the 2024 trial itself moving 2018's annual excess from +522 to -3,904, which the
ONS called a "notable" change. The article also had the "neutral" quote
describing the test as a whole, when the paper uses it for the net working-day
adjustment in its worked example. Fixes: the dek now says a 2024 ONS paper
credited a rival method with keeping the annual total fixed. The 2024 paragraph
now says what "neutral" applied to, adds the 2018 movement, and quotes the OHID
"advantage" as the paper words it. The closer now ends on the unreported annual
change. This narrows the claim to what the record supports. The reporting is not
thin here, because the workbook arithmetic carries the thesis without any
attribution of intent.

"Clear catch-up effect", the brief's second point. The draft said "Its data show
little catch-up after a single spring holiday" and left out the ONS's own
reading. Section 5 says Figure 2 shows "a clear catch-up effect following single
or double" holidays, then qualifies Figure 3: for single holidays, "no clear
evidence of a distinct two-week catch-up period". The paragraph now gives both
statements in the ONS's words before the 10,309 against 10,269 figures. I cut the
"Yet", because it set up a contradiction the ONS text does not contain. The real
tension, which is the single-holiday "absorbed within the same month" exclusion
against the 4.6% cut to September 2022, now stands without it.

Smaller fix: "The law requires registration within five days" became "A death
must be registered within five days, eight in Scotland". The GOV.UK page states
the deadline but does not name the law, and Scotland's deadline differs.

Labels in the headline, dek and headings checked: "a tenth" (10.1%), "due in
early 2027" (Notice), "4,306" (Table_3 K7). Every printed href and data-nb-url
returned 200 with the expected content type: ONS article and dataset pages, the
xlsx, the Fig01 and Fig03 CSVs, the generator CSV, EAP216 PDF, the blog, the
GOV.UK pages and JSON, and the OHID page. Every source is primary for what it is
cited for. The piece claims no independent corroboration, and every ONS document
in it is cited as the ONS speaking.

The Figure 10 quote stops before the caption's "with the OHID and Working Days
model also performing well". The section states the ONS's own case first and the
table carries the counts, so I left it.

## Reads well

Little went. The draft is plain and exact, close to the guide's register.
"Without coefficients, nobody outside the ONS can say how much of the 4,306 is
real timing" ended on an unclear noun. It now says "a genuine registration
effect", the record's term. "The ONS gives its reasons" was an empty lead-in and
I folded it into the attribution. To make room for the fairness additions I
trimmed inside survivors: the source sentence in the opener, "rarely being the
best model" to "rarely best", and "strongest after double ones".

Against the recent record: the opener states the finding and does not open on an
institution. The headline has a process, not a named entity, as its subject. The
dek carries no figures. The four headings differ in length and form. The old
closer ended on the unsupported intent claim. The new one ends on the piece's own
finding, not on a limit of the evidence, so it avoids the house closer. None of
the phrasings on the avoid list appear. The section sequence is not official
figure / reconstruction / divergence.

## The experience

Both charts match the record. Figure 1 values recompute from the chart-1.py
inputs against Table_1, and the Figure 2 bars match Table_2 column L.
Annotations are correct (coronation 8 May 2023, Good Friday 29 March 2024).
Captions are labels. The equation shows which term is new and admits gamma is
unpublished. Table 1 does the "all nations" comparison faster than prose could.
My edits were prose only and changed no layout, so the writer's phone, desktop,
light and dark checks still stand.

What it gives beyond its sources: the annual effect of the new model, by year
and by month, which the ONS workbook makes possible and the ONS article never
states. It also shows the weekly mechanism behind it. That matches the
original-work sentence in the handoff, which no longer leans on "built its
holiday test to avoid it". The headline holds as the largest claim: +10.1% of
2022 excess.

## Edits

- Dek (meta and page): "which the ONS built its 2024 holiday test to prevent" became "which a 2024 ONS paper credited a rival method with keeping fixed".
- 2024 paragraph: "neutral across April and May, as required" now attributed to the trial's added-back working days.
- 2024 paragraph: added "The trial still moved 2018's annual excess from +522 to -3,904" (EAP216 Impact, Supplementary Table 6; locator widened to "Options and Impact").
- 2024 paragraph: OHID quote reintroduced as the ONS crediting it "with an advantage".
- Catch-up paragraph: replaced "Its data show little catch-up" with the ONS's own "a clear catch-up effect" and "no clear evidence of a distinct two-week catch-up period"; locator extended to Figures 2 and 3.
- Catch-up paragraph: removed "Yet"; "excludes single-holiday months from catch-up" became "from catch-up adjustment".
- Catch-up paragraph: "The ONS gives its reasons. Modelling catch-up" became "The ONS says modelling catch-up".
- "The law requires registration within five days" became "A death must be registered within five days, eight in Scotland".
- "is real timing" became "is a genuine registration effect".
- Closer: "that comes from the calendar the ONS's own Easter test was built to keep out of annual figures" became "a change to annual totals that the December article never reports".
- Opener: restated the derivation sentence more briefly (same content).
- Consistency section: "rarely being the best model by month" became "rarely best by month".
- Restamped: 1,190 words, 5 min, 8 sources.

## Decision

approve. With the intent claim narrowed and the ONS's catch-up reading quoted, the
argument stands on the workbook and the record, and the proof passes at 1,190
words.
