# Draft handoff: feature/solar-polarity-detector-ageing (writer 01)

## Original work

The article lays MAGiDiff's controls out as two routes to the 86.7% no-prior score, a clock route and a default-to-one-cycle route. It marks which links of each route have a reported number behind them, shows that the link from the classifier's clock to the polarity model was never tested, and names the split that would settle it: no-prior accuracy by test year, or the 304 Å ablation run on the polarity model (Fig. 3 and the last section).

## Proof

`nb check … --series feature --repo …` with links checked: BLOCK 0, WARN 0, PUBLISHABLE. 1,192 words against a hard ceiling of 1,200, so an editor cut is safer than an addition. Every figure checked in the `nb preview` build at 390 px and 1280 px, in light and dark themes. Nothing overflows the page, and the table fits a phone with no sideways scroll.

## Decisions an editor may question

- Fig. 1 uses + and − schematically. The evidence states the pattern (opposite in each hemisphere, reversing each cycle) but not which sign led in cycle 24, so the caption calls it conceptual.
- Contradiction 4 (the paper's "nearly 10×" against V10's 16.9× from 2018) is left out to stay inside the word band. The prose gives the V10 figures (10.2% in January 2016, 5.9% from June 2018) without setting them against the paper's phrase. One sentence would restore the point if the editor wants it.
- Contradiction 7 (cause of the 304 Å loss) is left out on purpose. The article does not need a cause.
- The V10 point is stated as conditional ("If it used V10"), as the commission decided.
- The Fig. 15 wrong-sign examples (both from 2024) are left out because two hand-picked cases cannot decide the question.
- In the table, the 1700 Å cell reads "no effect", with the paper's exact words ("virtually no effect", no number) in the caption. The full quote in the cell made the table scroll sideways on a phone.

## Open questions

None blocking.
