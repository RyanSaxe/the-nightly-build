# Evidence record: feature/ons-excess-deaths-method (researcher 01)

**Fallback: does not apply.** The ONS article of 16 December 2026 is a full
method change. It tests four alternatives against the current model, publishes
the data behind eleven figures, and ships a workbook comparing current-model and
Working Days expected deaths for every week, month and year from 2022 to 2025.
The comparison covers the UK, its countries, the English regions and both sexes.

**Candidate original contribution (from the data):** The new baseline raises the
UK's 2022 excess-death count by 4,306, from 42,700 to 47,007 (10%), and June
and September 2022 account for 6,275 of the change. Those are the months of the
one-off bank holidays for the Platinum Jubilee and the Queen's funeral. The ONS
article never reports this annual effect. It comes from a model that, unlike the
OHID alternative the ONS's own 2024 review paper credited with preserving annual
totals, lets a year's bank-holiday count move its expected deaths.

**Summary.** The evidence is strong on what the new model changes and by how
much. The ONS workbook gives both models' expected deaths side by side, to the
cell, and the article gives the holiday mechanism and the model comparison. The
change concentrates in holiday weeks. Weekly revisions reach 13.7% of expected
deaths (UK, week 17 of 2025), and nine UK weeks flip the sign of their excess.
The volatility the ONS calls "substantially" reduced falls by 37% for the UK when
measured as the standard deviation of week-to-week changes in excess deaths, but
by only 9% in Scotland. Annual totals also move: 2022 excess rises by 4,306 and
the 2024 and 2025 deficits deepen by 3,416 and 2,653. Two points cut against the
ONS's framing. First, its own BIC data show the Working Days model fitting
Scottish monthly data worse than the current model in 80 of 84 months, which
sits badly with "performs strongly across both timescales and all UK nations".
Second, Scottish registrations show almost no dip in the weeks of the St
Andrew's Day and Scottish summer bank holidays, but the model cuts expected
deaths in those weeks anyway. The thin part is causation. Without the model
coefficients, which the ONS does not publish, nobody can say how much of each
annual revision is a genuine registration effect and how much is a holiday
effect that should net out within the year. Every "excess" figure below is
derived by the researcher as deaths minus expected deaths. The workbook
publishes deaths and expected deaths, not excess.

## Orchestrator decisions taken without asking

- I treated the brief's "outputs from that method across UK countries" as the
  workbook `estimatingexcessdeathsdec2026update.xlsx`, the only file on the
  dataset page. The superseded February 2024 workbook (29.2 MB) was not
  downloaded. For the earlier method change I relied on the February 2024
  article's own Tables 1 and 2.
- I counted the 16 December 2026 ONS blog by the Head of Mortality Statistics as
  a primary for ONS claims, since it is the ONS describing its own method.
- I did not contact NRS or council registration services to find out whether
  Scottish register offices close on St Andrew's Day. That is recorded under
  Limits.

## Sources

### S1. ONS methodology article, December 2026

```text
URL:         https://www.ons.gov.uk/peoplepopulationandcommunity/healthandsocialcare/causesofdeath/articles/estimatingexcessdeathsintheukmethodologychanges/december2026
Kind:        primary. The ONS authors and owns the method, the tests and the recommendation.
Establishes: firsthand: the holiday problem, the five models tested, the BIC comparison, the recommendation, retained choices (COVID exclusion, age groups), and the plan to implement in early 2027.
Paraphrase:  Expected deaths come from quasi-Poisson regression. The current model assumes five working days per week, includes no holiday adjustment, and uses population as an offset. The Working Days model keeps the current model and adds the actual number of working days in each week (or month) as a predictor. Register offices close on public and bank holidays, so deaths are registered later. Holiday weeks show fewer deaths than expected and later weeks show more. Movable holidays such as Easter fall in different weeks each year, which makes the period being estimated inconsistent with the historical baseline. Four alternatives were tested against the current model for E&W, Scotland and NI, 2017 to 2023: Working Days; Double bank holiday Catch-up (redistributes days lost over double holidays evenly to the next two weeks); All bank holiday Catch-up (two-week catch-up after doubles, one-week after singles); and the Person-years working days model, which uses log person-years working days as the offset and is what OHID uses. The ONS recommends Working Days as the most consistent across weekly and monthly series and all nations, and because it "aligns directly with the administrative reality that register offices close". Catch-up effects appear in the descriptive analysis, but modelling them "did not consistently improve statistical performance". Its confidence intervals cover uncertainty in expected deaths only, not variation in observed deaths.
Locators:    Notice (implementation in early 2027); Section 1 Main points; Section 2 "The impact of public and bank holidays"; Section 5 "Models tested", "Model evaluation", "Results" (Figures 1 to 11), "Monthly model comparison", "Summary of results and recommendation"; Section 6 (COVID adjustment, age groups); Section 7 (uncertainty intervals, subnational breakdowns).
Quote:       "Monthly data are also used by the Office for National Statistics (ONS) to derive published annual totals." (Section 5, Monthly model comparison). This is the article's only mention of annual totals.
Quote:       "explicitly modelling these catch-up effects did not consistently improve statistical performance across weekly and monthly estimates. The Working Days model therefore offers a simpler approach without assumptions about the timing or extent of delayed registrations." (Section 5, Summary)
Quote:       "Months with only a single public or bank holiday were excluded from catch-up adjustment because any registration delays are likely to be absorbed within the same month" (Section 5, Monthly model comparison)
```

