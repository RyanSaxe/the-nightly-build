# Editorial review: feature/el-nino-record-by-index (editor/01)

## Correct

Thesis, from the draft alone: the 2026 El Niño is the strongest since 1950 on the ONI, which NOAA stopped using for official monitoring on 1 February, and fourth on the RONI it uses now; on RONI, topping the list in October–December or November–January takes a monthly value above any since 1950. Under it:

1. SON 2026 is 2.73 on the ONI (prior high NDJ 2015, 2.59) and 2.15 on RONI, behind 1982-83 (2.40), 1997-98 (2.28) and 2015-16 (2.25). Held. I downloaded `oni.ascii.txt`, `RONI.ascii.txt` and `Rnino34.ascii.txt` and sorted them: every value and the rank match.
2. The rank flips because the ONI − RONI gap has grown, to +0.58 in SON 2026, and the ONI record also depends on ERSST version. Held. The annual-gap bands (−0.37 to +0.09 before 2010 except 1988 and 1998; +0.25 to +0.64 since 2016) check against the record's series. The v5 and v6 ONI tables give 2015 NDJ 2.8 and 2.6. One break: the draft said the v5 ONI table "stops at May–July 2026", following the evidence record (MJJ). The live v5 page I opened has five 2026 cells, DJF to AMJ, so it ends at April–June. I narrowed the sentence to "ends in mid-2026", which both readings support, and I am asking the orchestrator which is right (below).
3. December would need 3.12 (2.97 to round to 2.5) for an OND RONI at CPC's line, and NDJ needs a December–January average of 2.71 (2.63), against a record month of 2.50 (Jan 1983). Held. The mean of Sep–Nov 2026 in `Rnino34` is 2.15 exactly, so RONI is the plain three-month mean, and the arithmetic follows. The writer's additions recompute: 3 × 2.40 − 2.29 − 2.09 = 2.82 and (3 × 2.40 − 2.09) / 2 = 2.555, printed as 2.56. The draft gave only the 2.82 and attached it to no season, straight after an NDJ sentence, so it read as an NDJ figure. It now carries both figures.
4. The absolute-anomaly view is stated fairly. Held. The WMO release I opened says "strongest El Niño since the start of modern datasets in 1950" and "has broken away from the rest of the pack", and names no index. OISST October 3.25 and November 2015 2.72 match `sstoi.indices`. CPC's October and November discussions carry the 54% SON and ~60% OND/NDJ odds against "+2.5°C or more for a 3-month RONI value", worded as quoted.

Labels: the WMO forecast is for "the central and eastern equatorial Pacific", not a "Niño-region", so I used the release's own words. The draft's "The highest month CPC has recorded since" had no clear antecedent for "since", so I rewrote it as the warmest month so far in CPC's files. L'Heureux's title comes from PNS 26-05, so that statement now cites [3] alongside [7].

Links: all fourteen `href`s open. The CPC, NWS and WMO pages return 200. IOP and Carbon Brief refuse curl with 403 but open in a fetching browser, and their text matches the cited passages: the abstract sentence, the 1/(1 − A) definition, and "around 4.1C". The circular PDF has the "simply removes" passage in FAQ item 5. Kinds: thirteen primaries are documents the quoted organisation owns. Carbon Brief is correctly marked secondary. No website is counted as an independent author.

## Reads well

Headline. "The record El Niño of 2026 ranks fourth on NOAA's official index" opened by calling the event a record in the paper's own voice, and the piece exists to show that the record depends on the index. A reader who only sees the headline gets two contradicting claims. The new headline is "The 2026 El Niño tops NOAA's former index and ranks fourth on its official one". The event is the subject, the verbs are in the present tense, both halves are in the data, and it does not use the "Organization says" frame. I did not use "a record only on the retired index", because the OISST monthly value is also a record.

Dek. The draft's dek ran 33 words and hung its number on the rounding convention ("by about 0.5°C" is 2.97 − 2.50). It now reads "Once the warming of the whole tropical ocean is subtracted, even matching the 1982-83 record by October–December takes a December warmer than any month since 1950." It runs 26 words and makes one claim that holds without the rounding argument (2.82 > 2.50). It has no attribution opener, no second contrasting figure, and does not restate the headline.

