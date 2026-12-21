# Draft handoff: feature/a220-dual-engine-shutdown (writer 01)

Article: `.nb-work/feature/a220-dual-engine-shutdown/library/feature/a220-dual-engine-shutdown.html`
(assets `asset-1.png`, `asset-2.png` beside it under `a220-dual-engine-shutdown/`).

## Original-work sentence

The article sets the TSB's detector cases side by side (V2.9 versus V2.11.10, with the
same slow high-altitude deceleration) to show that the software fix did not add the
fault but switched on a requirement gap that had never been able to fire, and it draws
the four-channel picture to show that "three of four detected" still meant one
requirement reaching both engines.

## Proof

`nb check ... --series feature --repo /home/user/the-nightly-build` (links checked):
`BLOCK: 0`, `WARN: 0`, PUBLISHABLE. Stamped: 1,198 words (band 600-1,200, so there is
no room left to add), 5 sources, 5 min. No warning left on purpose.

Rendered at 390 px and 1280 px, light and dark, no horizontal scroll. The two
source-asset figures keep a white ground in dark mode because they are TSB images.

## Display text checked against the record

- Headline: V2.11.10's noise filtering exposed the altitude-free requirement (TSB 1.6.11.5,
  2.1.2); both engines shut down on touchdown (1.1). No figure in the headline.
- Dek: four channels, identical V2.11.10 software (1.6.8, 1.17.2.4.9); requirement had
  no altitude term (2.1.1); 11 July 2021 (1.1). `nb-meta` dek and rendered dekline are identical.
- Subheads carry no dates, numbers or places except "Three of four" (1.17.2.4.9) and
  "one second" (1.1 times, 1639:59 to 1640:00).
- The headline and dek avoid the recent mold (named actor plus past-tense finding, a figure plus
  "which/and"). The close is a conclusion about what certification verified, not a
  recommendation, a "what would settle it" step or a patch line.

## Decisions made conservatively

- **Crew was told.** The article says the caution appeared, was shared with an unrelated
  fault, and was not explained, per the re-decided angle. It does not claim the caution
  stayed on screen to touchdown (only that it appeared 27 min 15 s before it), because the
  record states it stayed displayed after the condition ended but gives no end time.
- **Certification.** Written as what the standards required plus the TC/Airbus Canada
  disagreement. The article never says nobody looked.
- **No thresholds.** 23 degrees mid-thrust, 75% N1, 16,000 ft and 2 s are not used as
  detector values. The only altitude figure is TC's directive statement, set against the
  TSB's "no universal threshold" (1.6.9). Diagrams are schematic and the prose says so.
- **Software versions.** "V2.11.14.1 or later" is the AD's minimum (not V2.11.14). The
  SB-date versus Q4 2022 release discrepancy in the record is not used.
- **EASA.** Only "publishes the directive as US-2022-27-04". No claim that EASA adopted
  or issued anything.
- **Source assets.** TSB Figures 9 and 8 (PDF pp. 33 and 32; the evidence record said
  pp. 30 to 32, but Figure 9 is on p. 33) are the full TSB images, no crop needed because
  they carry no page furniture. The TSB host returns 403 to the capture tool's plain
  `urlopen`, so I served the researcher's downloaded JPEGs from localhost and ran
  `nb asset image` on them. Same pixels as the TSB originals.
  **Reuse terms** (checked at tsb.gc.ca/eng/avis-notices): non-commercial reproduction is
  allowed without further permission if the complete title and author are given and the
  copy states the version's URL; commercial redistribution needs PWGSC permission. The
  captions name TSB and the figure number and cite source 1 (title, author and URL are in the
  source entry). If the editor reads this paper as commercial, the figures need clearance or
  a redraw.
- `nb-meta` `mode` is `open` to match the series (the starter file said `collection`).

## Cut for the word band (available if the editor wants any back, each needs words)

Table of V2.9/V2.11.10 against real fault/normal deceleration (TSB Figures 6 and 7 are
only in prose now: V2.9 "could not fire", V2.11.10 "began to see the deceleration"), the
altitude-adjusted N1 threshold contrast ("mixed levels of detail", 2.1.1), Recommendation
A26-01 and safety concerns ASC26-01/02, the AFM wording that was later removed (4.1.1),
147 US engines and the AD deadline, the hardware-only quantitative analysis (1.17.5.2),
the 2025 CMT harmonised interpretation and AC 525-022, and the Airbus Canada safety actions.

## Open evidence question for the researcher

TSB 1.6.11.8 (PDF p. 34, footnote to the stability-and-control evaluations) says: "Given the
extreme unlikelihood of a UHT condition being present on both engines at the same time, a
dual-engine UHT condition was not evaluated." It is not in the evidence record, so I left it out,
but it bears directly on the "did certification look" question and supports the Airbus Canada
side of the dispute. Worth a line if the record is extended.
