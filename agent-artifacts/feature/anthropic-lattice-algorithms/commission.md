# Commission: feature/anthropic-lattice-algorithms

Run date: Tuesday 2026-12-01 (scheduled, `nb duty`, open section). Template:
article. Words 600 to 1,200 (strict), 2 to 4 flex sections, at least five
sources. Tags: none.

## Assignment

- Subject: the four lattice cryptography papers Anthropic posted on 30 November
  2026 (reported as the `anthropics/formal-math` repository on GitHub), whose
  results the repository credits to an internal research Claude model, with a
  Lean 4 formalization of their main theorems written by AI models. Coverage
  reports that the repository calls the headline algorithms asymptotic and not
  practical at ML-KEM and ML-DSA parameters, and that the first paper's quantum
  algorithm is called "galactic".
- Reason to read it now: published yesterday; the 30 November brief reported the
  Cryptography Incident Review Group's formation without any AI result, and the
  group is reported to have since said the results do not threaten deployed
  post-quantum cryptography.
- The angle to test: where each paper's claimed improvement sits against the
  parameter sizes standardized in FIPS 203 (ML-KEM) and FIPS 204 (ML-DSA), and what
  the Lean formalization does and does not establish about the printed mathematics.
  The original work this piece should do: put the papers' own stated complexities
  next to the deployed parameters and the best known attacks' costs, so a reader
  sees how far the asymptotic gain is from mattering. Drop or change this angle if
  the primaries do not support it, and say why.
- Show, do not tell: a drawing of the mechanism or a computed comparison (claimed
  exponent or cost curve against the classical/quantum baseline, marked at the
  standardized dimensions) carries the core section. Visuals per
  `press/editorial.md`.
- Fair treatment: state Anthropic's own framing of the results (including any
  sentence on lowered long-term confidence) in its words before weighing it, and
  state CIRG's verdict in its words.

## Sources

- Required primary: the GitHub repository README and the four papers themselves
  (read the stated main theorems and complexity claims, the "galactic"/not
  practical passages); the CIRG statement on its own site; FIPS 203 and FIPS 204
  for parameter sets; the best-known-attack baseline from a primary (e.g. the
  ML-KEM submission's security analysis or a cited cryptanalysis paper).
- Secondary only for reaction, attributed: named cryptographers' public comments.
  Aggregator sites (FourWeekMBA, explainx, KuCoin flash, etc.) are not citable.
- The 30 November daily brief (`nb history --show daily-brief/2026-11-30`) is
  this paper's earlier report on CIRG; do not contradict it without a source.

## Neighbours in this edition

Daily brief 2026-12-01 excludes this story. The RL lesson (double Q-learning)
shares no ground.

## Recent patterns to break

Recent feature headlines lead with an institution or a model as subject plus a
numeric contrast, and deks open "In <source>'s <document>, ..." (three of the last
five). Headings often take "<Thing> <verb>s <number>" form. Do not use the
"In X's preprint/report, ..." dek opener. Avoid "by construction" and "does not
hold constant", recurring in recent pieces.

## Production

Policy (balanced, editor required): writing-coach capable/low, researcher
capable/high, writer capable/high, editor inherit/high. Actual model and effort
recorded per role below.
- writing-coach/01: sonnet (capable), low
- researcher/01: sonnet (capable), high

## Decisions after research (researcher/01)

- Angle narrowed: paper 1 is the only one with an algorithm and a running time,
  and it is the piece's subject. Its bound improves as the ring degree n grows,
  while FIPS 203/204 fix n = 256 and raise security through the module rank k
  (CIRG footnote 3). The core visual places the standards at n = 256 against the
  degrees where the paper's own figures and the Lean thresholds (n ≥ 2^29, 2^30)
  start, with paper 1's own Limitations magnitudes (about 2^840 copies at m = 1024;
  sampler rank above 2^10400 at ML-KEM-512). Designers' round-3 core-SVP costs may
  appear as the baseline, labelled as the 2021 specification's estimates.
- Papers 2 to 4 get one short passage: reductions, not attacks, which the papers
  say give no meaningful bounds for concrete parameters.
- Do not print the researcher's derived 2^813,000 lower bound (it is the
  researcher's arithmetic, not a source).
- Anthropic's "lower our long-term confidence" sentence is not in any primary
  found. Do not quote or paraphrase it (orchestrator's decision).
- CIRG: quote its own words, both "falls far short of compromising the current
  NIST standards" and "reasonable to expect that the attack will be improved".
  Do not use the commission's stronger paraphrase. Keep CIRG footnote 1 (ETH
  credit) out of the piece.
- Lean: report what the README states (theorem counts, standard axioms only,
  statement fidelity "for the reader to judge"). Do not claim the build was
  independently verified; the paper has not rebuilt it and CI does not check it.
- writer/01: sonnet (capable), high
- editor/01: inherit, high
- editor/01 decision: approve
