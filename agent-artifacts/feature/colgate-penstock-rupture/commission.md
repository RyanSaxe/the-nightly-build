# Commission: feature/colgate-penstock-rupture

Run date: 2026-12-23. Source: scheduled `nb duty`, open series. Topic chosen by the orchestrator
from four scouted candidates (others: US Census negative net migration, Azure storage outage
preliminary review, World Malaria Report 2026).

## Topic and why now

In February 2026 the 14-foot penstock at Yuba Water Agency's New Colgate powerhouse on the North
Yuba River (California, FERC project P-2246) ruptured. The Independent Forensic Team's report to
FERC, dated 15 December 2026, gives the cause. Primary document:
https://www.yubawater.org/DocumentCenter/View/8986/Colgate-Penstock-Incident-IFT-Panel-Report-PDF

Scout's reading, to be verified, not repeated as fact: the fracture began at the weld of a
temporary lifting lug added in 2025 beside an existing reinforcing-collar weld, never
post-weld heat treated, on 1960s ASTM A212-B plate of low impact toughness at operating
temperature; a small "pop-in" tear became brittle fracture under normal rewatering pressure.

## Angle (direction)

The finding the piece must establish from the report: which combination of conditions let an
ordinary operating pressure split the pipe, and what the report's tests show about each condition.
The original work is to show readers the fracture-mechanics logic (stress concentration, residual
stress, material toughness at temperature) with the report's own measurements, so a reader can see
why no one factor was enough. The researcher tests that angle against the report; if the report
names a different decisive factor, follow the report.

## Visual direction

Each section is built around one visual. Candidates: a drawn diagram of the lug, collar welds and
crack origin and path; the Charpy energy-temperature data with the operating temperature marked;
a figure captured from the report with `nb asset` where its own image shows it best. The writer
chooses; at least one drawn mechanism diagram.

## Boundaries

- Cite the report by section and page for every finding. Secondary coverage for context only.
- Keep consequences (water released, erosion, outage, cost) to what the report or the agency
  documents state.
- Do not attribute blame beyond what the report states; separate the report's findings from any
  judgment.
- 600-1200 words, 2-4 flex sections, at least 5 sources.

## Recent patterns to break

The last two failure-investigation features (A220 engines 2026-12-21, Shap derailment 2026-12-18)
both walked a linear chain of causes, one figure per link, ending on a timeline or certification
point. Do not repeat that shape. Recent headlines often take the form "<agent> <past-tense verb>
... after/that ..."; and one recent heading was a bare quoted figure ("Fifty per cent, one step
above ..."). Avoid both.

## Neighbours in this edition

Daily Brief (2026-12-23) and RL lesson on action masking in policy gradients. The brief must not
carry this story.

## Production

| Role | Model | Effort |
| --- | --- | --- |
| writing-coach/01 | inherit | low |
| researcher/01 | inherit | high |

## Decisions recorded during production

- Return to service: Yuba Water's 29 September newsletter statement ("we still don't know"), dated
  as such, is sufficient; no further attempt on the Cloudflare-gated recovery site. State it with
  its date or leave return to service out.
- FERC letter: cite by accession number 20260217-3073 with the third-party copy as the URL, noting
  the copy in the source note.
- Do not call the lug "temporary"; the report does not, and the lug was in place at rupture.
- The counterfactuals carry different weight: post-weld heat treatment has numbers behind it
  (p. 195 "ample margin"); typical penstock steel and moving the lug do not. The piece must say so
  rather than present three equal "any one would have prevented it" claims.
- The contractor's lawsuit and the rewatering rate (117 ft/h max vs a 100 ft/h guide) are the
  contradictory evidence; address them fairly in a sentence or two, attributed.
- Diameter: use the report's 14 ft for the ruptured section.

| writer/01 | inherit | high |
- Fig. 1 pressure gap (powerhouse ~584 psi vs rupture location ~203 psi): explain it in the caption
  only if the report itself states the reason (elevation/head), cited to its page; otherwise leave
  the caption as is. Decided by the orchestrator; the editor checks the report.

| editor/01 | inherit | high |
