# Evidence record: feature/cohen-lenstra-5-torsion (researcher 01)

The documents support the commission's core: on 3 December 2026 (UTC) Carlo Pagano committed two preprints to `google-deepmind/superhuman/cohen_lenstra`. The 191-page Part I states as Theorem 1.1 that the average of #Cl(K)[5] over imaginary quadratic fields, ordered by |discriminant|, equals 2. That is the Cohen–Lenstra value. The 70-page Part II proves only an upper bound: the second moment of #Cl(K)[3] is O(1) on average, with no asymptotic. Cohen and Lenstra's 1984 paper names "p = 5 and α = 1" as one of the two next cases they hoped the Davenport–Heilbronn method would reach (§10 H, p. 61). Those are the two cases these preprints address, and the second only partly. Verification is thin. Neither paper is on arXiv or peer reviewed. The Lean 4 formalization is claimed in the README and in both papers, but the code is not in the repository as of 5 December 2026 ("will be added here shortly"). The Cogentic paper (arXiv:2609.40324) describes no Lean component. I found no named number theorist's public assessment, and no DeepMind blog post or social post by Pagano or Thang Luong. Three corrections to the commission's framing. (1) The word "semi-autonomously" appears in the papers' title-page footnote, not in the README. (2) The papers classify the work as type [A], "Essentially Autonomous", in Aletheia's taxonomy, while the README says Cogentic was "steered by Pagano". (3) "Bhargava's 2-torsion" result concerns cubic fields, not imaginary quadratic fields. For imaginary quadratic fields, the proven averages before this were n = 2 (elementary), 3, 4, powers of 2, and (December 2025) 6. Among odd primes, only 3 had been proven.

## Sources

### P1. DeepMind repository README
```text
URL:         https://github.com/google-deepmind/superhuman/tree/main/cohen_lenstra
             (README: https://github.com/google-deepmind/superhuman/blob/main/cohen_lenstra/README.md)
Kind:        primary — authored by the claimant (Google DeepMind / Pagano); owns the claim and the collaboration account.
Establishes: what DeepMind claims, who built the harness, Lean status as of posting.
Paraphrase:  Results "obtained by Google DeepMind's Superhuman Reasoning team in collaboration with the
             Cogentic team." (a) proof that the average size of the 5-torsion subgroup in class groups of
             imaginary quadratic fields equals 2, as predicted by Cohen–Lenstra; (b) proof that the second
             moment of 3-torsion in class groups of quadratic fields is bounded, so 3 divides the class
             number of a positive proportion of both real and imaginary quadratic fields. Lean 4
             formalizations of the main theorems of both papers, "verified with no custom axioms beyond
             Lean 4's standard axioms", were "obtained entirely by the Cogentic harness"; "The Lean 4 code
             will be added here shortly." Licence: Apache 2.0 for software, CC-BY 4.0 for other materials;
             "This is not an official Google product."
Locators:    README sections "Human–AI Collaboration", "Lean 4 Formalization", "License and disclaimer".
Quote:       "These papers were obtained by the Cogentic harness (arXiv:2609.40324) in collaboration with
             Carlo Pagano (Google DeepMind and Concordia University). Both the initial breakthrough and the
             subsequent advances were achieved by Cogentic, steered by Pagano, who (also with the help of
             Aletheia 2, a sequel to arXiv:2602.10177) found a flexible generalization of Cogentic's concepts
             to guide it to these results. All work used an internal version of Gemini 4 and was carried
             out as part of the Discovery Strike effort, led by Thang Luong."
Quote:       "The Cogentic harness was built by Yang Cai, Vineet Gupta, Yanchen Jiang, Christopher Liaw,
             Aranyak Mehta, Grigoris Velegkas, and Di Wang (Google Research and Google DeepMind; Yang Cai is
             also affiliated with Yale University)."
Note:        The README does NOT contain the word "semi-autonomously" (it is in the PDFs, P2/P3 p. 1).
             Repository history (git clone, 5 Dec 2026): one commit touches cohen_lenstra/ —
             cec5818b73529a492d37c2cdc09e45d21dd368a0, author Carlo Pagano, 2026-12-03T02:31:38Z,
             "Add Cohen-Lenstra heuristics papers and README." HEAD = that commit; directory holds only
             README.md, average_5_torsion.pdf, second_moment_3_torsion.pdf. No Lean files. 02:31 UTC is
             the evening of 2 December in the Americas, which is why some coverage says "December 2".
             Downloaded files' git blob hashes match the commit's tree.
```