Statistics status: "official statistics in development" (Section 1). Contact
team as printed: Population Life Events.

### S2. ONS dataset, December 2026 (the comparison workbook)

```text
URL:         https://www.ons.gov.uk/peoplepopulationandcommunity/healthandsocialcare/causesofdeath/datasets/estimatingexcessdeathsintheukmethodologychanges
File:        https://www.ons.gov.uk/file?uri=/peoplepopulationandcommunity/healthandsocialcare/causesofdeath/datasets/estimatingexcessdeathsintheukmethodologychanges/current/estimatingexcessdeathsdec2026update.xlsx
Kind:        primary. The ONS's own model outputs, with deaths data from ONS, NRS and NISRA.
Establishes: firsthand: registered deaths, current-model expected deaths with 95% CI, Working Days expected deaths with 95% CI, and their difference, weekly (Table_1), monthly (Table_2) and annual (Table_3), 2022 to 2025, for UK, E&W incl. non-residents, England, nine English regions, Wales, Scotland, NI, by sex.
Paraphrase:  Column layout. Table_1 and Table_2: A Area, B Sex, C Year, D Week/Month, E Deaths, F current expected, G and H current lower/upper 95% CL, I Working Days expected, J and K WD lower/upper CL, L "Difference in expected deaths estimate". Table_3: A Area, B Sex, C Year, D Deaths, E current expected, F and G CL, H WD expected, I and J CL, K difference. Header row 6, data from row 7. Column L/K = current minus WD (checked: max error 1.4e-12), so a positive difference means the new model expects fewer deaths and finds more excess. Monthly rows sum exactly to Table_3 for 2022 and 2023, and within 3 deaths for 2024 and 2025, where the monthly figures are stored as integers.
Locators:    Sheets Cover_sheet, Contents, Notes (notes 1 to 10), Table_1 (5,616 data rows), Table_2 (1,296), Table_3 (108). Rows for 2022-23 come first for all areas, then 2024-25 (e.g. UK monthly 2024 starts at Table_2 row 655).
Quote:       Note 6: "Counts of death registrations may not exactly match those previously published." Note 8: "Estimates from the current method may not exactly match previously published estimates of excess deaths."
```

Dataset page also carries a correction dated 2 August 2024, which belongs to the
February 2024 edition: weeks 52 and 53 had been estimated with a six-year rather
than five-year baseline "because of a human error".

### S3. Chart data behind Figures 1 to 11 of S1

```text
URL:         S1 page; each figure's "Download this chart .csv" link, e.g. https://www.ons.gov.uk/generator?uri=/peoplepopulationandcommunity/healthandsocialcare/causesofdeath/articles/estimatingexcessdeathsintheukmethodologychanges/december2026/4497491e&format=csv
             Figures 1 to 3 (interactive) data: https://www.ons.gov.uk/visualisations/dvc3704/Fig01/data.csv (likewise Fig02, Fig03)
Kind:        primary. ONS data published with its article.
Establishes: firsthand: mean weekly registrations by week type (Figs 1 to 3); weekly excess deaths under all five models for E&W, 2017-2019 (Fig 4, chart id 3aafdfa3) and 2022-2023 (Fig 5, 4497491e); BIC per reference week (Figs 6 to 8: 5a59f1eb E&W, df5f45b4 Scotland, 75e89d92 NI) and per reference month (Figs 9 to 11: 39cefaee E&W, 5eb94ca5 Scotland, 23e0a099 NI), 2017-2023.
Paraphrase:  See Numbers. Each CSV has a header row at line 7 with columns: current, Working Days, Double catch-up, OHID, All catch-up.
Locators:    S1 Section 5, under each figure.
```

### S4. ONS methodology article, February 2024 (the method being refined)

```text
URL:         https://www.ons.gov.uk/peoplepopulationandcommunity/healthandsocialcare/causesofdeath/articles/estimatingexcessdeathsintheukmethodologychanges/february2024
Kind:        primary. The ONS's own description of the model the December 2026 change modifies, and of the five-year average it replaced.
Establishes: firsthand: the current model's specification, the five-year baseline with a one-year lag, COVID-period exclusions, bottom-up additivity, how annual totals and annual CIs are built, and the old-versus-new comparison from 2011 to 2023.
Paraphrase:  Replaced the five-year average of registered deaths with a quasi-Poisson model of age-specific rates (age, coarse age, sex, region, linear trend, week or month of year, age by season, population offset). The monthly model includes the number of weekdays in the month. It "does not adjust for bank holidays". Each model is fitted to five years of data with a one-year lag; e.g. January 2024 is estimated from February 2018 to January 2023. Annual totals are sums of monthly estimates. Annual CIs come from separate annual models, assuming the same coefficient of variation. Weeks and months where COVID was the underlying cause of at least 15% of UK deaths are excluded: April-May 2020 and November 2020 to February 2021 (monthly), weeks 14-22 2020 and week 45 2020 to week 8 2021 (weekly). Section 7 listed modelling public holidays as future work but warned it "may be challenging to apply this consistently across UK countries" because "some public holidays and registration office closures are determined locally in Scotland and Northern Ireland".
Locators:    Section 1; Section 2 "Statistical modelling" (para on monthly model and weekdays; para on five-year baseline); Section 3 "Calculation of excess deaths", "Confidence intervals", "Accounting for the coronavirus (COVID-19) pandemic", "Producing estimates..." (annual models); Section 4 Tables 1 and 2; Section 5 Figure 4; Section 7 bullet on public holidays.
```

