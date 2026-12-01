# Draft handoff: feature/anthropic-lattice-algorithms (writer 01)

## Original work

The piece shows that paper 1's step bound improves in the ring degree n, which FIPS 203 and 204 hold at 256 while raising security through module rank (which the bound charges at least k_*^8), and it puts the paper's, CIRG's and the designers' stated magnitudes on one axis to show that no source gives the cost at n = 256, only floors.

## Proof

`nb check ... --series feature --repo /home/user/the-nightly-build` with links checked: BLOCK 0, WARN 0, PUBLISHABLE. 1,168 words, 13 sources (all primary), 3 flex sections. `nb preview` built; captured with Playwright at 390 px and 1280 px, light and dark, no horizontal overflow, all three figures inspected. No warning left on purpose.

## Judgment calls and open questions for the editor

- "Rank is charged at least k_*^8" is my reading of the paper's printed inequality k_*^4 <= ln m_* (Section 9.6, p. 49) squared by the exponent. The sentence about where an improvement would have to land ("a gain reaches them only if it cuts the dependence on k_*") is labelled in the prose as my reading. The 2^813,000 derived bound and the n = 2^16 to 2^18 crossover are not printed, per the commission.
- Fig. 2 puts three different kinds of number on one linear exponent axis (attack costs, CIRG's marker, and a lattice rank). The labels and caption say so ("a size, not a cost", "none is the cost of a run at n = 256"). The 2^840 marker is paper 1's Section 8 figure for rotations of Z^1024, labelled as not a deployed problem.
- The attack range 2^107 to 2^287 spans two cost models (core-SVP quantum and refined classical gates) across the six sets, from the 2021 round-3 specifications; the caption says "designers' 2021 estimates".
- CIRG's "key question" sentence is quoted up to "NIST standards" and drops its tail "or other practical structured-lattice systems".
- The CI claim ("three to four hours", manual only) rests on the comment in `.github/pins/lattices.env`. The Actions pages the researcher read second-hand are not cited. "No outside rebuild had turned up by 1 December" rests on the researcher's finding none.
- Not used, per the commission: Anthropic's "lower our long-term confidence" sentence, CIRG footnote 1, any claim of independent Lean verification.
- Display text checked against the record: headline and dek figures (256, 2^10400 for ML-KEM-512 from paper 1 p. 49), nb-meta dek and rendered dekline identical, no "In X's ..." dek opener, no colon, no "by construction" or "does not hold constant".
