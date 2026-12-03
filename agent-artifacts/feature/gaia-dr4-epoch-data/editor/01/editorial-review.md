# Editorial review: feature/gaia-dr4-epoch-data (editor/01)

## Correct

Thesis, read from the draft alone: DR4 publishes the per-transit astrometric
records for 2.79 billion sources, and DPAC's own orbit searches took in only
about 4 percent of them, so the rest are open to anyone's fit. Under it:
(1) a record is one along-scan coordinate, and proper motion, parallax and an
orbit add into the w series; (2) a companion shows up as the residual of the
single-star fit and goes away when an orbit term is added; (3) DPAC's orbit
pipelines took about 118 million and 5.8 million sources, with an acceleration
fit on all of them, and the outputs are candidate counts with stated
contamination; (4) the 5.28-year baseline limits long-period companions.

All four held. I opened all twelve printed hrefs (each returned 200 and landed
on the document) and read past the quoted passages. Breaks and fixes:

- "Typically ten" CCD measurements. Hernández et al. section 5 says "nine or
  ten". Changed to nine or ten, one from the sky mapper and the rest from the
  astrometric field.
- Keplerian against arc. Documentation 11.2.1 gives a full Keplerian when the
  period "does not exceed the mission duration, or when the covered orbital arc
  provides sufficient leverage", and an arc when the period is "significantly
  longer". The draft drew the line exactly at the baseline. Narrowed to "up to
  about that length" and "much longer".
- "Cannot possibly aim at completeness, because equal-mass twins give zero
  signal." Section 4.4.9.2 gives distance, period and masses as the general
  reason and twins (equal mass-to-light ratio) as an example. Twins are now an
  example, and the "because" is gone.
- DR3 comparison. The DR3 page's 169,227 counts orbital astrometric solutions of
  every type, while DR4's 3,421,010 is the `Orbital` type alone. The ratio
  stands (20.2, rechecked) but the sentence now names both scopes. Table 11.1's
  section column points `Orbital` to 11.2.4.3, the unresolved-binary module, so
  the attribution the writer flagged is supported. I cite 11.2.1 beside it.
- The 118 million. The draft cited the exoplanet paper for the other pipeline's
  input. DPAC's binary-stars story page (CU4, in the evidence record) gives
  118.5 million for the same pipeline. I added it as a source next to Sahlmann.
- "First" claim. The opening now says DR4 is the first Gaia release to publish
  individual position measurements for stars. That matches the researcher's
  scoping (DR3 had solar-system epoch astrometry) and Hernández's wording.
- Dek. "DPAC's binary-orbit pipeline ran on about 118 million ... and the epoch
  rows of the rest are public too" left out the exoplanet pipeline, and the
  "too" was wrong because every source's rows are public. Rewritten (see Edits).
  2,793 million less 118 million is 2.675 billion, printed as 2.7 billion.
- Fig. 3's third bar showed an output (14,253,041 passed), but the caption
  called every bar an input. The label and caption now say what that bar is.
  Shares rechecked: 4.22, 0.21 and 0.51 percent.

Arithmetic I redid: 129,625,750,708 / 2,793,008,451 = 46.4; 3,421,010 /
169,227 = 20.2; 5.2 × 9.55e-4 = 4.97e-3 au, which is 0.50 mas at 10 pc and
0.050 mas at 100 pc; 106.5° at 60″/s is 106.5 minutes; 5.28 / 11.86 = 0.45.
Jupiter's 5.2 au, mass ratio and 11.9-year period are textbook values and stay
uncited. The parallax-uncertainty comparison is labelled per source and stays
as scale only.

Fig. 2 did not hold. It was a synthetic simulation with no script in the
bundle and no evidence-record entry, so its rms values (2.0 and 0.3 mas) could
not be checked. Its caption described a "five-parameter fit", which the
commission bars for DR4 because DR4's standard solution has six parameters.
The "nine-parameter" fit only works with eccentricity and periastron fixed,
and the caption did not say so. The evidence record already names DPAC's own
Gaia BH3 figure (binary-stars page, Figure 3, CC BY-SA 3.0 IGO) as the asset
that shows this mechanism on real Gaia transits. I captured it with
`nb asset image`, cut it into its four panels without resampling so it stacks
on a phone, and replaced the synthetic figure. The prose now reports its
residuals as the record does: up to about 15 mas under the single-star model
and a few tenths of a mas under the binary model. This ends the five-parameter
problem, and the last section's ExoPlanetLab sentence now refers back to an
orbit the article has already shown.

Kinds. Under the researcher's test (a primary owns the claim), ExoPlanetLab
(Hobbs) and the Epochalypse paper (Yahalomi et al.) are primary for the results
they are cited for, their own tool's validation and their own simulation
finding. As secondaries they would have been supplying a number (1.4 sigma),
which a secondary may not do. Both are relabelled primary, with their authors
named in the source labels. No source in the piece is presented as independent
corroboration of another. ESA's release page (s1) is cited only for the date
and the releasing parties, for which it is primary.

## Reads well

