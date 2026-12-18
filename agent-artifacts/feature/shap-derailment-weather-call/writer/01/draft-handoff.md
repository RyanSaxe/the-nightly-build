# Draft handoff: feature/shap-derailment-weather-call (writer 01)

## Original work

The article puts the 2 November decision-tool score against the tool's own
bands and the night's timeline against the meeting's stated reason. That shows
the score was one zero away from "no action required". It also shows that the
"trains running through the night" the minutes relied on were an Up Main train
an hour before the slip and a Down Main train that could not see it. RAIB states
each fact but does not put them side by side.

## Proof

`nb check ... --series feature --repo /home/user/the-nightly-build` with links:
BLOCK 0, WARN 0, PUBLISHABLE. Stamped at 1,195 words, 5 sources, 5 min.

No warnings left. The proof counts every text node toward the 1,200-word
ceiling: SVG labels, captions, citation numerals and the sources list as well as
prose. About 390 of the 1,195 words are outside the body prose, so any editorial
addition must be paid for with a cut.

## Evidence and voice notes for the editor

- **Passages read beyond the record's wording.** To redraw Fig. 6 and state the
  meeting's view fairly, I opened the report the researcher cited and read
  passages inside the record's locator ranges. These were: para 32 (the names
  and weights of the seven criteria), para 60-61 (mid-slope drain
  "substantially blocked by vegetation", crest-drain water cutting a new channel
  into it), para 70 (slope on the at-risk earthworks list), para 78 (the weather
  plan treats site watchmen as unsafe in the dark) and para 79 (the meeting's
  reasons: traffic left no obvious slot, and the peak risk was hard to time).
  Every figure in the Numbers section is used exactly as given there.
- **Commission timing corrected.** The commission's re-angle calls it the
  afternoon before. The teleconference ran 10:00-10:24 on 2 November (para 34),
  so the article says the morning before.
- **"Midpoint" not used.** The 50% is described as the lowest score in the
  "mitigations short of a BSR" band (para 33), with the arithmetic that one
  more zero gives 40%.
- **Sensor 039.** Para 36 and para 99 disagree on the time of 039's last
  report. The timeline uses para 99 (04:36), which para 80 also uses.
- **Not claimed.** The article does not say that an offline alert existed
  before the accident. It does not say that the new alert or the 3-second
  setting would have caught this slip, and it states that RAIB cannot say.
  NRB25-06 and Petley are not cited.
- **Visuals.** Fig. 1 (cross-section) and Fig. 4 (decision tool) are inline SVG
  redraws of Network Rail-credited material. Fig. 1 is schematic, and the slip
  outline and sensor position are illustrative, not measured. Fig. 2 is drawn
  to scale from 02:30. Fig. 3 is RAIB's own Figure 8, captured with
  `nb asset pdf` from p17 (clip 62,62,460,352.5) with the scrollbar removed.
  I checked all four at 390 px and 1280 px in light and dark. Nothing overlaps
  and the page has no horizontal scroll.
