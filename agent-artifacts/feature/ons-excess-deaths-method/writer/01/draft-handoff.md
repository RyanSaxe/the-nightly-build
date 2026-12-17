# Writer handoff: feature/ons-excess-deaths-method (01)

## Original work

The ONS's December 2026 comparison workbook shows that the Working Days model raises UK 2022
excess deaths by 4,306 (10%), almost all of it in the Jubilee and funeral months, and moves every
later year's total with its bank-holiday count. The ONS article never reports that annual effect,
and its 2024 options paper had built its holiday test to avoid it. The article derives the
annual and weekly figures, shows by week how the effect arises (the holiday-week dip is filled
while the catch-up surplus that follows stays), and sets it against the ONS's own stated
preference.

## Proof

`nb check ... --series feature --repo /home/user/the-nightly-build` (links included):
`BLOCK: 0`, `WARN: 0`, verdict PUBLISHABLE. Stamped at 1,154 words, 5 min, 8 sources.
No warnings left on purpose.

Visuals checked in `nb preview` with Playwright (system Chrome at /usr/bin/google-chrome, since
the bundled Playwright browser was missing) at 390px and 1280px, in light and dark. The page
does not scroll sideways. Table 1 scrolls inside its wrapper on a phone, as the runtime intends.
Chart PNGs are on fixed light paper by house design.

## Decisions taken without asking

- The word count covers all rendered text, including the sources list, citation numerals and
  equation TeX. To stay under the hard 1,200 ceiling I shortened source titles, simplified the
  equation to `log E[D] = log P + Xβ + γW`, and cut some material: the OSR 2023 critique, the
  blog's "most strongly across every measure" line, the baseline echo of 2022's holidays in
  later Junes and Septembers, and the 2024 ordinary-week detail. The BIC table answers the
  blog's overstatement without quoting it.
- Evidence locator correction: the record gives the UK's largest weekly revision (2025 week 17)
  as Table_1 row 2884. The row is 2883, and 2884 is week 18. The values in the record are right.
  The article does not use this figure.
- The record reads the ONS Figure 3 data as showing no clear catch-up after single spring
  holidays. The ONS text says Figure 2 shows "a clear catch-up effect following single or double"
  holidays. The article gives only the Figure 3 numbers (10,309 against 10,269) and presents them
  as the ONS's own data supporting its choice, which is fair to both readings.
- "Weeks 13 to 15 held it in recent baseline years" draws on calendar dates (Good Friday in
  weeks 13 to 15 in 2021 to 2024) that I worked out from ONS week numbering. The record states it
  without citing a source, and it carries no citation in the article.
- The 7,722 figure (how much wider the 2022-to-2024 gap becomes) is derived as 4,306.2 + 3,415.9
  from Table_3 column K.

## Open questions

None blocking. The split of the 4,306 into genuine registration timing and artefact cannot be
made without the ONS coefficients, and the article says so.