### P2. Part I: "The average 5-torsion in class groups of imaginary quadratic fields"
```text
URL:         https://github.com/google-deepmind/superhuman/blob/main/cohen_lenstra/average_5_torsion.pdf
Kind:        primary — the claimant's own paper; owns the theorem statement and the collaboration account.
Establishes: exact theorem, normalisation, method outline, collaboration narrative, Lean and arXiv status.
Paraphrase:  Sole listed author Carlo Pagano (1 Google DeepMind, 2 Concordia University), dated
             December 3, 2026, 191 pages (PDF created 2026-12-03 01:11 UTC). Abstract: the average size of
             the 5-torsion subgroup of the class group of an imaginary quadratic field equals 2 as
             predicted by Cohen and Lenstra.
             Normalisation: F⁻(X) = negative fundamental discriminants −D with 0 < D ≤ X; average of
             #Cl(K_{−D})[5] (the full 5-torsion subgroup, identity included), ordered by D; limit = 2.
             Equivalent form (1.1): N5(X) = #{(−D, G): G ≤ Cl, #G = 5} = (3/(4π²))X + o(X), using
             #F⁻(X) = (3/π²)X + O(X^{1/2}). So #Cl[5] − 1 averages 1 (four non-identity elements per
             order-5 subgroup). Imaginary fields only; no real-quadratic 5-torsion result.
             Corollary 1.2: number of D5 quintic fields (imaginary quadratic subfield, unramified over it)
             with Disc ≤ Y is (3/(4π²))Y^{1/2} + o(Y^{1/2}).
             Literature (p. 3): for ℓ = 3 the prediction is Davenport–Heilbronn's theorem; "Even the
             boundedness of the average size of Cl(K)[ℓ] over imaginary quadratic fields K has remained
             open for ℓ ≥ 5"; best prior bound for ℓ = 5 was X^{5/4+ε} (Soundararajan); function-field
             analogues (Ellenberg–Venkatesh–Westerland; Landesman–Levy) in a large-q limit; "No known
             analogue of such results exists over Q so far."
             Method (pp. 4–6): parametrize order-5 classes via an index-5 relation lattice in Z² (c and c²),
             giving a 7-dimensional variety V in 12-dimensional affine space = fibre product of two spaces
             of Bhargava cubes ("two relations of degree 3"); main term from real and p-adic densities;
             error terms split into four regions handled by incomplete Eisenstein series, elementary
             counting plus an a-priori linear bound, exponential sums, and (bulk) iterated Poisson
             summation + measure rigidity from homogeneous dynamics (Lindenstrauss, Ratner,
             Margulis–Tomanov).
             §4.5 "Why the answer is 2": 2 = 1 + 1, the identity plus an expected one non-trivial class
             of order 5 per discriminant; Remark 4.18 says the same heuristic computation gives one
             non-trivial class of order ℓ "for every odd prime ℓ".
             Theorem 1.3 (announced for Part II): (a) lim sup of average (#Cl[3])² < ∞; (b) 3 divides the
             class number of a positive proportion of imaginary quadratic fields; (c) Σ #Cl(K_{−D})[7] =
             O(X^{6379/5000}) (= X^{1.2758}). Also "a novel proof of Davenport–Heilbronn".
Locators:    p. 1 (title, abstract, footnote *); p. 3 (§1 intro); p. 4 (Thm 1.1, (1.1), Cor 1.2,
             §1.1); pp. 5–6 (§1.2); p. 6 (§1.4, Thm 1.3); p. 7 (§1.5, Acknowledgements); p. 41 (§4.5,
             Remark 4.18); pp. 57–58 (§6.7 proof of Thm 1.1). Main text pp. 3–58; appendices A–E pp.
             58–187 (Appendix C exponential sums pp. 69–140; Appendix E ergodic theory pp. 143–187);
             references pp. 188–191.
Quote:       (p. 1 footnote) "The results were obtained semi-autonomously and formalized using an
             internal version of Gemini 4 and the Cogentic harness [10] ... To analyze intermediate
             progress and expand the scope of the results, the author also utilized the Aletheia2
             harness—a sequel to [25] internally developed by Google DeepMind's Superhuman Reasoning
             team."
Quote:       (p. 3) "In fact, proving Cohen–Lenstra for any prime ℓ ≥ 5 has increasingly obtained the
             reputation, among experts, of an intractable problem. In this paper we break through this
             barrier and prove the Cohen–Lenstra prediction for ℓ = 5."
Quote:       (p. 6, §1.4) "The main theorem of this paper has been end-to-end formalized in Lean by
             Cogentic team. The author will improve the exposition in the coming weeks, before uploading
             this draft to the arXiv."
Quote:       (p. 7, §1.5, verbatim including typos "breakthorugh", "Alethiea2") "This is a result of type
             [A], according to the taxonomy given in [25]. The first breakthrough was obtained by the
             Cogentic harness [10], that showed that the average 5-torsion is at most O(log(X)^C). On a
             second iteration Cogentic was able to obtain O(1). At that point we pushed for an
             asymptotic. The agents made a second breakthorugh showing that the average 5-torsion is
             strictly bigger than 1. It took them considerable effort to close the gap and get an
             asymptotic, with a third breakthrough where they finished it off using ergodic theory. At
             that point the author had understood enough of the proof to be able to reformulate the
             agent's strategy as parametrizing ℓ-torsion elements using index ℓ sublattices of Z^N, for an
             auxiliary N. We asked agents to reprove Davenport–Heilbronn [17] and to explore further
             averages with this general approach. Sent in this direction the Cogentic harness reproved
             Davenport–Heilbronn, established that the second moment of the 3-torsion is bounded. The
             bound on the 7-torsion was obtained by Alethiea2. During part of the digestion of Cogentic's
             output that was used to extend our result further, and also in the rewriting process, the
             author has also used Aletheia2, a new version of the harness described in [25]. All of this
             work was done using an internal version of Gemini 4. After getting the final manuscript, we
             used the Cogentic Lean harness to formalize the result in Lean 4."
Quote:       (p. 7, Acknowledgements) "I am very grateful to the Cogentic team for kindly taking care of
             the Lean formalization of the project ... We warmly thank Peter Koymans for insightful
             conversations."
```

