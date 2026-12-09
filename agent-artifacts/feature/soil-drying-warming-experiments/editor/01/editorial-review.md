# Editorial review: feature/soil-drying-warming-experiments (editor/01)

## Correct

Thesis: across the pooled SWEDDIE experiments, the number of degrees a plot was warmed says little about how much its soil dried. The clearest drying is at SPRUCE, where the air heating also lowers humidity. Claims under it:

1. The paper's own results contradict its abstract on drying and warming. §3.2 ("not strongly related ... in contrast to our expectations") and the abstract quotation both match the PDF word for word. Held.
2. SPRUCE's realized warming rises with depth and stays below every target. Chart-1's CSV is byte-identical to the researcher's `spruce_out.csv`. The figures in the text (4.5 °C at the surface, 8.1 °C at 2 m, a monotonic rise below 30 cm, no target reached) check against it. The caption says this is the article's own recompute from the SWEDDIE dataset. Held.
3. The per-degree drying rate depends on which degree you divide by. I recomputed every cell in the table from the moisture means and the realized means (for example −13.72/9 = −1.52 and −13.72/5.44 = −2.52). Held.
4. Only the boreal forest slope sits away from zero. Table 2's values match chart-2 and the text. Held.

Fig. 4's boreal reading: I rendered p. 9215 and sampled the marker colours. All four SPRUCE rows and all four B4WarmED Ely rows are exactly the legend's boreal-forest colour (RGB 0,109,44). The Cloquet, Harvard, Achenkirch and Blodgett rows are the temperate colour. No other row is boreal. The reading holds, so I kept it attributed to Fig. 4 and made it say what follows from it: by that figure, the one slope away from zero rests on two experiments.

One break. The article said the Hanson design paper "expected more evaporation from the peat". Hanson §4.2.3 says the variable-humidity choice "led to greater proportional surface evaporation from Sphagnum (essentially all ground cover)". The evidence record paraphrased that as an expectation. I rewrote the sentence as "ties that to more evaporation from the Sphagnum moss covering the surface", which both the record and the source support. The citation is unchanged.

All five printed hrefs return 200 and land on the source. The preprint DOI resolves to the discussion page, which links the preprint. All five are `primary`, and none claims an independent author. The Hanson RH figures (81.8, 45.1) and the §3.2 heat-loss sentence check against the Hanson PDF.

## Reads well

- The opening sentence "Field experiments that warm soil are meant to show whether a warmer climate dries it" went. It passes the placeholder test and delays the finding. The piece now opens on the finding.
- "The expectation is the authors' own" pointed back two paragraphs to a referent a linked-in reader no longer has. It is now "The authors expected drying to track warming", which states the view in its holders' terms before the quotations test it.
- I replaced "I recomputed" with a sentence saying what Fig. 2 computes. The paper has no byline, so the first person had no one behind it.
- The heading "Counting the degree: SPRUCE's drying rate, two ways" was a colon subtitle. It is now "SPRUCE's drying rate depends on which degree is counted".
- In the closer I cut "and the SPRUCE table shows why", which graded the article's own argument. The last sentence now gives the two rates directly.
- The dek stacked two clauses with a comma and "and", against both the headline standard and the commission. I rewrote it to one detail: the drying at SPRUCE, where forced warm air also lowered the humidity.

## The experience

Both PNG charts had text of about 4 px at phone width. I raised the font sizes in `chart-1.py` and `chart-2.py`, shortened chart-2's axis title so it no longer clips, and re-rendered both with `nb chart`. The data is unchanged. The page has no horizontal overflow and no console errors at 390 and 1280 px, light and dark.

What the piece adds beyond its sources: it recomputes SPRUCE's warming from the open data and shows that the same plot's drying rate moves from 1.5 to 2.5 % VWC per °C depending on whether a degree means the target or the warming the soil received. The writer's original-work sentence says the same.

## Edits

- Dek, in both the meta and the visible text: rewritten to one detail.
- Para 1: cut the generic first sentence and folded the subject into the finding.
- Para 3: "The expectation is the authors' own" became "The authors expected drying to track warming".
- §2 para 1: dropped the first person, so the sentence now says what Fig. 2 computes.
- §3 heading and section label: `counting-the-degree` became `which-degree`.
- §3 humidity sentence: "expected more evaporation from the peat" became "ties that to more evaporation from the Sphagnum moss covering the surface".
- §4: said that only SPRUCE and B4WarmED's Ely site carry Fig. 4's boreal colour, and so that the one slope away from zero rests on two experiments. The Table S1 peatland note became a separate sentence.
- Closer: cut "and the SPRUCE table shows why" and stated the two rates directly.
- `chart-1.py` and `chart-2.py`: larger fonts, a shorter chart-2 axis title and dtick 0.5. Both charts re-rendered.

## Decision

Approve: the argument holds against the paper, the figure and the recompute, and the remaining problems were editable.
