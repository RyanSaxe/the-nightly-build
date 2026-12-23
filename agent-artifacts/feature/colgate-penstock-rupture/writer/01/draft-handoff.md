# Draft handoff: feature/colgate-penstock-rupture (writer 01)

## Original work

The article sorts the report's three primary causal factors by the stage each acts on.
Initiation is the lug placement and the residual stress, shown as flow-strength depths of
0.040 in. and 0.125 in. on either side of the 0.08 in. tear. Instability is the residual
stress and the toughness, shown on the failure assessment diagram. Using the report's own
numbers, the article then shows that only the heat-treatment counterfactual is backed by a
calculation, while the better-steel case is stated without numbers and the lug-spacing case
reaches only "likely".

## Proof

`nb stamp`, then the brief's exact proof command with link checks:
`BLOCK: 0`, `WARN: 0`, verdict PUBLISHABLE. Stamped at 1193 words, 5 sources, 5 min.
The series is strict and the ceiling is 1200 words, so the editor has about 7 words of
headroom. Any addition needs a matching cut.

## Choices the editor should know

- Visuals: Fig. 1 is the report's Fig. 6-104 (pressure trace, no spike). Fig. 2 is a drawn
  inline-SVG section of the weld gap and depth zones. The gap and depths share one scale and
  the weld shapes are schematic. Fig. 3 is `chart-1.py`, all 91 Charpy values from Tables
  13–16, with markers for 40°F, the fit's 4 ft-lb at 45°F and the 25 ft-lb spec for new
  steel. Fig. 4 is the report's Figs. 6-123 and 6-124 (the static-toughness diagrams, without
  and with PWHT). An annotated K_r equation and a three-row table close the piece.
  I checked all of them at 390 px and 1280 px, in light and dark.
- The FAD values in the prose (Kr about 0.59 with PWHT; the crossing between 160 and 203
  psi) are the researcher's chart readings and are hedged with "near" and "between". The
  0.57 comes from 25/43.7, which the prose shows.
- The Fig. 4 caption notes that the charts say 0.075 in. where the text says 0.08 in.
- Contradictions handled: the lawsuit and the 117 ft/h vs 100 ft/h guide are attributed in
  the orientation. The reuse decision is not attributed to anyone. The lug is never called
  "temporary". Return to service is given only as the 29 September "don't know" statement,
  with its date.
- Sources: 5, in first-citation order. The FERC letter is cited by accession number in
  `data-nb-note`, linked to the third-party copy.
- Left out to stay inside the band: the arrest-toughness diagrams, triaxiality, the video
  timing, the A212 withdrawal history, the erosion volume and the 94/108 ksi legend peaks.
  The peaks were deliberately omitted as mesh-dependent.

## Open questions

None blocking. Fig. 1 shows the powerhouse trace (about 584 psi) beside the rupture-location
trace (about 203 psi). The record does not state that the difference is elevation head, so
the caption does not explain it. If the editor wants that explained, it needs a sourced line
from the orchestrator.