### P3. Part II: "The second moment of the 3-torsion in class groups of quadratic fields is bounded"
```text
URL:         https://github.com/google-deepmind/superhuman/blob/main/cohen_lenstra/second_moment_3_torsion.pdf
Kind:        primary — claimant's own companion paper.
Establishes: exact companion theorem; the predicted second-moment values; that Part II is an upper
             bound, not the Cohen–Lenstra value.
Paraphrase:  Sole author Carlo Pagano (Google DeepMind; Concordia), December 3, 2026, 70 pages.
             Theorem 1.1: Σ_{−D∈F⁻(X)} (#Cl(K_{−D})[3])² ≪ X, absolute constant. Corollary 1.2: the same
             for real quadratic fields, via Scholz reflection. Corollary 1.3: liminf of the proportion of
             imaginary (and of real) quadratic fields with 3 | class number is > 0 (Cauchy–Schwarz with
             Davenport–Heilbronn). States the heuristics predict the average of (#Cl[3])² is 6 (imaginary)
             and 22/9 (real), and that "Even the finiteness of the upper limit of this second moment has
             remained open." Prior bounds: Ellenberg–Venkatesh pointwise bound gives O(X^{4/3+ε});
             Chan–Koymans slightly below 4/3. §1.4: an asymptotic "presents substantial difficulties";
             Shiu's sieve "cannot produce a sharp leading constant". Repeats the 7-torsion bound "due to
             Aletheia2" and that the author "will be working on improving that bound until everything
             lands on the arXiv."
Locators:    p. 1 (abstract, footnote); p. 2 (§1, (1.1), predictions 6 and 22/9, Thm 1.1); p. 3 (Cors
             1.2–1.3, §1.1); pp. 5–6 (§1.4); p. 6 (§1.5 Human–AI collaboration, Acknowledgements).
Quote:       (p. 6, §1.5) "This is a result of type [A], according to the taxonomy given in [13]. As
             recounted in Part I [20], after the Cogentic harness [3] achieved the asymptotic formula for
             the average 5-torsion and the author reformulated the strategy as parametrizing ℓ-torsion
             via sublattices of Z^N, we directed the agents to explore further averages with this general
             approach. Sent in this direction, the Cogentic harness established that the second moment of
             the 3-torsion is bounded, yielding the core argument developed here. ... After getting the
             final manuscript, we used the Cogentic Lean harness to formalize the result in Lean 4."
```

### P4. Cohen & Lenstra, "Heuristics on class groups of number fields" (1984)
```text
URL:         https://hdl.handle.net/1887/2137 (Leiden University repository scan; published in Number
             Theory, Noordwijkerhout 1983, Lecture Notes in Math. 1068, Springer 1984, pp. 33–62,
             doi:10.1007/BFb0099440)
Kind:        primary — the authors' own statement of the heuristics and predictions.
Establishes: the predicted averages by prime; which cases were theorems in 1984; the authors' own
             naming of p = 5 as a next case.
Paraphrase:  Heuristic principle: weight isomorphism classes of groups G by 1/#Aut G (Fundamental
             Assumptions 8.1, p. 55): imaginary quadratic = "0-average", real quadratic = "1-average";
             fields ordered by |discriminant|. Consequences (§9, pp. 57–58), p an odd prime, r_p the
             p-rank of the odd part of the class group (so p^{r_p} = #Cl[p]):
             imaginary: (C 2) Prob(p | h): f(3) ≈ 43.987%, f(5) ≈ 23.967%, f(7) ≈ 16.320%;
             (C 4) average number of elements of exact order n (n odd) is 1;
             (C 6) average of p^{r_p} is 2, average of p^{2r_p} is p + 3.
             real: (C 8) average number of elements of exact order n is 1/n; (C 10) average of p^{r_p}
             is 1 + p^{−1}, average of p^{2r_p} is 2 + p^{−1} + p^{−2}.
             (C 6) and (C 10) with α = 1, p = 3 are Davenport–Heilbronn theorems (§9 and §10 B).
Locators:    printed pp. 33–34 (§1 motivations), 55 (Fundamental Assumptions 8.1), 57–58 (§9,
             C1–C10), 60–61 (§10 B, H). Scan OCR is noisy; values checked against P5 and P6.
Quote:       (§1, p. 33) "The motivation for this work came from the desire to understand heuristically
             (since proofs seem out of reach at present) a number of experimental observations about class
             groups of number fields"
Quote:       (§10 H, p. 61) "It would in fact be very interesting to know if the Heilbronn-Davenport
             results can be extended to proving C 6 or C 10 with p = 3 and α = 2 or with p = 5 and α = 1."
             [α = 1, p = 5 is Part I's theorem (imaginary case only); α = 2, p = 3 is the second moment,
             for which Part II gives only boundedness.]
```

