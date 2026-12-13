# Writer handoff: feature/benchmark-leakage-base-models (01)

## Original work

The article redraws the paper's Table 4 as a grid that sets the authors' discounted matches (WinoGrande, DROP) apart from the rest, and recomputes the Table 9 averages without them. That shows the indictment rests on five of 80 cells above 20% (four ERNIE, one MiMo), that 14.1 of ERNIE's 16.6 lost points come from four benchmarks, and that about a third of DeepSeek's and Hy3's small drops comes from WinoGrande, a benchmark whose matches the authors say are not evidence.

## Proof

`nb check ... --series feature --repo /home/user/the-nightly-build` with links: BLOCK 0, WARN 0, PUBLISHABLE. Words 1,192 against a strict ceiling of 1,200, so an editor's addition needs a matching cut.

## Arithmetic of my own (paper does not report it), all from Table 4 or Table 9

- Five of 80 cells exceed 20% (Table 4).
- 14.1 of ERNIE's 16.6 points: drops of 96.34 + 84.40 + 74.00 + 26.34 = 281.08, divided by 20.
- WinoGrande's share and the unzeroed drops (0.9 / 0.8 / 4.3 / 15.9) match the evidence record's computed figures. The citations carry `data-nb-note` saying they are computed, and chart-1.py recomputes them and asserts the paper's reported averages.

## Judgement calls the editor may want to weigh

- The heatmap (Fig. 2) and the probe diagram (Fig. 1) are inline SVG, not `nb chart`, so they stay readable at phone width and follow the dark theme. Fig. 2's values are transcribed from Table 4 and show no number in zero cells (the caption says an empty cell means nothing was detected). Fig. 3 is `nb chart` (chart-1.py).
- I connect ERNIE's in-order traces to Oren et al.'s canonical-order test as the article's own observation. Neither paper makes that link.
- The HumanEval+ explanation (a different reference implementation) is called "the likely cause" and says the paper does not explain the gap.
- Left out for length: R40 and MaxxBench (as the brief allows), Zhang et al.'s GSM1k result, Carlini on duplication, InfiX beyond the caveat, and the Baidu card's MMLU figure (its settings differ).
- No vendor response: stated in one clause. Baidu's ERNIE 5.0 decontamination quote appears with its generation named, so it is not read as a claim about this model.

## Open questions

None blocking.
