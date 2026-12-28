# writer brief: paper-of-the-day/organizing-intelligence (01)

Inputs:
- /Users/ryansaxe/Projects/news/the-nightly-build/.nb-work/paper-of-the-day/organizing-intelligence/agent-artifacts/paper-of-the-day/organizing-intelligence/editorial-direction.md
- /Users/ryansaxe/Projects/news/the-nightly-build/.nb-work/paper-of-the-day/organizing-intelligence/agent-artifacts/paper-of-the-day/organizing-intelligence/commission.md
- /Users/ryansaxe/Projects/news/the-nightly-build/.nb-work/paper-of-the-day/organizing-intelligence/agent-artifacts/paper-of-the-day/organizing-intelligence/writing-coach/01/voice-guide.md
- /Users/ryansaxe/Projects/news/the-nightly-build/.nb-work/paper-of-the-day/organizing-intelligence/agent-artifacts/paper-of-the-day/organizing-intelligence/researcher/01/evidence.md
- /Users/ryansaxe/Projects/news/the-nightly-build/.nb-work/paper-of-the-day/organizing-intelligence/.nb-context/template-contract.yaml
- /Users/ryansaxe/Projects/news/the-nightly-build/.nb-work/paper-of-the-day/organizing-intelligence/.nb-context/runtime-assets.yaml
- /Users/ryansaxe/Projects/news/the-nightly-build/.nb-work/paper-of-the-day/organizing-intelligence/.nb-context/furniture/engine.md
- /Users/ryansaxe/Projects/news/the-nightly-build/.nb-work/paper-of-the-day/organizing-intelligence/.nb-context/furniture/press.md
- /Users/ryansaxe/Projects/news/the-nightly-build/.nb-work/paper-of-the-day/organizing-intelligence/.nb-context/furniture/template.md
- /Users/ryansaxe/Projects/news/the-nightly-build/.nb-work/paper-of-the-day/organizing-intelligence/library/paper-of-the-day/organizing-intelligence.html

Output:
- /Users/ryansaxe/Projects/news/the-nightly-build/.nb-work/paper-of-the-day/organizing-intelligence/agent-artifacts/paper-of-the-day/organizing-intelligence/writer/01/draft-handoff.md
- Article HTML: /Users/ryansaxe/Projects/news/the-nightly-build/.nb-work/paper-of-the-day/organizing-intelligence/library/paper-of-the-day/organizing-intelligence.html

Proof:  /Users/ryansaxe/Projects/news/the-nightly-build/nb check /Users/ryansaxe/Projects/news/the-nightly-build/.nb-work/paper-of-the-day/organizing-intelligence/library/paper-of-the-day/organizing-intelligence.html --series paper-of-the-day --repo /Users/ryansaxe/Projects/news/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me.

## Run-environment caveats

- Never run bare `python` or `python3` in shell commands; always use `uv run python` (a hook enforces this).
- Use `/Users/ryansaxe/Projects/news/the-nightly-build/nb` for `stamp`, `check`, `preview`, and `render-check`.
- Playwright is installed in the project environment (`uv run python -c "import playwright"` works). Use `nb preview` plus Playwright to render and visually inspect every custom SVG diagram and KaTeX equation at both desktop (~1280px) and phone (~390px) widths, in both light and dark themes, saving scratch screenshots under `/Users/ryansaxe/Projects/news/the-nightly-build/agent-notes/arxiv-2611.05417/renders/` and inspecting them directly with `read_file` before handing off.
- Also run `/Users/ryansaxe/Projects/news/the-nightly-build/nb render-check` if available to catch runtime JS/KaTeX/layout issues before handoff.

## Recent shapes to break (`paper-of-the-day`)

- **Recent headlines:** "Looped transformers turn depth into a dial", "Sandbagging turns capability tests into menus", "Mamba matches the Transformer with a state that never grows". Avoid `[Subject] turns [X] into [Y]` and avoid colon subtitles.
- **Recent deks:** Semicolon join in `looped-transformers-and-astra`; `Authors model X, then show why Y` in `mechanism-design-alignment-control`; `...and the same fixed-size state...` in `mamba`. Build a fresh one-sentence dek.
- **Recent openers:** `mechanism-design-alignment-control` opens with an abstract definition ("An evaluation score becomes a permission when..."). Open grounded in the paper's concrete problem and numbers instead.
- **Recent section headings and closers:** `looped-transformers-and-astra` closed with "What the papers establish, and what they do not" and "The right study order is therefore..."; `mechanism-design-alignment-control` closed with "The next useful evaluation is therefore..."; `mamba` closed with "Where a fixed state stops". Avoid comma+"and" headings, avoid "Where ... stops", and avoid "The next ... is therefore..." closers.

## Focus for this round

- The owner specifically asked for a detailed, efficient-to-read mathematical and visual walkthrough of *Organizing Intelligence* using **custom diagrams and math**.
- Aim for the rich upper half of the `paper` template word band (`1800–3400` words; target roughly `2,700–3,250` words so every equation, mechanism, regime transition, wage decomposition, and critical limit is genuinely unpacked without exceeding `3,400` words).
- Use custom theme-matched inline SVG diagrams (following `press/editorial.md` CSS variable, `viewBox`, and responsive panel rules) and color-coded KaTeX equations (`figure.nb-math` with `nb-mc1`..`nb-mc4` and `nb-math-legend`).
- Integrate the researcher's load-bearing primary-source checks (including Bertalanič & Fortuna 2026 on homogeneous vs. heterogeneous teams, Kim et al. 2025's centralized-vs-uncoordinated split, Aparicio & Zofío Dec. 2026 on regime identifiability, and the appendix disclosures on convexification/transfers/Section 2 viability) naturally into the critical review and verdict so the reader leaves knowing both how the model works and exactly where its load-bearing joints can snap.
