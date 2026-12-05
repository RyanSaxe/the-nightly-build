# Editorial review: feature/cohen-lenstra-5-torsion (editor/01)

## Correct

Thesis, from the draft alone: Cohen and Lenstra asked in 1984 for two cases beyond Davenport–Heilbronn, the first moment at p = 5 and the second moment at p = 3. On 3 December 2026 Pagano's two preprints claimed the first as an exact average over imaginary quadratic fields and the second only as a bound, and the only checks reported are the authors' own. The claims under it:

1. Part I's Theorem 1.1 says the average of #Cl(K_{-D})[5] over negative fundamental discriminants with 0 < D ≤ X tends to 2. Held. The equation, the normalisation (identity included, ordered by D) and the legend match Part I p. 4. The by-hand arithmetic holds: (3/(4π²))X subgroups over (3/π²)X fields is one subgroup per four fields, times four non-identity elements, so one element of order 5 per field, plus the identity, gives 2. This is (C 4) and (C 6) of Cohen–Lenstra p. 58. Imaginary only: Part I has no real-quadratic result, and the article says the 6/5 prediction is untouched. "Ordered by discriminant" was loose for negative discriminants. Changed to "absolute discriminant".
2. Cohen and Lenstra named exactly these two cases. Held. I reread §10 H in the scan (printed p. 61, "with p= 3 and a = 2 or with p = 5 and a= l", OCR noise only), and §10 B for Davenport–Heilbronn as the only proven cases in 1984. The gloss "α is the moment, the average of (#Cl(K)[p])^α" stands for α = 1 and 2. (C 6) is stated as a falling-factorial average, but the paper's own "in particular" sentence gives the averages of p^r and p^{2r} as 2 and p + 3, and that is all the article uses.
3. Part II gives only a bound. Held. Part II p. 2 gives Theorem 1.1 (≪ X, imaginary), p. 3 gives Corollary 1.2 (real, via Scholz) and Corollary 1.3 (positive proportion with 3 | h, both signatures), and pp. 5–6 contain "cannot produce a sharp leading constant". The predictions 6 and 22/9 are on p. 2 and agree with p + 3 and 2 + 1/p + 1/p² at p = 3.
4. Verification. The facts held. The README's Lean sentence is verbatim. The cohen_lenstra path has one commit (cec5818, Pagano, 3 December) holding README.md and two PDFs, with no Lean files. I rechecked the commit list and tree on GitHub on 5 December. Part I §1.4 puts arXiv after "the coming weeks", and the Cogentic paper (v2, 1 October; first posted 30 September) treats Lean only as a possibility on p. 10. Two sentences went past what the record owns. "Every check reported so far was made by the authors' own teams" is now "The only checks the documents report are the authors' own", which is what the documents can show. The closing "no outside check of either is public" rested on the AI Daily Digest, a third-party aggregator whose negative finding nobody owns. I recast the close as a dated absence the repository itself establishes ("as of 5 December the formal proof of neither is public") and cut the digest sentence and source. This narrowed a claim to what the record supports. The reporting on outside reaction is thin (the researcher's Limits list where it searched), and the piece now leaves that point out where before it rested it on a weak source.

Table. I checked every predicted value against (C 6) and (C 10) (2 / 4/3, 6 / 22/9, 2 / 6/5, 2 / 8/7). Proven and open cells: #Cl[3] proven 1971, reproved (Part I §1.5 and p. 6). (#Cl[3])² was not known to be bounded (Part II p. 2) and is now bounded with the value open. #Cl[5] had Soundararajan's X^{5/4+ε}, which Part I p. 3 calls the best in the literature, and is now average 2. #Cl[7] had Heath-Brown–Pierce Theorem 1.1, whose exponent 3/2 − 3/16 = 1.3125 I recomputed, and the claim is 6379/5000 = 1.2758 (Part I Theorem 1.3(c), attributed to Aletheia2 in §1.5). The caption said these were "the best results" before 3 December. The record shows HBP was the best known bound at ℓ = 7 as of 2017 and nothing later, so the caption now says "earlier results".

Labels in the headline, dek and subheads. Pagano's affiliations (Concordia faculty page, both papers' title pages) held. "DeepMind preprint" holds: the author lists Google DeepMind first, and the work sits in google-deepmind/superhuman. The Cogentic harness is named without an owner, since the README credits it to Google Research and Google DeepMind authors. "Section 1.5 of each" and "type [A]" are in both papers (Part I p. 7, Part II p. 6). The Aletheia Table 8 quotation is verbatim, and so is "semi-autonomously" in both title-page footnotes.

