# Editorial review: feature/debate-versus-sampling (editor/01)

## Correct

Thesis, from the draft alone: in Lian's preprint, the only significant debate gain over equal-call sampling (Qwen3.8-27B, MATH, 4,096 tokens, +3.1) is matched by the same model revising its own answers without seeing peers (+3.2), and part of that gain comes from truncated independent samples. The claims under it:

1. Earlier debate-versus-voting results depend on whether calls were matched. Du's vote used 3 calls against debate's 9. Huang's matched re-run went the other way, and two later matched studies favour debate. Held. Du §3.1 quote and Table 1, Huang §4 and Table 7 (88.2 against 83.0), Zhao Table 1 (74.79 against 71.58), and Wunderlich's abstract and §4.1 (+1.3) all checked against the sources.
2. Fixes to seeds, chat templates and answer reading reverse the preprint's re-runs of released code. Held against Table 2 and §4. The DMAD sentence gives −5.3 for the seed and reply-marker fixes and labels the table's −3.9 as including the reader, which is the form the commission asked for.
3. Correction raises single answers, dependence removes what voting adds, and in study D the terms are +5.8, −2.5 and −0.2. Held. I recomputed them from Table 3 and Table 14: (98.8 − 98.8) − (95.5 − 93.0) = −2.5, and the terms sum to +3.1. Unanimity of 99.0% in round 3 is in Table 14.
4. Matched private revision accounts for the gain, and truncation contributes. Held against §5, the Table 4 rows, the §6.4 quote and Appendix F.

Breaks and fixes:

- **"Debate's one win" was not established in the body.** The headline relied on it, but no sentence said that the +3.1 was the only significant gain. §5 ("Only one main comparison favours debate") says Qwen3.8 on MATH "is the only significant debate gain among the main comparisons". Study W's three-agent +2.1 [+0.3, +4.0] is an earlier secondary result that Appendix F says study D retests, so "one win" holds once the claim is limited to the main comparisons. I added that sentence to the opening, cited to §5.
- **"The only debate-over-revision interval that clears zero" was false as written.** Table 4 also gives debate minus Z (private revision from its own round-0 answers) at 8,192 tokens as +0.6 [+0.1, +1.2]. I narrowed the sentence to "the only interval in the last column", which shows only the matched control. That is an edit to match the record. The preprint says nothing explicit about whether Z5 survives Holm correction, and the article does not use the Z control, so I left Z5 out and did not restate it.
- **Locators.** I checked the handoff's inferred locators against the arXiv HTML headings. "Section 6.4" is correct. "Section 3, Appendix D" for compute is correct: the sentence is in §3, "Baseline for debate". "Section 5, Relation to earlier work" was wrong for the Zhao caveat. Its wording ("without matched private revision does not isolate communication as the cause") is in §2, "Does debate beat independent sampling?", so I moved the locator there. The token-limit percentages (9.7% against 1.3/0.4/0.1) are in Appendix D, "Token-limit checks", and not in Table 15, so that locator now names both appendices. I changed the Debate-or-Vote and Wynn paragraph from "Appendix B" to "Section 4; Table 2", because the Wynn baselines and the −5.0 to +0.4 change are in Table 2. The SuperGPQA Holm and "inconclusive" sentence had no citation, and it now cites §5, "More initial disagreement does not guarantee a debate gain".
- **The uncited "no independent replication or response by 6 December".** It reports a search. It is the researcher's finding, and the commission requires it. I ran a title search today and it returned nothing about the preprint. I kept it uncited because no source can support an absence, and it is worded as a search result, not as a fact about the world.
- **Headline actor.** "Agents revising alone" named nobody. Matched private revision is five copies of Qwen3.8-27B, each revising its own answer from debate's stored round-0 text. The new headline names the model and keeps "matched", which Table 4 supports: +3.1 against +3.2, a difference of −0.1 [−0.8, +0.7]. The §1 contributions list says "matched private revision performed the same". With the model now in the headline, I took it out of the dek.
- The table caption claimed "300 problems" for every row, but the printed rows come from the originals' own samples. The caption now limits 300 to the re-runs.

