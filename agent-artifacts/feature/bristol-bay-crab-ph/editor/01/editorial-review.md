# Editorial review: feature/bristol-bay-crab-ph (editor/01)

## Correct

Thesis, from the draft alone: the Report Card sets Bristol Bay's modelled 7.89 against a lab 7.80, and that comparison understates how far the bay's modelled bottom water has moved. Four claims carry it.

1. The 7.80 is one of three constant treatments in Long et al. 2013, and juvenile mortality at it was already about twice the control rate. Held. I reopened the PLOS ONE paper. Rates are 0.0023, 0.0047 and 0.025 per day ("104% higher", "997% higher"), pH was measured "on the pHF scale", 100% died at 7.5 after 95 days, and 7.8 tracked the control "for 50–70 days".
2. Litzow et al. 2025 find little effect above about 7.98, and the modelled annual mean has been below that every year since 2000. Held. I read the paper (NOAA IR copy): "little effect above pH ∼7.98", R² 0.21 and 0.45 with the stated intervals, the middle-shelf-only validation and the spurious-trend warning. I downloaded the Zenodo archive (record 14278331). All 54 annual values in chart-1.py match `pH_annual_values_2023.csv`, and no year from 2000 on reaches 7.98.
3. Bering shelf bottom water acidifies by rising DIC, with no dilution step, unlike Canada Basin surface water. Held. Pilcher 2025 gives −0.028 and −0.014 pH per decade, the total scale, and the CFSR forcing caveat. Qi's Fig. 4 steps and Yamamoto-Kawai's surface-only 2012 switch match the record.
4. The lab and model values sit on different scales and the model has not been validated in the bay. Held.

Breaks and fixes:

- **Monthly minima were mislabelled.** The draft called 7.821 (Oct 2018) and 7.826 (Sep 2021) "the two lowest monthly means in the authors' file". In `pH_monthly_values.csv` the second-lowest month is September 2018 (7.8257). September 2021 (7.8261) is the lowest month of a different year. The numbers are right but the label is wrong. Now: "the two lowest yearly minima", in the prose, the alt text and the chart-1.py docstring. The evidence record's wording is ambiguous on this point, so the orchestrator may want it clarified there. No number changed.
- **Headline.** "Died twice as fast" turned a doubled daily mortality rate, averaged over a 192-day trial in which 7.80 tracked the control for 50 to 70 days, into a speed. "Says Bristol Bay is nearing" paraphrased the essay fairly: it says modelled bottom water "fell to levels (pH = 7.89) approaching those known to reduce juvenile red king crab survival in the lab (pH = 7.80)". But it dropped "modelled bottom water" and stacked a second claim under the first. The new headline makes one claim in the primary's own word ("mortality twice that"): "Juvenile red king crab mortality had already doubled at the pH the Arctic Report Card warns about." It says nothing about wild crabs being past any level.
- **Dek.** "The start of the crab's productivity decline near pH 7.98" can be read as the date of a decline. The record describes the onset of pH's effect on productivity. Now: "puts the onset of pH's effect on crab productivity near 7.98". The dek still names the level by kind (statistical fit) and says the water is modelled.
- **Fig. 1 scale.** The Bering arrow was drawn as per-decade rates times 5.2 decades on the same scale as Qi's arrows II and III, beside a label giving per-decade rates. As a result an arrow labelled −0.028 was longer than one labelled −0.10. The shared scale also invited a magnitude comparison between an idealised worked example and a forcing-sensitive model total that no source makes. The total itself appears in no source. The arrow keeps its direction, is shortened, and the caption now says arrow I and the Bering arrow show direction only. II and III remain to one scale with each other.
- **Source kind.** s1 (the Report Card essay) was marked secondary. The article cites it only for what the Report Card itself says. Its authors include Litzow, Pilcher, Williams, Zimmermann and Wang, who also wrote the primaries it summarises. By the authorship-and-stake test it is not reporting from outside the authoring party, so it is now marked primary. No source-mix rule applies to this series.
- **Independence.** "Both Pilcher's team and the 2024 eastern Bering Sea ecosystem report" presented two confirmations. Pilcher leads the ecosystem report's acidification chapter, so this was one team. Now: "in water Pilcher's team calls relatively well buffered", still cited to both.
- **Links.** The Report Card PDF, PLOS, Copernicus, NPFMC and Zenodo links land on the documents. The CSP, Science and AGU/Wiley DOIs resolve to the right publisher pages behind bot challenges. Their titles and authors were confirmed via Crossref and DOI metadata. Michael Litzow's first name is confirmed by the NOAA IR record.

