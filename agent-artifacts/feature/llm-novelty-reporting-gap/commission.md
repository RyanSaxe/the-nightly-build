# Commission: feature/llm-novelty-reporting-gap

Run date: 2026-11-30 (scheduled, `nb duty`, open section). Template: article.
Words 600 to 1200 (strict), 2 to 4 flex sections, at least 5 sources.

## Assignment

- Subject: Guy Zyskind, "Language Models Make New Research Sound Old", arXiv
  2611.23546 (v1 dated 17 November 2026 on the abstract page; confirm).
- Angle to test: when asked directly whether a research question has been
  studied, the tested systems mostly judge it unstudied, yet their ordinary
  answers to the same question say it is open far less often. The gap between what
  a model judges and what it reports is the finding. The rebuilt answer (the
  paper's term) shows how much of the gap a pipeline can recover.
- Why now and for whom: readers build literature-review and research-assistant
  agents on these models. The piece should leave them able to reason about the
  difference between a model's judgment and its default report, and about what
  the paper's design does and does not control for.
- Visuals the writer should consider, built from the paper's tables: a per-system
  dumbbell of forced judgment against ordinary-answer "open" share, with the hedged
  share visible; a drawing of the three answer types (ordinary, forced fresh-session
  judgment, rebuilt); a drawing of how the 40 test questions were built (COLM 2026
  papers with no public version before July, coined names stripped, search cut off).
  Charts from `nb chart` for computed data; inline SVG for mechanisms.
- State the condition behind every number (live search vs shared papers); the
  abstract's figures and the tables' figures differ by condition.
- Name every system exactly as the paper writes it.
- Original work required: put the paper's numbers into a comparison or drawing the
  paper does not itself give, and test the angle against the paper's own limits.

## What the researcher must settle

- How ordinary answers were labelled studied / hedged / open (model judge or
  human; agreement figures). If a model labelled them, that is a limit the piece
  states.
- Sample sizes per condition (40 questions; the 503-item ladder and entity-pair
  sets; which 100 form the six-system comparison) and any intervals given.
- Whether the "capability and gap grow together across 22 models" claim has a
  figure and what it is.
- Whether any independent response or replication exists, or any prior work the
  paper builds on (sycophancy, calibration of "known/unknown"). A single-author
  preprint: say so; look for anything that breaks the angle.
- Whether code or data are released.

## Edition neighbours

The RL course publishes a DQN lesson tonight and the brief covers news. No overlap.
Recent features: none on LLM honesty or research assistants since ToolTurns (16 Nov).

## Recent patterns to break

- Recent feature headlines put an institution in subject position with a
  reporting verb ("Microsoft says", "MLPerf's GRPO benchmark stops"). Recent deks
  often join two findings with ", and" (UNAIDS, MLPerf, Microsoft). Do not use that
  dek mold.
- Headings in recent features often state a figure contrast ("Sixteen times the
  GPUs for a threefold speedup", "Fifteen hours after..."). Vary.

## Production

Policy (balanced): writing-coach capable/low, researcher capable/high, writer
capable/high (series sets writer effort high), editor inherit/high (required).
- writing-coach/01: sonnet (capable), low
- researcher/01: sonnet (capable), high

## Decisions after research

- Angle holds in direction in every system and both matched conditions. The piece
  states the model-made labels (two AI coders, 87%, kappa 0.80; coverage grades by
  GPT-6-Astra), the single-author preprint status, no released code or data, and
  that the rebuilt answer equals the judgment share by construction.
- Do not call the gap "hidden knowledge": the paper compares two outputs, not
  internal states. "Judgment" means only the binary studied/unstudied call.
- Use the live-search and shared-paper accepted-paper conditions for the main
  comparison; ladder and entity-pair results are unmatched and secondary.
- Section 5 (TPR comparison) is out of scope.
- Prior-work entries read at abstract level may be cited only for what their
  abstracts state.
- writer/01: sonnet (capable), high
- editor/01: inherit, high (approve)