### P5. Fouvry & Klüners, "On the 4-rank of class groups of quadratic number fields"
```text
URL:         https://doi.org/10.1007/s00222-006-0021-2 (Invent. Math. 167 (2007), no. 3, 455–513; online
             28 Nov 2006). Read from the author-hosted preprint:
             https://math.uni-paderborn.de/fileadmin/mathematik/AG-Computeralgebra/Publications-klueners/ranks.pdf
Kind:        primary for its own theorem; independent expert statement of the 2006 state of the art.
Establishes: 4-rank result (Gerth's p = 2 extension, all moments); that in 2006 the odd-p first moment
             was proven only for p = 3.
Paraphrase:  States Cohen–Lenstra's (C6)/(C10) as Conj±(p, α), extended to p = 2 by Gerth via Cl².
             Conj±(p,1) for odd p is the average 1 + p^{−1} (real) and 2 (imaginary). Theorem 1:
             Conj+(2, α) and Conj−(2, α) hold for every α ≥ 0, i.e. all moments of 2^{rk4}; in particular
             the average of 2^{rk4} is 3/2 (real) and 2 (imaginary). Genus theory makes the 2-rank itself
             grow (Σ 2^{rk2} ~ cX log X), which is why Cohen–Lenstra restrict to odd p.
Locators:    preprint p. 1 (abstract), p. 2 (Conjecture 1 and the "only proven for p = 3" sentence),
             p. 3 (Theorem 1).
Quote:       (p. 2) "This result is only proven for p = 3 as a consequence of the Davenport–Heilbronn
             theorem [3]."
```

### P6. Bhargava, Shankar, Tsimerman, "On the Davenport–Heilbronn theorems and second order terms"
```text
URL:         https://arxiv.org/abs/1005.0672 (v3, 20 Jun 2012)
Kind:        primary for the second-order terms; used here as the authoritative modern statement of the
             1971 Davenport–Heilbronn theorem (original gated, see Limits).
Establishes: exact Davenport–Heilbronn 3-torsion statement, real and imaginary.
Paraphrase:  Theorem 2 (Davenport–Heilbronn): Σ_{0<D<X} #Cl3(D) = (4/3)Σ_{0<D<X} 1 + o(X);
             Σ_{−X<D<0} #Cl3(D) = 2·Σ_{−X<D<0} 1 + o(X). Theorem 4 adds second main terms of order X^{5/6}.
             Numerical computations up to 10^7 "agree quite poorly", attributed to slow convergence.
Locators:    p. 1 (§1, Theorems 1–2); p. 2 (Theorem 4).
```

### P7. Bhargava, "The density of discriminants of quartic rings and fields"
```text
URL:         https://annals.math.princeton.edu/2005/162-2/p10 (Ann. of Math. 162 (2005), 1031–1063)
Kind:        primary — Bhargava's own theorem.
Establishes: Bhargava's 2-torsion average concerns CUBIC fields (Cohen–Martinet), not quadratic fields.
Paraphrase:  Theorem 5: average size of the 2-part (exponent-2) of the class group of cubic fields is
             5/4 (totally real) and 3/2 (complex), confirming the original Cohen–Martinet prediction
             despite poor agreement with computations (≈1.09 and ≈1.30 in tables).
Locators:    printed p. 1033 (Theorem 5 and discussion, footnote *).
```

### P8. Koymans, Lemke Oliver, Sofos, Thorne, "Asymptotics for 6-torsion and D6-extensions"
```text
URL:         https://arxiv.org/abs/2512.21920 (v1, 26 Dec 2025)
Kind:        primary for its own theorem; independent experts' summary of the record as of Dec 2025.
Establishes: the full list of proven asymptotics for #Cl[n] over imaginary quadratic fields before Part I.
Paraphrase:  Theorem 1.1: Σ_{−X<D<0} h6(D) = (3/π²)X(log X)∏_p(1 + 1/(p+1))(1 − 1/p) + O(X(log log X)^{7/2}),
             an asymptotic of order X log X, "the first instance" of Cohen–Lenstra–Gerth with n having
             more than one prime factor. Lists prior proven cases.
             Note: Part I (P2) does not cite this paper; it cites only Chan–Koymans–Pagano–Sofos on
             6-torsion.
Locators:    p. 1 (abstract, Thm 1.1), p. 2 (list of known cases).
Quote:       (p. 2) "To date, asymptotics for hn have only been proved for n = 2 (elementary; see §3.2),
             n = 3 (Davenport–Heilbronn [24]); n = 4 (Fouvry–Klüners [28]); and n an arbitrary power of 2
             (Smith [52, 53])."
             [Their refs: Smith, "The distribution of ℓ^∞-Selmer groups in degree ℓ twist families I/II",
             J. Amer. Math. Soc. 39 (2026) 1–72 and 453–514; arXiv:2207.05674 (12 Jul 2022).]
```

