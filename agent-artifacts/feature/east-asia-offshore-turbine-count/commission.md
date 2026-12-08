# Commission: feature/east-asia-offshore-turbine-count

Authorized by: `nb duty` for 2026-12-08 (feature, open section, no commission queued).
Template: article. Strict word band 600–1200, 2–4 flex sections, at least 5 sources.

## Why this story

A scouting pass on 8 December compared four candidates. A PNAS paper on flood trends hidden from river gauges ranked first on interest, but neither its text nor its supplement could be opened (pnas.org returned 403), and the paper's standard requires opening the source. The orchestrator chose the open one: a Scientific Data paper published 7 December 2026, "s41597-026-08879-5" (https://www.nature.com/articles/s41597-026-08879-5), which counts offshore wind turbines in East Asian waters from Sentinel-2 imagery each year from 2019 to September 2025. The data are CC-BY on figshare (https://doi.org/10.6084/m9.figshare.31742200.v7), with code on GitHub (huxinyue499/EA-OWT-GEE-postprocessing).

## The angle and the original work

The paper reports cumulative counts (scouted: 1,714 in 2019 rising to 7,919 by September 2025, with a jump in 2021) and a detector accuracy far above earlier global products. It does not, per the scout, compare its counts with official statistics. The feature's original work: break the published turbine inventory down by country and by year from the CSV, and set the satellite count beside what governments and industry report (for example China's 2021 offshore installation rush before its feed-in tariff for offshore wind ended at the close of 2021, and installed-capacity figures from GWEC or national agencies), saying where the two agree and where they do not, and why (a turbine "appears" in imagery when its tower is visible, not when it is commissioned).

The researcher confirms or breaks every part of this. If the 2021 jump has a documented policy cause, it comes from a primary (the NDRC/NEA notice). If official figures cannot be found in a comparable unit, the comparison narrows to what can be compared, and the researcher says so.

## Visuals

Each section is built around a visual. Candidates: annual new turbines by country (stacked), the 2021 surge against the subsidy deadline, a map or latitude/longitude scatter of turbine positions if the CSV carries coordinates, a drawn pipeline of how a turbine is detected and dated in Sentinel-2. Charts are built only from the verified CSV with `nb chart` (or inline SVG where a diagram). The writer picks two to four.

## Neighbouring articles this run

- daily-brief/2026-12-08 (news digest; must not carry this dataset as a technology item)
- reinforcement-learning/one-step-actor-critic (lesson; no overlap)

## Recent patterns to break

Recent feature headlines lean on "<Institution>'s <thing> <verb> ..." and numeric deks that give two contrasting figures ("from 26.1 to 4.8 per 1,000", "8% to 70% ... against 78% to 100%"). The El Niño feature (7 Dec) was built around comparing two indices; do not build this as "two counts disagree" in the same frame if a different structure serves. Deks recently end with a qualifier clause about peer review or single authorship; use that only if it is this piece's finding.

## Roles

| Role | Model | Effort | Note |
| --- | --- | --- | --- |
| writing-coach | inherit | low | |
| researcher | inherit | high | |
| writer | inherit | high | series sets writer effort high |
| editor | inherit | high | required |

## Decision after research (orchestrator, researcher/01)

The evidence redirects the angle. The piece is no longer "satellite counts versus official counts disagree". Decided angle: summed over the dataset's own rated capacity, the satellite inventory tracks China's official grid-connected capacity within a few percent from end-2022 on; the 2021 subsidy deadline (NDRC 〔2019〕882号, MOF/NDRC/NEA 〔2020〕4号) shows as a mainland surge concentrated in Jiangsu; turbine counts then fall while capacity holds because new turbines roughly doubled in rating; and the dataset's year field lags construction in late-built years and leads commissioning where towers stand before connection. The writer chooses which two to four of these carry visuals and their order.

Constraints the writer must carry:
- Taiwan is labelled "China" in the file. The Taiwan split is the researcher's coordinate rule, and the page says so when it uses it.
- The year field (First_Year) is not validated by the paper; the 99.96% figure covers 2025 locations only. Say this where a by-year claim is made.
- The capacity comparison is not fully independent: the authors compiled ratings partly from official and project records. Say so.
- The year-composite explanation for the 2021 lag is the researcher's inference, and the second-half share rests on a secondary. Present it as an explanation consistent with the data, attributed as the paper's judgment where it is ours, or cut it.
- Japan west of 137.5°E and Vietnam are outside the study frame; do not present Japan or Korea totals as national totals.
