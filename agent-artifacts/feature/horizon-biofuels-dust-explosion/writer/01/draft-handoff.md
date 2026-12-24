# Draft handoff: feature/horizon-biofuels-dust-explosion (writer 01)

## Original work

The article runs the CSB's own Appendix F equations across tower strengths and
lines up each safeguard the record engaged against where the CSB's conclusions
carry it. That shows that building venting is the one safeguard the CSB ties to
all three deaths (Finding 7), and the only one that never reaches the probable
cause, a recommendation, a key lesson or the news release.

## Proof

`nb check ... --series feature --repo /home/user/the-nightly-build` (links
included): BLOCK 0, WARN 0, PUBLISHABLE. 1,171 words against a ceiling of
1,200. The count includes SVG labels, equation TeX and the source list, so an
editor who adds text needs to cut the same amount elsewhere.

All four visuals were checked in `nb preview` at 390 px and 1280 px, in light
and dark. The safeguards comparison began as a three-column `nb-table`. On a
phone the runtime's `td.txt` minimum width pushed the key column off screen, so
it is now an inline SVG matrix (Fig. 4).

## Judgment calls the editor should check

- **Fig. 4 shows a finding and the probable cause, and leaves out R1.** I first
  marked R1 as covering equipment ("Engineering Controls") and housekeeping
  ("Fugitive Dust Management") but not venting. That was inconsistent, because
  R1's "Building Design" could cover venting just as well. The prose now says
  exactly that: R1 lists "Building Design" without saying whether it covers
  venting.
- **"Venting appears in none of the nine recommendations, the six lessons or the
  news release."** I checked this as a string search of the report text
  (pp. 98–102) and the release. The release's "explosion prevention and
  protection systems missing" and the probable cause's "outdated equipment that
  lacked explosion safeguards" are generic. The probable-cause phrase is quoted
  so a reader can weigh it.
- **Derived figures, labelled as this paper's:** 19% of 84 m². The Fig. 3 curve
  (chart-1.py, using CSB inputs and NFPA 68 Eq. 8.2.1.1, 8.2.2.3 and ×1.7,
  L/D 2.2). About 25 m² at Pred 2 bar (computed 24.7). The curve stops at
  2 bar. I did not use the researcher's 3.5-bar break-even point, because NFPA
  68's applicability limits were not checked.
- **Page corrections against the PDF:** the evidence record puts Findings 1–8 at
  p. 93, which is right. Findings 13–14 are at p. 94, 16–17 at p. 95, 29–30 at
  p. 96, and R1 at p. 99. The locators use these pages.
- **Victims:** named once as the CSB names them (p. 3), with no ages.
- **Company response:** the article has no clause saying the company has made no
  public response to the report. No source I could cite affirmatively states
  that absence. The contest of the OSHA citation is reported, attributed to OSHA
  via Nebraska Public Media.

## Open questions

None blocking.