### P9. Heath-Brown & Pierce, "Averages and moments associated to class numbers of imaginary quadratic fields"
```text
URL:         https://arxiv.org/abs/1409.3177 (v2, 1 Jul 2017; Compositio Math. 153 (2017) 2287–2309)
Kind:        primary for its own bounds; independent statement of prior 5-torsion bounds.
Establishes: the pre-2026 upper bound for 5-torsion and the trivial bound for ℓ ≥ 7.
Paraphrase:  For ℓ = 5 the best known average bound is Σ_{0<d<X} h5(−d) ≪ X^{5/4+ε} (Soundararajan 2000,
             also Hough 2010); for ℓ ≥ 7 nothing better than trivial X^{3/2+ε} was known; their Theorem
             1.1 gives X^{3/2 − 3/(2ℓ+2)+ε} for ℓ ≥ 5 (for ℓ = 7: X^{1.3125+ε}; Part I's claimed 7-torsion
             bound X^{1.2758} would improve this). Second-moment bounds for ℓ = 3: X^{4/3+ε}.
Locators:    pp. 1–2 (§1, eqs. 1.3–1.8, Theorem 1.1).
Quote:       (abstract) "nontrivial upper bounds for averages of hℓ(−d) have previously been known only for
             ℓ = 3, 5."
```

### P10. Pierce, Turnage-Butterbaugh, Wood, "On a conjecture for ℓ-torsion in class groups of number fields: from the perspective of moments"
```text
URL:         https://arxiv.org/abs/1902.02008 (v3, 8 May 2021)
Kind:        secondary for the record (survey section by named experts); independent of DeepMind.
Establishes: Cohen–Lenstra moment form and expert list of proven cases (as of 2021).
Paraphrase:  For imaginary quadratic fields Cohen–Lenstra imply Σ|Cl_K[ℓ]|^k ~ c⁻_{ℓ,k}·#F, where
             c⁻_{ℓ,k} = number of subspaces of (Z/ℓZ)^k. Known asymptotic cases: Davenport–Heilbronn
             (ℓ = 3, k = 1, constants 2 and 4/3); Bhargava (cubic fields, 2-torsion, k = 1); Fouvry–Klüners
             (4-torsion analogue, all k); Smith (2^k-class groups); Koymans–Pagano (ℓ^k class groups of
             degree-ℓ cyclic fields).
Locators:    §3, pdf pp. 8–9 (eq. 3.1 and following paragraph).
```

### P11. Feng et al., "Towards Autonomous Mathematics Research" (Aletheia)
```text
URL:         https://arxiv.org/abs/2602.10177 (submitted 10 Feb 2026; v. 6 Mar 2026)
Kind:        primary for the taxonomy Part I/II invoke ("type [A]"); authored by DeepMind (Pagano,
             Hassabis, Luong among 28 authors), so not independent.
Establishes: what "type [A]" means.
Paraphrase:  Proposes "Autonomous Mathematics Research Levels". Autonomy axis (Table 8): H = Primarily
             Human; C = Human-AI Collaboration ("both parties contribute in an essential way"); A =
             Essentially Autonomous. Separate significance axis (Table 9, levels 0–4); "the Level of
             Mathematical Significance can only be evaluated by mathematicians, who are moreover experts
             on the particular domain". Parts I/II state only the autonomy level, no significance level.
Locators:    §6.1, Table 8 (printed p. 16); Table 9 and discussion (p. 17); Table 1 (p. 2).
Quote:       (Table 8, level A) "The core mathematical content is fully AI-generated without any
             essential human intervention. (Human authors are still ultimately responsible for the final
             paper content.)"
```

### P12. Cai et al., "Cogentic: Multi-Agent Orchestration for Automated Proof Discovery"
```text
URL:         https://arxiv.org/abs/2609.40324 (submitted 30 Sep 2026)
Kind:        primary for the harness design; DeepMind/Google Research authors, not independent.
Establishes: how the harness that produced the proof works; that its published description has no Lean
             stage.
Paraphrase:  Orchestrator allocates parallel provers across directions; adversarial verifiers check each
             draft alone and all drafts together; record of attempts and a "verified ledger" of lemmas
             carry over between rounds; an advisor tunes instructions; literature reviewers supply
             background. After a draft clears: comparator → formal writer → paper verifier → verified
             manuscript. Prior results (online learning, auctions, mechanism design; base model Gemini
             3.1 Pro or early Gemini 4 Argon) "independently verified by domain experts". Lean is
             mentioned only as a possible future route (§ on throughput, p. 10). Project page
             sites.google.com/view/cogentic (last updated 30 Sep 2026) lists five results, none the
             Cohen–Lenstra work.
Locators:    abstract; §1 p. 1; §2 pp. 2–3; Figure 1 p. 3; §2.5 and §3 p. 4 ("Each run operated from the
             problem statement without human mathematical intervention"); p. 10 (Lean remark).
Quote:       (p. 10) "One possibility is to formalize in a proof assistant such as Lean (Moura and Ullrich,
             2021), so that correctness is settled mechanically. However, human understanding of the
             solution might lag behind."
```

### P13. Concordia University faculty page, Carlo Pagano
```text
URL:         https://www.concordia.ca/artsci/math-stats/faculty.html?fpid=carlo-pagano
Kind:        primary for title/affiliation (employer's own page).
Establishes: exact title.
Paraphrase:  "Assistant Professor, Mathematics and Statistics"; research: "Number theory: arithmetic
             statistics, arithmetic dynamics, rational points and sphere packings". Page does not mention
             Google DeepMind (the papers list both affiliations). His arXiv record includes prior
             arithmetic-statistics work (e.g. Koymans–Pagano on ℓ^∞ class groups; Chan–Koymans–Pagano–
             Sofos on 6-torsion, arXiv:2403.13359), i.e. he works in this exact area.
Locators:    page header.
```

