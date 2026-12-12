# Draft handoff: feature/ercot-data-center-survey (writer 01)

## Original work

The article sorts the survey's 184.3 GW by who has checked each commitment
behind it. ERCOT's Batch Zero audit covers site control, collateral and, for 57
loads, equipment and customers. Developers' unverified answers cover known
customers, on-site generation and off-site contracts. Neither the report nor the
audit sorts it this way. Fig. 3 and the closing paragraph show the result.

## Proof

`nb check ... --series feature --repo /home/user/the-nightly-build`, links
included: BLOCK 0, WARN 0. 1,191 words, inside the strict 600-1200 band, so
there is little room for additions. The count includes captions, SVG text and
the source list.

No warnings left.

## Choices the editor may question

- **Fig. 1 puts two populations on one axis.** It shows survey gross peak (bars)
  next to utility-reported data-center load from the April forecast (line,
  S6 slide 3). The report forbids direct comparison with Batch Zero data
  (p16), not with the TSP forecast. The prose says the survey's population is
  narrower, which is why its total is smaller. Record peak is drawn as a
  dashed legend trace.
- **The 44-54% and 45% figures sit side by side.** The first is approved loads'
  monthly peak draw (S11). The second is surveyed Large Loads' expected annual
  energy utilization (S1 p34). The report pairs them itself (pp29, 34). The
  prose names each measure and does not divide one by the other.
- **The two tables were replaced.** Each `txt` cell has a 14rem minimum width,
  so both tables scrolled sideways on a 390px phone and hid their key column.
  The measures are now a stat strip with prose definitions. The checks are a
  two-panel SVG (Fig. 3) that stacks on a phone. All visuals were checked at
  390px and 1280px, in light and dark themes, through `nb preview` and
  Playwright. There was no horizontal page scroll and no console errors.
- **Left out on purpose:** the Webber quote (a second-hand retelling via DMN and
  the FT), the 17 December PUCT meeting, the 131 GW by-2028 figure, the
  35%/11% "all capacity" split, the gas rows of Fig B.3.3 (not charted, so the
  unconfirmed segment readings are not used), SB 6 and water.
- **Option A is given only as endpoints** ("would have cut the 2032 total to
  201.7 GW"). The "32%" wording is not used (Contradictions 8).

## Open questions

None blocking. One judgment call: the headline leads with the customer
finding, and generation and Batch Zero go in the dek and body. If the
orchestrator wants the headline to carry the whole checked/unchecked sort, the
dek would need rewriting to match.
