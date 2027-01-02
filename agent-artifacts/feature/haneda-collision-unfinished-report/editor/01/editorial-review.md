# Editorial review: feature/haneda-collision-unfinished-report (editor/01)

## Correct

Thesis, from the draft alone: the JTSB's 17 December 2026 fact-finding draft
puts the Haneda sequence on the record to the second, and the analysis and the
cause are still owed by a final report that the law requires. Under it sit
three claims. The Dash 8 pilots took the C5 taxi instruction as a runway
clearance and crossed an unlit hold line 74 seconds before impact. The runway
occupancy alert ran for 67 seconds without sound, and Tower East never knew of
it. The stopped Dash 8 showed the approaching A350 one dim white strobe inside
the centerline light row. All three held against the draft's English (2.9,
2.12.2.4, 2.12.3, 2.21.1) and the evidence record.

Fig. 1: I checked every plotted time and all nine JAL516 distances against the
record's timeline and the Table 1-1 series, and recomputed the SVG coordinates
(3.6 units per second, 6 units per nm). All match, including the alert bar
ending at 17:47:28 and the stop bar running from 17:46:46 to 17:47:27. Fig. 2:
threshold, aiming point (300 m), touchdown (380 m), stop (560 m), 15 m light
spacing and the 14, 12, 9.7 and 400 cd bars are all to scale and all match the
record. The width comes from "60 m east of centerline, about 30 m from the
edge", so the plan is 60 m wide.

Two breaks, both found by reopening the cited sources.

1. The closing section said the Japanese behind the first progress report's
   "highly probable" is 考えられる. The Japanese edition of that report
   (jtsb.mlit.go.jp/aircraft/rep-acci/keika20241225-JA722A_JA13XJ.pdf, 3.2.1 and
   3.4.1, printed pp.125-128) uses 推定される in those sentences. 考えられる is
   the verb of 3.1.2 alone, which the English renders "It is probable" and which
   the explanatory material (s12, p.4) quotes. The evidence record extended
   the 3.1.2 wording to every use of "highly probable". Fix: the paragraph now
   says the first progress report named the same three points as combining
   factors, that its English calls this "probable", and that the Japanese
   考えられる means "is considered". That narrows the claim to 3.1.2, which both
   the record and the source support. "Highly probable" no longer appears.
2. The quotation "it would be difficult to detect the object unless the pilot
   consciously looked for it" was printed as what the draft "concludes". In
   2.22.1.5(3) it is an opinion of third-party evaluators, airline pilots who
   reviewed the Chubu video with A350 HUD imagery composited in. Fix: it is now
   attributed to "airline pilots who reviewed the test video".

Derived durations: the 41-second bar's caption says it subtracts the draft's
times. The prose now names a start point for each interval ("74 seconds from
the hold line to impact, 41 from the stop and 67 from the alert"). The old
"67 seconds under the alert" could be read as the full 68-second alert.

No sentence states a cause. The closing paragraph now cites the overview (s4,
p.1) for what is left to the final report. It no longer attributes that to "the
law", which requires a cause but says nothing about the pilots' reasoning.

Headline, dek and labels: "Tower East", "DHC-8-315", "34R", the dates and the
hearing date all match their owning documents. The dek said "the Coast Guard
crew". Finding 2.12.3.1 is about the captain and first officer, so the dek now
says "pilots".

Headline second clause. "and name no cause" meets `spec/headlines.md`. It has
a subject and a present-tense verb, and it is a claim the piece defends. It is
not a count, a colon subtitle or a question. The overview says in terms that
cause is excluded, and three years on that is the news. The 2024 report's
"three factors" might seem to contradict it. That report says itself that the
cause still has to be clarified, and the body now ties those factors to the
draft's findings. It stays.

Links and kinds: the proof's link check passes for all twelve hrefs. All twelve
sources are government primaries (JTSB, MLIT, e-Gov), and the piece claims no
independent corroboration.

For the orchestrator, not acted on: the same Japanese report shows the wording
strengthening, 推定される in 2024 and 認められる in the 2026 draft, while the
English goes the other way ("highly probable", then "it is considered"). That
comparison is not in the evidence record. I left it out. If you want it, it
needs a recorded line and about 25 words from somewhere else.

## Reads well

Cut: "There is no third progress report." The expectation of a third report came
from the commission, and nothing in the article sets it up. The useful fact
underneath, that the table lists every publication, moved into the table
caption with its source (s11).

The old "highly probable" paragraph gave a reader no subject for the phrase
("in its sections on the Dash 8 and JAL516"). The replacement links the 2024
factors to the three findings the reader has just seen.

The ministry's alert changes sat at the end of the DF paragraph, after the
interval sums. They moved to close the alert paragraph, where their subject is.
The DF paragraph now ends on the intervals that Fig. 1 draws.

The edges passed the placeholder test. "It does not say why", "There was no
moon", and "In January 2024 it made no sound" carry their nouns. Openers,
headings and the dek break the recent record's count headlines, "so" deks and
finding-phrase headings. The register matches the voice guide: times first,
plain statements of what the record leaves open.

## The experience

At 390 px and 1280 px, in light and dark, Fig. 1, Fig. 2 and the table show no
overlaps and no horizontal overflow. Screenshots are in the scratchpad, named
haneda-collision-unfinished-report-*. Fig. 1's labels are small on a phone but
legible.

What the piece gives beyond its sources: one time axis that sets the
transmissions, the Dash 8's positions, the silent alert and the A350's distance
side by side, and a to-scale plan that puts the stop point just past the aiming
point, inside the centerline row. The sources hold these in separate tables and
figures. The piece also shows that the three facts the 2024 report called
factors are the facts the 2026 draft now finds, and that the reason behind them
is still missing. This matches the writer's original-work sentence.

## Edits

- Dek (h1 dekline and nb-meta): "Coast Guard crew" changed to "Coast Guard pilots".
- Alert paragraph: now closes with the ministry's tone and "STOP IMMEDIATELY" sentence, moved from the DF paragraph.
- DF paragraph: intervals now read "74 seconds from the hold line to impact, 41 from the stop and 67 from the alert".
- Visibility section: "The draft's English concludes that" changed to "Airline pilots who reviewed the test video said".
- Table caption: "Every JTSB publication on the accident to 2 January 2027", citing s11 last.
- Closing section: removed "There is no third progress report."
- Closing section: replaced the "highly probable" / 考えられる paragraph with the combining-factors sentence and narrowed the s8 locator to 3.1.2, p.113.
- Last sentence: "is what the law leaves to the final report" changed to "is left to the final report", citing s4 p.1.
- Re-stamped: 1,195 words, 12 sources. Proof with links: BLOCK 0, WARN 0, PUBLISHABLE.

## Decision

approve. Both factual breaks were fixable from the cited sources and are
fixed, and the argument needs no change.
