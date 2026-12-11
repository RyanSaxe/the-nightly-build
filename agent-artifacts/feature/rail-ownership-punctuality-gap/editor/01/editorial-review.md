# Editorial review: feature/rail-ownership-punctuality-gap (editor/01)

## Correct

Thesis, from the draft alone: the public/private punctuality gap the government cites
is a property of which operators sit in each group, and the 2026 slump at the newly
transferred operators was booked mostly to Network Rail. Under it:

1. Both Commons claims reproduce from ORR's tables.
2. With membership fixed, the late ratio was 1.62 in summer 2022, when at most three of
   the ten were public, and it averaged 1.58 before the 2025 transfers and 1.60 after.
3. 90% of the transferred five's added delay minutes in periods 4 to 6 was attributed to
   Network Rail. Their own-cause delay rose 8% and their operator-caused cancellations fell.
4. Counter-evidence: the cancellation gap widened in 2026 because private operators got
   worse, WMT and c2c worsened on their own account, and attribution is a convention.

I opened ORR Tables 3133, 3123 and 3184 and recomputed from the raw rows rather than the
record. All 18 fixed-group Time to 3 pairs and late ratios reproduce (80.37/67.79, ratio
1.641 for July to September 2026; 84.27/74.48, ratio 1.622 for summer 2022). So do the
13- and 5-quarter means (1.585, 1.598), the cohort changes (−4.7, −1.3, −5.6, GB −3.08),
the contemporaneous 79.06/78.46 and 80.28/69.49, the concession-inclusive 81.87/80.28, and
every Table 3184 figure: the cohort totals, the 90.2/5.0/4.7, 60.1/19.1/20.9 and
61.0/27.8/11.2 shares, +265% severe weather, +109% track, +8% own-cause, WMT +28% and c2c
+46%/+118%. The writer's derived figures (32.2, 19.6, 0.6, 10.8, 11.1, 12.6) are right.
I read Hansard and the c2c written answer through the official Parliament APIs. Both quotes
are verbatim, and the Members API gives Griffiths's post as Shadow Parliamentary Under
Secretary (Transport).

Breaks and fixes:

- **Headline place label.** "Britain's public rail operators" also covers ScotRail, TfW
  Rail and Caledonian Sleeper, which are public and outside the group. "Before they were
  public" was also wrong for three of the ten. The headline is now "The government's ten
  public train operators led on punctuality while most were still private".
