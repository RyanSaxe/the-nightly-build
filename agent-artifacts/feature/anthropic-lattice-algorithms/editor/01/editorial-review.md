# Editorial review: feature/anthropic-lattice-algorithms (editor/01)

## Correct

Thesis, from the draft alone: paper 1's quantum algorithm gains on lattice reduction only as the ring degree n grows, while FIPS 203 and 204 hold n at 256 and add rank, and no source puts a number on its cost at n = 256. Claims under it:

1. Paper 1's step bound charges rank much more heavily than degree. It held. Paper 1, Section 9.6, p. 49 prints k^4 <= ln m_* and states C >= 1 for the quantum bounds, then uses "k^8 > kn" itself to get its crossover with 2^kn. So "at least k_*^8" is the paper's printed reasoning, not just the writer's reading. The draft said the exponent "grows at least as k_*^8" and left out C >= 1, which the floor depends on. Rewritten to name both premises and to state a floor, not a growth rate. The displayed bound had dropped the printed β^C factor (Table 2, p. 7). Restored, with a legend entry.
2. The standards fix n = 256 and scale by rank. Checked against FIPS 203 Table 2, FIPS 204 Table 1 and CIRG footnote 3 on the live page. It held.
3. At n = 256 the only figures are floors. It held, but Fig. 2 did not show it honestly (see the experience section).
4. The Lean artifact proves existence statements with an unspecified constant. The closing sentence broke. It said the statements "give the shape of the cost at n = 256". Cases.lean states the ML-KEM-like and ML-DSA-like theorems only for n >= 2^29 or n >= 2^30, so they say nothing at n = 256. Rewritten to say that even a value for c would give no cost at n = 256. That sentence now closes the piece on its thesis. A first fix wrote "begin at n = 2^29", which is wrong for the ML-DSA and message-recovery statements (2^30). Corrected to "2^29 or 2^30".

Smaller breaks: "Comparator checks them using only the standard axioms" misdescribed the tool. The README says it verifies that the proofs use only those three axioms. Reworded. The "three to four hours" claim is now attributed to the CI configuration comment it comes from.

CIRG quotes, checked against the HTML of cirg.org/statements/1/: all exact. The "key question" quote stopped at "NIST standards." with a closing period, which presented a clipped sentence as complete and narrowed CIRG's question, which also covers "other practical structured-lattice systems". Restored the full clause. The verdict quote stops at a comma in the original ("..., and delaying the transition"). The clause stands on its own and its meaning holds, so it stays.

Hrefs: CIRG, NIST and pq-crystals return 200 as printed. The GitHub blob URLs are refused by this session's proxy (403 to curl and the REST API). I confirmed each path in the local clone at the cited merge commit, and fetched one (lattices.env) through WebFetch, which rendered the GitHub page with the quoted comment. `nb check --check-links` passes. Kinds: all 13 are primary for what they are cited for. The Kyber and Dilithium specifications are the designers' estimates of attacks on their own schemes, and the caption attributes them that way. CIRG is cited only for its own statements.

## Reads well

Went:
- "The formula suggests where an improvement would have to land." An abstraction acting, and it says nothing the next sentence does not.
- "That reading is mine". It advertised the writer's care. The real qualification stays: neither Anthropic nor CIRG says it, and the reasoning is tied to "the bound above".
- "The magnitudes that exist are different kinds of number." This described a figure that mixed kinds instead of fixing it. It went with the old figure.
- "in every parameter set" after "FIPS 203 and 204 fix n at 256". The legend already says it, and the word budget needed the room.

Headline: the draft's "The new quantum lattice algorithm improves with the ring degree ML-KEM and ML-DSA hold at 256" opens on a definite referent that a reader from a link does not have. It names no actor, and it reads as a garden path until "hold". New: "A quantum lattice attack from Anthropic gains only as ring degree grows, and ML-KEM and ML-DSA hold the degree at 256". It names the actor without the institution-first, numeric-contrast form of the last five features. "Attack" is CIRG's word. "Only as ring degree grows" rests on CIRG footnote 3 and on paper 1's crossover at fixed degree. The `<title>` is now "A lattice attack that gains only with ring degree".