### S5. UKSA Methodological Assurance Review Panel paper EAP216, 12 November 2024

```text
URL:         https://uksa.statisticsauthority.gov.uk/wp-content/uploads/2024/12/EAP216-Excess-mortality-options.pdf
Kind:        primary. The ONS's discussion paper to the UK Statistics Authority's methodology panel. The ONS authored it about its own method.
Establishes: firsthand: why holidays were left out in February 2024, the first Easter-only tests, and the ONS's own stated preference for adjustments that leave annual totals unchanged.
Paraphrase:  Holidays were not adjusted for because individual register offices in Scotland and NI "may close on days that are different from the nationally designated public holidays", and the ONS chose UK-wide consistency "at the expense of optimality in any specific country". In monthly data most holidays fall in the same month every year and are absorbed by the seasonal term. The exceptions are Easter and one-off holidays, and the 2022 Jubilee is cited. The Easter test removed holidays from the month's working days and then added catch-up back "leaving the overall net effect of the adjustment to be neutral across April and May, as required". It found Easter adjustment beat no adjustment for 98.1% of months in E&W, 75.0% in Scotland and 85.9% in NI, under a three-week catch-up. Of OHID's person-working-days offset it says: "An advantage of this approach is that it preserves the annual estimates of excess mortality (it simply 'moves' some expected deaths between neighbouring periods)". Easter adjustment changed annual excess for 2018 from +522 to -3,904 and for 2019 from -34,408 to -30,771. It also records that by week 38 of 2024, 444,865 deaths were expected in E&W, more than the 444,099 registered in the same weeks of 2020, giving cumulative 2024 excess of -32,114.
Locators:    Section 1 executive summary; Section 2 (2024 year-to-date figures, p.1); Section 6 "Accounting for public holidays", subsections Issue, Options (pp.12 to 15), Impact (p.15), footnote 3 (all compared specifications had the same number of coefficients).
Quote:       "An advantage of this approach is that it preserves the annual estimates of excess mortality (it simply “moves” some expected deaths between neighbouring periods)" (Section 6, Options, p.15)
Quote:       "These large swings in estimated excess mortality are an artifact of the current methodology not accounting for calendar-based changes in registration activity, not a real-world event that would require a public health response." (Section 6, Issue, p.13)
```

### S6. ONS blog, 16 December 2026: "Improving excess death estimates: why bank holidays matter"

```text
URL:         https://blog.ons.gov.uk/2026/12/16/improving-excess-death-estimates-why-bank-holidays-matter/
Kind:        primary for what the ONS claims about its method. Author David Mais, "Head of Mortality Statistics at the ONS" (as printed).
Establishes: firsthand: the ONS's public framing, one worked example, and the implementation date.
Paraphrase:  About 10,000 deaths a week are registered in E&W. No single approach performed best on every measure. All models improved on the existing method. Working Days was selected as the model that "performed the most strongly across every measure". For weeks 16-19 of 2025 (Easter and early May), the current model found 4,823 fewer deaths than expected in E&W and the Working Days model 2,265. The method goes on the weekly deaths dashboard from January 2027, with NRS and NISRA implementing at the same time. The changes "will not fundamentally alter our understanding of excess deaths".
Locators:    sections "Registrations take a holiday" and "Working on Working Days".
```

The weeks 16-19 figures check against S2. Table_1, E&W incl. non-residents,
2025, rows 3194-3197: current excess sums to -4,822.6 and Working Days to
-2,264.5.

### S7. ONS blog, 4 April 2025: "Excess deaths – our continued work towards a better understanding"

```text
URL:         https://blog.ons.gov.uk/2025/04/04/excess-deaths-our-continued-work-towards-a-better-understanding/
Kind:        primary. ONS statement of plans. Author Dr Vahé Nafilyan OBE, "deputy director for the health division, ONS".
Establishes: firsthand: that the holiday refinement followed the November 2024 MARP and was announced for 2025. Also lists age groups, uncertainty and subnational breakdowns as further work.
Paraphrase:  Current models count weekdays but not bank holidays, "when registration offices are closed and any deaths have to be registered at a later date". Periods affected include Christmas and Easter. Working towards Accredited Official Statistics status.
Locators:    sections "Further improvements", "Accounting for public holidays".
```

### S8. OSR review of excess deaths reporting, 13 February 2023

```text
URL:         https://osr.statisticsauthority.gov.uk/publication/osrs-review-of-excess-deaths-reporting/
Kind:        primary for the regulator's findings. The Office for Statistics Regulation is the UK Statistics Authority's regulatory arm and writes about ONS from outside its production team.
Establishes: firsthand: the regulator's 2023 critique that led to the February 2024 change: different bodies (ONS, OHID, CMI) produced different excess figures for 2022, the ONS had not explained its method choices, and the ONS "must review its methods".
Paraphrase:  For England, week 1 to 25 of 2022, ONS excess was 2,985 and OHID's 894. For weeks 26 to 52 the figures were 29,961 and 29,478. OSR asked ONS to engage users openly, explain uncertainty, and explain what it means by "expected deaths". It noted 2022 deaths were 6.3% above average while ASMRs were 0.7% below.
Locators:    sections "Measuring excess deaths" (Figures 1 and 2), "ONS monthly excess mortality measures", "Reporting excess deaths in the future".
Quote:       "While there isn’t one definitive right answer on what the expected number of deaths should be, users should be supported in understanding this."
```

