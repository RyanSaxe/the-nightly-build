# Commission: feature/mouse-brain-single-neuron-map

Authorized by `nb duty` on 2026-12-22 (open section). Template `article`. Strict word band
600 to 1,200 words, two to four flexible sections, at least five sources.

## Subject

The BRAIN Initiative Cell Census Network's whole-mouse-brain circuit paper, Mitra et al.,
"The neuronal circuit architecture of mouse brains", Nature, online 16 December 2026
(https://www.nature.com/articles/s41586-026-11381-y, open access), and the companion papers
and data it points to (braincircuits.info, Zenodo 10.5281/zenodo.23669551, the companion
Perspective 10.1038/s41586-026-11366-x).

## Why now

A flagship paper and a multi-paper package published six days ago with open data. Coverage
reports the headline count of mapped neurons and not how those neurons were obtained.

## Angle to test

Provisional, for the researcher to confirm or break: the map's unit has moved from the
tracer injection, which labels whatever cells sit near the needle and so spills into the
neighbouring area (the scout's reading of the paper: one prelimbic injection landed 43% in
prelimbic cortex and 30% in a neighbour, another 46% and 34%), to the single reconstructed
neuron placed in a shared coordinate frame. The bottleneck is no longer imaging but tracing
and proofreading: on the scout's reading, about 200,000 neurons imaged whole, about 25,000
reconstructed and about 10,000 proofread by hand. The feature shows that funnel, the
pipeline that produces it, and what single-neuron data shows that region-to-region matrices
could not.

If the paper's own numbers do not support the funnel or the injection-spill reading, follow
what they do support and tell me before the writer starts. Every figure must come from the
paper or its data, never from a press release.

## Reader

The press reader: CS and mathematics, ML systems in production, no neuroscience assumed.
Define a tracer injection, a reconstruction, proofreading, the Common Coordinate Framework
and any brain region named. The ML angle (automated soma detection and tracing, human
proofreading as the label bottleneck) is welcome where the paper supports it and must not
become the piece.

## Visuals

Build each section around a visual: the imaged-reconstructed-proofread funnel by method,
the stacked bar of where injections landed, the pipeline as a drawn mechanism, coverage by
brain region. The writer chooses; inline SVG with theme variables or `nb chart` from the
paper's tables, or a captured figure where the original shows it best.

## Boundaries

No general history of connectomics beyond one sentence. No claims about the human brain.
Not the fly or mouse electron-microscopy connectomes except as a one-sentence contrast with
a cited source.

## Neighbours in this edition

The daily brief (news and technology) and a reinforcement-learning lesson on recurrent
policies. The brief has been told to avoid this paper.

## Recent patterns to break

The last six feature headlines were each a single declarative sentence with a past-tense or
present-tense verb and a named actor and a mechanism ("A noise filter exposed the flaw…",
"E. coli selected for fast growth learned to…", "LiteLLM's proxy checked…"). Deks lean on a
long sentence with a figure and a comma clause ("Because every…, one quick pull…"; "Halving
the time…took away…, and 40,000 generations later…"). Recent section headings are
past-tense event narration; this piece's headings should be steps of an argument.

## Model and effort record

Researcher: inherited model (policy "capable"), effort high. Writing coach: inherited,
low. Writer: inherited, high. Editor: inherited, high.

## Decisions after research (orchestrator, round 01)

- Angle reframed on the researcher's evidence: the paper's claim is a move from the
  region-to-region connectivity matrix to one shared coordinate frame that holds tracer
  injections and single neurons together, with the single neuron as the new resolution.
  Do not write that single neurons replaced injections; the paper says injections remain
  the primary mesoscale method, and that reconstructions give potential connectivity only.
- Funnel: show the paper's three consortium totals (about 200,000 imaged, an estimate;
  about 25,000 reconstructed; 10,000 proofread) and, separately, what the 25,000 are made
  of (4,107 brain-wide projection neurons with full axons against 20,905 local tracings),
  from Fig. 2a–h. Do not present the 15,441 automated / 9,571 split as a finding; the
  paper does not state it. Drop "by method" for imaged and proofread counts.
- The injection spill rests on two injections stated in the text. Show both as they are,
  with the unitemized remainder labelled as such, and say they are two examples.
- Rival counts (Perspective's "more than 100,000"; Fig. 1b's ~10^5; ~800,000 in the Brain
  Image Library at different proofreading stages) and the CCF share (text "over 90%",
  figure 86.8%) must be reconciled in the prose or a note, not silently picked.
- The "why now" stays the publication date and open data; do not claim coverage missed
  the funnel.