A note on fairness, with no change made: Litzow's own abstract uses the same framing ("∼7.89 in 2023, approaching levels that reduce juvenile survival in laboratory studies"). The article attributes the comparison to the Report Card, says Litzow co-wrote it, and quotes the essay accurately, so it does not misstate anyone's view.

## Reads well

What went:

- "Read the table down." It said nothing and lectured the reader.
- "Takes the left-hand arrow alone." It pointed at a figure the reader had not reached, and "left-hand" was ambiguous between two panels. Now "takes only the carbon route", in the section heading's own noun.
- "Is not a measured distance." It was vague about what was wrong with the gap. Now "mixes two scales", which is the record's point.

Made self-contained for a reader arriving from a link:

- "The Report Card's switch from freshening to CO2" referred to a switch no sentence had introduced. The paragraph now states the Report Card's claim before scoping it to the Canada Basin's top 19 m. "Mainly" restores Yamamoto-Kawai's "primarily attributed".
- "One of the essay's authors" pointed at an essay the opener had not named. The first sentence now names the acidification essay.

The opener heading repeated the new headline's claim, so it now names what the essay does: "A lab treatment set against a model mean". The headline no longer follows the "X had N where Y calls for M" mould, and neither the dek nor the opener copies the recent deks' "By the X's calculation" pattern. The prose keeps each value tied to its owner and scope, as the voice guide asks, and "That steepening is suspect" stays because the next sentence backs it. Two semicolons in captions became periods.

## The experience

Fig. 1 no longer implies magnitudes the record cannot support. In the table, "pH" and "Ωarag" were set in capitals by the table style, which made them "PH" and "ΩARAG". They now keep their case, and "Deaths per day" became "Daily mortality rate" so it is not read as a count. I checked the page in `nb preview` at 390 px and 1280 px in both themes. The SVG panels stack on a phone with nothing overlapping, the chart's labels read at both widths, and the headline wraps cleanly. The chart is a white plate in dark mode, which is how the engine renders it.

What the piece gives beyond its sources: it plots the authors' own series against every level it gets compared with, each labelled by kind. That shows the modelled mean crossed the field-estimated onset in 2000, while the Report Card's yardstick is a lab level, on another scale, at which mortality had already doubled. This matches the handoff's original-work sentence, and the piece earns it.

## Edits

- Headline and `<title>`/nb-meta title: "Juvenile red king crab mortality had already doubled at the pH the Arctic Report Card warns about".
- Dek (rendered and nb-meta): "start of the crab's productivity decline near pH 7.98" → "onset of pH's effect on crab productivity near 7.98".
- Orientation h2 → "A lab treatment set against a model mean".
- Opener sentence 1: "The Arctic Report Card 2026" → "The acidification essay in the Arctic Report Card 2026".
- Yamamoto-Kawai paragraph rewritten to state the Report Card's claim first; added "mainly".
- "takes the left-hand arrow alone" → "takes only the carbon route".
- Fig. 1: Bering arrow end moved from (70,196) to (110,142), same direction; caption now says II and III share one scale and arrow I and the Bering arrow show direction only.
- Monthly minima relabelled "the two lowest yearly minima in the authors' monthly file" (prose, alt text, chart-1.py docstring and comment); chart re-rendered with `nb chart`.
- "is not a measured distance" → "mixes two scales".
- Table: header "Deaths per day" → "Daily mortality rate"; `text-transform: none` on the pH and Ωarag headers; caption semicolon → period.
- Deleted "Read the table down."
- "both Pilcher's team and the 2024 eastern Bering Sea ecosystem report call" → "Pilcher's team calls"; "overstate what they meet" → "overstate the acidity they meet".
- s1 `data-nb-kind` secondary → primary.
- Restamped: 1,179 words (band 600 to 1,200), 9 sources, 5 min. Proof: BLOCK 0, WARN 0, PUBLISHABLE.

## Decision

approve. The argument holds against the primaries, and every break was fixable by an edit in this checkout without adding a fact.
