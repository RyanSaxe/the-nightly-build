# Draft handoff: feature/rng-seeded-paper-data (writer 01)

## Original work

The article reproduces the PLOS One deposit as four consecutive seed-42 calls whose (μ, σ) are the Results' printed mean ± SD figures, then prices a coincidental match per printed decimal against a generous search space, which shows where a generator match identifies its source (long, precise sequences, including both exhibited cases) and where it cannot (short, coarsely printed ones, which is where Neuroskeptic's untested false-positive rate applies).

## Proof

`nb check ... --series feature --repo ...` with links: BLOCK 0, WARN 0, PUBLISHABLE. Stamped at 1,184 words (strict band 600–1,200), 8 sources, 5 min.
I checked all five figures (pipeline SVG, code listing, equation, decimal-odds SVG, overlap SVG) with nb preview and Playwright at 390 px and 1280 px in light and dark themes. No horizontal page scroll. The code listing scrolls sideways inside its own box on a phone, which is the runtime's normal behaviour for long code lines.

## Open evidence questions

1. **The record misstates one finding, and the draft avoids the wrong version.** The record's summary says the means and SDs of columns C–E "are exactly" the printed mean ± SD. That holds for the generator parameters. It does not hold for the deposited columns' own sample statistics. I recomputed the seed-42 draws with NumPy 2.5.3. Sample mean ± SD (ddof=1) come out as VCO2 3.31 ± 0.16, CHOox 221.1 ± 18.6 and FATox 7.01 ± 3.12, against the printed 3.39 ± 0.21, 226.1 ± 18.3 and 6.9 ± 3.7. Only VO2 (3.58 ± 0.25) rounds to its printed figure. The article says only that the Results print the four (μ, σ) pairs as measured means ± SD, and the closing line says the same. If you want the sharper claim ("the printed statistics are the generator inputs and do not match the paper's own deposit for three of four variables"), the researcher should confirm it against the xlsx. It is new arithmetic, and I have not added it to the claim set.
2. "More than 180 orders of magnitude" (orientation and section 3) is 210 − 20.6 from the record's Numbers section. "Nine orders" at two decimals is the record's own figure.
3. The record gives no exact titles for the Blacklight report, the Elton post or the Neuroskeptic post, so the source labels describe each one and do not quote a title. Neuroskeptic is marked secondary, as the record classifies it.
4. The Crossref source links to the PLOS paper's works record as a representative. The check itself covered all 500 DOIs, as the locator says.
