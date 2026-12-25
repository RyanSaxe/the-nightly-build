# Draft handoff: feature/bristol-bay-crab-ph (writer 01)

## Original work

The article puts the authors' own 1970 to 2023 Bristol Bay bottom-pH series on one chart with the levels it is compared against, each labelled by kind (statistical onset ~7.98, model monthly minima, lab treatment 7.80 on the free scale, the 1995 forcing change). It sets the Long 2013 treatments beside their Ωarag in a table and draws why the Bering shelf bottom acidifies by rising DIC alone while the Canada Basin surface also has a dilution step. Together these show that the Report Card's "approaching 7.80" comparison sets a lab level where deaths had already doubled against a modelled mean that crossed the field-estimated onset in 2000.

## Proof

`nb check ... --series feature --repo /home/user/the-nightly-build` (links checked): BLOCK 0, WARN 0, PUBLISHABLE. Stamped 1,188 words (band 600 to 1,200), 9 sources, 5 min. The word count includes the sources list, captions and SVG labels, so there are only 12 words of headroom. A revision that adds text has to cut the same amount elsewhere.

Visuals checked in `nb preview` with Playwright at 390 px and 1280 px, light and dark: Fig. 1 (two inline-SVG panels that stack on a phone), Fig. 2 (`chart-1.py` → `chart-1.png`) and the table. On a phone, the chart's annotation text renders small (about 7 px) but stays legible.

## Decisions the editor should know

- Fig. 1 scale: arrows II and III (Qi Fig. 4 steps) and the Bering arrow share one scale. I drew the Bering arrow as Pilcher's per-decade bottom rates multiplied by 5.2 decades (1970 to 2022). That total is not stated anywhere in the prose. Arrow I's length is schematic, as the caption says.
- Chart: I compared the 7.98 onset with annual means, and the prose says the onset applies to a five-year average. The 7.80 line is labelled free scale, and the prose says the gap between it and the series is not a measured distance. I did not publish the researcher's free-to-total estimate or the researcher's trend fits.
- The headline names the lab level and attributes "nearing" to the Report Card. The dek names the statistical onset and says the water is modelled. Neither says the crabs are past a threshold.
- I left out the NOAA funding change and the snow crab result to stay inside the word band.
- Source titles for Long 2013, Litzow 2025 and Qi 2022 are short descriptors (journal, author, year), not full article titles. The evidence record does not give the exact titles and I did not invent them.

## Open questions

- None that block. The "lowest monthly means" (7.821, 7.826) come from the researcher's tabulation of the archive's monthly file, cited to that file. I did not recompute them.
