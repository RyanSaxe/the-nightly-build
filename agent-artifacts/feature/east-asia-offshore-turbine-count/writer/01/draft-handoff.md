# Draft handoff: feature/east-asia-offshore-turbine-count (writer 01)

## Original work

The article splits the EA-OWT inventory by country (separating Taiwan by coordinates) and prices each turbine at its listed rating. It then sets the result against NEA's grid-connected capacity and Taiwan's official turbine count, which the paper never does. That shows agreement within 2.5–3.9% from end-2022 on. It also shows the 2021 shortfall (−2.8 GW) reappearing as a 2022 excess (about +2.7 GW).

## Proof

`nb check ... --series feature --repo /home/user/the-nightly-build` (links included): BLOCK 0, WARN 0, PUBLISHABLE. 1,142 words, 13 sources. No warnings were left.

## Choices the editor should check

- The 2022 excess is the writer's arithmetic on the record's numbers. EA-OWT 2022 mainland adds 6,674.5 MW. NEA's implied 2022 addition is 30.38 − 26.39 = 3.99 GW. The excess is 2.68 GW, set against the 2021 shortfall of 16.90 − 14.14 = 2.76 GW.
- Mean ratings in Fig. 1 come from the record's MW and count series. Two 2019 mainland records lack Cap_MW, so 2019 divides by 1,656.
- Source 12 (The Paper, H1 2021 = 214.6万千瓦) sits under "Discarded" in the evidence record, but the record keeps its figure in Contradictions. It is cited as secondary and attributed in prose ("as reported by The Paper"). The 87% second-half share depends on it. If the editor wants it gone, drop that sentence. The mechanism paragraph still stands on the paper's own "pixel-wise arithmetic mean" and "could delay the earliest observable year".
- The late-year dilution mechanism is labelled as our inference twice: in the prose and in the Fig. 3 caption. Fig. 3 is marked conceptual. Its monthly squares are illustrative, and panel B's start month is invented.
- "Jiangsu" is the researcher's latitude band (31–35.2°N). It is named as such in the Fig. 1 caption, and the prose says "along Jiangsu's coast".
- Charts use numeric x positions with tick labels. In this plotly/kaleido build, explicit category axes and string years both misrender (bars dropped or collapsed).

## Open questions

- None blocking. The headline says "match" for a capacity comparison that uses the dataset's compiled ratings. The dek and the second section say so plainly. The independent count check is Taiwan's 371 against 374.
