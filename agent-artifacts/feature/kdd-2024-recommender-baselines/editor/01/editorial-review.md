# Editorial review: feature/kdd-2024-recommender-baselines (editor/01)

## Correct

Thesis, from the draft alone: in the KDD 2024 audit, only SGFCF beats the tuned baselines in most settings. For three of the papers that claimed state of the art (SCCF, POGCN, RGCL), the published numbers already lose to those baselines, so whether the code reproduces does not decide the case. The claims under the thesis:
1. Reproduction and baseline strength are separate failures (Fig. 1).
2. Three specific setups let a published comparison claim a win: a weak reported MultVAE in SCCF, single-behaviour baselines in POGCN, and no popularity baseline in CDR's 5%-train split (Fig. 2).
3. Only the baseline result can be compared with 2019 and 2021, because the reproducibility test changed.

How each held:
- I checked every Fig. 1 value and its plotted position against Table 2 in the record, and every Fig. 2 value and position against the Table 33-36, 41 and 51 numbers. All of them match. I checked the derived figures too: 0.1398/0.0396 is 3.53x, 0.1905/0.1299 is +46.7% and 0.2303/0.1775 is +29.7%.
- I reopened the audit's HTML (arXiv 2612.20728v1) and read past the passages the record quotes.
  - The 4-contacted, 1-replied footnote holds. So do the CDR LastFM reply, "ignore behavior labels", the RGCL "interpreted with caution" line, DCF's backbone claim, and the 5-15% / 12-to-2-of-16 SGFCF re-tuning result.
  - The same SGFCF passage continues: "SGFCF remains among the three strongest methods in almost all settings." The draft quoted the collapse from 12 to 2 of 16 and left that sentence out, which is unfair to SGFCF. I added it.
  - The BoxGNN passage says it is best on MovieLens and only "competitive but not uniformly best" on LastFM. The draft's "wins on two of its three datasets" overstated LastFM. Rewritten to "leads on MovieLens and mostly on LastFM, and loses on E-Shop".
  - The audit says to read its RGCL comparison "with caution". The draft called that comparison "the fair test". Rewritten so the caution is stated.
- Headline test.
  - "Survives" implied a binary that BoxGNN breaks. BoxGNN wins 58.3% of comparisons on means but only 50% under significance, so it falls short of the audit's bar, "a majority of the evaluated settings under both mean effectiveness and statistical significance". It also implied that DCF's claim had died, which the audit did not test.
  - I changed the headline to "One of seven KDD 2024 recommenders reliably beats tuned baselines". That follows the abstract's own "only one approach reliably outperformed baselines". It is a statement about the comparison, which DCF's systems do lose. The opener carries both the BoxGNN qualification and the DCF caveat in its first paragraph.
- Fig. 2's POGCN panel showed only LightGCN (0.0059) as "a baseline as its paper reported it". In the CDR panel the ring is the paper's best baseline, so a reader would take POGCN's ring the same way and conclude that POGCN beat its baselines sevenfold. POGCN claimed +22% over a best multi-behaviour baseline of 0.0324 (record, POGCN Tables 1 and 3). I added that ring. It also shows that a baseline which saw every behaviour still scored far below RP3beta, which agrees with the prose's "at least partly".
- The opener's "the shortfall is already in the papers' own tables" read as though the papers' tables showed a loss. Those tables show wins against the papers' own baselines. Changed to "their published numbers".
- Every href resolves to the cited arXiv abstract page (all ten returned 200 with the expected titles). All ten sources are correctly marked `primary`: each one owns its own audit, method claim or rerun. The only claim of independence, "Outside that group" for Rendle at Google, is true.
- No number, title, date or quotation was changed. The SVG label and prose spelling "Mult-VAE" became "MultVAE", the same model under one name.

## Reads well

- Cut the paragraph that introduced Fig. 1. It said again what the caption and legend already said. Its one useful point, that each method is scored on both published numbers and reruns, moved into the caption.
- "CDR is the one method whose published numbers win a real share ... and whose reruns win none" was tightened to free words for the fairness additions.
- The Rendle sentence gave two RMSE figures without the point: the rerun baseline beat newer published methods. It now says so.
- The no-author-response sentences had been attached to the Anelli counterweight, where they did not follow. They now form their own paragraph.
- Edges checked. The opener leads with the finding, not a date or an agency. The closer is the article's own practical conclusion: a reader can spot two of the three faults in a setup section, and the third needs a rerun. None of the paper's baseline hyperparameters were released. It stays.
- Against the recent record, the headline is shorter and leads with neither "had X where Y" nor a number. The dek does not open with an attribution. The headings are not built as numeric findings. The one question heading is answered in the next sentence.
- No borrowed phrasing from the voice guide's exemplars or from the commission survived the read. The register matches the guide: flat statements, judgment where the record supports it, and the preprint's limits stated in the same voice.

## The experience

- Both figures were rendered through nb preview and Playwright at 390 px and 1280 px, in light and dark. No labels overlap and no arrows fall short.
- Fig. 1's "100%" and "0" ticks sit close at the panel join but stay legible. CDR now carries a ‡ for its two-of-three datasets, as the record asked.
- The added POGCN ring and its label fit at phone width.
- On a phone the table hid the one comparable column, the baseline result, off-screen to the right. I moved that column next to the year. The like-for-like result is now visible without scrolling, and the columns that cannot be compared are the ones a phone reader has to scroll to. The order also follows the prose above the table.
- What the piece gives beyond its sources: the preprint reports reproduction and baseline wins in one summary row per method. The article separates them and shows, in paired numbers drawn from each paper and the audit, the three setups that produced a published win. It also limits the 2019 comparison to the one measure that still compares. This matches the writer's original-work statement.

## Edits

- Headline (h1, title, nb-meta): "survives" changed to "reliably beats".
- Opener: BoxGNN sentence rewritten to match the audit's per-dataset reading.
- Opener: "the papers' own tables" changed to "their published numbers".
- Cut the paragraph that introduced Fig. 1.
- Fig. 1 caption: "all 13 tuned baselines" changed to "every tuned baseline", which allows for EASE-R being omitted in some settings. Added "on published numbers and reruns" and "‡ Two of three".
- Fig. 1: CDR label marked ‡.
- CDR paragraph after Fig. 1: sentence tightened.
- RGCL: "The fair test is" changed to "The usable comparison, which the audit says to read with caution, is".
- Fig. 2: added a ring for the best baseline in POGCN's paper (0.0324), with its label. The aria-label was updated to match.
- Fig. 2 caption: "a baseline tuned by the audit" changed to "a baseline as the audit ran it", because TopPop has no hyperparameters.
- "Mult-VAE" changed to "MultVAE" in the Fig. 2 label, the aria-label and the SCCF paragraph.
- SGFCF re-tuning sentence: added that it stayed among the three strongest methods almost everywhere.
- Rendle sentence: added that the rerun beat several newer methods.
- No-response sentences split into their own paragraph.
- Table: "Beat tuned baselines" column moved to second position.
- Ran nb stamp and the proof after the edits: 1,198 words, BLOCK 0, WARN 0, PUBLISHABLE. nb-meta "model" stays "Claude".

## Decision

approve. The argument holds against the primary sources, and every break could be fixed from the record without a new argument.
