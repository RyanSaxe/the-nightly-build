# Commission: feature/debate-versus-sampling

Series: feature (open), template `article`, strict. Bands: 600–1,200 words, 2–4 flex sections. At least 5 sources.
Authorized by: `nb duty` for 2026-12-06. Topic chosen by the orchestrator from a scouting pass of the 4 December arXiv cs.LG listing (alternates: "The Agent Amendments" arXiv 2612.04609; speculative-decoding drafter budget arXiv 2612.04869).

## The story

Yongsheng Lian, "Does Multi-Agent Debate Beat Sampling? Correction, Dependence and Measurement Error", arXiv:2612.04570, submitted 2 December 2026 (single author; HTML at https://arxiv.org/html/2612.04570v1). It re-runs four published debate pipelines and runs controlled experiments with six open-weight models on four reasoning benchmarks, comparing debate with equal-call sampling (majority vote over independent samples at the same number of model calls) and with matched private revision. It splits each gap into answer correction, lost voting benefit as answers converge, a weaker final vote, and measurement error. Headline results per the abstract: debate beats equal-call sampling only for Qwen3.8 on MATH at a 4,096-token limit (3.1 points), shrinking to 0.5 at twice the limit; it never beats matched private revision; a fixed answer parser removes an apparent drop in Debate-or-Vote; fixing seed and chat-template errors turns DMAD's apparent gain into a 3.9-point loss.

## The angle

The mechanism, shown: revision can make individual answers better while interaction makes them correlated, and a majority vote over correlated answers is worth less than one over independent ones. The feature draws that trade (the decomposition) and sets the published claims beside the corrected results, so a reader who has run self-consistency sees exactly when debate pays and why it usually does not. Second, the measurement point: parser, seed and chat-template errors that flipped published conclusions, each named with the pipeline it affected.

Be fair to the debate side: state what the original debate papers claimed (Du et al. 2023 "Improving Factuality and Reasoning in Language Models through Multiagent Debate" at least, and the original papers behind the re-run pipelines such as Debate-or-Vote and DMAD) in their own words before the correction. Five sources minimum must be sources that change the reading: the original papers, the preprint, and any independent prior evidence on debate vs. self-consistency (e.g. earlier work finding debate does not beat majority voting at matched compute), never padding.

Verification status: a single-author preprint, not peer reviewed; code status as the paper states. Say so plainly, sourced. Model names (Qwen3.8 etc.) exactly as the paper prints them. If the full text does not support the abstract's numbers, or the paper is withdrawn, tell the orchestrator before the writer starts.

## Visuals (writer decides)

The material supports: a diagram of the mechanism (independent samples vote vs. debate rounds pulling answers together); a chart or table of the decomposition terms per model/benchmark from the paper's tables (via `nb chart` from the record's verified series, or an `nb-table`); a table of published claims against re-run results. Build each section around one visual.

## Neighbouring articles in this edition

Daily Brief 2026-12-06 (news; the brief researcher is told not to pick this preprint) and an RL lesson on REINFORCE and the policy gradient theorem. No overlap.

Related coverage: feature 2026-11-30 (frontier models hedging on novelty, preprint), feature 2026-11-16 (ToolTurns benchmark). Don't frame this as part of a trend of benchmark corrections.

## Recent patterns to break

Recent feature headlines state a number-laden finding about a named document ("Gaia DR4 publishes...", "MLPerf's GRPO benchmark stops...", "A DeepMind preprint offers..."); deks often start "On <source>'s estimates", "In <person>'s preprint", "Among the..."; two of the last five deks lean on a "where the only X was Y" contrast. Headings run as short declaratives with a figure or as "<noun phrase>, and <noun phrase>" pairs ("Who did the work, and who has checked it"). Vary these.

## Model and effort record

Writing coach: capable (sonnet), low. Researcher: capable (sonnet), high. Writer: capable (sonnet), high. Editor: inherit (opus), high (required).

## Decisions after research (researcher/01): these supersede the angle above where they differ

- Three of the four re-run pipelines (Debate-or-Vote, DMAD, Wynn et al.) are themselves critiques of vanilla debate; only Du et al. (2023) is pro-debate. Do not present the re-runs as "debate's claims corrected". Present them as what each pipeline printed and what the re-run found, in each paper's own terms. The fair statement of the debate side is Du et al.'s claim plus the newer matched-budget studies that favour debate (Zhao et al., arXiv 2610.04686; Wunderlich et al., ACL SRW 2026), stated in their words and with their caveats.
- DMAD: its "+10.0 apparent gain" is the preprint's own run of DMAD's released code; the −3.9 includes the preprint's answer reader, and the seed and chat-template fixes alone give −5.3. State it exactly that way; do not repeat the abstract's compression.
- The one positive result (Qwen3.8-27B on MATH, 4,096 tokens, +3.1 over equal-call sampling) is matched by private revision (+3.2; debate minus revision −0.1 [−0.8, +0.7]) and is partly a token-cap artifact (independent samples hit the cap ~9.7% vs 0.1–1.3% in later debate rounds; +0.5 at 8,192 tokens). This is the piece's spine: the one win was revision, and part of it was truncated answers.
- The Table 3 "correction" term compares debate with independent sampling, so it includes private revision. The effect of reading peers alone is the Table 4 debate-minus-revision split. Label the decomposition accordingly.
- Write "no reliable gain over private revision", not "never beats": two unadjusted intervals exclude zero, and the paper says neither survives Holm correction without printing adjusted p-values.
- Verification: single author, v1, not peer reviewed, code and data "will be released upon publication", no independent response found as of 6 December. The answer-reader human audit covers 100 Qwen2.5 outputs. Say so plainly.
