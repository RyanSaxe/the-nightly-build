# Draft handoff: feature/kdd-2024-recommender-baselines (writer 01)

## Original work

The preprint's Table 2 reports reproducibility and baseline wins as one summary row per method. The article pulls them apart: it plots each method's published-number wins beside its rerun wins (Fig. 1), which shows that SCCF, POGCN and RGCL already lose before anyone reruns them. It then sets each paper's own reported baseline beside the audit's baseline in paired Recall@20 values (Fig. 2) to show how SCCF, POGCN and CDR claimed wins that the tuned baselines take back: a weak reported Mult-VAE, single-behaviour baselines, and a missing popularity baseline.

## Proof

`nb check … --series feature --repo /home/user/the-nightly-build` (links included), run after `nb stamp`: BLOCK 0, WARN 0, PUBLISHABLE. 1,187 words, inside the strict 600–1,200 band. The count includes the SVG labels, captions, table and sources list, so the editor has about 13 words of headroom.

Both inline-SVG figures and the table were checked through `nb preview` and Playwright at 390 px and 1280 px, in light and dark. No labels overlap and no arrows fall short. On a phone the table scrolls sideways, as the runtime is designed to do, and the last column starts off-screen.

## Choices the editor may question

- DCF is kept out of the "three whose published numbers lose" count, and the article states its backbone claim and that the audit did not test it. RGCL's point is its published ML-1M figure against EASE-R. The default-hyperparameter rerun is called uninformative, and the 87% figure was cut for length.
- The 2019 comparison is made only on the baseline count. The table and prose say that the reproducibility test changed and that the 2026 shares count metric values. "All seven would count by the old test" is the researcher's reading (Contradiction 2), written as a counterfactual.
- POGCN: the audit's baselines "ignore behaviour labels". The pooled-training reading is the researcher's inference, so the article says the gap is "at least partly" about what each baseline saw. The figure label reads "no behaviour labels", not "all behaviours".
- Left out for length: the SGFCF off-by-one (open question in Contradiction 11, not needed for the argument), BoxGNN's E-Shop detail, the threshold-sensitivity curve, and the 87% RGCL rerun gap.
- Short citation labels are used for the five cited KDD papers, giving author and method name only, to fit the word band. The full titles are in the evidence record if the editor wants them and can spare the words.

## Open questions

None blocking. The Anelli et al. counterweight went in.
