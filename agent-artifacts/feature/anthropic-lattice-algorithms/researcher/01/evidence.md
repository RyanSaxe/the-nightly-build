# Evidence record: feature/anthropic-lattice-algorithms (researcher 01)

Run date 2026-12-01. Repository state read: `anthropics/formal-math` at commit `487d55985d80f85f6b749248c513ec43eae38336` (merge of PR #66 "lattice-papers", 2026-11-30 14:47 -0800), cloned shallow to `/home/user/anthropics/formal-math`. The four papers were read from the PDFs in `lattices/papers/` (text extracted with `pdftotext`; tables and theorem boxes also checked as page images).

## Summary

The repository exists and matches the commission's account. All four papers are Anthropic-authored ("Anthropic, November 2026"), the README credits the results to "an internal research Claude model", and the word "galactic" and the "not practical for the parameter sets of ML-KEM and ML-DSA" sentence are in paper 1's own abstract and Limitations. The CIRG statement is on `cirg.org`, dated 30 November 2026, and is quoted in full below. The commissioned angle (papers' stated complexities against FIPS 203/204 parameters and best-known attack costs) is **supported for paper 1 only**. Papers 2, 3 and 4 are reductions, not algorithms: they state approximation-factor losses between problems, and two of them say outright that "the reductions give no meaningful bounds for concrete parameters". There is no running-time-versus-deployed-parameters comparison to make for them; what they bear on is the security argument for unstructured LWE and Regev-style encryption. For paper 1, every constant in the exponent is left unspecified ("C"), so no printed number gives the true cost at n = 256; what the primaries do give is (a) the paper's own limitation statements with a few explicit magnitudes, (b) the formal Lean statements, which name n >= 2^29 or 2^30 as the threshold for ML-KEM/ML-DSA-like families, (c) CIRG's "even 2^1000 quantum operations would be far below its cost", and (d) a lower bound on the printed bound that I derived from the paper's own inequalities (marked as my arithmetic). Thin spots: Anthropic's own sentence on "lowered long-term confidence" was not found at a primary (see Limits); the best-attack baseline is from the 2021 round-3 Kyber and Dilithium specifications, not a post-standardization estimate; I did not rebuild the Lean project.

## Sources

### Anthropic repository and papers

```text
URL:         https://github.com/anthropics/formal-math
Kind:        primary. Anthropic's own repository index for the artifact the article examines.
Establishes: The repository exists, is Apache-2.0, and lists five Lean projects: zeta23, 3sum-apsp, eth, vp-vnp, lattices. The lattices row reads: "The main theorems of four papers on lattice problems and lattice-based cryptography, among them galactic quasi-polynomial quantum algorithms for integral and module lattices, stated for programs of a quantum word RAM (Claude, papers in the folder)". Lean pin: leanprover/lean4:v4.34.1.
Paraphrase:  "lattices/ is not submitted to Palomar for now. It has no formalization.yaml, and CI verifies it only in a manual run (workflow_dispatch, projects = lattices), at tool pins of its own". A push or PR touching lattices/ therefore verifies nothing automatically.
Locators:    Top-level README.md, table and the paragraph under it; section "CI".
Quote:       "CI verifies it only in a manual run (`workflow_dispatch`, projects = `lattices`)"
```

```text
URL:         https://github.com/anthropics/formal-math/blob/main/lattices/README.md
Kind:        primary. Anthropic's own description of what the formalization covers and does not.
Establishes: Authorship statement, theorem counts, what is trusted, what is not formalized, how to check.
Paraphrase:
  - Authorship: "The results were discovered by an internal research Claude model. The formalization was written by AI models." Also "Research artifact. Not maintained and not accepting contributions."
  - Table of papers with counts of main / further statements: paper 1: 81 / 104; paper 2: 24 / 35; paper 3: 19 / 35; paper 4: 8 / 16. Sums: 132 main statements and 190 further statements (I checked the sums).
  - "What is formalized" table: main theorems, 132 statements, stated in PaperDefs/, checked by Comparator; intermediate theorems, remarks and detailed forms, 190 statements, in PaperDetails/, Comparator; the machine (standard P, BPP, PSPACE, BQP; simulations, oracles, resources), 63 theorems in Challenge/Machine.lean, Comparator; the papers' lemmas and that explicit programs execute the printed algorithms, in proof/QLStatement/ and proof/QL/, checked by `lake build` only (not Comparator).
  - Assumptions: "They assume no conjecture and no published theorem: the cited results that the proofs use are formalized as well, with their proofs." Algorithms are programs of a quantum word RAM "defined in about 1,000 lines in CryptoDefs/", and time is the number of its steps. Axioms behind the compared theorems: propext, Classical.choice, Quot.sound. "Only Challenge/ contains sorry."
  - Not formalized or weaker than printed: running times count machine steps, "so some bounds differ from the printed ones by logarithmic factors"; "That a program executes a printed algorithm means that it records the printed values and makes the printed calls and random choices, in order"; where a paper cites a subroutine without giving it, "the programs use one of ours"; two remarks are not formalized (one heuristic, one with open questions); Remark 7.17 of paper 4 is conditional on an open question, as in the paper.
  - What a reader must trust: "the statements and the definitions that they use (CryptoDefs/, PaperDefs/, PaperDetails/, ConsistencyDefs/, Mathlib), Challenge/, the configuration files, and the checkers; for the last row of the table above, also the statements in proof/. That the statements say what the papers say is for the reader to judge; AI readers have compared them with the text."
  - Build cost: "a little over an hour on 12 cores, with 12 GB of memory and 21 GB of disk"; Comparator's three configurations "about 60, 40 and 5 minutes and up to 14 GB".
  - Practicality sentence: "The results are asymptotic, and the algorithms are not practical for the parameter sets of ML-KEM and ML-DSA."
Locators:    Sections "What is formalized", "Not formalized, or formalized weaker than printed", "How to check it".
Quote:       "The results are asymptotic, and the algorithms are not practical for the parameter sets of ML-KEM and ML-DSA." (exact wording is the evidence)
```

```text
URL:         https://github.com/anthropics/formal-math/blob/main/lattices/docs/departures.md
Kind:        primary (Anthropic's list of where the Lean statements differ from the papers).
Establishes: Departures that matter for the article.
Paraphrase:
  - All papers: time is machine steps (paper 1 counts bit operations and gates); PaperDefs state that "a program with the printed properties and bounds exists"; "Each statement has its own constants where the text shares one. 'Sufficiently large' has explicit values, some very large, in the explicit programs."
  - Paper 1: "The hypothesis (Sampler) of Part 2 is discharged, so it does not appear in the statements." P01/Cases.lean "has simplified forms with success probability 2/3 ... Its statements on square Module-LWE and on schemes like ML-KEM and ML-DSA make the abstract and Section 12.5 concrete, with thresholds (n >= 2^29 or 2^30 for the schemes) that the paper leaves unnamed."
  - Paper 3: in Theorem A and Corollary 5.2 the machine time carries a further polylogarithmic factor; in the quantum reductions the time is that of the program that writes the circuits, "a call counting as one step".
  - Paper 4: the time (n (ln n)^k)^O(1) of Theorem 1.2 is written as a power of n ceil(log2 n)^k.
  - "The machine": quantum programs with oracles, the oracle programs of paper 1 and expected time "are defined on the machine only" (not tied to Turing machines/circuits).
  - Not formalized: Remark 25.20 of paper 1 (open questions), Remark 6.4 of paper 4 (a heuristic), outlines of proofs and comparisons with the literature.
Locators:    sections "In all papers", "Paper 1", "Paper 3", "Paper 4", "The machine", "Not formalized".
```

```text
URL:         https://github.com/anthropics/formal-math/blob/main/lattices/PaperDefs/P01/Cases.lean
Kind:        primary (the Lean statements themselves).
Establishes: What the formal statements for ML-KEM-like and ML-DSA-like families say, at what degree n, and with what time form.
Paraphrase:
  - Theorem forms read "exists a program, exists a constant c : N" so the formal time bound is 2^(c * (log2 n)^2) with c existentially quantified. No numeric c is stated anywhere in the statement.
  - MLKEMLike.KeyRecoveryInFamiliesTheorem: one program, told the degree and the rank, finds the secret key for all coins of key generation but a fraction 2^(-n/2^17), in time 2^(O(log^2 n)), for all three parameter sets, all powers of two n >= 2^29 and all primes 13n <= q <= 2^n.
  - MLKEMLike.MessageRecoveryInFamiliesTheorem: n >= 2^30, fraction 2^(-n/2^19), same time form, for all uBits <= n compressing u no more than the standard does.
  - MLDSALike.KeyRecoveryInFamiliesTheorem: recovers s1; n >= 2^30; primes 32736n <= q <= 2^n; fraction 2^(-n/2^15). The file's own comments note the standards have 3329 = 13*256 + 1 and 8380417 = 32736*256 + 1.
  - ModuleLWETheorem (square matrices, any fixed rank): n large, q in [11*rank*noise^2*n, 2^n], time 2^(c * rank^8 * (log2 n)^2), all instances but a fraction 2^(-n/(240*rank)), success probability 2/3.
  - Standard parameter tables encoded in the file match FIPS 203 Table 2 and FIPS 204 Table 1 (checked): ML-KEM (rank, eta1, eta2, du, dv) = (2,3,2,10,4), (3,2,2,10,4), (4,2,2,11,5); ML-DSA (rows, columns, eta) = (4,4,2), (6,5,4), (8,7,2).
Locators:    "Schemes like ML-KEM and ML-DSA (Section 12.5)" near the end of the file (final ~50 lines); parameter tables earlier in the file.
```

```text
URL:         https://github.com/anthropics/formal-math/blob/main/.github/pins/lattices.env
Kind:        primary (CI configuration).
Establishes: lattices is MANUAL_ONLY=1 and SPLIT_JOBS=1; comment: "The check takes three to four hours, so pull requests and pushes do not run it." Tool pins: leanprover/comparator v4.34.0 (commit d03acab1...), nanoda_lib 0.4.32 (commit 0da9f98f...).
```

```text
URL:         https://github.com/anthropics/formal-math/actions/runs/46530557673  and  https://github.com/anthropics/formal-math/actions/runs/46534464019
Kind:        primary (GitHub Actions pages for Anthropic's repository), read through a summarizing fetch, so details are second-hand to me and should be reopened by the editor.
Establishes: Run 46530557673 (push of the merge commit, 10 s): the "detect changed projects" job's annotation says "lattices is verified by manual runs only (workflow_dispatch, projects = lattices)", so that run verified nothing. Run 46534464019 (manual `workflow_dispatch` by zygi-anthropic on main at commit 487d559, "Lean projects" run #49, 2 h 36 m 16 s) is shown as successful, with four verify jobs and artifacts named logs-lattices-build, logs-lattices-comparator-machine, logs-lattices-comparator-paper1, logs-lattices-comparator-papers2to4. The page showed a loading error and job logs were not viewable, so I did not see the "Your solution is okay!" lines.
```

```text
URL:         https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf
Kind:        primary (the paper that makes the claim). Title "Galactic quasi-polynomial quantum algorithms for integral and module lattices", author "Anthropic", November 2026, 283 pages. PDF page numbers equal printed page numbers.
Establishes: (see "Paper 1 in detail" below)
Locators:    Abstract p.1; Overview and Tables 1 and 2, pp.3-7; Limitations p.13; Section 1.1 p.14; Section 1.4 p.20; Section 8 pp.39-40; Theorem 9.1 and Remark 9.2 p.42; Section 9.6 pp.49-50; Section 9.8 pp.51-52; Section 12.5 pp.77-78 (Table 12.1).
```

```text
URL:         https://github.com/anthropics/formal-math/blob/main/lattices/papers/02-search-svp-to-sis-and-lwe.pdf
Kind:        primary. "Approximate search SVP reduces to SIS and SIVP and, quantumly, to LWE and GapSVP", Anthropic, November 2026, 114 pages.
Locators:    Abstract p.1; Overview pp.3-9, Table 2 p.7.
```

```text
URL:         https://github.com/anthropics/formal-math/blob/main/lattices/papers/03-converse-of-the-dual-attack.pdf
Kind:        primary. "A converse of the dual attack, and a quantum equivalence of SIVP and LWE at small noise rates", Anthropic, November 2026, 95 pages.
Locators:    Abstract p.1; Overview pp.3-5; Table 2 p.6.
```

```text
URL:         https://github.com/anthropics/formal-math/blob/main/lattices/papers/04-pke-from-gapsvp-classical.pdf
Kind:        primary. "Public-key encryption from GapSVP within O~(n), classically: an adaptive reduction to decision LWE in dimension kn with exponential modulus", Anthropic, November 2026, 49 pages.
Locators:    Abstract p.1; Section 1.1 pp.1-4 (Theorems 1.2, 1.3, Corollary 1.4, Table 1.1, Limitations).
```

### Paper 1 in detail

**Problem.** Quantum algorithms for several lattice problems in quasi-polynomial time. Abstract (p.1): the main tool "samples discrete Gaussians, at widths down to O(sqrt(m)), on the dual of any integral lattice of rank m"; with it the paper "find[s] an orthonormal basis of any rotation of Z^m, decompose[s] lattices into indecomposable orthogonal summands, and approximate[s] shortest vectors in ideals of cyclotomic fields within polynomial factors." "For module lattices of polylogarithmic rank over power-of-two cyclotomic rings, we approximate SVP, SIVP and CVP within a factor linear in the dimension. In this setting we also solve random instances of search Module-LWE with short secret and error, for suitable moduli of polynomial size, and for NTRU lattices modulo q with a key of norm below sqrt(q) we find the densest rank-one submodule, which contains the key."

**Stated main results and complexity (exact expressions).**

- Convention (p.4): steps are "bit operations, quantum gates and measurements" (Definition A.8). A bound is quasi-polynomial in m if it is at most 2^(log^O(1) m). beta is the input bit length. T(m, beta) = m^(4 log m + 4 log log 4m) * beta^(C_T), log = log base 2 (equation 1.1, p.4).
- Table 1 (p.6), number of steps: orthonormal basis of a lattice isometric to Z^m (search ZLIP): m^(4 log m) * beta^C (Theorem 31.1 / 1.1, Las Vegas, expected steps). Discrete Gaussian sampling at widths at least C*sqrt(m) on the dual of an integral lattice of rank m: m^(2 log m) * beta^C (Corollary 38.4 / 1.5). All indecomposable orthogonal summands: m^(4 log m) * beta^C. SVP and SIVP in ideals of number fields Galois over a totally real subfield, factor C n (|C| + ln 2n)^(1/2) rd_K: |C|^(log n) * n^(2 log n) * beta^C (Theorem 38.5(b) / 26.3(b)).
- Table 2 (p.7), module lattices of rank k over Z[x]/(x^n + 1), n a power of two: "The number of steps is at most 2^(C log^2 m_*) * beta^C, where m_* = ceil((2n)^(C k_*^2) * 2^(C k_*^4))". k_* = k for the canonical filtration and for Module-SIS (Theorem A, Corollary 9.9, Theorem D(a)); k_* = k + 1 for SVP, SIVP, CVP with approximation factors O(kn) (Theorem B(b)-(d)); k_* = d + m for search Module-LWE (Theorem 9.1); k_* = max{d + m + 1, 2J - 1} for Theorem C.
- Theorem 9.1 (p.42): search Module-LWE over R = Z[x]/(x^n + 1), rank d, m samples, k = d + m, prime q with q^(dm/k) >= 2 (10 (ln n + 2))^k and 3 sigma sqrt(kn) <= q^(m/k); uniform A; secret and error coefficients independent integers with E x^2 <= sigma^2 and |x| <= B sigma. Assuming (Sampler), the algorithm "terminates after at most 2^(C (k^2 log n + k^4)^2) beta^C steps in every execution, and returns 'failure' with probability at most 1/2. Except with probability at most 13 (3/2)^k ln(2q) exp(-n/(10 B^4)) over A, s and e, every output other than 'failure' is (s, e)." The failure bound is below 1 iff n > 10 B^4 ln(13 (3/2)^k ln(2q)) (Remark 9.2).
- Quasi-polynomial reading, paper's own (Section 9.6, p.49): "We have k^4 <= ln m_* <= C (k^2 ln 2n + k^4)"; for k <= ln^(1/2) 2n the bound in Theorem A(c) is exp(C log^2 2n) beta^C; "The bounds are quasi-polynomial in n if and only if k <= log^O(1) n."
- CIRG's one-line version (footnote 1 of its statement): asymptotic running time "n^(poly(k) log(n))" for module lattices of rank k over power-of-two cyclotomic rings of degree n, "n^O(log n) for fixed rank k", ignoring polynomial factors in input length.

**Regime where it beats the prior best (paper's own statements).**

- Prior best for finding short vectors in module lattices of rank k >= 2 over R, worst case: "the fastest known algorithms are, to our knowledge and up to polynomial speed-ups, those for lattices of rank kn over Z [LPMSW19, Section 1], such as BKZ, which for polynomial approximation factors takes time 2^(Theta~(kn))" (Section 9.8, p.51).
- Crossover with that baseline, paper's own (Section 9.6, p.49): "they exceed 2^(kn) for k > n^(1/7), where k^8 > kn." For n = 1 (no module structure, i.e. plain LWE and SIS) "the bounds therefore exceed 2^k for k >= 2; in particular, they give no sub-exponential bound for LWE and SIS."
- Prior classical bound for Module-LWE at fixed rank, as the paper reports it (Section 9.8, p.52): "a classical algorithm with expected running time 2^(O(n / log log n)) is given in [GHH26]" (and [You26, Theorem 7]). I read the abstract of [GHH26] (arXiv:2610.11254v1, submitted 8 Oct 2026, Gao, Han, Hu): short-secret recovery for Kyber/ML-KEM and Dilithium/ML-DSA families in expected time and space 2^((1/2+o(1)) n / ln ln n); the authors state their results "don't reduce the concrete security of the currently specified parameter sets". So the regime where paper 1 wins is: fixed or polylogarithmic rank, ring degree n growing without bound, with the exponent in n having to be compared constant-for-constant, which the paper cannot do because C is unspecified.
- Where the paper says the hypotheses fail at the standards (Section 9.6 pp.49-50 and Section 12.5 pp.77-78): Theorem 9.1 "does not apply to rounded samples, and for m = d and q close to the lower bound in Table 12.1 its condition 3 sigma sqrt(kn) <= q^(m/k) fails"; the families satisfy the hypotheses of Theorem C (a list as the output, rank up to max{k+1, 2J-1}) for all sufficiently large n; "For the rounded samples of the three parameter sets of ML-DSA the first term of the bound for the probability in Theorem C(a) and (c) exceeds 1 for all gamma_0 and eta that satisfy (Small ratio)"; "The Module-SIS parameters of ML-DSA are not treated." Table 12.1 (p.78): ML-KEM needs prime q >= 13n and sigma sqrt(kn) <= 0.86 q^(m/k); ML-DSA needs q >= 32736 n and sigma sqrt(kn) <= 0.95 q^(m/k); both need B0 sigma_s <= (q/n)^(1/2) in Theorem C(c).
- Why only growing n matters (paper's Limitations, p.13): the Module-LWE theorems "exclude the ratios sigma/q >= q^(-d/k) (kn)^(-1/2), in particular all ratios sigma/q >= n^(-1/2)". The "parameter families" extend ML-KEM and ML-DSA "to growing n, which are defined in Section 12.5 and are not part of the standards" (p.13); the standards fix n = 256 (Section 9.6).

**The paper's own words on practicality.**

```text
Quote (abstract, p.1):  "The algorithms are galactic: the bounds on their running times are asymptotic, and the algorithms are not practical for the parameter sets of ML-KEM and ML-DSA."
Quote (Limitations, p.13): "The algorithms are galactic, that is, asymptotically fast but too slow for inputs of realistic size; in particular, they are not practical for the parameter sets of cryptographic standards."
Quote (Limitations, p.13): "For rank m = 1024 and the bound 12 m for the norm of the given full-rank set in the dual lattice, one execution of the circuit of Theorem 5.2 in the decoder of Part 1 up to distance 1/2 prepares about 2^840 copies of the class state (Section 8); in the list decoder of Part 5 up to distance 1/2, for a form 2b with b integral, the circuit of Theorem 37.13 prepares about 2^551 copies (Section 31.5). The constants in the exponents of m_* are not made explicit; for module lattices of ring degree n >= 2 and rank k the Gaussian sampler is applied to lattices of rank greater than n^(52 k^2) (Remark 23.9)."
Quote (Section 9.6, p.49): "For ML-KEM-512, with n = 256 and d = m = 2, the canonical filtration of a module lattice of rank d + m + 1 = 5 is computed, and by Remark 23.9 some sampling instances have rank over Z greater than n^(52*5^2) = 2^10400."
```

Section 8 (pp.39-40), the only place paper 1 computes a crossover itself, for rotations of Z^m (not a deployed problem): for m = 1024 the parameters of Proposition 6.3 are r = 1025, lambda = 40, d = 25,600, kappa = 43, N about 2^841; one execution of the circuit prepares about N/2 = 2^840 copies of the class state, "while m^(4 log m + 4 log log 4m) is about 2^543; the remaining factor is absorbed into the factor beta^(C_T)". Known running times at m = 1024: heuristic classical 2^(0.146 m) about 2^150; quantum with quantum random access to classical memory 2^(0.1235 m) about 2^126. "The number of copies of the class state for a single execution is below 2^(0.146 m) only if m exceeds about 8800, and below 2^(0.1235 m) only if m exceeds about 10,900; for m = 9000 we have N about 2^1288 and 2^(0.146 m) = 2^1314." This compares one component of the cost (copies of one state in one execution), not total running time.

### Papers 2, 3, 4 in detail

**Paper 2 (reductions to SIS and LWE).**

- Problem: worst-case to average-case reductions of Ajtai (to SIS) and Regev (to LWE), extended "to Gaussian widths below the smoothing parameter". Answers a question of Lyubashevsky and Micciancio [LM09, Section 1.2] (can cryptography be based on worst-case search SVP or CVP) for SIS-based primitives and, quantumly, for encryption.
- Main results (abstract p.1; Table 2 p.7): Theorem A(a): given an oracle for SIS_{n,m,q,beta} with q >= C beta sqrt(n log n), classically approximate the filtration by minima in rank n within C beta sqrt(n log(nm/delta)). Theorem A(b): CVP in rank n - 1 within C beta sqrt(n log(nm beta/delta)). Theorem B(b): a solver for SIVP_gamma in rank n gives search SVP within C n^(3/2) sqrt(log n) gamma^2, classically. Theorem C: a delta-solver or distinguisher for LWE_{k,m,q,alpha} with alpha q >= 2 sqrt(n) (n <= k) gives approximation within C n sqrt(log(nm ln(2/alpha)/delta)) / alpha, quantumly. Corollary 18.2: a solver for GapSVP_gamma in rank m + 1 gives search SVP in rank n within C n sqrt(m log m) gamma, quantumly (conditions m >= max{n, 50}, gamma <= 1.1^m, (7 gamma m^(3/2))^(n/m) <= 0.2 sqrt(m)).
- Prior state: reductions "from approximate search SVP were known for special lattices, such as those with lambda_2 >= poly(n) lambda_1" (abstract).
- Practicality, own words (Overview, p.7): "The running times of the reductions are bounded by polynomials, in most cases of large degree, and the reductions give no meaningful bounds for concrete parameters." The word "practical" does not occur in the paper; ML-KEM and ML-DSA are not named (searched).
- It also states what it does not obtain: "classical reductions from approximate search SVP to LWE or to decision problems ... or results for Module-LWE" (p.8).

**Paper 3 (converse of the dual attack; SIVP-LWE equivalence).**

- Problem: given a circuit that distinguishes Gaussian noise of width tau modulo a fixed rank-n lattice from uniform, find a short dual vector; then reductions between SIVP and LWE at small noise rates.
- Main results (abstract p.1; Table 2 p.6): Theorem A: a nonzero vector of L* of norm at most C sqrt(n) log(2n/delta)/tau (the converse; "a dual vector of norm O(sqrt(log n))/tau yields a distinguisher"). Theorem B: SIVP in rank n within C n^(5/4) sqrt(ln(nm/delta)) alpha^(-1/2) reduces quantumly to LWE (power-of-two modulus, alpha q >= Q with Q = C n^(5/2) sqrt(ln(nm/delta)) ln n), "instead of the known poly(n)/alpha", in ranks n up to about 2 k log q / log(n^(5/2)/alpha). Theorem C: classical reduction from LWE to SIVP_gamma. Combined with paper 2: IND-CPA security of Regev's LWE cryptosystem "with Regev's parameters" is based on worst-case quantum hardness of search CVP within O~(n^(3/2)). Equivalence statement: LWE and SIVP within 2^((1 +- epsilon) theta n), where theta = (log2(1/alpha))^2 / (4 k log2 q) and "2^theta is the root Hermite factor at which the basic dual attack is estimated to succeed" (stated for 1/alpha and alpha q above large powers of k, log q <= poly(k)). Also: no polynomial-time black-box reduction to rank n + O(1) lowers the exponent 2 or 1/2 of gamma by a constant "unless SVP_poly(n) is solvable in quantum time n^(O(log n))".
- Practicality, own words (Overview, p.5): identical sentence to paper 2, "the reductions give no meaningful bounds for concrete parameters". ML-KEM and ML-DSA are not named.

**Paper 4 (public-key encryption from GapSVP, classical).**

- Problem: "two classical reductions from GapSVP in rank n to decision LWE in dimension kn, k <= n^O(1), with noise rate alpha >= n^(-O(1)) and modulus q >= 2^(n/2)/alpha, for the approximation factor O~(k n alpha^(-1/k)) in place of O~(n/alpha)".
- Theorem 1.2 (p.2): for every c >= 1 there are C and a probabilistic algorithm such that, for k, m, p, 1/alpha <= n^c and alpha q >= 2^(n/2), given a stateless oracle with advantage at least 1/p on LWE_{kn,m,q,alpha}, it decides lambda_1(L) <= d versus lambda_1(L) > C k sqrt(n) T_0 (T_0/alpha)^(1/k) d, with T_0 = ln n + k ln ln n, in time n^(C (ln n)^k) times a polynomial in the bit length. Theorem 1.3: same with ndmin in place of lambda_1, T_0 = ln n + k ln n and time n^(Ck). Corollary 1.4 (encryption): for q = 2^n, Regev's scheme in dimension kn is IND-CPA secure unless GapSVP in rank n within C n^(1+1/k) (ln n)^(1+2/k) (k fixed) or within C n (ln n)^(3/2 + 1/c0) (k the largest integer with ceil(log2 n)^k <= n^(c0)) is solvable; for k >= 3 the first factor is below the O~(n^1.5) of the quantum reduction. Table 1.1 (p.4): [Reg09] quantum, polynomial modulus, O~(n^1.5); [Pei09] classical, exponential modulus, O~(n^2); Corollary 1.4(a) classical, dimension kn, modulus 2^n, C n^(1+1/k) (ln n)^(1+2/k); Corollary 1.4(b) classical, dimension Theta(n log n / log log n), modulus 2^n, C n (ln n)^(3/2 + 1/c0).
- Practicality, own words (Limitations, p.4): "For polynomial moduli, the dimension n' is n^(2+o(1)) ... in Theorems 1.2 and 1.3, the modulus is exponential because the discrete Gaussian samples are drawn with an LLL-reduced basis. In Corollary 1.4, public keys have about k^2 n^4 bits." The paper has no sentence about ML-KEM, ML-DSA or concrete parameters (searched for practical, concrete, ML-KEM, ML-DSA, FIPS, NIST: no hits). The scheme it concerns is Regev's, with modulus 2^n, not ML-KEM.
- Not a result about attacking anything: it lowers the hardness assumption needed for the security proof of a Regev-type scheme (classical reduction from GapSVP within a smaller factor).

### Anthropic's framing of the results

```text
URL:         https://github.com/anthropics/formal-math/blob/main/lattices/README.md  (and paper 1, abstract and Limitations)
Kind:        primary.
Establishes: Anthropic's own framing available in the repository: results found by an internal Claude model; formalization by AI models; "asymptotic ... not practical for the parameter sets of ML-KEM and ML-DSA"; "galactic". There is NO sentence in the repository, the four papers (grep for confidence, long-term, threat), or the lattices docs about lowered or raised confidence in structured lattices.
```

The sentence the commission calls Anthropic's "lowered long-term confidence" appears only in a news outlet's quotation attributed to Anthropic (see Discarded, OfficeChai). I could not find the Anthropic page it comes from. It is not citable as primary until someone locates it.

### CIRG

```text
URL:         https://cirg.org/statements/1/
Kind:        primary for CIRG's verdict (the group authored it). Title "Initial Assessment of Anthropic's Findings on Lattice Cryptography". Dated 30 November 2026 (time element datetime="2026-11-30"). Fetched as raw HTML and the text read directly; a summarizing fetch tool refused to reproduce it verbatim, so the text below is from the HTML.
Establishes: CIRG's account of what Anthropic shared and when, its reading of the cost at the standards, its asymptotic point, its recommendations, and two footnote claims on scale.
Locators:    Body, sections "NIST structured-lattice PQC standards." and "Recommendations."; footnotes 1, 2, 3 at the foot of the page.
```

Verbatim, the passages the article will rest on:

- "On November 16th, Anthropic shared with several of us a collection of mathematical results about lattice cryptography, a leading category of 'post-quantum' cryptography (PQC) ... We welcome cryptographic research of this kind by frontier AI labs, with responsible disclosure of the results."
- "Anthropic's most prominent claim is a quantum, quasi-polynomial-time algorithm for attacking certain module-lattice problems, including some versions of Ring- and Module-LWE."
- "By contrast, Anthropic said it found no improvement in classical (non-quantum) attacks on any mainstream lattice cryptosystems of either flavor, or in quantum attacks on the unstructured ones. Moreover, other findings in its report strengthen the theoretical foundation for cryptography based on unstructured lattices. We view this as meaningful evidence in support of the post-quantum security of mainstream unstructured-lattice systems."
- "At present, when applied to NIST's structured-lattice standards (currently ML-KEM and ML-DSA), Anthropic's attack algorithm requires vastly more computation than the best previously known attacks. Those earlier attacks are already far beyond practical reach, and the scale of the new attack is galactic. Moreover, the attack requires large-scale quantum computation, which is far more costly to carry out than classical computation of comparable scale."
- "The significance of the new attack is asymptotic: it says that if these standards were scaled up in a certain way, their quantum security would increase much more slowly than previously believed. This asymptotic improvement comes from exploiting the kind of algebraic structure used in these standards. It is reasonable to expect that the attack will be improved in the near future. A key question is whether such improvements will actually reduce the cost of breaking the NIST standards or other practical structured-lattice systems."
- "We recommend continuing the transition to post-quantum cryptography. At present, the reported attack falls far short of compromising the current NIST standards, and delaying the transition would prolong reliance on existing systems that can be broken with far fewer quantum resources than this new attack requires."
- Footnote 1: "Specifically (and ignoring polynomial factors in the input length), the asymptotic running time is n^(poly(k) log(n)) for module lattices of rank k over power-of-two cyclotomic rings of degree n; this is n^(O(log n)) for fixed rank k. Anthropic's result is separate from recent classical, slightly subexponential-time attacks on structured lattices using OpenAI's refutation of the Exponential Time Hypothesis."
- Footnote 2: "We used AI models to help optimize the current attack and estimate its cost. To give a sense of scale, even (say) 2^1000 quantum operations would be far below its cost for the smallest parameter sets (ML-KEM-512 and ML-DSA-44), even under assumptions favorable to the attacker."
- Footnote 3: "More precisely, the asymptotic speedup applies as the degree n of each structured component grows. By contrast, ML-KEM and ML-DSA reach higher security levels by increasing the number of components (the rank k) while keeping n=256 fixed."
- Further recommendations (verbatim): "choose the highest security level each application can support"; "hybrids that combine schemes based on different mathematical foundations"; "designing agile systems so that individual schemes can be replaced quickly"; "NIST and other bodies prioritize standardizing additional public-key cryptosystems based on diverse designs, even at some cost in efficiency"; frontier AI labs should "share their findings, including what they tried, which systems resisted attack, and how much effort they devoted to each."

```text
URL:         https://cirg.org/
Kind:        primary (the group's own page).
Establishes: Self-description: "The CIRG is a group of cryptographers aiming to review and help navigate cryptanalytic advances. We advise on how to disclose a break, communicate with those affected, and plan for cryptographic resilience." Lists one statement (the one above) and 21 members, among them Dan Boneh (Stanford University), Matthew Green (Johns Hopkins University), Chris Peikert (University of Michigan), Daniele Micciancio (UC San Diego), Vadim Lyubashevsky (IBM Research), Nadia Heninger (UC San Diego & Inria Saclay), Phong Nguyen (Inria Paris and ENS/PSL), Noah Stephens-Davidowitz (Cornell University). "Members serve in a personal capacity; affiliations are listed for identification only." The 30 November daily brief said the statement was marked forthcoming; it is now published, which does not contradict the brief.
```

### Parameters and baseline attack costs

```text
URL:         https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf
Kind:        primary (the standard).
Establishes: ML-KEM parameters. Section 8, Table 2 (printed p.39; PDF p.48): n = 256, q = 3329 for all; ML-KEM-512: k = 2, eta1 = 3, eta2 = 2, du = 10, dv = 4; ML-KEM-768: k = 3, eta1 = 2, eta2 = 2, du = 10, dv = 4; ML-KEM-1024: k = 4, eta1 = 2, eta2 = 2, du = 11, dv = 5. Claimed categories: ML-KEM-512 category 1, ML-KEM-768 category 3, ML-KEM-1024 category 5 (Section 8 text after Table 3). "q is the prime integer 3329 = 2^8 * 13 + 1". Encapsulation key sizes 800 / 1184 / 1568 bytes. FIPS 203 prints no attack-cost figures; it refers to the submission's analysis for security.
```

```text
URL:         https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf
Kind:        primary (the standard).
Establishes: ML-DSA parameters. Section 4, Table 1 (PDF p.25, printed p.15): q = 8380417, d = 13 dropped bits, ring Z_q[X]/(X^256 + 1) (Section 2 notation); (k, l) = (4,4), (6,5), (8,7) for ML-DSA-44/65/87; eta = 2, 4, 2; tau = 39, 49, 60; "Claimed security strength": Category 2, Category 3, Category 5. Public key sizes 1312 / 1952 / 2592 bytes. Note ML-DSA-44 is category 2, not 1. No attack-cost figures printed in the standard.
```

```text
URL:         https://pq-crystals.org/kyber/data/kyber-specification-round3-20210804.pdf
Kind:        primary for the designers' cost estimate of the best known attacks on their own scheme (the authors' own estimate; the stake is the designers' claim, not an independent audit). Version dated 2021-08-04 (round 3 specification, pre-standard).
Establishes: Table 4 (PDF p.21): Kyber512 / Kyber768 / Kyber1024: NIST level 1 / 3 / 5. Core-SVP methodology, primal attack only: lattice attack dimension d = 999 / 1419 / 1885; BKZ block size beta = 406 / 626 / 878; core-SVP classical hardness 118 / 183 / 256 (bits); core-SVP quantum hardness 107 / 166 / 232. Refined estimate for classical attacks (Section 5.2): d = 1025 / 1467 / 1918; beta = 413 / 637 / 894; sieving dimension beta' = 375 / 586 / 829; log2(gates) = 151.5 / 215.1 / 287.3; log2(memory in bits) = 93.8 / 138.5 / 189.7.
Locators:    Table 4 (Section 4.3-4.4); Section 5.1.4 and 5.2 (gate count G = (1025 - 413) * C^2 * 2^137.4 = 2^151.5 for Kyber512).
Quote:       "while the core-SVP methodology introduced 5 years ago has pushed designers to be more conservative than previously, it now appears this estimation technique is too coarse to produce accurate security estimates." (Section 5.2; why both series are given.)
Caveat:      Kyber round 3 Table 1 (spec p.10) gives n, k, q, eta1, eta2, (du, dv) = (256, 2/3/4, 3329, 3/2/2, 2, (10,4)/(10,4)/(11,5)), the same as FIPS 203 Table 2. Spec text (summary of changes and Section 4.4 discussion of Kyber512) notes that for Kyber512 the key-recovery figure counts 118 bits for the public key while 112 bits is the figure if rounding is treated as an LWR problem; Table 4 reports 118. The final standard (ML-KEM) is a later revision with changes outside the parameter table; I did not diff them.
```

```text
URL:         https://pq-crystals.org/dilithium/data/dilithium-specification-round3-20210208.pdf
Kind:        primary (designers' own estimate; round 3 specification dated 2021-02-08, pre-standard).
Establishes: Table 1 (PDF p.8), NIST levels 2 / 3 / 5: LWE hardness: BKZ block size b (GSA) 423 / 624 / 863; classical core-SVP 123 / 182 / 252; quantum core-SVP 112 / 165 / 229; BKZ block size (simulation) 433 / 638 / 883; log2 classical gates 159 / 217 / 285; log2 classical memory 98 / 139 / 187. SIS hardness: BKZ block size 423 (417) / 638 (602) / 909 (868); classical core-SVP 123 (121) / 186 (176) / 265 (253); quantum core-SVP 112 (110) / 169 (159) / 241 (230) (parenthesized for strong unforgeability). Table 2 (p.15): q = 8380417, (k, l) = (4,4), (6,5), (8,7), eta = 2, 4, 2, matching FIPS 204.
```

```text
URL:         https://arxiv.org/abs/2610.11254
Kind:        primary for its own claim (the prior-best classical bound that paper 1 cites). Read the arXiv abstract page only. "Provable Subexponential Algorithms for NIST Third-Round Lattice Families", Gao, Han, Hu, v1 submitted 8 October 2026.
Establishes: Short-secret recovery for Kyber/ML-KEM and Dilithium/ML-DSA families in expected time and space 2^((1/2+o(1)) n / ln ln n) (as the abstract is summarized by the fetch tool); the authors state the results do not reduce the concrete security of currently specified parameter sets. I did not read the paper body.
```

## Contradictions

1. **Commission vs primaries on what the four papers are.** The commission treats the four papers as having "claimed improvement[s]" to set against deployed parameters and best-attack costs. Only paper 1 is an algorithms paper with running-time bounds. Papers 2, 3 and 4 are reductions between problems; their quantitative content is an approximation factor lost in a reduction (for example n^(5/4) alpha^(-1/2) in paper 3, n^(1+1/k) in paper 4) and polynomial or n^(O(k)) running times. Papers 2 and 3 say "the reductions give no meaningful bounds for concrete parameters" and do not name ML-KEM or ML-DSA. Paper 4 concerns Regev's scheme at modulus 2^n. A cost-versus-n comparison at the standardized parameters can be drawn for paper 1 only.
2. **CIRG on ML-DSA vs paper 1 on ML-DSA.** CIRG says the attack "when applied to NIST's structured-lattice standards (currently ML-KEM and ML-DSA) ... requires vastly more computation than the best previously known attacks." Paper 1 (pp.49-50, 77-78) says something different for ML-DSA: its guarantee does not apply at the standardized ML-DSA parameters at all ("the first term of the bound for the probability in Theorem C(a) and (c) exceeds 1 for all gamma_0 and eta that satisfy (Small ratio)"; "The Module-SIS parameters of ML-DSA are not treated"). The paper's ML-DSA result is a statement about key recovery in growing-n families, not a cost at n = 256. CIRG's ML-DSA-44 figure in footnote 2 is CIRG's own estimate, with no derivation published.
3. **"The results do not threaten deployed post-quantum cryptography" (commission's paraphrase of CIRG) is stronger than CIRG's wording.** CIRG says the attack "falls far short of compromising the current NIST standards" and in the same section says "It is reasonable to expect that the attack will be improved in the near future. A key question is whether such improvements will actually reduce the cost of breaking the NIST standards." Quote CIRG, not the paraphrase.
4. **Paper 1's Theorem 9.1 does not cover ML-KEM at the standard modulus (my arithmetic from printed hypotheses).** For ML-KEM-512, d = m = 2, k = 4, n = 256, the centered binomial with eta1 = 3 has variance eta1/2 = 1.5, so sigma = sqrt(1.5) = 1.2247 (variance of the centered binomial is a standard fact, not printed in the paper). Theorem 9.1 needs 3 sigma sqrt(kn) <= q^(m/k) = q^(1/2). 3 * 1.2247 * sqrt(1024) = 117.6, so q >= 13,828, above 3329. This agrees with the paper's own remark that Theorem 9.1's condition "fails" for m = d with q near the lower bound. The weaker Table 12.1 condition for Theorem C, sigma sqrt(kn) <= 0.86 q^(1/2): 1.2247 * 32 = 39.2 <= 0.86 * sqrt(3329) = 49.6, holds. So the applicable statement at n = 256 is Theorem C (rank 5 filtration), consistent with paper 1's ML-KEM-512 sentence, but even there the paper says the algorithm is not practical.
5. **Attribution of the ETH refutation.** CIRG footnote 1 refers to "OpenAI's refutation of the Exponential Time Hypothesis". This repository's `eth/` project, in the same repository as the lattice work, credits "an internal research Claude model" with a refutation of ETH (`eth/README.md`, `eth/paper.pdf`, "A 2^o(n) Time Algorithm for 3-SAT", author "Claude, Anthropic"). Paper 1 does not mention ETH. Do not attribute the ETH result in this piece. The classical subexponential Module-LWE attacks paper 1 cites as prior art ([GHH26] and others) are by outside authors.
6. **No contradiction found** between the commission and the primaries on: the repository's existence, the authorship credit to a Claude model, the "galactic" label for paper 1, the not-practical sentence, the 30 November date, CIRG's formation. The Lean README does not say "axiomatized": it says no conjecture and no published theorem is assumed, and I found no `axiom` declaration in `lattices/` (grep over all 4,328 `.lean` files).

## Numbers

Parameters at the standards (n = 256 for all):

```text
Figure: ML-KEM-512 / 768 / 1024: k = 2 / 3 / 4, q = 3329, eta1 = 3 / 2 / 2, eta2 = 2, du = 10 / 10 / 11, dv = 4 / 4 / 5; claimed category 1 / 3 / 5. Underlying LWE dimension k*n = 512 / 768 / 1024 (my product).
Owner:  FIPS 203, Section 8, Table 2 (printed p.39).
Scope:  the three approved parameter sets; n and q fixed, security raised by increasing k.

Figure: ML-DSA-44 / 65 / 87: q = 8380417, d = 13, (k, l) = (4,4) / (6,5) / (8,7), eta = 2 / 4 / 2, tau = 39 / 49 / 60; claimed category 2 / 3 / 5.
Owner:  FIPS 204, Section 4, Table 1 (printed p.15).
Scope:  the three approved parameter sets; ring Z_q[X]/(X^256 + 1).
```

Best known attack cost at those parameters, designers' estimates (2021), series suitable for a plot against parameter set:

```text
set            | LWE dim d (Kyber table) | BKZ blocksize | core-SVP classical (bits) | core-SVP quantum (bits) | refined classical log2 gates
Kyber512 (ML-KEM-512)  | 999   | 406 | 118 | 107 | 151.5
Kyber768 (ML-KEM-768)  | 1419  | 626 | 183 | 166 | 215.1
Kyber1024 (ML-KEM-1024)| 1885  | 878 | 256 | 232 | 287.3
Dilithium2 (ML-DSA-44) | -     | 423 (GSA) / 433 (sim.) | 123 | 112 | 159
Dilithium3 (ML-DSA-65) | -     | 624 / 638 | 182 | 165 | 217
Dilithium5 (ML-DSA-87) | -     | 863 / 883 | 252 | 229 | 285
Owner:  Kyber round-3 specification Table 4 (PDF p.21); Dilithium round-3 specification Table 1 (PDF p.8).
Scope:  primal-attack core-SVP (classical sieving 2^(0.292 b), quantum 2^(0.265 b) type model: the specs' own methodology) and, for the "refined" column, the specs' gate-count model; ring degree n = 256; MLWE key recovery. Round-3 specifications of 2021, before the final standards (the MLWE parameters match FIPS 203 and FIPS 204).
```

Paper 1 stated quantities at or near n = 256 (all asymptotic; C unspecified):

```text
Figure: Sampler lattice rank greater than n^(52 k^2); at ML-KEM-512, n = 256, k_* = 5: greater than 2^10400.
Owner:  paper 1, Section 9.6 p.49 (Remark 23.9 cited); the value 2^10400 is printed.
Scope:  the largest Gaussian-sampling instances inside the rank-5 canonical-filtration computation for ML-KEM-512 only.

Figure: log2 of the printed step bound is at least (k_*^4 / ln 2)^2, using the paper's inequality k^4 <= ln m_* (p.49) and its statement C >= 1 for the 2^(C log^2 m_*) bounds. MY ARITHMETIC, a lower bound on the printed upper bound, not on the true running time. With k_* = d + m + 1 and m = d, ignoring J (assumes 2J - 1 <= d + m + 1):
        ML-KEM-512 (k_* = 5):  log2 m_* >= 901.7 ; steps bound >= 2^813,000  (the paper itself uses k_* = 5 here)
        ML-KEM-768 (k_* = 7):  log2 m_* >= 3,464 ; >= 2^12,000,000
        ML-KEM-1024 (k_* = 9): log2 m_* >= 9,466 ; >= 2^89,600,000
Owner:  paper 1 Table 2 and Section 9.6 (inputs); arithmetic mine.
Scope:  Theorem C at the ML-KEM ranks only. Not computed for ML-DSA, where the paper says its guarantee does not apply at the standard parameters.

Figure: Theorem 9.1 exponent (k^2 log n + k^4)^2 with k = d + m, times the unspecified C: 147,456 C (k = 4, ML-KEM-512), 2,509,056 C (k = 6), 21,233,664 C (k = 8), at n = 256. MY ARITHMETIC; Theorem 9.1 does not meet its own hypotheses at q = 3329 (Contradiction 4).
Owner:  paper 1 Theorem 9.1 p.42.

Figure: crossover for the lower-bound curve against 2^(k n) at k_* = 5 (my arithmetic: (k^4/ln 2)^2 = 813,035 versus k n): the lower bound drops below k*n between n = 2^16 and n = 2^18. Because C is unstated, the true crossover is at or above this; treat as a floor, not an estimate.
Owner:  paper 1 inequality and the BKZ baseline 2^(Theta~(kn)) on p.51.
```

Formal statements' own thresholds (Lean, `PaperDefs/P01/Cases.lean`):

```text
Figure: n >= 2^29 (ML-KEM key recovery); n >= 2^30 (ML-KEM message recovery; ML-DSA key recovery). Standard n = 256 = 2^8, a factor 2^21 or 2^22 below. Time 2^(c * (log2 n)^2) with c a natural number the statement leaves unspecified; at n = 2^29 the exponent is c * 841, at n = 2^30 it is c * 900, so at least 2^841 and 2^900 steps for any c >= 1 (my reading of the formal form). Failure fractions 2^(-n/2^17), 2^(-n/2^19), 2^(-n/2^15).
Owner:  Lean file above; the paper itself "leaves unnamed" the thresholds (docs/departures.md).
Scope:  Anthropic's formal restatement for families with q growing as q >= 13n (ML-KEM) or q >= 32736n (ML-DSA), n a power of two, not the standardized q.
```

Ring-degree-free asymptotic comparison, for a curve (all as printed or reported, units steps):

```text
Figure: paper 1 (module lattices, fixed or polylog rank k): 2^(C log^2 m_*), m_* = (2n)^(C k_*^2) 2^(C k_*^4); equivalently n^(poly(k) log n) (CIRG fn.1).
Figure: classical lattice-reduction baseline, module rank k >= 2: 2^(Theta~(kn)) (paper 1 p.51).
Figure: classical subexponential at fixed rank: 2^(O(n / log log n)) ([GHH26] as cited by paper 1 p.52); abstract of [GHH26]: 2^((1/2 + o(1)) n / ln ln n).
Owner:  paper 1 pp.49-52; CIRG fn.1; arXiv:2610.11254v1 abstract.
Scope:  growing ring degree n; the paper's bound is above 2^(kn) once k > n^(1/7); constants unspecified, so curves share shape, not position.
```

Paper 1 Section 8 series (rotations of Z^m; not a deployed problem):

```text
Figure: m = 1024: copies of the class state per execution about 2^840; m^(4 log m + 4 log log 4m) about 2^543; known heuristic classical 2^(0.146 m) about 2^150; quantum (QRACM) 2^(0.1235 m) about 2^126.
Figure: crossover of the single-execution copy count with 2^(0.146 m) at m about 8800; with 2^(0.1235 m) at m about 10,900; at m = 9000, N about 2^1288 versus 2^(0.146 m) = 2^1314.
Owner:  paper 1 Section 8 pp.39-40 and Limitations p.13.
Scope:  one component of the cost of the Part 1 decoder, not total time.
```

CIRG's own scale statement: 2^1000 quantum operations "would be far below its cost for the smallest parameter sets (ML-KEM-512 and ML-DSA-44)" (footnote 2); no derivation published.

Lean counts: 132 main statements (81 + 24 + 19 + 8), 190 further statements (104 + 35 + 35 + 16), 63 machine theorems; total 385 compared theorems. I checked the 385: `Challenge/Paper1.lean` has 185 theorems (= 81 + 104), `Challenge/Papers2to4.lean` has 137 (= 24 + 35 + 19 + 35 + 8 + 16), `Challenge/Machine.lean` has 63, each with one `sorry` (385 total); the three comparator JSON files list 185, 137 and 63 theorem names and permit 3 axioms. Build: 4,328 `.lean` files in `lattices/`.

## Limits

- **Anthropic's sentence on lowered long-term confidence was not found at a primary.** It exists in a news outlet's quotation ("These results do, however, lower our long-term confidence in structured lattices, on which both schemes rely"; "a limited signal that weaknesses in structured lattices could be found in the future"; "We still believe that ML-KEM and ML-DSA are two of the strongest public key algorithms available"; the other three papers "raise our overall confidence in unstructured lattices"). It is not in the repository, the four papers, or the lattices docs, and I could not find an Anthropic page carrying it (anthropic.com/research and /news listings and red.anthropic.com show nothing for it). The writer should attribute it to the outlet, find the primary, or leave it out; the commission excludes aggregator sites.
- **No printed number gives the true running time at n = 256.** Paper 1 states "The constants in the exponents of m_* are not made explicit". The only magnitudes at ML-KEM-512 are 2^10400 (sampler rank) and what can be derived as a lower bound on the printed bound (2^813,000, my arithmetic). CIRG's 2^1000 is a floor with no derivation. The comparison with the baseline attacks (2^118 to 2^287) is therefore "far above", not a ratio.
- **No concrete cost for ML-DSA.** Paper 1 says its guarantee does not cover the standardized ML-DSA parameters and does not treat ML-DSA's Module-SIS. CIRG's ML-DSA-44 claim is its own.
- **Best-attack baseline is dated.** Sources are the 2021 round-3 Kyber and Dilithium specifications, by the designers. FIPS 203 and 204 print no attack costs. I found no post-2021 primary re-estimate for ML-KEM or ML-DSA and did not search the cryptanalysis literature (dual-attack revisions, other estimators) beyond these. The same table exists in two metrics (core-SVP and refined gates) that differ by 31 to 36 bits across the six sets (for example 118 versus 151.5 at Kyber512); choose one metric per curve and say which.
- **The Lean artifact was not rebuilt by me.** The build needs a little over an hour on 12 cores. Evidence of a successful full verification is a GitHub Actions page for a manual run (46534464019, 2 h 36 m, success) read through a summarizing fetch; the logs were not viewable. The push and merge runs verified nothing for lattices. No outside (non-Anthropic) check of the Lean artifact or of statement fidelity was found; the README says "AI readers have compared them with the text" and that whether the statements say what the papers say "is for the reader to judge".
- **What the formalization establishes and does not.** It establishes that, in Lean's kernel (replayed in the independent nanoda kernel via Comparator), the 385 listed statements are proved from the three standard axioms; the statements are existence claims for programs on a quantum word RAM that Anthropic defined (about 1,000 lines), with machine-step time bounds that "differ from the printed ones by logarithmic factors" in places. It does not check that the Lean statements match the printed text, nor that the programs are exactly the printed algorithms (only that they make the printed calls and random choices in order, with other work "not fixed"), nor the two unformalized remarks, nor anything about whether the machine model reflects a physically buildable quantum computer. The `proof/QL*` layer is checked by `lake build` only, and the README says a reader must also trust the statements in `proof/` for that row.
- **I did not read the papers in full** (283, 114, 95, 49 pages). I read each abstract, overview, main-result tables and theorem boxes, limitations, related-work paragraphs bearing on prior best, and for paper 1 Sections 1.1, 1.3-1.4, 8, 9.1, 9.6, 9.8, 12.5. I did not check any proof. Statements about what the "prior best" is are the papers' own, except [GHH26], whose arXiv abstract I read.
- **No individual cryptographer reaction beyond CIRG was collected.** CIRG members' personal comments (the commission allows reaction only as attributed secondary) were not searched beyond the group's statement.
- **The claim that the results are "published yesterday" rests on the repository's merge time** (2026-11-30 14:47 -0800) and CIRG's date; the papers carry "November 2026" with no day.

## Source assets

```text
Asset: Paper 1, Table 2 (p.7) and Table 1 (p.6): the step-count column and the k_* column, with the m_* definition in the caption.
Shows: that the module-lattice bound is 2^(C log^2 m_*) with m_* = (2n)^(C k_*^2) 2^(C k_*^4), so the rank enters as k^8 in the exponent while n enters as log^2 n.
Crop:  keep the row list, the k_* column, and the caption formula for m_*; omit the unrelated isometry rows of Table 1.
```

```text
Asset: Paper 1, Limitations bullet (p.13) and Section 9.6 "Parameter sets" bullet (p.49), the paragraphs containing "2^840 copies", "n^(52 k^2)" and "2^10400".
Shows: the authors' own quantification of "galactic" at ML-KEM-512 and at m = 1024.
Crop:  keep the full sentences with the exponents; omit neighboring bullets.
```

```text
Asset: Paper 1, Section 8 "Numerical values" and "Comparison with known running times" paragraphs (pp.39-40).
Shows: the paper's own crossover computation (m about 8800 and 10,900; N about 2^1288 versus 2^1314 at m = 9000), the only crossover in the four papers.
Crop:  keep both paragraphs and the numbers; omit Part 2's start on p.41.
```

```text
Asset: Paper 1, Table 12.1 (p.78) with the "Parameter families for ML-KEM and ML-DSA" paragraph (p.77).
Shows: which conditions on q (q >= 13n; q >= 32736n) and on sigma define the growing-n families that the theorem covers, and that n = 256 is outside them.
Crop:  keep the table and the sentence on the standards fixing n = 256; omit the lemma text after it.
```

```text
Asset: Kyber round-3 specification, Table 4 (PDF p.21), and Dilithium round-3 specification, Table 1 (PDF p.8).
Shows: BKZ block size and attack cost in bits (core-SVP and refined gates) for each of the six standardized parameter sets, the baseline against which the new algorithm is compared.
Crop:  keep the header row with parameter-set names and NIST levels, and the BKZ and cost rows; omit the cycle-count and size rows in Dilithium's Table 1.
```

```text
Asset: CIRG statement, footnotes 1 to 3 and the paragraph "NIST structured-lattice PQC standards."
Shows: a third party's complexity formula n^(poly(k) log n), its 2^1000 scale marker, and the point that the standards scale rank k at fixed n = 256 while the attack improves as n grows.
Crop:  text in the page's own typography; keep footnote numbers matched to their statements.
```

```text
Asset: Lean statement MLKEMLike.KeyRecoveryInFamiliesTheorem in PaperDefs/P01/Cases.lean (the def with n >= 2^29 and time 2^(c * n.log2^2)) and the README's ModuleLWETheorem example.
Shows: the form in which Anthropic's formal artifact states the result: existential constant c, large-n threshold, time exponent quadratic in log n.
Crop:  keep the quantifier lines and the doc comment naming 3329 = 13*256 + 1; omit the import header and other defs.
```

```text
Asset: Paper 4, Table 1.1 (p.4): approximation factors for encryption by reduction: [Reg09], [Pei09], Corollary 1.4(a), (b).
Shows: that paper 4's claim is a smaller approximation factor in a security reduction (n^(1+1/k) versus n^1.5 and n^2), not an attack.
Crop:  keep all four rows with the source, reduction type, dimension, modulus, factor columns.
```

## Discarded

```text
https://officechai.com/ai/anthropic-discovers-quantum-algorithm-against-ml-kem-and-ml-dsa-lattice-cryptography-but-post-quantum-encryption-remains-safe/ : news aggregator dated 1 December 2026; it is the only place I found the Anthropic quotation on lowered confidence, and it does not name the Anthropic page. Excluded as a citable source under the commission; the same article's descriptions of the repository and CIRG match what I read at the primaries, and its quote on practicality ("For real-world key sizes, the method is still dramatically slower than the methods that already exist"; "We tested whether it could be extended to pose a practical threat to widely-deployed security schemes - it could not") is likewise unlocated at a primary.
https://fourweekmba.com/ai-anthropic-lattice-results-lower-our-long-term-confidence/ : aggregator named in the commission as not citable; the fetch returned HTTP 403 and I did not read it.
https://www.implicator.ai/anthropic-releases-set-mathematical-results-lattice/ : fetch returned HTTP 403; secondary coverage, not read.
https://www.anthropic.com/research/discovering-cryptographic-weaknesses : read; it is Anthropic's July 2026 post on the HAWK and reduced-round AES results, not the 30 November lattice release. It says nothing on these four papers. Useful only as background that the paper's Section 1.1 mentions HAWK's July 2026 withdrawal.
https://red.anthropic.com/2026/lattices/ : returns the red.anthropic.com index page with no lattice article (a guessed URL, not a real post).
Web search results (brandefense.io, convergedigest.com, nacionale.com, kucoin.com flash, dev.to, steamdb.com, digg.com, cyberscoop search hits): secondary or aggregator coverage; not opened beyond snippets, not used for any figure.
https://github.com/anthropics/formal-math/tree/main/eth and its README: read only to resolve the ETH attribution question (Contradiction 5); not relevant to the lattice angle.
```
