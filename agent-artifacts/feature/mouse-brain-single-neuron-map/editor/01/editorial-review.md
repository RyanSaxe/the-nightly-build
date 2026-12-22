# Editorial review: feature/mouse-brain-single-neuron-map (editor/01)

## Correct

Thesis, from the draft alone: the BICCN flagship proposes mapping tracer
injections and single traced neurons into one coordinate frame in place of the
region-to-region matrix, and with imaging counted as done, tracing and
proofreading now set how many neurons that frame holds. Under it:

1. Injections aimed at one region spill into neighbours, so a matrix row filed
   by target is coarse. Held. Flagship "Mesoscale projections" para 4 gives 43%
   PL / 30% ILA and 46% PL / 34% ACA, "not uncommon", "false concreteness". One
   break: the draft attached "false concreteness" to the matrices' boundaries.
   The paper says it of atlas regions. Recast as a separate sentence.
2. The funnel is roughly 200,000 imaged (an estimate), 25,000 traced, 10,000
   proofread, and 4,107 of the 25,000 are brain-wide. Held against
   "Single-neuron reconstructions" paras 1 and 2 and the Fig. 2 caption.
   Recomputed: 1 in 8, 1 in 20, 19,965/25,012 = 79.8%, 21,704/25,012 = 86.8%,
   panel sums 4,107 and 20,905.
3. One region row averages several projection classes. Held against Wheeler et
   al. (abstract, Fig. 4 text) and flagship Fig. 6c. One break: the flagship
   says the presubiculum result "challenges" the null hypothesis. The draft had
   "rejecting", which is Wheeler's own verb. Changed to "challenging", since the
   sentence is attributed to the flagship.

Points from the brief:

- "Primary method ... in larger vertebrates" is verbatim ("Mesoscale
  projections", para 1). The draft's sentence could be read as saying mice are
  excluded. The same paragraph goes on to the consortium's thousands of mouse
  injections, so I added "and the consortium added thousands of them in mice".
  That puts the scope in place without reading anything into the quote.
- 15,441: Liu et al. Results (SEU-D15K) and Methods ("Tracing local
  morphology") show a fully automatic APP2/neuTube pipeline with automatic
  pruning, validated against the 1,876 curated neurons' dendrites by feature
  distribution. So "automatically ... as a population, not tree by tree" stands.
  I made the denominator explicit ("Of those 19,965"). The 9,571 subtraction
  does not appear and nothing implies it.
- Closer: "until it is traced and checked" contradicted the article's own Liu
  sentence, because the 15,441 went into the frame without per-tree checks. Now
  "until someone traces it". "Roughly four times the 25,000" claimed more
  precision than "approximately 10^5" allows. Now "against the 25,000 done so
  far".

Hrefs: all ten opened. The NIH address 301-redirects to
nih.gov/news-and-media/news/..., which I printed. The Zenodo concept DOI lands
on records/25204330. The BIL banner text matched on 22 December. `--check-links`
passes. Kinds: all primaries are documents by the owning authors, or a portal
or repository describing itself. NIH was the only secondary and is now cut (see
below). No independent source is claimed.

## Reads well

Cut:
- "Most of the 25,000 are local tracings", from the intro. It said ahead of time
  what section 4 shows, and it sat between two sentences about the coordinate
  frame.
- "Coverage is uneven: primary visual cortex has 772 projection neurons and no
  local tracings." It was a stray fact, and no step of the argument used it.
- The NIH press-release correction (two sentences and source 9). It corrected
  coverage, not the paper. It also had to go to bring the piece under the
  1,200-word band once the figures were drawn as SVG.
- "with 30% and 34% in a neighbouring area" repeated Fig. 1. Now "close to a
  third in a single neighbour".

Lifted: the CAR paragraph now ends on the paper's own finding that
single-annotator tracings had "numerous instances of erroneously connected or
missing neurites". The case that proofreading sets the count rests on that
sentence, and the draft left it out. The intro's last sentence now names what
the space holds and why tracing limits it, so the third heading has something
to stand on. Fig. 4 now names D19 in the prose, and the caption says how to read
oval size and pink labels.

Headline: the draft ("Some 200,000 mouse neurons imaged, 10,000 proofread by
hand") has no finite verb and no actor, so it fails spec/headlines.md. Now
"BRAIN Initiative labs have proofread about one in twenty of the mouse neurons
they imaged". It has an actor and a verb, and its surprise is the article's own
ratio. It breaks the recent pattern by using the present perfect and a ratio,
with no mechanism clause. The dek was "The BICCN's Nature summary drops...".
"Drops" overstated a proposal, and the acronym was undefined at that point. Now
"Their Nature summary argues for placing ... instead of a region-to-region
wiring table". It has no figure and no comma clause, unlike the recent deks.
Headings were already argument steps and stay.

## The experience

Both `nb chart` PNGs rendered 324 CSS px wide on a 390 px phone, which put their
text at about 6.5 px. Caption text is about 14 px. I redrew both as inline SVG
on a 400-unit viewBox with theme variables, which gives 9.7 to 10.5 px text on a
phone and follows dark mode. Their data matches the deleted scripts and the
evidence record. Fig. 1 marks the unitemised remainder with dashed boxes. Fig. 3
puts each label above its bar. The Fig. 6c capture now scrolls sideways on a
phone at a minimum width of 30rem. Its labels are about 10 px and D19 with its
hypothalamic targets is in the first view. On desktop it shows whole. I checked
all four figures at 390 and 1280 px in light and dark. There is no horizontal
page scroll.

Beyond its sources: the piece sets the paper's scattered counts side by side.
The reader sees that four fifths of the 25,000 are one panel of mostly automatic
dendrite tracings, that about one imaged neuron in twenty has been proofread,
that neither PL injection was half in PL, and that one matrix row averages five
classes. This matches the handoff's original-work sentence.

## Edits

- Headline, `<title>` and nb-meta title rewritten (actor and verb).
- Dek rewritten in the header and nb-meta.
- Intro para 2: "every labelled population" changed to "tracer injections";
  "Most of the 25,000 are local tracings" cut; last sentence recast; locator
  narrowed.
- Fig. 1: chart-1.png replaced by inline SVG. Caption now explains the dashed
  boxes.
- Injection section: neighbour figures trimmed; "These are two examples, not a
  survey" shortened to "They are two examples"; "false concreteness" reattached
  to atlas regions.
- "Primary method" sentence: "in mice" scope added.
- Skeletonization sentence aligned with the Conclusions wording.
- CAR paragraph tightened; single-annotator error quote added.
- "Only 4,107 of the reconstructions" changed to "Of the 25,000 reconstructions,
  4,107".
- Fig. 3: chart-2.png replaced by inline SVG. Caption now reads "by panel", not
  "by imaging method".
- Liu sentence: "Of those 19,965" added.
- VISp coverage sentence cut.
- Presubiculum: class labels introduced; "One class alone" changed to "Only
  D19"; "rejecting" changed to "challenging".
- Fig. 4: wrapped in an overflow-x div with min-width 30rem; caption adds oval
  size and pink labels.
- NIH sentences and source 9 cut; BIL renumbered to 9.
- Closer: 10^5 sentence de-precisioned; BIL described as the consortium's
  repository, with a flagship citation added; last sentence changed to "until
  someone traces it".
- chart-1.py/.png and chart-2.py/.png removed from the article folder (no longer
  referenced).
- `nb stamp`: 1,197 words, 9 sources, 5 min.

## Decision

Approve after direct edits. The argument holds on the evidence, and every break
was fixable from the record and the sources.