No OSR publication specific to the December 2026 change was found.

### S9. OHID, "Excess mortality within England: post-pandemic method"

```text
URL:         https://fingertips.phe.org.uk/documents/excess-mortality-within-england-post-pandemic-method.htm
Kind:        primary. OHID describes its own model, which is the "OHID model" tested in S1.
Establishes: firsthand: how OHID handles working days, and why its approach keeps annual totals fixed.
Paraphrase:  Exposure is an offset of person-working-days. Each month's population is divided by the total working days in the calendar year and multiplied by the working days in that month. The year's exposure is therefore unchanged and only redistributed between months.
Locators:    "Statistical modelling" para (offset: person-working-days); section on monthly denominators ("Deaths are almost exclusively registered on working days...").
```

### S10. GOV.UK bank holidays (calendar data)

```text
URL:         https://www.gov.uk/bank-holidays (data: https://www.gov.uk/bank-holidays.json)
Kind:        primary. The government's own calendar for each UK jurisdiction.
Establishes: holiday dates used to interpret the workbook.
Paraphrase:  E&W bank holidays: 2022 = 10 (incl. 2 June Spring, 3 June Platinum Jubilee, 19 Sept State Funeral of Queen Elizabeth II), 2023 = 9 (incl. 8 May coronation), 2024 = 8, 2025 = 8. Scotland: 11, 10, 9, 9 (2 January, first-Monday-of-August summer holiday and St Andrew's Day; Good Friday but no Easter Monday). St Andrew's Day fell on 30 Nov 2022, 30 Nov 2023, 2 Dec 2024 (substitute) and 1 Dec 2025 (substitute). NI: 12, 11, 10, 10 (St Patrick's Day; Battle of the Boyne, 14 July in 2025).
Locators:    JSON divisions "england-and-wales", "scotland", "northern-ireland".
```

### S11. GOV.UK "What to do after someone dies: register the death"

```text
URL:         https://www.gov.uk/after-a-death/register-the-death
Kind:        primary. Government guidance on the legal deadline.
Establishes: that registrations are deferred, not lost: deaths must be registered within 5 days (8 in Scotland) of confirmation, "This includes weekends and bank holidays".
Locators:    page body, line beginning "Register the death within 5 days".
```

### S12. Scottish Borders Council, Public holidays page (single council)

```text
URL:         https://scotborders.gov.uk/council-2/public-holidays
Kind:        primary for one council's practice.
Establishes: that at least one Scottish council closes most services on St Andrew's Day. This cuts against reading the flat Scottish St Andrew's weeks as "offices stayed open".
Quote:       "The majority of our services are closed on the early May bank holiday and the St Andrew's Day bank holiday."
```

## Contradictions

1. **"Strong across all nations" vs the ONS's own Scottish monthly BIC.** S1
   (Summary) says the Working Days model "performs strongly across both
   timescales and all UK nations". S6 says it "performed the most strongly
   across every measure" and that "all the models improved on our existing
   methodology". S1's Figure 10 data (chart 5eb94ca5) show the current model
   with the lowest BIC in 58 of 84 Scottish months and Working Days lowest in 3.
   Working Days beats the current model in only 4 of 84 months, and mean BIC is
   16,272 for current against 16,295 for Working Days. S1's own caption for
   Figure 10 concedes the current model "generally shows better model fit" in
   Scotland. Working Days is never the best monthly model in NI (OHID 68
   months, current 16) and is best in only 7 of 84 E&W months (OHID 58). It is
   the best weekly model in Scotland (360 of 365 weeks) and NI (316 of 365).
   In E&W, All bank holiday Catch-up is best in all 365 weeks. The ONS's real
   case is consistency (never the worst), not "most strongly across every
   measure". S6 overstates S1.

2. **The blog's Easter window flatters the change.** S6 reports E&W weeks 16-19
   of 2025: excess moves from -4,823 to -2,265. Widen the window to weeks 13-20
   (S2 Table_1 rows 3191-3198) and the Working Days total is more negative than
   the current model's: -4,699.8 against -4,187.0. The new model moves deficit
   out of the Easter weeks into weeks 13-15, which held Easter in baseline years
   but not in 2025. It redistributes the deficit and does not remove it.

3. **The ONS's 2024 preference for annual neutrality vs the model chosen.** S5
   designed its Easter adjustment to be "neutral across April and May, as
   required". It praised OHID's offset because "it preserves the annual
   estimates". The chosen Working Days model has no catch-up term. S2 Table_3
   shows annual expected deaths moving with the year's bank holidays: UK 2022
   -4,306 (10 E&W holidays), 2023 -586 (9), 2024 +3,416 (8), 2025 +2,653 (8).
   S1 does not mention the annual effect. S1 also concedes that single-holiday
   delays "are likely to be absorbed within the same month". In June and
   September 2022 the model still cuts expected deaths by 8.4% and 4.6%.
   **Counter-evidence, to state fairly:** S1's own descriptive figures (S3,
   Figs 1-3) show no clear catch-up after single spring holidays. Spring
   single-holiday weeks average 8,441.91 registrations against 10,501.24 in
   non-holiday weeks, and the two following weeks average 10,308.73 against
   10,268.54 for "other non-bank holiday weeks". So the lost day's registrations
   are not visible in the next fortnight. S11's legal deadline means they must
   be registered eventually. The data cannot say when.