- **DfT attribution.** "Figures it circulated" asserted in the paper's voice something only
  Newsdive reports. Following the commission's decision, the text now says "figures Newsdive
  reported DfT circulating" and keeps "has not published its grouping". I also removed
  "English", which the Chiltern statement does not use ("under contract with the
  Department for Transport").
- **Cohort dates.** The prose said "the five operators transferred from May 2025", which
  includes Chiltern (20 September 2026) and makes six. It now reads "between May 2025 and May
  2026" once and "the transferred five" after that. Chart 2's label is rebuilt the same way,
  as the commission decided.
- **ORR attribution quote.** The draft said "Fires, trespass and vandalism" go to Network Rail.
  ORR's p11 sentence lists "severe weather, vandalism, cable theft and trespass", and fires
  are not in it. The list now follows ORR's wording.
- **Concession comparison.** The 81.9% to 80.3% comparison is against the nine operators that
  were public for the whole quarter, not against the fixed ten (80.4%). The sentence now
  names the nine.
- **Contemporaneous grouping.** The 79.1/78.5 and 80.3/69.5 figures exclude open access and
  the fixed groups include it. The sentence now says "leaving out open access".
- **"Whatever its trains do."** That overstated the GWR point, which only holds at GWR's
  current level. It now reads "at that level its transfer alone will lower the public average".
- **Smaller wording fixes.** ORR's caveat covers "these statistics", so "operator tables" is
  now "statistics". "All nine fell from April to June" read as a fall during that quarter and
  now reads "against April to June". "Those still private until September" implied all five
  transferred in September, so it is now "the private five, Chiltern included".
- **Citation.** The Greater Anglia statement (s10) is added to the sentence dating the six
  transfers, because it is the source for the Greater Anglia, WMT and GTR dates.

Every printed href lands on its source. Two of them, Hansard and the written question,
serve a Cloudflare check to scripts and load in a browser. Both are canonical
parliament.uk addresses, and I confirmed their content by ID. The `data-nb-kind` values are
right: Newsdive is the only secondary and is marked secondary.

One small inconsistency is left, and the question below covers it. The summer cancellation
gaps are differences of the rounded group rates. Unrounded, 2022 is −0.004 (printed −0.01),
2025 is 0.205 (printed 0.20) and 2026 is 1.981 (printed 1.99). I did not change any figure.

## Reads well

- **Cut: it said nothing.** "Delay attribution shows where the transferred operators' losses
  were booked." It only announced the next sentence. Its one job, introducing the term, now
  sits inside the definition ("Under delay attribution, Network Rail assigns…").
- **Cut: it repeated the page.** "On the transferred operators' trains, 90% of the rise in
  delay minutes was attributed to Network Rail." The heading and the 90% bar label already
  carry the figure, so the paragraph now opens on what the chart cannot show: weather +265%
  and track +109%.
- **Rewritten: the dek.** It restated the headline with a number. It now carries the two
  things the headline leaves out: Alexander's 60% stood at 62% in 2022, and Network Rail
  carried 90% of the transferred five's extra delay. It does not open on a framing clause
  and has no review-status closer, which avoids the recent pattern.
- **One word for one idea.** The heading's "new delay" is now "extra delay", the term the dek
  and the orientation use.

I found nothing taken from the briefing or from the voice guide's exemplar passages. The
commission's phrases ("held fixed", "predates the transfers") appear only as the article's
own findings, written in its own words. The register matches the guide: arithmetic shown, no
raised voice, Griffiths's count called "exact" before it is set in context. The closer ("Each
transfer will change the gap the government cites before any train runs differently") passes
the placeholder test because it depends on GWR, Avanti and EMR moving across the line.

## The experience

Chart 1 now labels the summer quarters "Jul–Sep" in place of "Q3". In ORR's financial-year
quarters Q3 is October to December, so the old label invited a misreading the chart had to
explain away. Chart 2's top cohort now names its actual dates. I checked both charts at 390 and
1100 px in light and dark themes. Nothing overlaps or clips, and the page does not scroll
sideways. Two visuals are enough at this length, and a third would need a cut from the
argument.

Neither ORR nor either side of the Commons exchange shows the reader that the ten "public"
operators held the same lead over the private group in 2022, when seven were still privately
run, or that the transferred five's summer losses were booked to Network Rail. The handoff's
original-work sentence says the same, and it holds.

## Edits

- Headline (title, meta, h1) rewritten for the correct group and the three already-public operators.
- Dek rewritten to stop restating the headline and to carry the attribution finding.
- Orientation: "shadow minister" became "shadow transport minister".
- Section 2: DfT's circulated figures attributed to Newsdive as reporting; "English" removed.
- Section 2: s10 citation added to the transfer-dates sentence.
- Section 2: "operator tables" became "statistics" in the ORR caveat.
- Section 2: "transferred from May 2025" became "between May 2025 and May 2026".
- Section 2: concession comparison now names the nine operators public all quarter.
- Section 3 heading: "took 90% … new delay" became "was assigned 90% … extra delay"; section id and label updated to match.
- Section 3: "fell from April to June" became "fell against April to June".
- Section 3: cohort references now read "the transferred five" and "the private five, Chiltern included".
- Section 3: the announcing sentence about delay attribution was cut and the term folded into the definition.
- Section 3: the sentence repeating the 90% figure was cut.
- Section 3: ORR's list of external causes now matches p11 (fires removed).
- Section 5: "leaving out open access" added to the contemporaneous comparison.
- Section 5: "whatever its trains do" became "at that level … alone".
- Section 5: "Each move" became "Each transfer".
- chart-1.py: x ticks relabelled "Jul–Sep YYYY"; in-chart note trimmed; PNG rebuilt with `nb chart`.
- chart-2.py: top cohort relabelled "Transferred May 2025–May 2026" and docstring updated; PNG rebuilt.
- Restamped: 1,197 words, 5 min, 15 sources. Proof: BLOCK 0, WARN 0, PUBLISHABLE.

## Decision

approve. The argument holds against the primary tables, and every correction was within an editor's reach.