What went or changed. "The paper's authors" was a dangling referent: the paper had appeared only in an equation caption, so I named it as the 2021 paper that set out the method. "It measures how warm the box is" claimed more than an anomaly can show, so it now says what the anomaly is measured against. In the closer, the clause "which is the quantity NOAA now uses to monitor El Niño" repeated section 1, so I folded it into an appositive. "The version 5 table stops at May–July 2026" was also cut down (see Correct). Nothing in the draft came from the briefing or the voice guide's quoted passages. I found no borrowed Hausfather, Hand or Harford phrasing and no clause lifted from `commission.md`. The opener leads with the numbers, not a "but" reversal. The closer states the article's conclusion, not CPC's next release date. Both differ from the recent record.

Register: the draft already reads like the voice guide, plain and concrete about what is averaged over which months. It did not need lifting beyond the fixes above.

## The experience

The charts were the main loss on a phone. At 390 px the PNGs show at 324 px wide, so the draft's 22–24 px chart type rendered at about 6.5 CSS px, a third the size of the captions. I rebuilt all three with `nb chart` at 36 px type. The legends are gone and the series are labelled on the plot: ONI and RONI on the first dumbbell row, "ERSSTv5" beside the open circle, and "Dec 3.12 for 2.50" and "Dec 2.97 for 2.45" beside the December marks. The y-axis title is shorter. Chart text now renders at about 9.5 CSS px at phone width. I checked the page at 390 px in light and dark and at 1280 px: no horizontal scroll, no label collisions, and the arrows land on their bars. The data literals and assertions in each script are unchanged. The SVG map and the annotated equation stay, and they draw the mechanism the press prefers.

What the piece gives that the sources do not: no source ranks this event on the index NOAA now uses, and none works out what December would need. CPC's own odds assume a line that, on the November data, needs a month above any since 1950. The handoff's original-work sentence makes the same claim, so the piece is not a restatement of its sources.

## Edits

- Headline (h1, `<title>`, nb-meta title): "The 2026 El Niño tops NOAA's former index and ranks fourth on its official one".
- Dek (dekline and nb-meta): replaced with the 26-word sentence above.
- §2: "The paper's authors, … among them, wrote that" became "The 2021 paper that set out the method, with CPC's ENSO team lead Michelle L'Heureux among its authors, says". Added citation [3] for her title.
- §3: "The version 5 table stops at May–July 2026" became "The version 5 table ends in mid-2026" (record and live page disagree on the end month).
- §4: "Even passing 1982-83's 2.40 would take a December of 2.82°C" became "Even matching 1982-83's 2.40 takes a December of 2.82°C, or a December–January average of 2.56°C". 2.82 gives exactly 2.40, so the old "passing" overstated it.
- §4: "a Niño-region anomaly of about 3.7°C for December" became "a December anomaly of about 3.7°C for the central and eastern equatorial Pacific".
- §4: "The highest month CPC has recorded since is 3.25°C, for October" became "The warmest month so far in CPC's files is October, at 3.25°C".
- §4 closer: "It measures how warm the box is" became "It measures the box against its own 1991–2020 average". RONI is now introduced as "the index NOAA now monitors" in place of the trailing "which is the quantity…" clause.
- Sources [4] and [13]: replaced the descriptive labels with the pages' actual titles, read from the opened pages.
- chart-1.py, chart-2.py, chart-3.py: 36 px type, direct labels in place of legends, re-rendered with `nb chart`.
- `nb stamp`: 1,186 words, 14 sources, 5 minutes. Proof with `--check-links`: BLOCK 0, WARN 0, PUBLISHABLE.

## Decision

Approve. The argument holds on CPC's own files, and the remaining fixes were labels, scope and legibility, all made here. One factual question goes to the orchestrator: the v5 ONI table's end month. The article no longer depends on the answer.