### S1. AI Daily Digest, issue #233 (2026-12-04)
```text
URL:         https://github.com/diclogic/ai-daily-digest/issues/233
Kind:        secondary — third-party aggregator, no stake.
Establishes: only that, as of 4 Dec, a reader of the repo found no outside verification and no posts
             by Hassabis or Luong; it repeats README content.
Paraphrase:  "Neither preprint is on arXiv"; "No named mathematician on record about this specific
             claim"; neither Hassabis nor Thang Luong appears to have posted about it.
Locators:    item on Cohen–Lenstra preprints.
```

### S2. Crypto Briefing, "Google DeepMind claims proof of Cohen-Lenstra 5-torsion conjecture using Gemini 4 models"
```text
URL:         https://cryptobriefing.com/google-deepmind-cohen-lenstra-conjecture-gemini-4/
Kind:        secondary — trade press; byline Diego Almada Lopez, 3 Dec 2026 03:29 EST.
Establishes: nothing firsthand; quotes no named person. Gives posting date as "December 2, 2026"
             (consistent with US time of the 02:31 UTC commit). Says Lean code unpublished as of 3 Dec.
```

## Contradictions

- **"Semi-autonomously" vs "type [A]" vs "steered by Pagano".** Both PDFs' title-page footnote: "obtained semi-autonomously" (P2/P3 p. 1). Both §1.5: "a result of type [A]", which Aletheia defines as "Essentially Autonomous ... fully AI-generated without any essential human intervention" (P11 Table 8). README: Cogentic achieved the breakthroughs, "steered by Pagano, who ... found a flexible generalization of Cogentic's concepts to guide it" (P1). §1.5's narrative has humans choosing targets ("At that point we pushed for an asymptotic"; "We asked agents to reprove Davenport–Heilbronn"), and Pagano reformulating the strategy after the asymptotic was reached. These are the claimants' own words and can all hold at once: Aletheia's level A allows humans to pose questions. But they use different labels, and the writer should quote rather than pick one.
- **Commission vs README on "semi-autonomously".** The commission attributes the word to "the repository". It is in the PDFs (which are in the repository), not in the README text.
- **Lean: claimed, not shown.** README: formalizations of "the main theorems of both papers" were "obtained entirely by the Cogentic harness", with code "will be added here shortly". Part I §1.4: "end-to-end formalized in Lean by Cogentic team". §1.5 and Acknowledgements: done "after getting the final manuscript" by "the Cogentic Lean harness" or the Cogentic team. The Cogentic paper (P12) describes no Lean component and treats Lean as a future possibility. As of 5 Dec 2026 the repository HEAD (cec5818) contains no Lean files. Nobody outside can check what was formalized: whether the Lean statement matches Theorem 1.1, or which libraries and axioms were used.
- **Commission's "Bhargava's work on 2-torsion".** Bhargava 2005 Theorem 5 is about cubic fields (5/4, 3/2), not imaginary quadratic fields (P7). For imaginary quadratic fields, 2-torsion is governed by genus theory and its average grows like log X (P5 p. 2), so Cohen–Lenstra exclude p = 2.
- **Commission's "only proven average ... was 3-torsion".** True for odd primes (P5 p. 2, P8 p. 2, P9). False for all n. Before Part I, proven imaginary-quadratic averages of #Cl[n] were n = 2 (elementary), 3 (Davenport–Heilbronn 1971), 4 (Fouvry–Klüners 2006/07), every power of 2 (Smith, arXiv 2022 / JAMS 2026) and 6 (Koymans–Lemke Oliver–Sofos–Thorne, arXiv Dec 2025, composite) (P8 p. 2). Part I's literature review cites none of Fouvry–Klüners, Smith or KLOST 2025.
- **Posting date.** Commit 2026-12-03T02:31:38Z; PDFs dated December 3, 2026. Some coverage (S2) says 2 December, which is correct in US time zones. Use "3 December (UTC)" or the papers' date.
- **Part II vs the prediction.** Cohen–Lenstra predict that the second moment of #Cl[3] is 6 (imaginary) and 22/9 (real) (P4 C6/C10; P3 p. 2). Part II proves only that it is bounded (≪ X in sum), and §1.4 says its methods "cannot produce a sharp leading constant". The README's phrasing ("is bounded") is accurate. Any shorthand such as "proved the second moment" overstates it.
- **Scope of "Cohen–Lenstra proved".** Part I proves the first moment for ℓ = 5, imaginary fields only. It does not prove the distribution, the real-quadratic value 6/5, higher moments, or any ℓ ≥ 7 (only an upper bound for ℓ = 7). Cohen–Lenstra–Martinet in general has been partly disproved and corrected for other families (Bartel–Lenstra, arXiv:1803.06903), but that concerns other number fields, not odd p over quadratic fields, and does not touch this result.
- **No contradicting claim found.** I found no prior claim of an asymptotic for average 5-torsion over Q, no correction or retraction, and no public dispute as of 5 Dec 2026. Shankar–Tsimerman (arXiv:2112.12949) give only conditional pointwise bounds for 5-torsion.

