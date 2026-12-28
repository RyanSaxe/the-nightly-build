# Writer handoff: paper-of-the-day/organizing-intelligence (01)

## Original work

This reconstruction connects Imas, Koh, and Legg's closed-form firm-scaling and wage-reversal equations directly to the convexification, identical-weight, and observability assumptions disclosed in their appendices and tested by Bertalanič and Fortuna (2026), Kim et al. (2025), and Aparicio and Zofío (2026), separating which equilibrium insights survive as organizational algebra from where the paper's empirical calibration and macro phase-transition claims break.

## Proof result

- Command: `/Users/ryansaxe/Projects/news/the-nightly-build/nb check /Users/ryansaxe/Projects/news/the-nightly-build/.nb-work/paper-of-the-day/organizing-intelligence/library/paper-of-the-day/organizing-intelligence.html --series paper-of-the-day --repo /Users/ryansaxe/Projects/news/the-nightly-build`
- Stamped counts: `words=3371`, `reading_minutes=15`, `sources=16` (14 `primary`, 2 `secondary`, all live links verified).
- Result: `BLOCK: 0`, `WARN: 2`, `verdict: PUBLISHABLE`.
- Warnings left on purpose: both `W-SENTENCE-DENSITY` warnings (`51 words with punctuation score 52` and `53 words with punctuation score 52`) come from the raw LaTeX tokens and unpunctuated `nb-math-legend` items inside the annotated KaTeX equations (`figure.nb-math`), not from prose paragraphs. Leaving the legend items without trailing periods follows the documented `nb-math` catalog format; all prose paragraphs pass with zero density, length, or banned-term warnings.

## Visual verification

- `nb render-check`: `render probe ok: 390px viewport, no overflow, styles attached (Newsreader), no page errors`.
- Playwright screenshots inspected directly via `read_file` across desktop (1280px) and phone (390px) in both light and dark themes (`agent-notes/arxiv-2611.05417/renders/`): `katex=14`, `katex_err=0`, `overflow=False`, `errors=[]` across all four viewport/theme combinations.
- Visual fixes applied and re-verified after initial inspection: shortened Eq. 1's top line from `L(\bar{y}_1, \bar{y}_2)` to `L` (retaining `L(\bar{y}_1, \bar{y}_2)` in the legend) to eliminate right-edge clipping of `1+m` at 390px phone width, and adjusted SVG label positions in Fig. 1(a), Fig. 1(b), Fig. 2(a), and Fig. 4(b) so zero text labels cross curves or hull edges.

## Open questions

- None blocking. Per `evidence.md` Limits, unverified figures from gated or bot-challenged sources (Humlum & Vestergaard's 3–7% pass-through range, Kim & Koning's startup headcount percentages, and the secondary p. 52 benchmark stats) were omitted.