4. **The Scottish holiday calendar vs Scottish registrations.** S4 and S5 warned
   that Scottish and NI register offices may close on days other than the
   national holidays. S1 says it used "national public and bank holiday
   calendars ... accounting for differences across the UK" and does not
   revisit the warning. In S2, Scottish weekly registrations dip sharply in the
   Good Friday week of 2024 but barely, or not at all, in the St Andrew's Day
   and summer bank holiday weeks. The model nonetheless cuts expected deaths in
   those weeks by 2.5% to 4.8% (see Numbers, "Scottish holiday weeks"). Counts
   are small (about 1,100 to 1,300 a week), so noise of several per cent is
   normal. S12 shows at least one council closing on St Andrew's Day. This is
   a pattern worth one sentence, not a finding.

5. **2022 excess under the current model differs between ONS publications.** S4
   Table 2 gives UK 2022 excess of 43,456 under the then-new model. S2 Table_3
   row 7 implies 42,700 (657,256 - 614,555.6) under the same "current" model.
   Note 8 of S2 attributes this to updated registration data. Population
   estimates were also revised (S2 Note 7). Use S2 for any comparison with the
   Working Days figure, so that the 4,306 is like for like.

6. **Interval widths are inconsistent between models and years.** S2 Table_3
   row 7, UK 2022: current CI 603,241-625,870 (width 22,628), Working Days
   604,600-615,899 (11,300). Row 61, UK 2024: current 705,181-708,152 (2,971),
   Working Days 705,456-714,707 (9,251). England 2024 (row 73): Working Days
   expected 583,704 sits outside the current model's CI of 580,382-580,959.
   S1 Section 7 says intervals cover only uncertainty in expected deaths. Do
   not use the intervals to argue a revision is or is not "significant".

## Numbers

