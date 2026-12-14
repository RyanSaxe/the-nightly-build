# Draft handoff: feature/rng-seeded-paper-data (writer 02)

## Original work

The article reproduces the PLOS One deposit as four consecutive seed-42 calls whose (μ, σ) are the Results' printed mean ± SD figures. It then prices a coincidental match per printed decimal against a generous search space. That shows where a generator match identifies its source (long, precise sequences, including both exhibited cases) and where it cannot (short, coarsely printed ones). The short, coarse matches are where the false-positive question applies, and neither scan author's reply puts a number on it for their list. This still holds after the revision.

## Proof

`nb check … --series feature --repo …` with link checks on: BLOCK 0, WARN 0, PUBLISHABLE. Stamped at 1,200 words, which is the strict limit, so any further addition needs an equal cut. 10 sources, 5 min. No warnings were left. I did not re-preview. No SVG geometry changed, and the only figure edits are two shorter captions.

## Editorial requests resolved

- Scan authors' replies: added to section four after Neuroskeptic's argument. Kauffman's analytical "1 in 10^20 or even less" and his seed null control are cited to his comment, new s8 (locator: comment 411827631). Elton's decoy run (433,914 real Europe PMC sequences against unused seeds, no hits at his 36-bit threshold) is cited to his comment, new s9 (locator: comment 411849759 and the paragraph). The article says he is quoting Claude's reading of his code. Both are marked primary for their own scan's control.
- Kauffman's 10^20 and the article's 10^20.6 are kept apart: "His figure is a probability per paper. Fig. 2's 10^20.6 counts places searched."
- What remains undocumented: "Neither control is documented beyond those comments, and neither author gives an expected number of false positives among the 500 or the 380." The wording follows the researcher/02 Limits. I avoided "per-paper rate" there because Kauffman's comment gives a hedged per-paper chance figure.
- Neuroskeptic is now introduced in section four ("The blogger Neuroskeptic"), because the orientation sentence was cut as the editor suggested. Sources are renumbered in first-citation order: Hoijman 4, CSV 5, Elton blog 6, Neuroskeptic 7, Kauffman comment 8, Elton comment 9, Crossref 10.
- "Fig. 2 shows where that rate matters" became "Fig. 2 shows where they would sit" (the false positives). The rate it referred to had moved two sentences up.

## Cuts to stay at 1,200 (decisions for the editor to check)

The two comment sources and their citations add to the count, because the proof counts source-list text and citation numerals. The orientation sentence alone did not cover them. I also cut the following:

- The orientation's Neuroskeptic sentence (as suggested).
- The Fig. 1 caption's "largest difference … 4.5 × 10⁻¹³" sentence. The code listing prints each column's maximum difference, so it was a duplicate. The caption now reads "Our reproduction of deposit columns B–E."
- The four (μ, σ) values written out in section two's Results sentence. Fig. 1 and the code listing show them. The sentence now reads "The paper's Results print all four pairs as measured means ± SD." The claim and citation are unchanged.
- The rhetorical question that opened section three. That opening now reads "We priced coincidence in its most favourable case, …".
- "Blacklight attributes the ranking to journals that require bulk source data, and gives no per-journal denominators." "Neither rate comes with its count of papers" still carries the denominator point.
- "such as described simulations and plotting jitter". The examples of legitimate matches in section four went.
- The quote of Elton's "Synthetic practice dataset…" case.
- Fig. 2 caption's "The bottom two bars are broken." The break marks are drawn on the bars.
- Fig. 3 caption's "and calls it 'not that high'".

## Open questions

- None on evidence. Elton's run-wide "1 in 115" and his 36-bit formula are not used. The decoy run is the part that answers Neuroskeptic's call for an empirical null.
