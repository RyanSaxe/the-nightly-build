# Draft handoff: feature/soil-drying-warming-experiments (writer 01)

## Original work

The article sets SPRUCE's nominal warming targets beside what its heaters delivered at each depth, recomputed from the open SWEDDIE dataset, and shows that the same plot's drying rate moves by about 1.5x depending on whether a "degree" means the target or the realized warming, a comparison the paper does not print.

## Proof

`nb check` with links: BLOCK 0, WARN 0 (PUBLISHABLE). 1,195 words, 5 sources, stamped.
Rendered with `nb preview` and screenshotted with Playwright at 390 px and 1280 px, light and dark. No horizontal overflow, no console errors. The two PNG charts keep their fixed light paper in dark mode by design; the inline SVG follows the theme. The table scrolls sideways on a phone.

## Open questions / things the editor should know

- Boreal forest = SPRUCE + a B4WarmED site is stated only as "Fig. 4 colours ... as boreal forest" (the researcher's legend reading), next to Table S1's "peatland". The dek and headline do not claim the boreal slope is driven by SPRUCE.
- The SPRUCE table (target vs realized warming, per-degree rates) is my arithmetic on the researcher's recompute (`chart-1.csv`, copied from `spruce_out.csv`). Moisture uses the 8 and 20 cm sensors only; realized warming is the mean over all temperature depths. Fig. 4's printed values agree to about 0.3 °C and 0.1 % VWC and are given in the caption.
- The ~10x gap between SPRUCE's per-realized-degree rate (2.5 to 3.8) and the Table 2 boreal slope (0.42) is stated as "different quantities, not reconciled by the paper" (Contradiction 12), nothing more.
- Fig. 1 is conceptual: it draws where heat is applied (rod depths from Table 1: SWELTR 1.4 m, SPRUCE 3.0 m), not a depth profile, because the paper finds the method-by-depth trends not significant. The depth contrast is not stated as a finding.
- Not used: the non-SPRUCE site recompute (heating-season filter missing, TRACE has no depth column), Rich 2015, Hicks Pries 2017, the GitHub package.
- Paper slips I avoided repeating: 11/4/8 method split, KAEFS target, "Table 3" citation, the abstract's per-degree moisture wording.
