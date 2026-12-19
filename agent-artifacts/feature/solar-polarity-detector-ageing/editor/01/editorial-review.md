# Editorial review: feature/solar-polarity-detector-ageing (editor/01)

## Correct

Thesis, from the draft alone: MAGiDiff's no-prior variant gets the field's sign right 86.7% of the time without the date, and its ultraviolet images carry a clock, but no experiment in the paper tests whether that variant reads the clock. Claims under it:

1. The filtergrams carry sign information (48.7% for ±B against 86.7% for no prior), and separate ResNet-50s recover hemisphere (94.7%) and cycle (98.5%) from them. Held. I checked Table 1 and Sec. 4.3.1 in the arXiv PDF I downloaded (2609.40043v1). The 6,294 samples, the three pass rates, both classifier figures and the 304/1700 Å ablation sentences match. 86.7 − 48.7 = 38.0.
2. The 304 Å channel's loss of sensitivity gives the classifier a clock, and if MAGiDiff used the V10 table that clock separates 2016 from 2024 but not the cycle boundary. Held. I fetched the V10 table and recomputed: 304_THIN on 1 May 2010 is 0.10250 × (1 − 0.001566 × 38) = 0.0964. On 1 January 2016 it is 0.01090 × (1 − 0.000418 × 245) / 0.0964 = 10.2%. From 18 June 2018 it is 0.00569 / 0.0964 = 5.9% with zero slope. 1700 Å bottoms at 0.02655 / 0.03445 = 77.1%. Boerner et al.'s "factor of almost 3" (abstract) and NOAA's December 2019 minimum both check.
3. No reported experiment ablates 304 Å on the polarity model or splits its accuracy by year or cycle, and the cross-cycle result cannot stand in. Held, and I tested it hard as the brief asked. I read Sec. 4.3, 4.3.1, 4.3.2, 4.6, 5 and searched the appendices for every polarity figure. The ablation sentence reads "We retested the network", where the network is the cycle classifier. The only per-period polarity number is Sec. 4.6's 89.7%, from a model given the true indicator and trained with sign-flip augmentation "while leaving the UV/EUV inputs and latitude channel unchanged". Nothing splits Table 1 by year.
4. A default to one cycle's Hale pattern could reach 86.7% without a clock. Held as stated: the paper gives no 2016/2024 composition of the test set. I changed "most test samples" to "the large majority", because a model that is near chance or worse in one year needs well over half the samples from the other to reach 86.7%.

Breaks and fixes:

- **The paper's hedge was attached to the wrong claim.** The draft quoted "Channel ablations provide evidence that the network may be doing this" as the authors' conclusion that the polarity model reads the clock. In Sec. 4.3.1, "the network" is the cycle classifier and "this" is picking up the amplified noise. For the polarity model the authors give a suspicion ("Our suspicion was…"), and then supply the prior because inferring the cycle "from instrument-specific degradation, is less robust than providing it as input directly". I moved the quote into the 304 Å section, right after the noise mechanism, and attributed it to the cycle classifier. I closed the classifier paragraph with the authors' reason for handing MAGiDiff the cycle, which the evidence record's S2 paraphrase already carries. This also makes the piece fairer to the authors, since they never claimed the link the draft had them hedging. The evidence record (summary and contradiction 2) and the commission share the misreading. The orchestrator should correct it for later roles.
- **The test was claimed to do more than it can.** The dek said a year split "would show whether their model works out the date from a fading extreme-ultraviolet channel". The close said a year split or the 304 Å rerun would distinguish a fading-detector clock from a one-cycle default. A year split tells a model that knows the cycle from one that assumes one. It cannot say where the knowledge came from, and only the 304 Å rerun on the polarity model tests that. I narrowed the dek, the opener's last sentence, the final heading and the closing paragraph to assign each test what it can show. This narrows to the record. It does not hide thin reporting.
- **Fig. 1 drew signs it could not support.** The caption said "conceptual", but the drawing put + on the northern leading spot in cycle 24. The record does not establish that, and I believe it is the reverse of what was observed. I redrew it with filled and hollow spots for opposite polarities, added a legend, and rewrote the aria-label and caption so the figure no longer commits to a sign.
- **Fig. 3 put the wrong number on a link.** The Hale's-law link carried the hemisphere classifier's 94.7%, which is a separate network, not the polarity model. The number that shows a model with cycle and latitude assigns the sign is MAGiDiff's 92.7%, and the label now gives that. "304 Å blanked" became "304 Å at its mean", the paper's operation. I made the same change in the opener and the close.
- **The 1700 Å table cell overstated.** It read "no effect" against the paper's "virtually no effect". It now reads "almost none", and the caption keeps the exact words.
- **Headline label.** "Never tests whether its model reads the date" could be read as a claim about the shipped model, which is handed the date by design. It now reads "reads the date off the images".
- **Citations.** I opened every href. The Hale DOI redirects to scixplorer.org, which puts up a bot check and returned 405, so I pointed it at the ADS scan the researcher read (articles.adsabs.harvard.edu/pdf/1925ApJ....62..270H, a 200 PDF). IOP returns a Cloudflare 403 to curl but serves the article title page to a browser. Springer, NOAA, sohoftp and arXiv land directly. I removed "Fig. 15" from the arXiv locator, since the article no longer uses it. All `data-nb-kind="primary"` labels hold: s1 and s2 are one paper in two versions, and the piece claims no independent source.