What went:
- "Beyond those input lists the rows are public, and so are the tools." The
  opening clause was wrong (all rows are public), and with the nouns stripped
  the rest reads "and so are the tools". I deleted it. The paragraph now starts
  on gaiasupdate.
- "next to the per-source summaries of earlier releases": the sentence was
  restating its own scope. It went when I cut the opening down to three
  sentences.
- "The community tool": the record does not support "community", and the author
  is named in the source. Replaced with "an open-source orbit fitter", which the
  abstract says.

What I lifted:
- The opening announced the release, and the finding arrived in its fourth
  sentence. It now states the finding in three sentences, as the series asks.
- "A Jupiter at 5.2 au" read as a hypothetical planet. It is now Jupiter, with
  its mass ratio and the reflex radius in one chain, in the register the voice
  guide asks for.
- The last sentence ("A Jupiter ... so DR4 sees an arc of it") is now the
  arithmetic itself: 5.28 years covers less than half of an 11.9-year orbit.
  The sentence before it now glosses the Epochalypse quote.
- Glosses added where a term first appears: milliarcseconds, parsecs, Gaia
  magnitude, "AL" in the captured panels. "P < 10 d" became "periods under
  10 days". "(RA, Dec) pair" became "pair of sky coordinates". "Mass functions"
  became "compatible with a planet-mass companion".

Recent record: the headline is a plain present-tense claim with no possessive
party and no antithesis, and the dek is a two-clause sentence rather than one
of the three molds. Neither copies the patterns in the commission notes. The
four headings are each built differently. The piece does not use the
"report's own tables qualify its headline" frame.

## The experience

The page now has two drawn figures and one source figure. Fig. 1 draws the
geometry and the sum of motions, Fig. 2 shows that mechanism on a real star in
DPAC's own fit, and Fig. 3 puts the pipeline inputs on one linear scale.
Checked in Chromium at 1100 px and 375 px, light and dark: no horizontal
overflow and no console errors other than the file-URL catalog fetch. The
captured panels read at phone width once they are stacked. The white source
panels sit acceptably on the dark theme. Fig. 3's citations now run in order.

What the piece gives beyond its sources: it draws the chain from one along-scan
coordinate to a fitted orbit, then puts the input lists of DPAC's companion
pipelines on one linear scale against all 2.79 billion epoch series, which no
source does. That matches the writer's original-work sentence except for the
synthetic star, which is now DPAC's Gaia BH3. The headline, the largest claim
in the piece, holds: Hernández et al. use "individual position measurements"
for exactly these tables.

Optional, not blocking, for the orchestrator: Sahlmann et al. section 6 and the
binary-stars page both say computing cost set the size of DPAC's samples, and
section 6 cites periodograms run on 1.8 billion series in under two weeks on
four nodes. Either would answer "why only 4 percent" in one sentence. Neither
is in the evidence record, so I did not add them.

## Edits

- Dek: "DPAC's orbit searches took in about 118 million of them, and the time series of the other 2.7 billion are open for anyone to fit." (HTML and nb-meta).
- Opening rewritten into three sentences that lead with the finding, with "first" scoped to stars.
- "typically ten" CCD measurements changed to "nine or ten".
- Fig. 1 caption reworded. The drawings are unchanged.
- "(RA, Dec) pair" changed to "pair of sky coordinates".
- Fig. 2: synthetic SVG panels replaced with the four panels of DPAC's Gaia BH3 figure (library/feature/gaia-dr4-epoch-data/gaia-bh3-1..4-*.png), with new alt text and caption.
- Section 2 first paragraph rewritten around Gaia BH3, defining mas.
- Jupiter wobble sentence rewritten, defining pc and Gaia magnitude.
- Keplerian against arc narrowed to the documentation's wording.
- DR3 against DR4 orbit sentence names both scopes, and `Orbital` is attributed to the unresolved-binary pipeline (Table 11.1 with 11.2.1).
- "Binary-orbit pipeline" renamed "unresolved-binary pipeline" throughout, Fig. 3 included.
- Mass-function clause rewritten as "compatible with a planet-mass companion".
- Fig. 3 third label changed to "All-source acceleration fit: 14,253,041 passed, 0.5%". The aria-label and caption were rewritten to match.
- "P < 10 d" quote trimmed and glossed. Completeness sentence: twins now an example, not the reason. Both quoted documents named.
- Opening clause of the last paragraph deleted. gaiasupdate and ExoPlanetLab sentences reworded.
- Epochalypse quote glossed. Closing sentence turned into the baseline-against-period arithmetic.
- Added source: ESA/Gaia/DPAC, Gaia DR4: Binary stars (primary).
- Sources renumbered by first appearance (13 sources).
- s12 and s13 (ExoPlanetLab, Epochalypse) relabelled primary, with author names added to their labels.
- nb stamp run: 1,117 words, 13 sources, 5 minutes.

## Decision

approve. The argument holds, every break was fixable from the record and the
cited documents, and the proof is BLOCK 0, WARN 0, PUBLISHABLE.