All S2 references are sheet, Excel row and column. "Excess" = Deaths minus
Expected, computed by the researcher. "Diff" = current minus Working Days
expected (S2's own column).

### Annual (S2 Table_3, all people)

```text
Figure: UK 2022 deaths 657,256; current expected 614,555.6; WD expected 610,249.4; Diff +4,306.2
Owner:  S2 Table_3 row 7, cols D, E, H, K
Scope:  deaths registered in the UK, calendar year 2022; annual = sum of monthly
Figure: UK 2022 excess 42,700 (current) vs 47,007 (WD), +10.1%
Owner:  derived from S2 Table_3 row 7
Scope:  as above
Figure: UK 2023 excess 10,899 (current) vs 11,485 (WD); Diff +586.2
Owner:  S2 Table_3 row 8
Scope:  2023
Figure: UK 2024 deaths 648,947; current expected 706,666; WD 710,081.9; Diff -3,415.9; excess -57,719 vs -61,135
Owner:  S2 Table_3 row 61
Scope:  2024
Figure: UK 2025 deaths 650,477; current expected 689,295; WD 691,947.8; Diff -2,652.8; excess -38,818 vs -41,471
Owner:  S2 Table_3 row 62
Scope:  2025
```

Annual revision by country, as Diff / current expected (S2 Table_3):

| Area | 2022 | 2023 | 2024 | 2025 | Rows |
|---|---|---|---|---|---|
| UK | +0.70% (+4,306) | +0.09% (+586) | -0.48% (-3,416) | -0.38% (-2,653) | 7, 8, 61, 62 |
| E&W incl. non-residents | +0.70% (+3,768) | +0.09% (+538) | -0.52% (-3,206) | -0.40% (-2,439) | 13, 14, 67, 68 |
| Wales | +0.42% (+143) | +0.06% (+21) | -0.48% (-182) | -0.39% (-145) | 43, 44, 97, 98 |
| Scotland | +0.73% (+441) | +0.06% (+38) | -0.14% (-93) | -0.21% (-139) | 49, 50, 103, 104 |
| Northern Ireland | +0.59% (+97) | +0.05% (+10) | -0.63% (-117) | -0.41% (-76) | 55, 56, 109, 110 |

Every country moves the same way in every year. No country reverses the annual
sign. Scotland's 2024 revision is proportionally the smallest (-0.14%).

Scale for the 2024 figure: by week 38 of 2024, E&W expected deaths (444,865)
exceeded registrations in the same weeks of 2020 (444,099). S5 p.1 records this
and calls the high expectation "broadly in line" with low 2024 ASMRs. So the
large 2024 deficit predates the holiday change and belongs to the February 2024
model.

### Monthly, UK, both models (S2 Table_2, rows 7-30 for 2022-23, 655-678 for 2024-25)

| Month | Deaths | Current exp. | WD exp. | Diff | Diff % | Excess cur. | Excess WD |
|---|---|---|---|---|---|---|---|
| 2022-03 | 56,779 | 56,582.9 | 57,070.8 | -487.9 | -0.9 | 196 | -292 |
| 2022-04 | 52,322 | 47,725.3 | 47,260.4 | 464.9 | 1.0 | 4,597 | 5,062 |
| 2022-05 | 55,095 | 46,651.4 | 48,731.1 | -2,079.7 | -4.5 | 8,444 | 6,364 |
| 2022-06 | 50,456 | 47,381.4 | 43,394.1 | 3,987.3 | 8.4 | 3,075 | 7,062 |
| 2022-09 | 51,733 | 49,507.2 | 47,219.5 | 2,287.7 | 4.6 | 2,226 | 4,514 |
| 2023-05 | 54,244 | 53,007.1 | 50,039.6 | 2,967.5 | 5.6 | 1,237 | 4,204 |
| 2023-06 | 53,158 | 50,331.9 | 51,147.3 | -815.4 | -1.6 | 2,826 | 2,011 |
| 2023-09 | 49,010 | 50,242.8 | 50,908.4 | -665.6 | -1.3 | -1,233 | -1,898 |
| 2024-03 | 52,770 | 59,011 | 56,571 | 2,440 | 4.1 | -6,241 | -3,801 |
| 2024-04 | 56,268 | 57,397 | 59,804 | -2,407 | -4.2 | -1,129 | -3,536 |
| 2024-06 | 48,361 | 51,346 | 52,366 | -1,020 | -2.0 | -2,985 | -4,005 |
| 2024-09 | 47,175 | 54,212 | 54,880 | -668 | -1.2 | -7,037 | -7,705 |
| 2025-03 | 55,339 | 57,541 | 58,528 | -987 | -1.7 | -2,202 | -3,189 |
| 2025-04 | 52,645 | 56,972 | 56,278 | 694 | 1.2 | -4,327 | -3,633 |
| 2025-06 | 50,539 | 52,226 | 53,244 | -1,018 | -1.9 | -1,687 | -2,705 |
| 2025-09 | 50,387 | 54,293 | 54,648 | -355 | -0.7 | -3,906 | -4,261 |
| 2025-11 | 51,614 | 54,851 | 55,552 | -701 | -1.3 | -3,237 | -3,938 |

The full 48-month UK series is in Table_2 at the rows given. Every month not listed
has |Diff| under 1%. 2022 decomposition: June +3,987 and September +2,288 sum to
6,275. May -2,080 offsets part of it, because the Spring bank holiday moved out
of May into 2 June 2022 (S10). May, June and September net to +4,195, which is
97% of the year's +4,306. Only one UK month changes the sign of its excess:
March 2022 (row 9), +196 to -292.

Mechanism readable from the table (researcher's inference, not stated by the
ONS): one-off holidays act twice under the current model. They depress their
own month. Then they sit in the five-year baseline (S4: months m-12 to m-71),
depressing expected deaths for that calendar month in later years. June shows
this in 2023, 2024 and 2025 (-1.6%, -2.0%, -1.9%) and September in 2023, 2024
and 2025 (-1.3%, -1.2%, -0.7%). Under the current model the baseline carries the
2022 Jubilee and funeral until 2027.

### Weekly (S2 Table_1)

```text
Figure: largest single-week revision, UK 2025 week 17 (Easter Monday 21 April): current exp. 13,731.0, WD 11,849.3, Diff +1,881.7 (13.7%); deaths 10,807; excess -2,924 -> -1,042
Owner:  S2 Table_1 row 2884
Scope:  UK, week ending Friday 25 April 2025
Figure: UK 2024 week 18: Diff -1,533.1 (-12.3%); excess +168 -> -1,365 (sign flips)
Owner:  S2 Table_1 row 2832
Scope:  UK, week ending 3 May 2024. No holiday in 2024; early May bank holiday fell in week 18 in most baseline years (e.g. 2021, 2022, 2023)
Figure: Queen's funeral week, UK 2022 week 38: deaths 10,063; excess -1,058 -> +52; Diff +1,109.9 (10.0%); following week 39 excess +1,324 -> +1,309 (barely changed)
Owner:  S2 Table_1 rows 44, 45
Scope:  UK, weeks ending 23 and 30 Sept 2022
Figure: Jubilee week, UK 2022 week 22: deaths 7,896; excess -1,394 -> -591; Diff +802.2 (8.6%); week 23 rebound +1,911 -> +1,897 (unchanged)
Owner:  S2 Table_1 rows 28, 29
Scope:  UK, weeks ending 3 and 10 June 2022
Figure: sign flips in weekly excess, 2022-2025: UK 9 of 208 weeks; E&W 11; Scotland 6; NI 7. Weeks with |Diff| > 5% of expected: UK 21, NI 37
Owner:  derived from S2 Table_1
Scope:  all people, 208 weeks per area
Figure: ordinary weeks carry most of the 2024-25 weekly revision. E&W weeks with no bank holiday: 2024 sum of Diff -6,851.8 over 45 weeks (median -57.7 per week) vs holiday weeks +2,745.6 over 7; 2025: -7,081.4 (median -59.7) vs +3,582.0. In 2022 ordinary-week median was -12.0
Owner:  derived from S2 Table_1 with S10 holiday dates (ONS weeks end Friday; week 1 ended 7 Jan 2022, 6 Jan 2023, 5 Jan 2024, 3 Jan 2025)
Scope:  E&W incl. non-residents. Weekly sums are a separate model from annual totals and do not match Table_3
Figure: Christmas barely moves: UK 2024 week 52 Diff -53.1; 2025 week 1 Diff -82.5
Owner:  S2 Table_1 rows 2866, 2867
Scope:  fixed-date holidays fall in the same week each year and are already absorbed by the week-of-year term (consistent with S5 p.12)
```

E&W weeks 13-20 of 2025 (S2 Table_1 rows 3191-3198), for a chart:

| Week | Deaths | Current exp. | WD exp. | Excess cur. | Excess WD |
|---|---|---|---|---|---|
| 13 | 11,243 | 10,821.0 | 11,555.1 | 422 | -312 |
| 14 | 11,448 | 10,552.3 | 11,881.3 | 896 | -433 |
| 15 | 11,002 | 11,411.3 | 12,349.4 | -409 | -1,347 |
| 16 | 9,362 | 11,986.6 | 10,707.2 | -2,625 | -1,345 |
| 17 | 9,394 | 12,117.2 | 10,374.1 | -2,723 | -980 |
| 18 | 12,488 | 10,473.6 | 11,715.8 | 2,014 | 772 |
| 19 | 9,769 | 11,258.1 | 10,480.4 | -1,489 | -711 |
| 20 | 11,537 | 11,809.8 | 11,879.5 | -273 | -343 |

Holidays (S10): Good Friday 18 April (week 16), Easter Monday 21 April (week
17), early May bank holiday 5 May (week 19).

### Volatility (the ONS says "substantially reduce" but gives no number)

```text
Figure: SD of week-to-week change in weekly excess, 2022-2025: UK 929 (current) vs 582 (WD), -37%; E&W 850 vs 529, -38%; Scotland 95 vs 86, -9%; NI 51 vs 44, -14%
Owner:  derived from S2 Table_1
Scope:  208 weeks per area, all people
Figure: E&W, SD of week-to-week change in excess: 2017-19 current 614, WD 400, Double catch-up 425, OHID 451, All catch-up 410; 2022-23 current 836, WD 542, OHID 474
Owner:  derived from S3 Fig 4 (3aafdfa3) and Fig 5 (4497491e)
Scope:  E&W weekly, 156 and 104 weeks
Figure: E&W cumulative weekly excess, 2017-19: current -33,457, WD -28,707; 2022-23: current 54,098, WD 57,098
Owner:  derived (summed) from S3 Figs 4 and 5
Scope:  sum of weekly excess; weekly sums are not the ONS's annual figures
```

### Model fit (S3, BIC; lower is better)

```text
Figure: share of reference periods where WD beats current: weekly E&W 365/365, Scotland 365/365, NI 365/365; monthly E&W 64/84 (76.2%), Scotland 4/84 (4.8%), NI 50/84 (59.5%)
Owner:  derived from S3 Figs 6-11
Scope:  2017-2023 reference periods
Figure: best model by count: weekly E&W All catch-up 365/365; weekly Scotland WD 360; weekly NI WD 316; monthly E&W OHID 58, Double catch-up 12, WD 7; monthly Scotland current 58, OHID 23, WD 3; monthly NI OHID 68, current 16, WD 0
Owner:  derived from S3 Figs 6-11
Scope:  as above
```

Caveat for the editor: S5 footnote 3 notes that its 2024 candidate models had
equal numbers of coefficients, so BIC there measured fit alone. The December
2026 Working Days model adds a predictor, so its BIC carries a complexity
penalty the OHID offset model does not.

### Holiday mechanism, descriptive (S3, Figs 1-3; E&W mean weekly registrations 2017-2023 excl. 2020)

| Season | Non-holiday week | Single-holiday week | Double-holiday weeks | 2 weeks after single | 2 weeks after double | Other non-holiday weeks |
|---|---|---|---|---|---|---|
| Spring | 10,501.24 | 8,441.91 | 9,749.57 | 10,308.73 | 11,436.27 | 10,268.54 |
| Summer | 9,743.79 | 8,390.83 | n/a | 10,062.67 | n/a | 9,672.93 |
| Winter | 12,731.29 | n/a | 10,787.58 | n/a | 14,755.33 | 12,281.50 |

A single spring holiday cuts the week's registrations by 19.6% (8,441.91 /
10,501.24), close to one in five working days. 95% CIs are in the CSVs
(fig0N_data.csv, columns min and max). Autumn is excluded because only the 2022
funeral fell then.

