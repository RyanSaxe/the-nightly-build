# Editorial review: feature/shap-derailment-weather-call (editor/01)

## Correct

Thesis, from the draft alone: RAIB puts the Shap derailment down to a blocked
drain on a known-weak slope and to the absence of any mitigation. The 2 November
teleconference chose that absence after its own tool scored the night 50%, the
lowest score in the mitigation band. A proving train would likely have found the
debris in the roughly 90 minutes it lay on the Up Main. The buried sensors are
RAIB's observation and not a cause.

Claims under it, and how each held against the report PDF (re-downloaded from
the printed href, 45 pages):

1. Drain and slope as causal. Paras 49-51, 58, 60-62, 64-65, 68-72 and 116 all
   held. Para 60 gives "substantially blocked by vegetation" and para 61 gives
   the crest drain "full, partially blocked", with water forming "a new channel"
   into the mid-slope drain. Para 70 puts the D4 slope on the at-risk list. The
   gap from 24 September to 3 November is 40 days, as printed.
2. The meeting's score and decision. Paras 32-34 and 75 match, and Figure 6
   (p15) matches the redraw criterion by criterion: 10/0/10/10/10/0/10, total
   50%. The 50% is the lowest score in the "50 or 60%" band, and one more zero
   gives 40%. Para 78 checked: the AEWP "suggested that it was not safe to
   maintain a site watchman in the dark". Para 79 checked: no obvious slot, and
   rain predicted over 2 days made the peak hard to time. Para 91 supports "the
   minutes did not record this recommendation, although they did note that it
   was not needed as trains were running through the night". Para 89 is a
   possible underlying factor, and the article calls it that.
3. The night. The times come from paras 35-38 and 99, and the Fig. 2 positions
   are to scale. I checked every y-coordinate against 1.6 px per minute from
   02:30. Para 80 supports the 90-minute claim.
4. Sensors not causal. Paras 97-104 and 118, and the press release's "did not
   cause this accident", all held.

Four breaks. All were fixed by narrowing to what the report says. None was
narrowed to hide thin reporting.

- "RAIB concludes that 039 and 040 went from still to buried": para 100 says "it
  is likely". It now reads "RAIB judges that 039 and 040 most likely went".
- "RAIB cannot say whether either change would have caught this slip": para 104
  covers only Senceive's other fast settings, and the report says nothing about
  whether the offline alert would have worked at Shap. It now reads "The report
  does not say whether either change would have caught this slip."
- "The sensors needed a faster measurement": para 104 says RAIB does not know
  whether faster settings would have worked, because nobody knows how long the
  burial took. It now reads "would have needed a measurement quicker than the
  burial".
- "the band that called for it" (the proving train): the band calls for
  "mitigations short of a BSR" (para 33), and the proving train was the
  engineer's choice within it (para 78). It now reads "the band that called for
  mitigation".

Smaller fidelity fixes: "judged site watchmen unsafe" became "advised against
site watchmen" (para 78, "suggested"). "Two days of rain" became "two days of
forecast rain" (para 79, "predicted"). "At 04:54" became "at about 04:54" (para
37). The Fig. 4 label "none issued" became "none shown", to match the tool's
rationale "No warning shown on met office site".

Headline, dek and headings checked against their owning paragraphs. "90
minutes" is 04:40 to 06:09:30, which is 89.5 minutes and RAIB's "approximately
90-minute period" (para 80). "Ruled out" fits paras 34 and 79. Neither line
assigns blame beyond causal factor 116b.

Every href was opened as printed. The report PDF, the investigation
announcement, USA 01/2025 and the press release all return 200 with the cited
words. BINDT returns 200 to a plain request, and its WAF blocks only a spoofed
browser user agent. The `data-nb-kind` labels hold. Four sources are RAIB's own
documents, labeled primary. BINDT is labeled secondary and is cited only for how
trade press read the USA. The article claims no independent corroboration. I
widened the s1 locator to include para 5, paras 103-104 and fig 14, all of which
the article uses.

Fig. 3 (RAIB Figure 8, captured) matches p17. Its alt text matches the traces.
Fig. 1 is an honest schematic. It converts Figure 9's plan view to a section,
the slope drawn at about 32°, and its caption says "not to scale".

## Reads well

Cut:
- "The risk was known." It said nothing: it passes the placeholder test, and
  the D4 sentence after it makes the point.
- "A slow train with a watchman, RAIB judges, would likely have found the debris
  'without risk to passengers'." This came from the briefing: it is the
  commission's re-angle sentence, nearly clause for clause. It is rewritten
  closer to para 80: "RAIB judges that a slow train carrying a watchman would
  likely have detected the slip".
- The old dek. It used the two-clause "and" shape the recent-pattern notes
  ruled out. Its "scored the risk one step above 'no action required' and then
  took no action" was a gotcha that read as blame beyond RAIB's causal finding,
  and it repeated the section heading word for word. It is replaced by one
  clause that states RAIB's finding and the score's meaning.

Fairness was the structural fault. In the draft, the timeline section stated
the minutes' reason and weighed it against the trains that actually ran. The
meeting's other two reasons (para 79) came only in the last section, after that
weighing. I moved the decision section ahead of the timeline. The meeting's
reasons now appear in full, in its own terms ("trains were running through the
night", plus the two para 79 reasons, plus what the minutes recorded), before
the night's trains are set against them. The proving-train definition moved
with it to its first use.

I found no borrowed phrasing from the voice-guide passages. Edges were read
alone. "Shap's score sat on the lowest of them" stays, because it ties RAIB's
general factor to this case. The closing comparison of sensors and proving
train now ends the article, after the sensors section it summarizes.

## The experience

The page now runs in the order things happened: the slope, the morning call,
the night, then the observation. Each section still sits on its visual. Checked
at 390 px and 1280 px in light and dark: there is no horizontal scroll, and
nothing overlaps beyond the 04:40:56 label sitting just inside the shaded
debris band, where it belongs. Fig. 3 is small on a phone, but the legend and
traces can be read.

What it gives beyond the sources: it puts the tool's 50% against its own bands,
and the minutes' "trains running through the night" against the one Up Main
train before the slip and a Down Main train that could not see the debris. It
ends on the contrast between the three things the sensors lacked and the one
decision the proving train needed. That matches the original-work sentence in
the handoff.

## Edits

- Reordered sections: fifty-per-cent now comes before debris-on-the-line and buried-sensors.
- Dek (header and nb-meta) rewritten as a single clause.
- Orientation: para 80 sentence rewritten away from the commission's wording.
- Drain section: cut "The risk was known."
- Decision section: proving train defined here, meeting's reason in its own terms added, "two further reasons", "forecast rain", "advised against site watchmen", minutes sentence rewritten.
- Decision section: closing comparison moved to the end of the article.
- Timeline section: opener now "The night trains the meeting cited ran."; "at about 04:54".
- Sensors section: "RAIB judges that ... most likely"; "The report does not say whether either change would have caught this slip."
- Closing paragraph: "would have needed a measurement quicker than the burial"; "the band that called for mitigation".
- Fig. 2 caption: cut "Times from RAIB." (the citation stays).
- Fig. 4 caption: cut "with its three bands"; label "none issued" became "none shown".
- s1 locator widened to include para 5, paras 103-104 and fig 14.
- Re-stamped: 1,198 words, 5 sources, 5 min. Proof: BLOCK 0, WARN 0, PUBLISHABLE.

## Decision

approve: the argument holds against the report, and every change it needed was
an edit, now made.
