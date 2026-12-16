# writer handoff: feature/ecoli-doubling-time-limit (01)

## Original work

Fig. 1 puts one 4-hour transfer cycle and one 2-hour cycle on the same clock,
computed from the preprint's own protocol parameters, so a reader can count
the dilutions that pay a wall-dwelling cell against the single transfer that
punishes it, and see that halving the interval took away six of the nine
payments while leaving the penalty and the growth costs untouched. The
preprint states the dilution means and the model algebra in two places and
draws neither.

## Proof

`BLOCK: 0 / WARN: 0 / verdict: PUBLISHABLE` on the brief's exact command, with
links checked. Words 1197 of 1200, 5 sources, 5 min read. No warnings left.

## Fifth source (resolved by orchestrator decision)

- Added Schavemaker and Lynch, eLife 2022 (PMC9323006) as source 4, kind
  primary. It is cited in the trait table's motility row for "about 10% of the
  energy budget", which the orchestrator addendum supports (5.0% to build plus
  5.2% to run, Table 1 combined 10.2%). The Reuveni ribosome paper moves to 5.
  The PMC URL passed link checking.
- To stay inside the band I cut the sentence introducing the selection
  coefficient, shortened the Fig. 3 caption to "Five lineages, before and after
  the change", dropped "A floor exists somewhere." from the closing paragraph,
  and changed "without a pause" to "nonstop". No claim was lost.
- Grant et al. 2021 and Lenski 2023 are still cited through the preprint, for
  the size row and the LTEE sentence. If the editor wants the owning documents
  there as well, that needs another researcher pass.

## Evidence notes the editor should know

- The commission's two corrections are honoured. Growth fell during the 4-hour
  phase; no measurement-inflation story appears anywhere, and the piece says
  plainly that doubling times come from free-floating cells in separate
  readers.
- Nothing claims the experiment located a limit. The closing section reports
  the traits that changed, carries the authors' own reading of each in the
  table's third column, and notes that growth was still rising at 60,000
  generations.
- The size row is not framed as a cost, the replication row is labelled as two
  populations tested, and the starvation trade-off is given with its three
  degrees of freedom.
- The Duke result is framed as a separate claim, not a response, and both
  papers are identified as preprints.
- No outside comment appears, per the dropped requirement.
- "Limit" and "speed limit" appear in neither the headline nor the dek.

## Visuals

All three were inspected with `nb preview` and Playwright at 390 and 1280 CSS
px, light and dark, at device scale 2–3. Horizontal overflow is 0 at both
widths in both themes. Fig. 1 is an inline SVG on theme variables; its labels
sit clear of the traces at phone width. Fig. 2 and Fig. 3 are `nb asset` PDF
crops of the preprint's Fig. 1B–C and Fig. 1D–G, both keeping the generation
axis, the 4 h / 2 h dashed marker and the printed annotations the record said
must survive the crop. The annotated equation renders through KaTeX with its
five terms colour-keyed to the legend.