Citations: all eight hrefs open the cited documents (abstract pages and the ACL Anthology page), and the printed titles match each document's metadata. Each `data-nb-kind="primary"` holds. Every source is the document that owns its numbers, and they come from eight separate author groups. The pipeline-fault descriptions are attributed to the preprint throughout, which is the honest treatment, since nobody opened the third-party repositories.

## Reads well

Nothing in the draft failed the placeholder test badly enough to cut. The prose stays close to its figures. I found no sentence taken from the briefing files or from the voice guide's exemplar passages.

Repeats of the recent record: two section headings were declaratives built around a figure ("Du's majority vote used three calls to debate's nine" and "Two fixes erased the ten-point debate gain in DMAD's released code"), and the commission flags that as the recent heading pattern. I rewrote them as "Once the calls match, earlier studies disagree", which also covers the whole section and not just its first row, and as "A seed and a reply marker turned DMAD's gain into a loss". The dek no longer opens on the model and does not use any of the flagged dek molds.

The last paragraph ended on a compute caveat and buried the conclusion two sentences earlier. I reordered it so the cost comes first and the piece ends on the finding it built: in none of the four settings did reading peers give a reliable gain. In the table, "eight columns" became "mean of eight tasks". "With one author" was redundant after the author's name and became "single-author".

To stay under the strict 1,200 words, I took the 95% interval out of the opening (Table 4 still prints it) and shortened three sentences.

## The experience

At 390 and 1,100 px, in light and dark, the page has no horizontal scroll. Both tables scroll inside their wrappers on a phone. Fig. 1's labels do not overlap, and its connectors reach the vote box. Fig. 1 earns its place: it is the only drawing of the dependence term, and the measured accuracies under each panel are what the next paragraph decomposes. The old caption ("Conceptual: invented answers, 42 correct") was too terse to make the split plain. It now says that the answers are invented, that the accuracies are measured, and the model, task, agent count and token limit they come from.

What the piece adds beyond its sources: it puts the preprint's only win through the preprint's own decomposition and its own matched control, and reads it as revision plus truncation, not peer reading. It also sets the earlier matched-call studies on both sides in one table. The writer's original-work sentence makes the same claim, and the article supports it.

## Edits

- Headline, `<title>` and meta title: "Agents revising alone matched…" became "Qwen3.8-27B revising its own answers matched debate's one win over sampling".
- Dek (meta and dekline): dropped "with Qwen3.8-27B".
- Opening: removed the 95% interval from the first paragraph.
- Opening: rewrote the preprint sentence as single-author. Added "The 3.1-point lead is the only significant debate gain among its main comparisons", cited to §5.
- Section 2 heading and label: "Once the calls match, earlier studies disagree" (`once-the-calls-match`).
- Zhao table cell: "eight columns" became "mean of eight tasks".
- Zhao-caveat locator: §5 became §2, "Does debate beat independent sampling?".
- Section 3 heading and label: "A seed and a reply marker turned DMAD's gain into a loss" (`seed-and-reply-marker`).
- Wynn sentence: shortened the baseline clause.
- Debate-or-Vote and Wynn locator: "Section 4, Appendix B" became "Section 4; Table 2".
- Re-run table caption: limited "300 problems" to the re-runs.
- Fig. 1 caption: rewritten to separate the invented answers from the measured accuracies, and to add five agents and 4,096 tokens.
- Truncation sentence: "does not establish causation" became "but not a proven cause". Locator now names Appendix D, "Token-limit checks", and Appendix F, Table 15.
- Last paragraph: narrowed the SuperGPQA interval claim to the matched column and cited it to §5. Reordered so the paragraph ends on no reliable gain from reading peers, after the cost.
- Ran `nb stamp` (1,196 words, 8 sources, 5 min).

## Decision

Approve. The argument holds against the sources. The two factual breaks, the missing "only win" claim and the overstated interval claim, are fixed from the record, and the proof with link checks passes with BLOCK: 0 and WARN: 0.
