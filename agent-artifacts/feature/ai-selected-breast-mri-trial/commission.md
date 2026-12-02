# Commission: feature/ai-selected-breast-mri-trial

Run date: Wednesday 2026-12-02 (scheduled, `nb duty`). Template: article.
Words 600 to 1200 (strict), 2 to 4 flex sections. At least five sources.

## Assignment

- Subject: the ScreenTrustMRI randomised trial, published online in The Lancet
  on 30 November 2026 (DOI 10.1016/S0140-6736(26)01728-9; PubMed 43112877; trial
  registration NCT04832594). In Sweden, an AI model run on screening mammograms
  flagged women at high risk of a cancer the mammogram missed, and flagged women
  were randomised to a supplemental MRI or to no MRI.
- Why now: published and presented at RSNA on 30 November; one of few randomised
  trials in which a model's output decides who receives a test.
- The angle to test: what the trial measures and what it does not. Randomisation
  happens after the model has selected women, so the trial compares MRI against no
  MRI inside the model's high-risk group. It shows what the selected women gain from
  MRI (early detection failure, per the scout's read of the abstract, 4.8 against
  26.1 per 1,000, difference −21.3, 95% CI −34.9 to −7.7). It does not by itself
  compare AI selection against another selection rule (breast density, as in the
  DENSE trial, or none), and it cannot show what the unflagged 92% would have
  gained. The piece makes that distinction clear and then says what the evidence
  does support, with the funnel from screened women to scanned women (participation
  and consent shape what the estimate means). The researcher's evidence may change
  or sink this angle; record what breaks it.
- Original work to do: put the trial's selection funnel and its result beside the
  comparison an owner of a screening programme would need (AI-selected group vs a
  density-selected group, from DENSE and the 2024 Nature Medicine ScreenTrustMRI
  report), with denominators made explicit, and say which comparison the evidence
  supports.
- Visuals (one per section, per the series prompt): a funnel drawn as inline SVG
  from the paper's flow numbers; a dot-and-interval plot of the trial's outcome
  rates; a diagram of where the model sits in the pathway (selection before
  randomisation). Use `nb chart` only for computed data.
- Fair statement of the opposing view: state the authors' and enthusiasts' case in
  their own words before qualifying it.
- Disclosures: record authors' conflicts as printed (scout reports two authors hold
  shares in ClearScanAI) and mention them only if they bear on a claim.

## Sources

- Required primary: the Lancet paper (full text if reachable, at least the
  abstract and the published flow diagram/outcome table); the trial registration.
- Candidates: Salim et al. / Strand group, Nature Medicine 2024 (ScreenTrustMRI
  first report: cancers per 1,000 MRIs); Bakker et al., NEJM 2019 (DENSE trial);
  Lancet 2026 MASAI final results if relevant; RSNA release or programme entry;
  a secondary report only for context, never a number.

## Recent patterns to break

Recent feature headlines lead with an institution or a model as subject plus a
numeric contrast; deks open "In <source>'s <document>, ..." in three of the last
six, and "By this paper's arithmetic" / "By Anthropic's own count" in others.
Do not use either dek opener. Headings often take the "<Thing> <verb>s <number>"
form; vary. Avoid "by construction", "does not hold constant", "set beside".

## Neighbours in this edition

- daily-brief/2026-12-02: told to exclude this trial.
- reinforcement-learning/multi-step-dqn-targets: no overlap.

## Production

Policy (balanced): writing-coach capable/low, researcher capable/high, writer
capable/high (series), editor inherit/high (required).
- writing-coach/01: sonnet (capable), low
- researcher/01: sonnet (capable), high

## Decisions after research (researcher/01)

- The angle holds: the Lancet abstract states the AI only identified women
  eligible for randomisation, and the 2024 Nature Medicine paper says AI vs
  density can be compared only against other studies.
- Counts: use the Lancet 2026 abstract's flow (59,810 screened; 4,555 high risk;
  4,103 invited; 1,315 agreed; 663 MRI arm, 559 scanned; 652 no MRI) as the one
  funnel. Do not mix in the 2024 paper's 59,354 / 3,821 figures; if the
  difference is mentioned at all, one clause says the 2024 interim report counted
  the steps differently.
- Per-arm event counts are not published openly. The writer may say the rates
  correspond to about 3 and 17 cancers only if the page shows the arithmetic and
  labels it as this paper's derivation from the published rates and arm sizes;
  otherwise give rates only. The exclusion of cancers diagnosed at the baseline MRI
  from the primary outcome must be stated plainly, since it defines what the 4.8
  measures.
- Cross-trial comparison (64.4 vs DENSE's 16.5 per 1,000 MRIs) is allowed only
  with both denominators named and the caveat that the populations differ; use
  the authors' own pooled comparator where they give one.
- Do not use the untraced "<3 per 1,000" low-risk figure. The paywalled full text
  was not read; do not claim anything only it would show (per-protocol results,
  stage, biopsies).
- writer/01: sonnet (capable), high
- writer/01 query (4,103 invited vs eligible): decided per the decision above;
  the page follows the Lancet 2026 abstract's wording, "invited", and the 32%
  consent share is 1,315 of 4,103 as that abstract counts them.
- editor/01: inherit, high
- editor/01 decision: approve after direct edits. The evidence record's description of the 25.7 per 1,000 comparator as the authors' own pooled figure is wrong (it is a cited meta-analysis); the editor's review records the correction and the page follows it.