## Numbers

```text
Figure: average of #Cl(K)[5] over imaginary quadratic fields = 2 (limit)
Owner:  P2 Theorem 1.1, p. 4 (claimed); prediction P4 (C 6), p. 58
Scope:  negative fundamental discriminants −D, 0 < D ≤ X, X → ∞

Figure: N5(X) = (3/(4π²))X + o(X) order-5 subgroups; #F⁻(X) = (3/π²)X + O(X^{1/2})
Owner:  P2 (1.1), p. 4; §6.7 p. 58
Scope:  same family; so the average of #Cl[5] − 1 is 1

Figure: Cohen–Lenstra imaginary-quadratic first moment: average #Cl[p] = 2 for every odd p
Owner:  P4 (C 6) p. 58; restated P5 p. 2
Scope:  ordered by |disc|

Figure: Cohen–Lenstra real-quadratic first moment: average #Cl[p] = 1 + 1/p (p=3: 4/3; p=5: 6/5; p=7: 8/7)
Owner:  P4 (C 10) p. 58 (general formula; specific values computed from it)
Scope:  real quadratic, ordered by disc

Figure: second moment average of (#Cl[p])²: p + 3 imaginary (p=3: 6), 2 + 1/p + 1/p² real (p=3: 22/9)
Owner:  P4 (C 6)/(C 10) p. 58; P3 p. 2 states 6 and 22/9
Scope:  as above

Figure: Prob(p | h), imaginary: p=3 43.987%, p=5 23.967%, p=7 16.320%
Owner:  P4 (C 2) p. 57
Scope:  imaginary quadratic fields (odd part of class group)

Figure: Davenport–Heilbronn: average #Cl[3] = 2 (imaginary), 4/3 (real)
Owner:  Davenport & Heilbronn 1971 (Proc. R. Soc. Lond. A 322, 405–420); statement read in P6 Thm 2 p. 1
Scope:  quadratic fields by |disc|

Figure: Fouvry–Klüners: average of 2^{rk4} = 2 (imaginary), 3/2 (real); all moments
Owner:  P5 Theorem 1, pp. 2–3
Scope:  fundamental discriminants

Figure: Bhargava: average 2-part of class group of cubic fields = 5/4 (totally real), 3/2 (complex)
Owner:  P7 Theorem 5, p. 1033
Scope:  cubic fields by |disc| (not quadratic)

Figure: Σ h6(D) over −X<D<0 ~ (3/π²)X log X · ∏_p(1 + 1/(p+1))(1 − 1/p)  [grows like X log X]
Owner:  P8 Theorem 1.1, p. 1
Scope:  imaginary quadratic fundamental discriminants

Figure: prior best 5-torsion bound Σ #Cl[5] ≪ X^{5/4+ε}
Owner:  Soundararajan 2000 (J. LMS 61, 681–690), as stated in P9 (1.5) p. 2 and P2 p. 3
Scope:  imaginary quadratic, 0 < d < X

Figure: Part I §1.5 progression: Cogentic bound O((log X)^C) → O(1) → "strictly bigger than 1" → asymptotic
Owner:  P2 §1.5 p. 7 (the claimant's own account; no dates given)
Scope:  average 5-torsion

Figure: announced 7-torsion bound Σ #Cl[7] = O(X^{6379/5000}) = O(X^{1.2758}); prior HBP bound X^{1.3125+ε}
Owner:  P2 Thm 1.3(c) p. 7 (attributed to Aletheia2); P9 Thm 1.1
Scope:  imaginary quadratic

Figure: page counts: Part I 191 pp (main text pp. 3–58; appendices pp. 58–187); Part II 70 pp
Owner:  P2, P3 (pdfinfo; contents pages)
Scope:  versions at commit cec5818

Figure: time from prediction to the 5-torsion claim: 1984 → 2026 (42 years); Davenport–Heilbronn 1971 predates CL
Owner:  P4; P2
Scope:  calendar
```

Timeline series, for a chart of proven averages in quadratic fields. Each entry gives the year of the first public version, with the journal year in brackets.
- 1971: n = 3, imaginary 2 and real 4/3 (Davenport–Heilbronn; Proc. R. Soc. A 322).
- 1984: Cohen–Lenstra heuristics published (LNM 1068). §10 B: the only cases then proven were Davenport–Heilbronn's. §10 H: they ask for p = 3, α = 2 and p = 5, α = 1.
- 2005: Bhargava, 2-torsion in cubic fields (Annals 162). This is a Cohen–Martinet case and does not concern quadratic fields.
- 2006/07: n = 4, 4-rank, all moments (Fouvry–Klüners, Invent. Math. 167).
- 2022 [JAMS 2026]: n = 2^k (Smith, arXiv:2207.05674).
- Dec 2025: n = 6, asymptotic (Koymans–Lemke Oliver–Sofos–Thorne, arXiv:2512.21920).
- 3 Dec 2026: n = 5, imaginary only, claimed (Pagano/Cogentic, GitHub preprint, unreviewed). The second moment of 3-torsion is claimed bounded, not proven equal to 6.

## Limits

