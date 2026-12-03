# Draft handoff: feature/gaia-dr4-epoch-data (writer 01)

## Original work

The article takes DPAC's per-table counts and papers and (1) draws the chain from one along-scan coordinate per transit to a proper motion, parallax and orbit, shown on a synthetic star whose residuals collapse when an orbit term is added, and (2) puts DPAC's companion-pipeline input lists (about 118 million and 5,798,902 sources) against the 2,793,008,451 sources with epoch rows on one linear scale, which none of the sources does.

## Proof

`nb check ... --series feature` with links: BLOCK 0, WARN 0, PUBLISHABLE. 1,087 words, 12 sources (10 primary, 2 secondary), 3 flex sections. No warning left on purpose.

Visuals rendered with `nb preview` and Playwright at 1100 px and 375 px, light and dark, no horizontal overflow and no console errors. Fig. 1 and Fig. 3 are inline SVG; Fig. 2 is two SVG panels computed from a synthetic simulation (seeded, 48 transits, 1.55-year orbit, 5-parameter against 9-parameter least squares), labelled as not DR4 data in the caption.

## Open questions for the editor

- Arithmetic of mine, stated as such in the text: 46 records per source, about 20 times as many `Orbital` solutions as DR3 astrometric orbits, the 0.5 mas and 0.05 mas Jupiter wobble at 10 pc and 100 pc, and the 4.2 percent and 0.2 percent input shares. "About 4 percent" in the last heading and in the opening is the 118 million share; the 5.8 million exoplanet input may overlap it, which Fig. 3's caption says.
- The `Orbital` count (3,421,010) is attributed to the binary-orbit pipeline in Fig. 3 on the researcher's record; Table 11.1 itself does not name the pipeline.
- The 11.9-year Jupiter period is textbook, uncited. The Jupiter wobble inputs (5.2 au, 9.55e-4 mass ratio, 100 mas per au at 10 pc) are textbook, uncited, flagged "check before drafting" by the researcher; I rechecked the multiplication.
- I did not use the ESA story page's headline exoplanet counts (about 9,600, about 550) or the documentation's 8,300 candidates, because they disagree and the piece does not rely on them. DR4 totals in TB are left out by the commission's instruction.
