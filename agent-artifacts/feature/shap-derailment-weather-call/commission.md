# Commission: feature/shap-derailment-weather-call

Authorized by `nb duty` for 2026-12-18 (open section). Template: article.
Strict: 600–1,200 words, 2–4 flexible sections, at least 5 sources.

## The story

RAIB Report 15/2026 (published 7 December 2026) on the derailment of a
passenger train that struck landslip debris in Shap cutting, Cumbria, on the
West Coast Main Line. Working claim, to be tested by the evidence: the cutting
had remote tilt-sensor monitoring, but the slip buried the sensors faster than
they sampled, so they went offline without reporting movement; the alerting
path for loss of sensors was not live, and the train reached the debris more
than an hour later. The post-accident changes (sampling interval, alert on two
or more sensors going offline) show the tradeoff between false alarms and
detection.

The angle for this paper's readers (engineers who run production monitoring):
a sensor system whose failure mode was silence, so missing data was the signal.
Show the mechanism and the sequence; do not lecture with an ML analogy. Any
comparison to software monitoring stays at most one sentence and only if the
report's own facts carry it.

Why now: final report published 7 December 2026.

## Boundaries

- The report is the owner of every timing, sensor ID, speed, rainfall figure
  and finding. Network Rail's bulletin and RAIB's 2025 urgent safety advice are
  primaries for what they state. Press coverage is context only.
- Separate RAIB's findings (causal, contributory, underlying) from what the
  article judges. Do not attribute blame beyond RAIB's findings.
- Distinguish the drainage defect and the weather/speed decision from the
  sensor failure; if the report says the sensors were not the cause, or that
  earlier action on the drain was decisive, that becomes the story.
- Injuries and human cost: report RAIB's figures plainly, once.
- The paper ran "rail-ownership-punctuality-gap" (UK train punctuality) on 11
  December. This is unrelated in subject; do not link it as background.

## Visual direction

Build sections around visuals: a timeline from the last train to impact with
sensor last-report times; a drawing of the cutting/sensor array and drain
(from the report's figures, captured with `nb asset` where a report figure is
better than a redraw); rainfall against the thresholds if the report gives the
series. Inline SVG per `press/editorial.md`.

## Recent-pattern notes (for writer and editor)

Recent feature headlines lead with a quantity or a named actor and a verb
("Counting bank holidays adds a tenth to...", "E. coli selected for fast growth
learned to..."). Several recent deks start with "The" + institution or a proper
noun and stack two clauses joined by "and"; avoid that two-clause dek shape
today. Recent section headings are full declarative sentences; build these
differently from one another. Recent closers end on an unresolved
institutional next step ("due in early 2027"); do not close on a pending date
unless the report makes it the conclusion.

## Models and effort

Researcher: inherit, high. Writing coach: inherit, low. Writer: inherit, high.
Editor: inherit, high (required). "capable" mapped to the session model.

## Re-angle after research (orchestrator decision, recorded)

The researcher's record (researcher/01/evidence.md) shows RAIB classes the
sensor failure as an observation, "not causal" (paras 95, 118), and finds that
even detection would not have prevented the accident because the system sent
no alerts to route control (para 102). Under this commission's own boundary the
story is therefore the causal chain RAIB does find: the blocked mid-slope drain
on saturated ground, a known-susceptible slope whose remediation was scheduled
for 2029–34, and the 2 November weather teleconference that rejected the
geotechnical engineer's proposed route-proving train when its decision tool
scored 50%. RAIB's para 80: a slow train with a watchman, run in the roughly 90
minutes after 04:36, would likely have found the debris without risk to
passengers.

New working claim: the decision that mattered was made the afternoon before,
on a scoring tool at its midpoint, and a route-proving train would likely have
found the slip in the 90 minutes before the passenger train arrived. The
sensors' silent burial is a supporting section, framed as RAIB frames it
(an observation, not a cause), including the 10-second measurement window
(sampling was every second) and wet debris blocking radio. Do not claim an
offline alert existed before the accident or that the new alert or 3-second
window would have caught this slip.

Slug changed to `shap-derailment-weather-call`. The Network Rail bulletin
NRB25-06 could not be opened; do not cite it. Five injuries (final report).
Rainfall values read off fig 5 are approximate; label them so or use the
report's stated totals (15 mm before the slip, a further 12 mm by impact).

Correction (orchestrator, after writer/01): the 2 November teleconference ran
10:00–10:24 (report para 34), so "the afternoon before" above is wrong; the
article's "the morning before" stands. 50% is the lowest score in the band
calling for mitigation, not a midpoint.