## Reads well

- Cut "Flip every field vector and the filtergrams do not change". The opener already says it.
- Cut ", with the cycle in the 304 Å channel" from the classifier paragraph. The table shows it and the next section explains it.
- Cut "That fits the ablation." It restated the sentence before it.
- Cut the sentence on the older calibration's 2× difference and the drift in the corrected mean, and with it source 7. It complicates the authors' mechanism without bearing on whether the polarity model reads any clock, and the article was over the ceiling after the fixes. The 304 Å rerun the close names would catch either kind of clock.
- "The result supports what the authors claim, that…" became "It supports the authors' claim that…".
- "never run" became "never tested", for a link in a diagram.

I found nothing lifted from the briefing files or from the voice guide's quoted passages, and no opener, dek or heading built like the last eight features in `nb history`. Most of the prose is already in the guide's register: short, the instruments' nouns, one clause of definition per term.

## The experience

At 390 px and 1280 px in light and dark, Fig. 1, the table, Fig. 2 and Fig. 3 render with no overlap and no sideways scroll (scrollWidth equals the viewport in all four). The new Fig. 1 legend sits clear of the grid. The Fig. 3 label fits left of the side route's dashed line. Fig. 2 matches the record's computed series point for point. Its caption names the V10 table and states that the post-2018 segment is a modelled constant, as the commission required. The chart PNG keeps a white panel in dark mode. It is legible, and I left it.

What the piece gives beyond its sources: it sets each of the paper's controls against two routes to the 86.7% and shows which link each one tests. The clock link is untested, and each of two reruns settles one half of the question. That matches the handoff's original-work sentence, with the second half now split correctly.

## Edits

- Headline and `<title>` / nb-meta title: added "off the images".
- Dek (nb-meta and dekline): rewritten to what a year split can show.
- Opener: "blanking" became "replacing … with its average"; the last sentence now names both reruns.
- Section 2: deleted the sign-invariance sentence (repeated the opener).
- Fig. 1: +/− glyphs replaced with filled and hollow spots, a legend added, the viewBox height raised to 240, aria-label and caption rewritten.
- Section 3: cut the 304 Å clause. Replaced the misattributed "may be doing this" quote with the authors' reason for supplying the prior, citing s2.
- Table: "no effect" became "almost none".
- Section 4: "dates the image" became "would date the image". Added the "may be doing this" quote, attributed to the cycle classifier, citing s1. Cut "That fits the ablation." Cut the older-calibration sentence.
- Fig. 3: "304 Å blanked: 50%" became "304 Å at its mean: 50%". The Hale's-law label changed from the hemisphere figure 94.7% to "with cycle and latitude given, 92.7%".
- Final heading: now "A year split and a 304 Å rerun would settle it".
- Section 5: "never run" became "never tested"; "Its images" became "Its training images"; "most test samples" became "the large majority of test samples"; tightened the authors'-claim sentence; rewrote the closing paragraph to assign each rerun its question.
- Sources: removed s7 (Oliveira e Silva) and set nb-meta sources to 6. Repointed the s3 href to the ADS scan. Dropped "Fig. 15" from the s2 locator.
- nb-meta words: 1180.

Proof after edits, with links checked: BLOCK 0, WARN 0, PUBLISHABLE. Engine word count 1,180.

## Decision

approve. The argument stands, and every break was fixable from the paper and the record. The orchestrator should correct the evidence record's and commission's reading of "may be doing this" before any later role relies on it.