Dek: kept the writer's detail and fixed "sampling from lattices" to "Gaussian sampling on lattices" (p. 49). The Unicode superscript ⁴ and ⁰ render from a fallback font in the italic serif, so "2¹⁰⁴⁰⁰" displayed as a broken glyph run. The dek now writes "two to the power 10,400". nb-meta and the rendered dekline match. For the same reason, every Unicode superscript in body prose is now `<sup>`.

The rank paragraph was flatter than the register in the voice guide. It now states the premise and the consequence in two short sentences. No borrowed exemplar phrasing found, and no briefing sentence lifted from the commission. The headings do not repeat the recent "<Thing> <verb>s <number>" form.

## The experience

Fig. 2 was the main problem. One linear "exponent of 2" axis carried four kinds of number: attack costs in two different cost models (2^107 is quantum core-SVP for Kyber512, 2^287 is refined classical gates for Kyber1024), CIRG's floor, a lattice rank, and a copy count for rotations of Z^1024, a problem no standard uses. The axis and the eye placed the new attack's cost near 2^10400, which no source states. The m = 1024 marker invited readers to tie it to ML-KEM-1024. Rebuilt as a per-set dot plot of costs only. It shows the designers' quantum core-SVP key-recovery estimates for all six sets (107, 112, 166, 165, 232, 229 bits, from Kyber Table 4 and Dilithium Table 1). Arrows from 2^1000 mark CIRG's floor for ML-KEM-512 and ML-DSA-44, and the caption says CIRG gives no figure for the larger sets. The 2^10400 rank is now in prose as a size. The 2^840 figure is out of the piece. The prose before the figure now quotes CIRG's floor, and the prose after it reads the gap.

The step-bound equation overflowed and clipped at phone width (k_*^4 and the ceiling were cut off). It is now stacked on two lines. Rendered with `nb preview` and Playwright at 390 and 1280 px, in light and dark: no horizontal overflow, both SVGs legible, no collisions. The exponent in the Lean sentence no longer wraps mid-expression.

What the piece gives beyond its sources: it locates the attack's advantage in the one parameter the standards never move, and it shows that the only magnitudes for n = 256 are floors, both from the paper's own inequality and the standards' tables. That matches the writer's original-work sentence, minus the 2^840 marker. The headline now states that claim with an actor.

## Edits

- Headline, nb-meta title and `<title>` rewritten as above.
- Dek: "sampling from lattices of rank above 2¹⁰⁴⁰⁰" became "Gaussian sampling on lattices whose rank exceeds two to the power 10,400" (meta and dekline).
- Equation: added β^C, stacked on two lines with `gathered`. Legend: C "at least 1", new β entry.
- Rank sentence rewritten to cite k_*^4 <= ln m_* and C >= 1, giving a floor of k_*^8 at any degree.
- "in every parameter set" cut from the FIPS sentence.
- Fig. 1 caption: "improves to the right" became "gains on lattice reduction to the right".
- Section 3 opening: CIRG's 2^1000 footnote moved ahead of the figure and split into two sentences.
- Fig. 2 rebuilt as a per-set dot plot (single cost model) with CIRG floor arrows. The rank and 2^840 markers were removed, and the caption and locators were rewritten.
- Added "The gap at the smallest sets runs from 2^107 to past 2^1000. Paper 1's own magnitude is a size." before the 2^10400 sentence.
- CIRG "key question" quote restored to its full clause.
- Cut "The formula suggests..." and "That reading is mine...". Kept the attribution as "Neither Anthropic nor CIRG says this."
- Comparator sentence corrected. The CI duration is attributed to the configuration.
- "No outside rebuild had turned up" became "had been published".
- Closing sentence corrected: the Lean statements begin at n = 2^29 or 2^30 and give no cost at n = 256.
- Unicode superscripts in prose replaced with `<sup>`. The SVG row labels were reordered in the DOM so the proof does not read them as a caps placeholder run.
- `nb stamp`: 1,198 words, 13 sources, 5 minutes.

Proof: `nb check ... --series feature --repo /home/user/the-nightly-build` (also with `--check-links`) gives BLOCK 0, WARN 0, PUBLISHABLE. The count is close to the 1,200 ceiling, so any later addition needs a cut.

## Decision

approve. Every publication-blocking fault (the dangling headline, the misleading figure, the clipped quote, the wrong Lean claim) could be fixed from the record and the primaries, and the argument stands as drafted.
