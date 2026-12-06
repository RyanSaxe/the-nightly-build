# Draft handoff: feature/debate-versus-sampling (writer 01)

## Original work

The article takes the preprint's one significant debate gain (+3.1, Table 3 study D) and shows on the page that it is a +5.8 correction, minus a −2.5 dependence term, minus 0.2 for vote size, then puts it beside the same preprint's matched private-revision control (+3.2, debate minus revision −0.1) and the token-cap evidence, so that the win reads as revision plus truncation and not as peer reading. Two tables set the earlier matched-call studies (for and against debate) and the published-versus-re-run pipeline numbers in one place each.

## Proof

`nb stamp`, then the exact `nb check` command from the brief with link checking: `BLOCK: 0`, `WARN: 0`, PUBLISHABLE. Words 1185 (band 1200, strict), 8 sources, 5 min. Rendered with `nb preview` and captured with Playwright at 390 and 1100 px in light and dark: no horizontal page scroll, Fig. 1 labels do not overlap, tables render (the three-column re-run table scrolls inside its wrapper on a phone). No warning was left on purpose.

## Display text check

- Headline, dek and subheads were checked against the evidence record: 3.1 / 0.5 (Table 4), 4,096 / 8,192 tokens, +10.0 for DMAD released code, 3.2 for matched revision, "one win" (the preprint's own "only significant debate gain among the main comparisons").
- The `nb-meta` dek and the rendered dekline are identical.
- Every display-text figure is attributed to the preprint's own tables, which own those figures.

## Decisions that follow the commission

- The re-runs are presented as what each pipeline printed against the preprint's re-run, not as debate claims corrected. DMAD's −3.9 is labelled as including the answer reader, with the seed and chat-template fixes alone at −5.3 in the prose.
- "No reliable gain from reading peers", not "never beats"; SuperGPQA's +2.0 [+0.1, +4.0] is named with the preprint's Holm and "inconclusive" wording.
- The decomposition's correction term is labelled as including private revision, and the Table 4 control is introduced right after it.
- The Zhao and Wunderlich studies that favour debate are in the first table with their caveats. Wunderlich is not cited by the preprint, so only Zhao's missing private-revision control is attributed to it.

## Open points for the editor

- Citation locators on source 1 are the preprint's section or table names. Section numbers for "Section 5, Relation to earlier work", "Section 6.4" and "Section 3" were taken from the HTML's running headings, not from numbered headers I could see directly.
- The sentence "A search found no independent replication or response by 6 December" is the researcher's finding (evidence record, Limits) and carries no citation, since no source can support an absence.
- Fig. 1 is a conceptual drawing with invented answers (42, 17, 8), labelled so in the caption. Only the four accuracies under it are measured (Table 3 study D, Table 14).
- The DMAD, Debate-or-Vote and Wynn pipeline-fault descriptions (seed, reply marker, parser rates) are the preprint's own account of the released code. The record notes the third-party repositories were not opened, and the article attributes them to the preprint throughout.