Citations as printed. Every href opened. Concordia, the five arXiv pages and the GitHub README and tree all landed. The two GitHub PDF links land on GitHub's file view of the committed blobs. Two hrefs needed changing. `hdl.handle.net/1887/2137` redirects to a Leiden Primo page that rendered blank in Chromium. I pointed s4 at the same repository's record page (scholarlypublications.universiteitleiden.nl/handle/1887/2137), which shows the paper with its PDF. s9 printed the Springer DOI with locators that read "preprint p. 2". I pointed it at the author-hosted preprint the record read and checked that the "only proven for p = 3" sentence is on its p. 2.

Kinds. s5 (Bhargava–Shankar–Tsimerman) is cited only for Davenport and Heilbronn's 1971 theorem, which BST report from outside. Changed to secondary. The others own what they are cited for (KLOST its 6-torsion theorem, HBP its ℓ = 7 bound, FK its theorem), or they are the claimants' own documents.

## Reads well

Went:
- "Part I's equivalent count can be checked by hand." A reader could take it to mean the theorem can be checked by hand. Now "Part I restates the theorem as a count of subgroups", and the arithmetic that follows still lets the reader do the sum.
- The digest sentence, for sourcing (above). I did not find any sentence lifted from the briefing files or from the voice guide's quoted passages. The commission's "42-year-old question in two parts" did not leak into the prose.
- Legend entry "5-torsion of Q(√−D)". A field has no torsion, so this was imprecise, not slop. Now "size of the 5-torsion of the class group of Q(√−D)".

Headline and dek. The old headline put the whole thing in 14 words with "claim" as the verb and the 1984 back-reference as a trailing clause. The old dek packed three qualifiers (unreviewed, 191-page, Lean not public) in front of its finding. The new headline names who, gives a non-adjudicating verb and states the result ("offers a proof"). The dek carries what the headline leaves out: who, the value, the family, and the one fact that makes the piece distinct (3 was the only odd prime with a proven average). The verification status now opens the body, where it is sourced. Neither line follows the recent "In <person>'s preprint" or "On <source>'s estimates" molds, and the headline carries no figure.

Headings: there are four, each built differently, and none follows the recent short-declarative-with-a-figure form. "Who did the work, and who has checked it" is the comma-and form, but it is the only one, and it is the section's question. I left it.

The draft was not running flat. The voice is the guide's register: the term, a one-line definition, then the hand-checkable instance.

## The experience

The rendered page passes at 390 px and 1280 px in light and dark, with no page-level horizontal scroll. The equation legend, table, timeline and swimlane all read. The swimlane text is small on a phone but legible, and the arrows meet their boxes. The only console error was the site catalog fetch under file://, which is unrelated to the article. Each section has one visual, and each visual carries its section. The timeline earns its place because it shows the even and composite cases moving while the odd primes stayed at 3.

Beyond its sources: the piece sets the two cases Cohen and Lenstra named in 1984 against what the 3 December preprints actually prove (an exact average for one, a bound for the other) and against the record and the documents' own three labels for the human and AI split. No single source does this. The draft handoff's original-work sentence says the same, so it survives.

## Edits

- Headline, `<title>`, nb-meta title: "A DeepMind preprint offers a proof of the Cohen–Lenstra average for 5-torsion".
- Dek, both places: "Carlo Pagano and the Cogentic harness put the average at the predicted 2 over imaginary quadratic fields, where the only odd prime with a proven average was 3."
- Orientation para 1: "ordered by discriminant" → "ordered by absolute discriminant".
- Equation legend, second term: now "size of the 5-torsion of the class group of Q(√−D), identity included".
- Orientation para 3: "Part I's equivalent count can be checked by hand." → "Part I restates the theorem as a count of subgroups."
- Table caption: "with the best results before and on 3 December 2026" → "with earlier results and the 3 December 2026 claims".
- Verification para: "Every check reported so far was made by the authors' own teams." → "The only checks the documents report are the authors' own."
- Verification para: cut the AI Daily Digest sentence and its citation, and removed source s12.
- Closing sentence: "no outside check of either is public" → "as of 5 December the formal proof of neither is public".
- s4 href: hdl.handle.net/1887/2137 → scholarlypublications.universiteitleiden.nl/handle/1887/2137.
- s9 href: Springer DOI → author-hosted preprint (math.uni-paderborn.de …/ranks.pdf), matching its "preprint p. 2" locators.
- s5 data-nb-kind: primary → secondary.
- Reran `nb stamp`: words=1156, reading_minutes=5, sources=11. Proof: BLOCK 0, WARN 0, PUBLISHABLE.

## Decision
approve. The argument holds against the primaries, and every break was a label, a scope or a source that I could fix from the record.
