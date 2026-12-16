# Commission: feature/ecoli-doubling-time-limit

Run date: 2026-12-16. Series: Feature (article template, open mode, strict:
600–1200 words, 2–4 flex sections, at least 5 sources). Authorized by
`nb duty` for 2026-12-16. The slug is fixed.

## Story

A Harvard (Paulsson lab) bioRxiv preprint posted about 30 November 2026,
doi 10.64898/2026.11.28.767365, evolved E. coli in turbidostats for roughly
60,000 generations under selection for fast division. Nature ran a news
feature around 10 December. Reported: doubling time fell from about 19 to
16.7 minutes; for roughly the first 20,000 generations growth rose through
biofilm on the vessel walls rather than faster division; halving the time
between transfers removed that route; afterwards independent lines found
similar mutations, and faster cells paid in size, DNA replication and
starvation survival. All of this must be verified against the preprint
itself (figure numbers, exact values, number of lines, protocol).

## Why now and what the piece adds

Reason to read now: the preprint and the Nature feature are within the last
three weeks. The piece's own work: show, from the preprint's own figures and
data, how the measured growth rate separated from the division rate while
cells grew on the walls, and what the protocol change did — i.e., how the
experiment's measured objective was met by a route the experimenters did not
intend, and how they closed it. The audience builds ML systems, so the
parallel with a proxy being optimized is obvious to them; state it once at
most, in plain terms, and keep the piece about the bacteria. Do not turn it
into an essay about reward hacking.

Then: what the post-fix lines show about where the limit on division speed
sits (the costs that accompanied speed), stated only as far as the preprint
supports. Separate what the authors measured from what they interpret.

## Visuals (the feature is built around them)

- A mechanism drawing of the turbidostat (dilution keeps density constant,
  so the dilution rate reads out growth), showing how wall growth seeds the
  liquid and inflates the read-out.
- A timeline or chart of doubling time (or growth rate) over generations,
  marking the wall-growth period and the protocol change, from the
  preprint's data (use `nb asset` to capture a source figure if its data are
  not tabulated; redraw as SVG if they are).
- Optional: a comparison of ancestor vs evolved on the measured costs.

## Boundaries and cautions

- It is a preprint, not peer reviewed: say so once, plainly.
- Prefer the preprint over the Nature feature for every number; use the
  Nature piece for outside comment (named researchers) only.
- Include at least one named outside view, quoted fairly, ideally one that
  questions the interpretation.
- No comparison to Lenski's LTEE beyond one sentence of context, sourced.

## Recent-pattern notes (for writer and editor)

Recent features (pypi-trusted-publishing-malware, rng-seeded-paper-data,
benchmark-leakage-base-models, ercot-data-center-survey):
- Headlines lead with a counted subject and verb ("Most of the X comes from
  one", "A NumPy seed regenerates four columns"). Fine form; avoid "Most of".
- Deks pack a named instance plus a number ("The PLOS One paper, one of 500
  on Blacklight's list, …"). Use a different dek construction.
- Section headings recently alternate full finding-sentences with terse noun
  phrases ("Where the reproductions cluster", "How much of each average
  survives"). Avoid the "Where … / How much …" opener pair.
- Several recent features close on a limit-of-the-system point ("a reviewer
  the owner's account can neither be nor reconfigure"). Close on what this
  experiment established about the bacteria.

## Neighbours in this edition

daily-brief/2026-12-16 (must not run this story),
reinforcement-learning/tuning-and-evaluation-seeds (selection bias in
hyperparameter search). Avoid ML-jargon framing that would make the two read
as the same idea.

## Production record

Policy (balanced, not required): writing-coach capable/low, researcher
capable/high, writer capable/high, editor inherit/high (required). Runtime:
Claude Code subagents on the orchestrator's model at runtime default effort;
no per-call effort control. Recorded as the closest available.

## Corrections and decisions after research (orchestrator, 2026-12-16)

The evidence record governs where it differs from the Story section above.

- Corrected: during the 4-hour-transfer phase planktonic growth rate fell
  (about 5%, Fig. 1G), it did not rise. Wall attachment did not inflate any
  doubling-time measurement; all doubling times come from planktonic cells in
  separate plate readers. What attachment changed was the selection: attached
  cells escape the dilution that removes liquid, so the vessel rewarded
  adhesion, which cost growth. The angle is therefore: the selection the
  experimenters built rewarded a behaviour that made cells slower at the trait
  they were selecting for, until shortening the transfer interval (about
  generation 19,000, 4 h to 2 h) removed that route; growth then rose to
  16.73 ± 0.10 min by 60,000 generations.
- Revised visuals: (1) a mechanism drawing of how dilution and chamber
  transfer act on liquid versus attached cells, and why the transfer interval
  decides whether attachment pays (Supplementary Note 2's model, as far as the
  record supports it); (2) the doubling time / growth rate trajectory over
  generations with the interval change marked, from the preprint's data or a
  captured figure. Do not draw a measurement-inflation mechanism.
- "Where the limit sits" is dropped. The preprint does not locate a limit:
  growth was still rising at 60,000 generations, and the one candidate
  bottleneck tested (DNA replication) was ruled out by the authors. Report
  only what the record supports about traits that changed on the way, with
  the record's cautions (size increase is not framed as a cost; replication
  slowed in one of two populations tested).
- Outside-voice requirement dropped: no outside researcher has commented on
  the preprint in reachable coverage. The Duke preprint (Hamrick et al., You
  lab, 15.9 min via a synthetic circuit) may appear as a rival result on the
  same question, framed as a separate claim and not as a response to this
  work. Both are preprints; say so.
- Affiliations as the record gives them (Paulsson at Harvard Medical School;
  Porse and Steel at Oxford).
- Headline and dek must not say "limit" or "speed limit".

## Decision on the source floor (orchestrator)

ThePrint is not cited. The fifth source is Schavemaker and Lynch 2022 (eLife),
which owns the flagellar energy-cost figure; the orchestrator verified it and
added it to evidence.md as an addendum.
