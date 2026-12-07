# Draft handoff: feature/el-nino-record-by-index (writer 01)

## Original work

The article ranks the strongest El Niños since 1950 on CPC's own ONI and RONI files. It shows that the 2026 record holds only on the retired ONI, and only on ERSSTv6. It traces the flip to the ONI − RONI offset, which has grown since 2016. It then works out from the monthly relative Niño-3.4 file that an October–December or November–January RONI at CPC's +2.5 line, or even above 1982-83's 2.40, needs a month warmer than any since 1950.

## Proof

`nb check ... --series feature --repo ...` with links checked: BLOCK 0, WARN 0, PUBLISHABLE. Stamped at 1,180 words, 14 sources, 5 minutes. The band cap is 1,200, so an editor's additions will need matching cuts.

## Judgment calls the editor should know

- **Arithmetic beyond the Numbers block.** The prose adds what it takes to pass 1982-83's 2.40 rather than CPC's 2.5: a December of 2.82°C (3 × 2.40 − 2.29 − 2.09) or a December–January average of 2.56°C ((3 × 2.40 − 2.09) / 2). Both come straight from Numbers values. They support the closer's claim that topping the list in OND or NDJ needs a month above 2.50. The closer and the dek are scoped to those two seasons because a December–February season could exceed 2.40 without any single month above 2.50. The article says CPC's record odds name only OND and NDJ.
- **The SOI check was cut** for length, as the commission allowed. Source and paragraph removed.
- **Odds history trimmed.** The Aug and Sep discussions (69%, 75%) and the October 83% figure were cut. The piece keeps the 12 November ~60% figure and the October SON 54% against the 2.15 outcome. It does not end on the 10 December date.
- **The "+2.5C in Niño-3.4" relative-OISST line** in CPC's November discussion is not mentioned. The article cites only the ERSSTv6 relative values, so no conflicting +2.5 appears on the page.
- **Source titles.** The WMO release and the Carbon Brief analysis are listed with descriptive labels, not headlines. The record gives neither page's exact title, and I did not want to make one up.
- **Visuals:** an inline SVG of the Niño-3.4 box inside the 20°N–20°S band (schematic, with latitude drawn at twice the scale), an annotated RONI equation, and three `nb chart` PNGs (event-peak dumbbell, annual ONI − RONI gap, what December needs). The visuals were checked at 390 px and 1280 px in light and dark: no horizontal scroll and no label collisions. The PNG text is small at phone width, which is inherent in the 1200 px export.

## Open questions

None blocking. If the orchestrator wants the SOI comparison back, it costs about 80 words, which would have to come out of section 3.