### Scottish holiday weeks (S2 Table_1; dip = holiday-week deaths vs mean of the two prior weeks)

| Holiday (S10) | Week | Deaths | Dip | WD cut to expected (Diff/current) | Rows |
|---|---|---|---|---|---|
| Good Friday 29 Mar 2024 | 2024 wk 13 | 1,089 | -13.5% | 6.7% | 5011 (prior 5009-5010) |
| Summer BH 5 Aug 2024 | 2024 wk 32 | 1,076 | -2.8% | 2.6% | 5030 |
| Summer BH 4 Aug 2025 | 2025 wk 32 | 1,021 | -3.8% | 2.5% | 5082 |
| St Andrew's 2 Dec 2024 | 2024 wk 49 | 1,230 | +4.4% | 4.8% | 5047 |
| St Andrew's 1 Dec 2025 | 2025 wk 49 | 1,254 | +0.8% | 4.7% | 5099 |

For comparison, NI St Patrick's Day 17 Mar 2025 (week 12, row 5374): 293
deaths, a -19.6% dip, and the model cuts expected by 8.8%. Monthly, Scotland
moves opposite to E&W in December 2024: +2.51% for Scotland (Table_2 row 1170)
against -0.33% for E&W (row 738). In November 2024 it is -3.44% (row 1169),
because the St Andrew's substitute day moved into December.