- No reaction from a named number theorist found as of 5 Dec 2026. Searched: general web, HN (two link-only submissions, 0 comments), Mathstodon public search (no results; statuses search may need auth). X and Bluesky could not be searched from here. Coverage found (S1, S2, mlq.ai, wpnews, FourWeekMBA [403]) quotes nobody outside DeepMind.
- No DeepMind blog post and no post from Pagano, Thang Luong or Hassabis found. S1 reports none as of 4 Dec.
- The Lean claim cannot be checked: no code is published, and the "Cogentic Lean harness" is not described in any public document I found. What "end-to-end" covers is unknown: statement fidelity, Mathlib dependencies, whether the appendices' analytic inputs are fully formal.
- The Davenport–Heilbronn 1971 original is gated (royalsocietypublishing.org 403). Its statement comes from BST (P6), Cohen–Lenstra (P4) and Fouvry–Klüners (P5). Bibliographic data checked via Crossref.
- Soundararajan 2000 not opened. The X^{5/4+ε} bound is taken from Heath-Brown–Pierce (P9) and Part I.
- Smith's papers read at abstract level only. The power-of-2 case rests on KLOST's summary (P8) and PTW (P10).
- I did not establish whether Part II's "positive proportion with 3 | h" is new. Part II implies it. I found no independent statement either way.
- No information on journal submission or peer review. Part I says the arXiv upload follows "in the coming weeks" after improving the exposition.
- How the 191-page text was divided between Pagano and the AI systems is stated only in general terms (§1.5: "rewriting process", "digestion of Cogentic's output"). No dates, model-call counts or logs are published.
- No assessment of correctness made, per commission.

## Source assets

```text
Asset: Part I Theorem 1.1 display and (1.1) (p. 4, top half)
Shows: the exact statement and normalisation (average of #Cl[5] = 2; 3/(4π²) count)
Crop:  keep Theorem 1.1 through equation (1.1), including the sentence on four non-identity elements

Asset: Part I §1.5 "Human–AI collaboration" paragraph (p. 7)
Shows: the paper's own account of three "breakthroughs" by the harness and the author's role
Crop:  keep the whole §1.5 paragraph including the "type [A]" sentence and the closing Lean sentence

Asset: Part I table of contents (pp. 1–3)
Shows: that most of the 191 pages are appendices (exponential sums pp. 69–140, ergodic theory pp. 143–187)
Crop:  sections 1–6 and appendix headings with page numbers; omit the footnote or keep it whole

Asset: Cohen–Lenstra 1984 §9 (C 6) and (C 10) (printed p. 58) and §10 H final sentence (p. 61)
Shows: the 1984 predicted averages (2; p+3; 1+1/p) and the authors naming p = 5, α = 1 as a target
Crop:  scan is OCR-noisy but the image is legible; keep (C 6) through the Heilbronn–Davenport sentence;
       for §10 H keep the last sentence only

Asset: Cogentic Figure 1 (arXiv:2609.40324, p. 3)
Shows: one round of the harness: orchestrator, briefings, parallel provers, verification, ledger,
       then comparator → formal writer → paper verifier
Crop:  keep the figure and caption; note it has no Lean stage (writer may redraw rather than capture)

Asset: Aletheia Table 8 (arXiv:2602.10177, p. 16)
Shows: definitions of autonomy levels H / C / A that "type [A]" refers to
Crop:  the three-row table with caption

Asset: KLOST 2025 p. 2 opening paragraph (arXiv:2512.21920)
Shows: independent experts' list of proven cases (n = 2, 3, 4, 2^k; now 6)
Crop:  the "To date, asymptotics for hn have only been proved..." sentence block
```

P1 README: None found (text only). P5, P6, P7, P9: None found beyond equations already in Numbers.

## Discarded

```text
https://fourweekmba.com/ai-deepmind-paper-claims-proof-of-a-42-year-old-prediction/: 403; secondary coverage, nothing a primary lacks.
https://pasqualepillitteri.it/en/news/38816/gemini-4-cohen-lenstra-conjecture-proof: 403; secondary blog.
https://mlq.ai/news/google-deepmind-claims-cohen-lenstra-5-torsion-proof-with-gemini-4/: seen only via search snippets and HN; repeats README.
https://x.com/Mr_Salio/status/2128394239570509971: third-party hype post ("Breaking"), no stake, no added fact.
https://scholarlypublications.universiteitleiden.nl/handle/1887/3816: Cohen–Lenstra "Heuristics on class groups" (LNM 1052, 1984), shorter companion; the Noordwijkerhout paper (P4) is the one cited by Part I.
https://arxiv.org/abs/1803.06903 (Bartel–Lenstra): concerns Cohen–Lenstra–Martinet for other families; does not bear on odd p over quadratic fields.
https://arxiv.org/abs/2112.12949 (Shankar–Tsimerman): conditional pointwise bounds only; not a prior claim of the average.
https://arxiv.org/abs/2206.08351 (Pierce ICM 2022 survey): pointwise-bound context only (open question for ℓ ≥ 5, p. 4); superseded for this angle by P9/P10.
https://arxiv.org/abs/1702.04644 (Wood–Wood): nonabelian generalisation; not needed.
https://sites.google.com/view/cogentic: read; lists five earlier results, not this one (recorded under P12).
```
