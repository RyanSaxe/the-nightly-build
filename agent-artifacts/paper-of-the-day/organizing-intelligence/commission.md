# Commission: paper-of-the-day/organizing-intelligence

## Assignment

- **Series:** `paper-of-the-day` (manual cadence, `strict: false`, `min_sources: 8`)
- **Slug:** `organizing-intelligence`
- **Template:** `paper` (`words: [1800, 3400]`, `flex_sections: [2, 8]`, `cite_rule: per-section`)
- **Focal paper:** Alex Imas, Andrew Koh, and Shane Legg, *Organizing Intelligence* (Google DeepMind; arXiv:2611.05417v1 [econ.TH], October 31, 2026; 108 pages). Canonical abstract URL: `https://arxiv.org/abs/2611.05417`. PDF URL: `https://arxiv.org/pdf/2611.05417`. Local copy already downloaded for fast inspection at `/Users/ryansaxe/Projects/news/the-nightly-build/agent-notes/arxiv-2611.05417/paper.pdf`.
- **Prior coverage:** None on this paper or on AI organizational economics. One earlier `paper-of-the-day` entry (`paper-of-the-day/mechanism-design-alignment-control`, 2026-09-04) covered an unrelated paper coauthored by Andrew Koh on mechanism design for capability evaluations.
- **Neighboring articles in this run:** None (single manual commission).

## Contribution and question

Answer how Imas, Koh, and Legg formalize the gap between single-agent AI capability gains and macroeconomic transformation, and evaluate how much of their phase-transition and wage-reversal machinery survives contact with their assumptions and current evidence.

The article must give a mathematically fluent reader in computer science and machine learning a complete, self-contained reconstruction of the paper's core machinery so they can reason with the model directly without reading all 108 pages.

## Required substance

The reconstruction must establish—with exact equations, definitions, and concrete numbers from the paper, not vague summaries:

1. **Multidimensional capabilities, capability envelopes, and mosaic intelligence:** How agents carry task skills plus a coordination capability, why harmonic-mean (or CES with elasticity < 1) competence penalizes bottlenecks, how the convex hull $E(A)$ lets complementary human specialists outproduce an AI that beats the average human, and how fixed human supply generates Ricardian rents.
2. **Competence versus coordination and the Coasean ceiling:** The firm-size scaling equation in the illustrative economy and the general model's assumptions on level shifts versus scaling returns; why optimal firm size $m^*$ is finite below the supercooperative threshold and breaks open past it ($\bar{y}_* > 1$), producing a phase transition to concentrated AI-heavy firms followed by continuous re-shrinking under finite market demand.
3. **The equilibrium concept and dual shadow values:** How competitive sorting selects the surplus-maximizing industry structure (and what the replacement-game / convexification machinery assumes to avoid non-existence with non-convex increasing returns).
4. **The four AI capability regimes and two modes of displacement:** Minimal AGI, Supercompetent AI, Supercooperative AI, and ASI; why displacement is gradual inside mixed human-AI firms versus sudden when standalone AI firms outcompete human firms, including non-monotonic firm-size dynamics.
5. **The wage decomposition:** Splitting equilibrium wage changes into a *technology effect* (change in marginal value holding firm organization fixed) and a *reorganization effect* (firm size and composition adjusting), and showing the exact mechanism by which reorganization reverses the sign of the technology effect.
6. **Relation to prior theory, empirical claims, and a reviewer's verdict:** How the model nests the Acemoglu–Restrepo task model as a special case; what empirical multi-agent coordination evidence (e.g., failure rates, error amplification, diminishing scaling returns) and labor-market studies the authors lean on; and where the paper's claims stop (static equilibrium, frictionless entry and reorganization, identical-weight supercooperativity assumption, no capital-adjustment or institutional frictions, and whether post-publication commentary or critique has emerged since October 31, 2026).

## Visuals and mathematical presentation

The owner explicitly asked for **custom diagrams and math** to make the paper detailed and efficient to read:

- Use **custom inline SVGs** inside `figure.nb-figure` (following `press/editorial.md`: theme CSS variables, `aria-label`, ~400-unit `viewBox`, responsive side-by-side panels where appropriate) to draw the mechanisms directly—for example:
  - Capability envelope $E(H)$ and harmonic-mean contours showing mosaic intelligence vs. solo AI.
  - Firm-size scaling curves across coordination regimes, showing the Coasean ceiling breaking into a phase transition and market-size cap.
  - The 2D regime map (competence vs. coordination) linked to firm structure and gradual vs. sudden displacement.
  - The technology-effect vs. reorganization-effect wage decomposition.
- Use **annotated KaTeX equations** (`figure.nb-math` with color-coded `nb-mc1`..`nb-mc4` terms and `nb-math-legend`) wherever the equations carry the mechanism.
- Use **tables** (`table.nb-table`) where comparing regimes or baseline allocations clarifies the numbers.
- Capture a source figure via `nb asset` only if an original PDF figure communicates something a custom theme-matched SVG cannot; custom theme-matched inline SVGs are preferred here because the user asked for custom diagrams and `press/editorial.md` favors mechanism drawings that adapt to light and dark themes.
- Every visual must be rendered with `nb preview` and inspected via Playwright screenshots at desktop and phone widths in both light and dark themes before handoff to the editor.

## Recent patterns to break

From the three most recent `paper-of-the-day` articles (`looped-transformers-and-astra`, `mechanism-design-alignment-control`, `mamba`):

- **Headline mold to avoid:** Two of the last three headlines use `[Subject] turns [X] into [Y]` ("Looped transformers turn depth into a dial", "Sandbagging turns capability tests into menus"). Do not use "turns X into Y" or a colon subtitle.
- **Dek molds to avoid:** Avoid semicolon reversals ("X does A; Y does B") and the "Authors model X, then show why Y" template used in `mechanism-design-alignment-control`.
- **Heading molds to avoid:** Avoid comma+"and" closing headings ("What the papers establish, and what they do not") and "Where [X] stops". Build each section heading in this paper's own nouns and vary their grammatical structure.

## Production policy and execution record

Resolved via `nb production-policy --series paper-of-the-day` (`profile: balanced`):
- `writing-coach`: policy `capable` / `low` -> executed with `inherit` (Gemini Neon High) via isolated subagent.
- `researcher`: policy `capable` / `high` -> executed with `inherit` (Gemini Neon High) via isolated subagent.
- `writer`: policy `capable` / `medium` -> executed with `inherit` (Gemini Neon High) via isolated subagent (elevated for custom SVG and mathematical fidelity).
- `editor`: policy `inherit` / `high` (`required: true`) -> executed with `inherit` (Gemini Neon High) via isolated subagent.