### Earlier method change (S4)

```text
Figure: UK annual excess, five-year average vs Feb 2024 model: 2019 6,006 vs -34,408; 2022 38,960 vs 43,456; 2023 31,442 vs 10,994
Owner:  S4 Section 4, Tables 1 and 2
Scope:  UK calendar years; the 2023 change was -20,448
Figure: Easter-only adjustment tested in 2024 moved annual excess 2018 +522 -> -3,904; 2019 -34,408 -> -30,771
Owner:  S5 Section 6, Impact, p.15
Scope:  UK, three-week catch-up specification
```

Scale: the December 2026 change to 2022 (+4,306) is about a fifth of the size of
the February 2024 change to 2023 (-20,448).

## Limits

- The model coefficients (the per-working-day effect by country) are not
  published, so the annual revisions cannot be split into a genuine
  registration-timing effect and an artefact. The 2022 claim stands on the
  arithmetic and S5's own design preference, not on a model decomposition.
- Whether registrations lost on single holidays are recovered later in the same
  month could not be established. S3's descriptive data show no visible
  two-week catch-up after single spring holidays. S11 says registrations must
  happen within 5 days (8 in Scotland), but compliance and coroner delays are
  not measured here.
- Register office closure practice in Scotland and NI on St Andrew's Day, the
  Scottish summer bank holiday and the Twelfth was not established. S12 is one
  council, and it closes. No NRS or registrar-specific source was found.
- No OSR, CMI, Royal Statistical Society or academic response to the December
  2026 change was found. It was published the day before this record. The OSR
  critique available is the February 2023 review (S8), which predates both
  method changes.
- The workbook gives no current-versus-WD comparison before 2022. Figures 4 and
  5 (S3) give E&W weekly excess for 2017-19 and 2022-23 under all five models,
  and that is the only earlier comparison.
- The 2024-25 rows in Table_2 and Table_3 are stored as integers while 2022-23
  carry full precision. The reason is not stated.
- The ONS publishes no confidence interval for the Diff column. Interval widths
  in Table_3 are inconsistent between models and years (Contradiction 6).
- "Expected deaths jumped 8.5% from 2023 to 2024" (UK current 651,172 to
  706,666) is a property of the February 2024 model (S5 p.1). It is not part of
  this change and is out of scope apart from context.

## Source assets

```text
Asset: S1 Figure 5, line chart of weekly excess deaths in E&W, 2022-2023, under all five models (PNG at https://www.ons.gov.uk/chartimage?uri=/peoplepopulationandcommunity/healthandsocialcare/causesofdeath/articles/estimatingexcessdeathsintheukmethodologychanges/december2026/4497491e, data in CSV)
Shows: current-model troughs and rebounds around spring holidays against the smoother Working Days line
Crop:  keep the ONS title, legend and source line; a redraw from the CSV showing only current vs WD is clearer than the five-line original
Asset: S1 Figure 2 (interactive, /visualisations/dvc3704/Fig02/), mean weekly registrations in holiday weeks and the two weeks after, by season, with 95% ranges
Shows: the deferral mechanism, i.e. the drop and the catch-up, in one picture
Crop:  interactive only; redraw from fig02_data.csv
Asset: S1 Figure 10, monthly BIC for Scotland, five models (chart 5eb94ca5)
Shows: the current model fitting Scottish monthly data best through 2021, against the article's "all nations" claim
Crop:  keep all five lines and the year axis
Asset: S2 Table_2 (workbook), UK monthly current vs WD expected
Shows: the June and September 2022 spikes in the revision; best as a redrawn bar chart of Diff by month, 2022-2025
Crop:  n/a (data table)
Asset: S5 Figure 8, estimated weekly UK excess in 2011 with the Easter dip and rebound circled (p.13)
Shows: the problem as the ONS first described it to its methodology panel
Crop:  keep the circled weeks and the axis
```

S4, S6, S7, S8, S9, S10, S11, S12: None found worth carrying.

## Discarded

```text
https://www.ons.gov.uk/aboutus/transparencyandgovernance/freedomofinformationfoi/excessdeathsmethodologychanges: FOI-2025-2511 restates the February 2024 method and one week's figures; nothing on holidays
https://www.scotcourts.gov.uk/about-us/news/news/2025/november/scts-arrangements-for-st-andrews-day-public-holiday: courts, not registration; only confirms the 1 Dec 2025 holiday date already in S10
https://www.nrscotland.gov.uk/public-holidays: fetched; no St Andrew's Day registration closure information found on the page
https://www.glasgow.gov.uk/article/9066/Public-Holiday-Closures: returned 403 (gated); not used
https://www.gov.uk/register-a-death: index page only; deadline taken from S11
Yahoo-syndicated Telegraph pieces on the February 2024 method (Heneghan criticism): secondary, concern the 2024 change and 2020 figures, out of scope (COVID retrospective)
```
