# Evidence record: feature/ercot-data-center-survey (researcher 01)

The record supports the commission's structure, with three corrections. The
first measure checks out: respondents' 2032 gross peak demand (184.3 GW) is
2.02 times ERCOT's record 91,134 MW hourly peak, and their requested grid
demand (177.4 GW) is 1.95 times it. The second claim needs softer wording.
Backup is "about half" of the 185.0 GW of on-site nameplate capacity (93.2 GW,
50.4%), the report's own words, so "most" overstates it. Primary generation
for normal operations is a third (60.4 GW). Of the 256 sites whose nameplate
covers their 2032 peak, only 51 could cover it with primary generation and 14
expect no grid draw. The third claim needs rewording. The RFI asked whether
end-use customers are "known" (question F-1d), not whether they are under
contract. 286 of 429 facilities (67%, holding 61% of requested demand) answered
No. The executive summary's phrase "no end-use customer under contract" is
ERCOT's paraphrase, so the piece should say "no known customer."

Two findings complicate "how little is firm". The survey's headline is smaller
than ERCOT's own planning input. In April 2026, utilities reported 235.9 GW of
data-center load for 2032 into ERCOT's preliminary load forecast, which totals
367.8 GW. ERCOT itself called that forecast too high, and the PUCT ordered it
adjusted. Separately, ERCOT's Batch Zero audit, published the same day, found
that 234 of 252 not-yet-energized Large Loads (155.6 of 166.8 GW) had the site
control and financial security their pathway required. Those checks are not
evidence of a customer or of generation, though. For the 136 qualified "studied
loads" (107.3 GW), the audit examined only site control and security.

The firmness evidence is strong and comes first-hand from ERCOT:

- 86% of on-site nameplate is still in planning, and 3% is operating.
- Contracted off-site power covers about 13% of 2032 gross peak.
- Loads already approved to energize have drawn 44% to 54% of their approved
  capacity.
- An ERCOT realization adjustment to its own forecast would have cut
  computational loads to roughly a third.

The record is thinnest on independent outside analysis of the 10 December
report. The one outside voice found is a UT Austin professor quoted by the
Dallas Morning News, which took the quote from the Financial Times. The FT piece
was not located, and nothing on record shows a PUCT or ERCOT board reaction.
The PUCT takes up the report on 17 December, after this record.

## Sources

### S1. The report (the primary document)

```text
URL:         https://www.ercot.com/files/docs/2026/12/10/ERCOT-Data-Center-State-and-Community-Impact-Report-2026-.pdf
Kind:        primary. ERCOT authored it "in consultation with" the PUCT and the
             TWDB (cover), and it owns the aggregation of the RFI responses.
             Every value except the population and response counts is reported
             by the developer and attested under RFI Section G. ERCOT has not
             verified any value "and does not intend to do so" (p15).
Establishes: first-hand ERCOT aggregates of 429 developer responses (snapshot
             October 2026; data extracted from RIOO on 20 October); ERCOT's own
             derivations (operating roles, coverage funnel, utilization); and
             ERCOT's caveats. It merely repeats context figures it cites from
             others, such as LBNL, EPRI, NERC and the GIS report.
Paraphrase:  On 14 September 2026, ERCOT sent a mandatory RFI to 465 not-yet-
             energized data-center facilities of 25 MW or more. They were Large
             Loads (75 MW or more) provisionally classified in Batch Zero, plus
             Medium Loads (25 to under 75 MW) that utilities reported as
             Substantiated Load. 433 responded (93%). All 245 Large Loads
             responded, and the 32 non-respondents are all Medium Loads. 429
             responses were analysed. The report summarises the answers in six
             chapters, contains no recommendations, and says its totals are
             "not an ERCOT load forecast".
Locators:    Cover p1. CEO letter p3. Executive Summary pp4-12, with Key Caveats
             and the three power measures on p12. Purpose and limitations
             pp14-19. Responses pp20-24. Profile pp25-28. B. Power pp29-54
             (B.1 p32-34; B.2 p34-35; B.3 p35-43; B.4 p43-45; B.5 p45-46;
             B.6 p46-48; B.7 p48-51; B.8 p51; B.9 p52; Appendix p53-54).
             F. Ownership pp121-123. Methodology pp124-125. Glossary pp127-132.
             Bibliography pp133-146. PDF page numbers equal the printed page
             numbers.
Quote:       Key Caveats (p12): "The total amount of requested grid demand
             overstates what will connect, since it is highly unlikely every
             project will be built, and those that do energize may not reach
             planned demand on schedule. Totals are sums of individual
             submissions (not an ERCOT load forecast)".
             p33: "These totals count every responding facility as reported, so
             they are better read as an upper bound than as an expected
             outcome."
             p16: "totals from different sections should not be added together
             or compared directly."
```

**How the report defines its measures**, from its own definitions. The writer
should keep these three apart, as the report warns on p12.

- **Requested grid demand: 177.4 GW.** RFI question B-1a, "Total peak
  interconnection capacity requested (MW)". It is "the maximum non-coincident
  demand facilities asked ERCOT to be able to serve from the grid through their
  interconnection" (p12; Glossary p131). The respondent box on every figure
  shows this measure, even when the chart plots something else (p125).
- **2032 gross peak demand: 184.3 GW.** RFI question B-1c, "Requested peak gross
  electricity demand (MW), by year". It is the combined non-coincident highest
  expected consumption "before any load served by on-site primary generation"
  (p12; Glossary p129). It exceeds requested grid demand because some
  facilities plan to serve part of their peak from on-site primary generation
  (p33).
- **On-site nameplate generating capacity: 185.0 GW.** RFI question B-2c. It is
  "the rated maximum capacity of on-site generation ... not load" (p12;
  Glossary p129, "It describes equipment, not load"). It covers 332 of 429
  loads, which hold 140.7 GW of requested grid demand (Fig B.3.2 respondent
  box).
- **Operating roles are derived by ERCOT, not reported** (Fig B.3.4, pp38-39).
  The rules apply in order:
  1. Backup: all diesel, plus other fuels that run 5% of the year or less
     (about 440 hours), or that give no run time and cannot run in parallel
     with the grid.
  2. Curtailment-only: runs only when the facility is asked to cut grid use, up
     to 20% of the year.
  3. Primary generation: any other non-diesel entry that runs more than 5% of
     the year.
  4. Role not determinable: no run time given, parallel-capable, and no
     curtailment answer.

  The RFI asked whether equipment is *capable* of parallel operation (B-2l),
  not whether it will run that way (p36).
- **"No net draw from the grid in 2032"** (Fig B.3.6 note, p40). It means the
  2032 peak demand from the grid, net of on-site generation (B-1e), is zero or
  within 0.5 MW of zero. B-1e excludes backup and emergency-only generation and
  is "calculated based on projected average capacity factor" (RFI guide, S4).
  The executive summary says these sites still use the grid "for stability or
  during generator outages but not for routine energy supply" (p5).
- **Utilization** (p34; Glossary p131) is annual grid consumption net of on-site
  primary generation (B-1f), divided by requested grid demand × 8,760 hours.
- **The 1,100 TWh figure** is "reported consumption capped at requested grid
  demand running all year" (p29, p35).
- **End-use customer** (Glossary p128) is "the user of a facility's computing
  capacity (F-1d)". Figure F.1.1's note reads "end-use customers of the
  computing capacity known (Yes = all, Partially = part, No = none)".
- **The population** (pp124-125) excludes energized facilities, facilities
  under 25 MW, non-ERCOT parts of Texas (El Paso, northeast and southeast
  Texas), and off-grid sites that never enter an interconnection route. ERCOT
  "holds no information on their number or size". The figures "are not to be
  interpreted as statewide data center totals" (p124).
- **The disclosure rule** (p17) publishes a value only where at least three
  respondents contribute and none accounts for more than 80%.
- **Cleaning** (pp124-125): ERCOT ran more than 100 automated checks, such as
  catching MWh entered for MW, and corrected values "where the intended value
  could reasonably be determined". It logged each change and kept the
  originals.
- **Answer rate**: 83% of answers contained a value and 17% were "N/A or unable
  to answer". 61% of N/A answers cited "not determined" (pp21-22). Cooling had
  the lowest answer rate (59%).

**Other first-hand findings from the report that bear on the angle**

- **Timing (p33; Fig B.1.1).** 349 facilities, with about 131 GW (74%) of
  requested grid demand, "ask to be energized by the end of 2028". The figure's
  own 2028 bar shows 85.0 GW of *gross peak demand* in 2028. The 131 GW is the
  full request of facilities whose first energization falls by 2028, not
  demand expected in 2028. The executive summary (p4) words it as "seeking to
  energize approximately 131 GW of grid demand by the end of 2028".
- **Utilization versus reality (p29, p34).** About 45% of Large Loads expect
  utilization of 90% or more in 2032, and 19% expect below 60%. Large loads
  ERCOT has approved to energize "have drawn about 44% to 54% of their
  approved capacity since December 2025". The report cites the ERCOT Monthly
  Operational Overview for this, checked in S11.
- **Generation status (p36).** "86% of reported nameplate capacity is in
  planning, 1% is permitted, 10% is under construction, while only about 3% is
  operating."
- **Commissioning lag (p47).** For loads requesting energization before 2028,
  64% of their 42 GW of dated on-site nameplate is due after the facility
  energizes. About 55 GW of nameplate (143 of 495 fuel entries) has no
  commissioning date (p46).
- **Parallel capability (p36).** About 93 GW of on-site nameplate can operate
  in parallel with the grid. About 94% of backup nameplate is isolated from the
  grid, and about 93% of primary generation is parallel-capable.
- **Diesel (pp43-44).**
  - Diesel totals 71.4 GW at 235 facilities, and diesel is the only on-site
    resource at 169 of them.
  - Of the 182 diesel entries that report run hours, 159 (87%) plan 100 hours a
    year or less, with a median of 50.
  - Typical on-site fuel storage is 12 to 48 hours.
  - 150 loads (about 50 GW of requested demand) carry diesel at or above 100%
    of requested demand.
  - Facilities with "over 100 GW of requested grid demand report no material
    amount of diesel backup".
- **SB 6 (p44).** 118 of 243 Large Loads (about 66 GW of requested demand)
  report enough grid-isolated on-site generation to serve at least half of
  their 2032 gross peak. For 87 of them, diesel alone meets the 50% threshold.
- **Batteries (p29, p45).** Batteries total about 51 GW. The 33.3 GW that
  reports a duration has a capacity-weighted average of 1.8 hours.
- **Off-site contracts (p48).** Contracted off-site power totals about 24 GW
  across 88 facilities (72 Large, 16 Medium), "roughly 13% of the 2032 gross
  peak demand". Of it, 10.1 GW is tied to planned resources, 6.5 GW to
  resources under construction, and 5.4 GW to existing resources.
- **Flexibility (p51).**
  - 47 facilities (about 6 GW) plan to enroll in demand response, and 150
    answered N/A.
  - 24 facilities (about 14 GW) are PCLRs, and 30 (about 12 GW) plan to
    register as CLRs.
  - 71 facilities (about 23 GW) fall into at least one of these groups.
  - The median voluntary curtailment price is $1,500/MWh, from 56 answers with
    an interquartile range of $250 to $4,500. In 2025, 0.02% of hub intervals
    reached that price (p30).
- **ERCOT context inside the report (p31).**
  - The large-load queue stood at about 474 GW in June 2026, about 90% of it
    data centers.
  - ERCOT's "preliminary 2026 long-term load forecast puts base demand ...
    at about 111 GW in 2032, before adding new Medium and Large Loads".
  - In September 2026, ERCOT conditionally classified about 194 GW for Batch
    Zero: 66.4 GW base and 127.9 GW studied.
  - The generation queue held about 461 GW at the end of October 2026, of which
    about 139 GW had a signed interconnection agreement (p32). This figure is
    cited from the GIS report and was not checked.
- **Large-load threshold (p25).** NERC's proposed registration threshold for
  Large Computational Loads is 50 MW at 100 kV or more. The report notes "the
  75 MW threshold ... is expected to shift".
- **Self-description (p55).** The report calls the water responses "some of the
  first public summaries of facility-level data on planned data center water
  use in Texas". It makes no comparable "first" claim for power.

### S2. ERCOT news release, 10 December 2026

```text
URL:         https://www.ercot.com/news/release/12102026-ercot-publishes-data
Kind:        primary. It is ERCOT's own statement about its two reports.
Establishes: the publication date; that the impact report and the Batch Zero
             report were released together; the 474,000 MW queue figure (June
             2026); the energization pause; and the next steps (PUCT open
             meeting on 17 December, Batch Zero study to resume in January).
Paraphrase:  The release calls the impact report an analysis of "nearly 56,000
             data points" from "more than 400" developers. 234 of 252 Batch Zero
             facilities (155,555 of 166,798 MW) met their pathway criteria.
             ERCOT paused the Batch Zero study and energization of 75 MW+ data
             centers and crypto sites pending the reviews.
Locators:    body paragraphs 3-7; "Background"; "What's next".
Quote:       Pablo Vegas, ERCOT President and CEO: "The information ERCOT
             gathered will give policymakers, regulators, and communities a
             clearer, fact-based picture of the impacts that data centers could
             have on the power grid and associated state resources."
             Jeff Billo, ERCOT Vice President of Interconnection and Grid
             Analysis: "The Batch Zero Eligibility Verification process has
             provided valuable confirmation that the vast majority of
             large-load project developers have taken concrete development
             steps".
```

### S3. ERCOT Batch Zero Eligibility Verification and Audit Report, 10 December 2026, with its PUCT cover letter

```text
URL:         https://www.ercot.com/files/docs/2026/12/10/Batch_Zero_Verification_and_Audit_Report_2026-12-10-.pdf
             (cover letter: https://www.ercot.com/files/docs/2026/12/10/Cover-Letter-for-PUC-Filing-of-Batch-Zero-Eligibility-Verification-and-Audit-Report.pdf ;
             filed in PUCT Project No. 59142)
Kind:        primary. ERCOT's own audit of developer attestations, reached "in
             consultation with Commission Staff". It is the main counterweight
             to the "nothing is firm" reading.
Establishes: first-hand verification results for Batch Zero Large Loads, and
             the evidence each pathway required.
Paraphrase:  362 Large Loads were conditionally classified in Batch Zero. 110
             of them were already energized and were not re-verified. Of the
             rest, 234 qualified and 18 were disqualified (12 Advancing (e)
             loads with 7,589 MW; 6 studied loads with 3,648 MW). Four studied
             loads were withdrawing. The most common deficiencies were site
             control, long-lead equipment not shown to be ordered, no binding
             end-use customer agreement "if applicable", and financial security.
             The 146 studied-load RFIs "primarily focused on site control
             (including options to purchase or lease and the sufficiency of the
             acreage covered) and financial security". The studied-load
             questionnaire (Table 9) asks nothing about customers or equipment.
             Advancing (e) loads had to show purchase orders for equipment with
             lead times of 18 months or more, and end-use customer status or
             binding contracts (Table 6). Excluded from Batch Zero on 3
             September: 373 projects, 302.2 GW (Table 2).
Locators:    §1.2 p3 (110 energized loads excluded from verification); §1.3 p4
             Table 1; p5 (deficiencies); §2.4 p10 Table 2; §4.3 p16-17 Table 6;
             §4.6 p19-20 Table 9 and n.39; §5 Internal Audit pp20-23. Cover
             letter p3 has the same Table 1.
Quote:       p4: "the findings in this report could change for various
             reasons ... For example, an ILLE's desire to withdrawal or cancel
             their project".
```

The report itself says (p16 of S1) that Batch Zero figures "should not be
compared directly with the data in this report". Use S3 to show what ERCOT
checked, not to reconcile megawatts.

### S4. ERCOT RFI Question Reference Guide, v1.0, 18 September 2026

```text
URL:         https://www.ercot.com/files/docs/2026/09/18/State-and-Community-Impact-RFI_Question-Reference-9.18.26.pdf
Kind:        primary. ERCOT's text of the questions it asked (bibliography
             C3 of S1).
Establishes: exact question wording behind the measures.
Paraphrase:  The guide gives the wording for each question:
             - B-1a: "Total peak interconnection capacity requested (MW)".
             - B-1c: "Requested peak gross electricity demand (MW), by year
               (use maximum projected MW value in each year indicated)",
               2026-2032.
             - B-1e: projected peak demand from the ERCOT grid, net of on-site
               generation excluding backup or emergency-only generation, based
               on projected average capacity factor.
             - F-1d: "Are the end-use customers of the computing capacity known
               at this time?", with options Yes, No and Partially.
Locators:    p10 (B-1 series); p29-30 (F-1d, F-1e).
Quote:       F-1d: "Are the end-use customers of the computing capacity known at
             this time?" The wording is evidence: the question asks "known",
             not "contracted".
```

### S5. Governor Greg Abbott, letter to PUCT Chairman Thomas Gleeson and ERCOT President and CEO Pablo Vegas, 3 August 2026

```text
URL:         https://gov.texas.gov/uploads/files/press/Thomas_Gleeson_Pablo_Vegas_Data_Centers_Directive_Letter_to_PUCT_ERCOT_August_2026_.pdf
Kind:        primary. It is the directive that commissioned the RFI.
Establishes: what was asked, including the self-power framing.
Paraphrase:  The letter cites roughly 474 GW of connection requests, "more than
             five times Texas' record peak", about 90% of them data centers. It
             orders a "comprehensive verification and audit" and orders that
             noncompliant projects be "denied connection". It also requires
             information on "the extent to which data centers are providing
             their own power or depending on the ERCOT grid for that power".
Locators:    p1, paras 2-4; p2, bullet 2.
```

The commission mentions a 14 September letter to the TWDB, which is about water
and was not opened. S1 p14 summarises it.

### S6. ERCOT, Preliminary Long-Term Load Forecast 2026-2032 (PUCT Project No. 58777, Item 38, filed 15 April 2026), with the ERCOT release of the same day

```text
URL:         https://interchange.puc.texas.gov/Documents/58777_38_1622647.PDF
             (release: https://www.ercot.com/news/release/04152026-ercot-releases-preliminary)
Kind:        primary. It is ERCOT's own load forecast filing. It is the "own
             long-term load forecast" the brief asks for.
Establishes: ERCOT's utility-reported planning number, which is larger than
             the survey, and ERCOT's own stated doubt about it.
Paraphrase:  The forecast plus TSP-reported Large and Medium Loads reaches
             278,003 MW in 2029 and 367,790 MW in 2032. Base forecast alone:
             111,318 MW in 2032. TSP-reported data-center Large Loads for 2032
             are 228,420 MW, plus 7,468 MW of Medium, for 235,888 MW. The 2025
             RFI equivalent for 2032 was 87,115 MW. ERCOT "has concerns with
             using the preliminary load forecast values". It projected the
             summer 2026 peak at 90,500-98,000 MW, against the forecast's
             approximately 112,000 MW. The actual record was 91,134 MW (S12).
Locators:    cover letter pp1-2 (Table 1 and the concerns paragraph);
             Attachment A slide 2 (LTLF series), slide 3 (TSP data-center
             submissions 2025 vs 2026), slide 7 (summer 2026 range). In the
             PDF these are pages 5, 6 and 9 (slide 7, "Deep Dive").
Quote:       Release, Pablo Vegas: "we believe this forecast to be higher than
             expected future load growth."
             Release: "is not a prediction of what will be built."
```

### S7. ERCOT, Proposal to Adjust Long-Term Load Forecast (PUCT Project No. 59772, Item 1, filed 18 May 2026), with Market Notice M-B051826-01

```text
URL:         https://interchange.puc.texas.gov/Documents/59772_1_1645544.PDF
             (notice: https://www.ercot.com/services/comm/mkt_notices/M-B051826-01)
Kind:        primary. ERCOT filing.
Establishes: that ERCOT sought to cut its own forecast, and its historical-
             realization method.
Paraphrase:  ERCOT cites "the unprecedented scale of the load ... and known
             supply chain constraints". It offered two options. Option A uses a
             historical realization rate: computational Large Loads from the
             2025 TSP RFI that had energized by 1 March 2026, divided by those
             listed. Option B uses the Batch Zero forecast, which ERCOT
             recommended as "a firmer starting point". Option A's chart takes
             2032 from 367,790 MW to 201,662 MW (2030: 319,650 to 183,503 MW).
             The filing also lists 258 medium loads (13,473 MW) in the 2032
             forecast, 157 of them computational (8,766 MW).
Locators:    PDF pp3-7 (filing pp2-6). Option A chart "Table 1: Historical
             Realization Adjustment to LTLF" is on PDF p5 (filing p4).
Quote:       "Use of this adjustment option would result in a 32% reduction to
             all computational Large Loads in the LTLF". See Contradictions:
             the chart is inconsistent with a 32% *cut*.
```

### S8. PUCT, Order Granting Adjustment Request (Project No. 59772, Item 18, 18 June 2026)

```text
URL:         https://interchange.puc.texas.gov/search/documents/?controlNumber=59772&itemNumber=18
             (PDF: https://interchange.puc.texas.gov/Documents/59772_18_1658216.PDF)
Kind:        primary. It is the regulator's order.
Establishes: that the PUCT judged the preliminary forecast in need of
             adjustment, and chose the Batch Zero method.
Paraphrase:  At the 17 April open meeting, the Commission "indicated that
             adjusting the LTLF to a more realistic value may be warranted".
             It approves Option B (Batch Zero base load) and orders ERCOT to
             file the adjusted MW values "once those MW values are known".
             Signed by Chairman Thomas J. Gleeson and Commissioners Kathleen
             Jackson, Courtney K. Hjaltman, Morgan Johnson and Patrick Rhode.
Locators:    pp1-3.
```

No adjusted MW values were found in Project 59772. Its filing list ends at Item
18. See Limits.

### S9. ERCOT Board of Directors, Item 14: Batch Zero Update (Jeff Billo, Vice President, Interconnection and Grid Analysis), 14-15 September 2026

```text
URL:         https://www.ercot.com/files/docs/2026/09/11/14-Batch-Zero-Update.pdf
Kind:        primary. ERCOT board material.
Establishes: the conditional classification, and that most queued load was
             excluded from Batch Zero.
Paraphrase:  204 projects (66.4 GW) were conditionally base load and 158
             (127.9 GW) studied. Excluded load: 302.2 GW across 373 projects.
             The studied-load chart splits 2032 into firm, PCLR and WLPUN
             (bring-your-own-generation). Only 11 WLPUN projects exist, and 9
             of them have generation above load.
Locators:    slides 1, 5, 6 ("This chart omits excluded load (302.2 GW, 373
             projects)"), 8.
```

### S10. ERCOT, "ERCOT Update", Pablo Vegas (President and CEO), Senate Committee on Business & Commerce, 29 July 2026

```text
URL:         https://www.ercot.com/files/docs/2026/07/29/ERCOT-Senate-July-29-Panel-1-Assessing-The-Grid.pdf
Kind:        primary. ERCOT testimony.
Establishes: the large-load queue figure and the Batch Zero security level.
Paraphrase:  As of June 2026, "ERCOT is tracking approximately 474 GW of Large
             Loads seeking interconnection, of which ~90% are data centers"
             (slide 6). Batch Zero studied loads must bring financial security
             to $50,000/MW (slide 5). The generation queue held 462,785 MW as of
             30 June 2026 (slide 7).
Locators:    slides 5-7, 10.
```

### S11. ERCOT Monthly Operational Overview (October 2026), 17 November 2026

```text
URL:         https://www.ercot.com/files/docs/2026/11/17/ERCOT-Monthly-Operational-Overview-October-2026.pdf
Kind:        primary. ERCOT operational data.
Establishes: what loads already approved to energize actually draw.
Paraphrase:  Of 9,456 MW with Approval to Energize, the observed
             non-simultaneous monthly peak in October 2026 was 5,115 MW (54%).
             Monthly snapshots run from December 2025 (4,011 of 8,786 MW, 46%)
             to the low of June 2026 (3,966 of 8,926 MW, 44%). The figure is the
             sum of each load's monthly maximum.
Locators:    slide 9, "Loads Approved to Energize - Observations".
```

### S12. ERCOT Monthly Operational Overview (July 2026), 17 August 2026

```text
URL:         https://www.ercot.com/files/docs/2026/08/17/ERCOT-Monthly-Operational-Overview-July-2026.pdf
Kind:        primary. ERCOT owns its system peak.
Establishes: the record peak.
Paraphrase:  "a new unofficial all-time peak demand record of 91,134 MW at hour
             ending 18 on 7/22/2026", 5,581 MW above the 85,508 MW record of 10
             August 2023. It is based on the maximum net system hourly value in
             the July 2026 Demand and Energy report, on preliminary
             settlements.
Locators:    slide 2 (highlights), slide 7.
Quote:       "unofficial", which is ERCOT's label.
```

### S13. U.S. EIA, "Hourly peak load in ERCOT set a new record, exceeding 91 GW on July 22", Today in Energy, 3 August 2026 (principal contributor Alex Mey)

```text
URL:         https://www.eia.gov/todayinenergy/detail.php?id=67906
Kind:        secondary for the ERCOT record, since ERCOT owns its peak. EIA is
             an independent federal statistical agency, and the figure comes
             from EIA-930 data reported to it, which makes this an independent
             corroboration. S1 cites it as [B26].
Establishes: corroborates 91.1 GW at 6:00 p.m. CT on 22 July 2026, 6% above
             85.5 GW. The peak was met by natural gas (48%) and solar (32%).
Locators:    paragraphs 1-2.
```

### S14. Texas S.B. 6, 89th Legislature (Enrolled), adding Utilities Code § 37.0561

```text
URL:         https://capitol.texas.gov/tlodocs/89R/billtext/html/SB00006F.htm
Kind:        primary. It is the statute.
Establishes: the large-load threshold and the backup-curtailment rule that S1
             applies.
Paraphrase:  § 37.0561(c) sets a 75 MW demand threshold "unless the commission
             determines that a lower threshold is necessary". Under (e),
             "on-site backup generating facilities" means generation "not
             capable of exporting energy to the ERCOT transmission grid and that,
             in the aggregate, can serve at least 50 percent of on-site demand".
             After deploying all market services except frequency response,
             ERCOT may direct such a customer to "either deploy the customer's
             on-site backup generating facilities or curtail load". The
             subsection does not authorize any emissions violation.
Locators:    SECTION adding § 37.0561, subsections (c) and (e).
```

### S15. Dallas Morning News, "Texas power demand could triple by 2032 and other key takeaways from ERCOT's data center reports", Lana Ferguson, 11 December 2026

```text
URL:         https://www.dallasnews.com/business/energy/article/ercot-data-center-reports-power-demand-water-use-22575998.php
             (dallasnews.com redirects automated clients to a paywall. The text
             was read in the publisher's syndicated copy on Yahoo News.)
Kind:        secondary. A newspaper reporting from outside.
Establishes: only that an outside academic voiced doubt, and that is second-
             hand: DMN says Webber told the Financial Times.
Paraphrase:  Michael Webber, professor of energy systems at the University of
             Texas at Austin, contrasted Texas drilling oil without a buyer with
             building compute without a customer.
Locators:    paragraphs on end-use customers (after the community-impact
             section).
Quote:       Webber: "I don't know if it works for compute the same way" and
             "There remains incredible uncertainty over how many will be built
             and how quickly." Both quotes are attributed by DMN to the FT,
             which was not located, so they count as one retelling chain.
```

### S16. The Texas Tribune, republished by KERA News on KEDT, "Data centers could boost Texas energy consumption by 28% in 2027 — and triple it by 2032", 11 December 2026 (no byline on the republished text)

```text
URL:         https://www.kedt.org/texas-news/2026-12-11/data-centers-could-boost-texas-energy-consumption-by-28-in-2027-and-triple-it-by-2032
             (republished copy; the original Tribune URL was not located)
Kind:        secondary.
Establishes: how press framed the figures, and the political calendar.
Paraphrase:  The story's "28%" divides the 25.8 GW 2027 gross peak by "91.2" GW.
             It calls that energy consumption, but it is peak demand. It
             quotes Jess Heck, Texas director of government affairs at the Data
             Center Coalition, on investment and not on the power figures. It
             reports that Gov. Abbott lost re-election and that Governor-elect
             Gina Hinojosa supports repealing the sales-tax exemption. Both are
             outside this piece's boundary.
Locators:    headline; demand paragraphs.
```

## Contradictions

1. **"Most" backup versus "about half".** The commission says most on-site
   generation is backup. The report says "about half of on-site nameplate
   capacity (93 GW) is on-site backup" (p36) and calls backup "the largest
   share" (p6). 93.2 / 185.0 = 50.4%. Backup is a majority only by 0.4 points,
   and the 29.3 GW "not determinable" (mostly batteries) could fall either way.
   Safe readings: "half is backup and a third is primary". Or use the site
   counts: 256 sites have nameplate covering their 2032 peak, 51 could cover it
   with primary generation, and 14 expect no grid draw.

2. **"Contracted" versus "known" customers.** The commission and the executive
   summary (p11: "no end-use customer under contract"; p12: "contracted
   customers") use contract language. The question asked was F-1d, "Are the end-
   use customers ... known at this time?" (S4). The chapter text says "report no
   end-use customer for their computing capacity" (p121). So the
   35%-versus-11% split is "customers for **all** of their computing capacity"
   (p121), not "any customer". Counting partial customers gives 43.6% of Large
   Loads (106/243) and 19.9% of Medium (37/186), derived from Fig F.1.1.

3. **The survey is not the largest claim on the record.** The commission calls
   184.3 GW "the headline demand". ERCOT's preliminary forecast used 235.9 GW of
   TSP-reported data-center load for 2032 and 367.8 GW in total (S6). ERCOT
   itself judged that too high, and the PUCT agreed it should be adjusted (S7,
   S8). The governor's letter compares the 474 GW queue to the record peak (S5).
   The survey is lower than these because its population is narrower: Batch
   Zero Large Loads plus substantiated Medium Loads. The 302.2 GW excluded from
   Batch Zero (S9) is outside it. The report warns against comparing it with
   Batch Zero data (p16). A writer should not imply the survey inflates the
   numbers relative to ERCOT planning. It is a developer-attested subset.

4. **Batch Zero verification versus "little is firm".** S3 found 93% of non-
   energized Batch Zero Large Loads eligible (234/252 by count; 155,555 of
   166,798 MW, 93.3%). Billo calls this confirmation that most developers "have
   taken concrete development steps" (S2). What was checked differs by
   pathway. The 136 qualified studied loads (107,296 MW) showed site control,
   with options counting, and posted security, about $50,000/MW per S10. They
   showed no customer, equipment or generation (S3 Table 9). Only the 57
   qualified Advancing (e) loads (31,215 MW) had to show long-lead equipment
   purchase orders and end-use customer status. The fair reading: site and
   money are firm for most, and customers and generation are not.

5. **131 GW "by end of 2028" versus 85.0 GW of 2028 peak.** Executive summary
   p4 says "Developers are seeking to energize approximately 131 GW of grid
   demand by the end of 2028". Fig B.1.1 shows 2028 gross peak demand of 85.0
   GW. The two describe different things: the full request of facilities that
   *first* energize by 2028, versus demand in 2028 (p33). A sentence implying
   131 GW of load in 2028 would be wrong.

6. **"Triples total system demand".** The report says that serving the load
   "would result in a total 2032 system demand level that is three times
   ERCOT's historical peak demand" (p4). The arithmetic adds a non-coincident
   sum (184.3) to the 91.1 GW record. The report itself says the peaks may not
   coincide (p33), that the RFI collected no hourly profiles (p29), and that the
   total is an upper bound (p33). ERCOT's own base forecast already reaches
   111.3 GW by 2032 without new loads (S6). The "tripling" and the "twice the
   peak" framing are ERCOT's, with those caveats.

7. **The record-peak figure differs slightly across sources.** ERCOT gives
   91,134 MW, "unofficial", on preliminary settlements (S12). EIA gives 91.1 GW
   (S13), the report 91.1 GW (pp4, 29, 31), and the Texas Tribune 91.2 GW (S16).
   Web search snippets also show 91.3 GW (S&P Global) and 91,308 MW
   (Gridstatus). Those pages were not opened. Use 91.1 GW, attributed to ERCOT's 22
   July 2026 hourly peak.

8. **S7's "32% reduction" wording versus its chart.** ERCOT's filing says the
   historical-realization option "would result in a 32% reduction to all
   computational Large Loads". Its chart cuts 2032 from 367,790 to 201,662 MW,
   a reduction of 166,128 MW. TSP-reported Large Loads of all types total only
   242,999 MW in 2032 (S6, slide 3 table). A 32% cut to computational loads
   could therefore remove at most about 78 GW. The chart is consistent with
   keeping roughly a third of computational load, a cut of about two-thirds.
   It is not consistent with cutting a third. The realization rate itself is
   not stated. Report the chart's endpoints, not a percentage.

9. **Two different $167 billion figures in S1.** On-site generation capital cost
   is "about $167 billion" (p41). The state sales-tax exemption is also "$167
   billion (78%)" of expected public assistance (p9). The scout attributed
   "$167 bn on-site power" to Bloomberg, which was not opened. Both figures
   belong to financing, outside this piece's boundary, but they must not be
   conflated if mentioned.

10. **The scout's notes, corrected.**
    - "35% of Large Loads have one" means "customers for all capacity" (see 2).
    - "Factrail's 61% of demand with no customer" is in the report after all:
      F.1 says "holding 61% of requested grid demand" (p121). It is first-hand
      ERCOT, and Factrail was not needed.
    - The LBNL citation is the 2025 Update, published June 2026 (bibliography
      B15), not a "2024" report.
    - "Large Loads eligible: 245" refers to responses. The analysed set
      contains 243 Large and 186 Medium (Fig F.1.1 counts). 17 of the Medium
      are voluntary sub-75 MW responses (p20).

11. **The commission's "first developer-by-developer count".** The report makes
    no such claim for power. Utilities already file facility-level large-load
    data with ERCOT (S6, S9), confidentially. What is new is a mandatory,
    developer-attested, published aggregate covering on-site generation roles,
    customers and ownership. "First public" or "first developer-attested" is
    defensible. "First count" is not.

## Numbers

**Population and response**

```text
Figure: 465 facilities issued the RFI; 433 responded (93%); 429 analysed
Owner:  S1, pp4, 20; Fig 2 p21
Scope:  Not-yet-energized ERCOT data centers of 25 MW or more. 245 Large + 203
        Medium + 17 voluntary issued. 417 by the 12 Oct deadline + 16 late. 4
        late responses excluded from the 20 Oct extract. The 433 hold about
        97% of issued requested demand.
```

```text
Figure: 243 Large Loads and 186 Medium Loads analysed
Owner:  S1, Fig F.1.1 p122 (84+22+137; 20+17+149)
Scope:  429 analysed facilities
```

**Requested grid demand by load zone, GW** (S1, Fig B.1.2 p34; 429 facilities)

| Load zone | Total GW | Large Loads | Medium Loads | Share of 177.4 GW |
|---|---:|---:|---:|---:|
| West | 73.1 | 70.7 | 2.4 | 41% |
| South | 49.4 | 47.2 | 2.2 | 28% |
| North | 44.7 | 39.4 | 5.3 | 25% |
| Houston | 10.2 | 8.8 | 1.4 | 6% |

Large Loads hold about 166 GW (94%) of the total (p25). The 33 facilities above
1 GW, 8% of the count, hold about 36% (p25).

**Gross peak demand by year, GW** (S1, Fig B.1.1 p33, also on p5; B-1c summed;
n = 425 of 429 facilities, 177.2 GW; 4 removed in data cleaning)

| Year | Large Loads | Medium Loads | Total |
|---|---:|---:|---:|
| 2027 | 22.5 | 3.3 | 25.8 |
| 2028 | 76.7 | 8.3 | 85.0 |
| 2029 | 114.7 | 11.0 | 125.7 |
| 2030 | 142.4 | 12.1 | 154.5 |
| 2031 | 157.5 | 12.4 | 169.9 |
| 2032 | 172.0 | 12.4 | 184.3 |

The 2032 segments sum to 184.4 in the chart's rounding. The totals are
non-coincident.

```text
Figure: 177.4 GW requested grid demand
Owner:  S1, pp4, 12, 25, 32
Scope:  Sum of B-1a over 429 facilities, non-coincident
```

```text
Figure: 184.3 GW 2032 gross peak demand
Owner:  S1, pp4, 12, 33
Scope:  Sum of B-1c for 2032, 425 facilities, non-coincident
```

```text
Figure: 91,134 MW record hourly peak, hour ending 18, 22 July 2026 ("unofficial")
Owner:  ERCOT, S12. Corroborated as 91.1 GW by EIA (S13). S1 uses 91.1 GW.
Scope:  ERCOT system net hourly peak. The prior record was 85,508 MW on 10 Aug 2023.
```

```text
Figure: ratio of 2032 gross peak to record peak, 2.02 (184.3 / 91.134); ratio
        of requested grid demand to record peak, 1.95 (177.4 / 91.134)
Owner:  derived from S1 and S12. S1 itself says "roughly twice" (p4).
Scope:  non-coincident facility sum against the coincident system peak
```

```text
Figure: about 131 GW (74% of requested demand) at 349 facilities asking to
        energize by the end of 2028
Owner:  S1, pp4, 33
Scope:  requested grid demand of facilities whose initial energization date
        falls by end-2028; not 2028 demand (see Contradictions 5)
```

```text
Figure: about 1,100 TWh of grid consumption in 2032; ERCOT customers used 488 TWh in 2025
Owner:  S1, pp4, 29, 35 (488 TWh cited from the ERCOT 2025 annual report, B14,
        which was not opened)
Scope:  2032 reported consumption, each facility capped at requested demand × 8,760 h
```

```text
Figure: 45% of Large Loads expect 2032 utilization of 90% or more; 19% expect below 60%
Owner:  S1, p34 (Fig B.2.1)
Scope:  Large Loads, 2032
```

```text
Figure: approved-to-energize loads drew 44%-54% of approved capacity (5,115 of
        9,456 MW in Oct 2026)
Owner:  ERCOT Monthly Operational Overview, S11 slide 9; cited in S1, pp29, 34
Scope:  sum of each approved load's monthly maximum, Dec 2025 to Oct 2026
```

Monthly series from S11, slide 9 (observed MW / approved MW):

| Month | Observed MW | Approved MW |
|---|---:|---:|
| Dec 2025 | 4,011 | 8,786 |
| Jan 2026 | 4,049 | 8,786 |
| Feb 2026 | 4,037 | 9,042 |
| Mar 2026 | 4,008 | 9,042 |
| Apr 2026 | 4,006 | 9,012 |
| May 2026 | 4,145 | 9,062 |
| Jun 2026 | 3,966 | 8,926 |
| Jul 2026 | 4,370 | 9,326 |
| Aug 2026 | 4,343 | 9,456 |
| Sep 2026 | 4,132 | 9,456 |
| Oct 2026 | 5,115 | 9,456 |

**On-site nameplate by derived operating role and fuel, GW** (S1, Fig B.3.3 p38,
also on p6; n = 332 loads with on-site generation, 140.7 GW requested; 495 fuel
entries)

| Resource | Primary generation | Curtailment-only | Backup | Not determinable | Total |
|---|---:|---:|---:|---:|---:|
| All on-site | 60.4 | 2.1 | 93.2 | 29.3 | 185.0 |
| Diesel | — | — | 71.4 | — | 71.4 |
| Battery | 9.1 | — | 16.1 | 25.5 | 50.8 |
| Gas, reciprocating engine | 10.8 | 1.2 | 2.5 | (~0.7 unlabeled) | 15.2 |
| Gas, turbine | 17.2 | (small, unlabeled) | 2.8 | 3.2 | 23.9 |
| Solar PV | 15.9 | — | — | — | 15.9 |
| Wind | 6.5 | — | — | — | 6.5 |
| Other | 0.7 | — | (small) | — | 1.3 |

The gas-row segment colors were read from a 300-dpi render. In the engine row,
the bright-blue 2.5 is backup and the mid-blue 1.2 is curtailment-only. Small
unlabeled slivers make the rows sum slightly below their printed totals.
Confirm these readings against the figure before charting the gas rows.

Shares of the 185.0 GW, derived: backup 50.4%, primary 32.6%, not determinable
15.8%, curtailment-only 1.1%. Diesel is 76.6% of backup (the report says
"about three-quarters", p37).

**On-site nameplate by fuel and load size, GW** (S1, Fig B.3.2 p37; the circled
value is the requested grid demand of loads reporting each fuel)

| Fuel | Large Loads | Medium Loads | Total | Requested demand of loads reporting |
|---|---:|---:|---:|---:|
| All on-site | 176.2 | 8.8 | 185.0 | 140.7 |
| Diesel | 66.6 | 4.8 | 71.4 | 100.4 |
| Battery | 48.9 | 2.0 | 50.8 | 50.5 |
| Gas, reciprocating engine | 14.3 | 0.9 | 15.2 | 18.6 |
| Gas, turbine | 23.7 | 0.2 | 23.9 | 23.2 |
| Solar PV | 15.6 | 0.4 | 15.9 | 16.6 |
| Wind | 6.5 | — | 6.5 | 8.0 |
| Other | 1.3 | — | 1.3 | 2.1 |

**Site-count funnel** (S1, Fig B.3.6 p40; text on pp5-6, 36, 39; base 332 loads
with on-site generation, 140.7 GW requested; 3 loads with an N/A 2032 gross
peak are excluded from coverage, so 329 are assessed)

| Stage | Loads |
|---|---:|
| Analysed | 429 |
| Have on-site generation | 332 |
| Nameplate at or above 2032 gross peak | 256 (of 329 assessed) |
| Diesel nameplate alone at or above 2032 gross peak | 148 (of 232 diesel loads with a 2032 peak) |
| Any primary generation (normal operations) | 76 |
| Primary generation nameplate at or above 2032 gross peak | 51 (27 of them include firm generation, p41) |
| Primary at or above peak AND no expected grid draw in 2032 | 14 |

97 facilities have no on-site generation: 56 Medium and 41 Large (p53).

**End-use customer status, facilities** (S1, Fig F.1.1 p122; F-1d "known";
n = 429, 177.4 GW)

By load size:

| Status | Large | Medium | Total | Requested GW |
|---|---:|---:|---:|---:|
| Yes (all capacity) | 84 | 20 | 104 | 49.5 |
| Partially | 22 | 17 | 39 | 20.0 |
| No | 137 | 149 | 286 | 107.9 |
| Total | 243 | 186 | 429 | 177.4 |

By requested energization date:

| Energization | Yes | Partially | No | Total | GW |
|---|---:|---:|---:|---:|---:|
| Before 2028 | 55 | 19 | 95 | 169 | 49.5 |
| 2028 or later | 49 | 20 | 191 | 260 | 127.9 |

Shares: No is 67% of facilities and 61% of requested GW (p121). Yes for all
capacity is 35% of Large (84/243) and 11% of Medium (20/186) (p121). The
right-hand panel's GW labels (49.5, 127.9) repeat values used elsewhere in the
figure. They sum to 177.4 but should be treated cautiously, since the
"Yes = 49.5 GW" label in the left panel is the same number.

**Off-site, timing and flexibility**

```text
Figure: about 24 GW contracted off-site power, about 13% of 2032 gross peak;
        5.4 GW from existing resources
Owner:  S1, pp7, 29, 48 (Fig B.7.1/B.7.2)
Scope:  88 facilities (60.2 GW requested) that reported arrangements
```

```text
Figure: on-site nameplate status: 86% planning, 1% permitted, 10% under
        construction, about 3% operating
Owner:  S1, p36
Scope:  share of reported on-site nameplate capacity
```

```text
Figure: 64% of 42 GW of dated on-site nameplate at pre-2028 loads is due after
        facility energization
Owner:  S1, pp29, 47 (Fig B.6.2)
Scope:  loads requesting energization before 2028; capacity with a commissioning date
```

```text
Figure: 118 Large Loads (about 66 GW requested) meet the SB 6 50%-backup test
Owner:  S1, pp6, 44
Scope:  118 of 243 Large Loads; grid-isolated on-site generation of at least 50%
        of 2032 gross peak
```

```text
Figure: median voluntary curtailment price $1,500/MWh (IQR $250-$4,500)
Owner:  S1, p51
Scope:  56 facilities that gave a price
```

**ERCOT's own forecast and queue** (S6, S7, S9, S10)

Preliminary long-term load forecast, MW (S6, Attachment A slide 2; forecast plus
TSP-reported Large and Medium Loads):

| Year | Base forecast | Base + Large + Medium | Option A adjusted (S7) |
|---|---:|---:|---:|
| 2026 | 98,087 | 112,371 | 105,462 |
| 2027 | 100,855 | 152,882 | 122,637 |
| 2028 | 102,420 | 221,379 | 147,959 |
| 2029 | 105,383 | 278,003 | 168,612 |
| 2030 | 107,287 | 319,650 | 183,503 |
| 2031 | 108,023 | 346,715 | 192,685 |
| 2032 | 111,318 | 367,790 | 201,662 |

The adjusted column is ERCOT's historical-realization option, from S7's chart on
PDF p5. The PUCT instead approved the Batch Zero option (S8), whose MW values
were not found.

TSP-reported data-center load, MW (S6, slide 3):

| Year | 2025 RFI | 2026 RFI Large | 2026 RFI Medium | 2026 total |
|---|---:|---:|---:|---:|
| 2026 | 12,733 | 7,401 | 1,029 | 8,430 |
| 2027 | 29,459 | 39,719 | 3,522 | 43,241 |
| 2028 | 56,494 | 99,350 | 6,189 | 105,539 |
| 2029 | 71,088 | 149,258 | 6,958 | 156,216 |
| 2030 | 77,965 | 186,958 | 7,177 | 194,136 |
| 2031 | 86,020 | 211,624 | 7,398 | 219,022 |
| 2032 | 87,115 | 228,420 | 7,468 | 235,888 |

```text
Figure: summer 2026 peak forecast approximately 112,000 MW in the preliminary
        forecast; ERCOT's own range 90,500-98,000 MW; actual 91,134 MW
Owner:  S6 (cover letter p2; slide 7); S12
Scope:  summer 2026 system peak
```

```text
Figure: about 474 GW of Large Loads in the queue, about 90% data centers
Owner:  S10 slide 6; S2; S5
Scope:  full large-load request queue as of June 2026
```

```text
Figure: Batch Zero conditional classification: 362 projects, 194.3 GW (66.4
        base, 127.9 studied); excluded 373 projects, 302.2 GW
Owner:  S9 slides 1, 6; S3 Table 2
Scope:  as of 3 Sep 2026
```

Batch Zero verification, 10 December 2026 (S3 Table 1, p4):

| Pathway | Qualified | Qualified MW | Disqualified | Disqualified MW |
|---|---:|---:|---:|---:|
| (a) energized before 25 Mar 2022 | 51 | 9,022 | 0 | 0 |
| (b) energized 2022 to 10 Jul 2026 | 59 | 15,496 | 0 | 0 |
| (c) QSA/IVRT | 17 | 6,604 | 0 | 0 |
| (d) Permian plan | 9 | 3,056 | 0 | 0 |
| (e) Advancing | 57 | 31,215 | 12 | 7,589 |
| (f) Committed | 14 | 6,183 | 0 | 0 |
| (g) Net metering | 1 | 1,200 | 0 | 0 |
| Studied | 136 | 107,296 | 6 | 3,648 |
| Total | 344 | 180,072 | 18 | 11,237 |

Non-energized loads only (excluding (a) and (b)): 234 qualified, with 155,554
MW; ERCOT's release says 155,555. 18 were disqualified. These are the
release's "234 of 252, 155,555 of 166,798 MW".

## Limits

- No independent quantitative analysis of the 10 December report itself was
  found. The only outside skeptic is Michael Webber (UT Austin), quoted by the
  Dallas Morning News citing the Financial Times. The FT article was not
  located, so this is a single second-hand retelling.
- No statement on the report by the PUCT or the ERCOT board was found. The PUCT
  discusses it on 17 December 2026, after this record.
- ERCOT's Batch Zero-adjusted long-term load forecast, ordered by the PUCT on 18
  June (S8), has no published MW values that I could find. The Batch Zero study
  was paused on 3 August and resumes in January (S2). ERCOT's current official
  2032 forecast beyond the preliminary 367,790 MW is therefore unknown here.
- S7 does not state the realization rate under Option A, and its "32%
  reduction" wording conflicts with its chart (Contradictions 8).
- The Independent Market Monitor's comments on the forecast adjustment (Potomac
  Economics, PUCT 59772 Item 9) could not be retrieved: the PUC Interchange
  returned HTTP 500 on three attempts. Their content is unknown.
- The LBNL 2025 Update (eScholarship 33m6w3x0), source of the 649 TWh, 1.45 PUE
  and about 50% utilization figures, is gated: it returned 403 and was not read.
  Those figures rest on the report's citation only.
- ERCOT's 2025 annual report (488 TWh) and the October 2026 GIS report (461 GW
  generation queue) were not opened. Both are report-cited.
- The survey cannot be reconciled with the Batch Zero megawatts. The report
  forbids direct comparison (p16), the RFI did not ask whether a facility is in
  Batch Zero, and the report does not split base from studied load (p18).
- The 14 "no net draw" sites' generation mix and size are not published beyond
  Fig B.3.9's ratio distribution. The disclosure rule may suppress detail.
- The RFI collected no hourly or seasonal load profiles (p29). Nothing in the
  record estimates the survey load's contribution to coincident system peak.
- Developer-reported values were not verified by ERCOT and will not be (p15).
  Every survey figure is the developers' claim as aggregated by ERCOT.

## Source assets

### S1, the report (capture with `nb asset pdf`; PDF page numbers equal printed page numbers)

```text
Asset: FIGURE B.1.1, "Gross peak demand across RFI respondents by year, GW", p33
       (duplicate on p5). Stacked bars 2027-2032, Large and Medium, with totals.
       The callout box reads "Facilities request 177.4 GW of grid demand from
       ERCOT". Footnotes 1-2 and the respondent box sit below.
Shows: the ramp from 25.8 to 184.3 GW, and that the 2032 peak exceeds the 177.4
       GW request.
Crop:  keep the title bar, the legend, all six bars with labels, and the callout
       box. Keep footnote 1 (the non-coincident definition) and the respondent
       box (425 of 429). Omit the body text above and below. The figure lacks a
       record-peak line, so a drawn chart with 91.1 GW marked may serve better.
```

```text
Asset: FIGURE B.3.3, "Nameplate capacity of on-site generation by (derived)
       operating role, GW", p38 (duplicate on p6). A horizontal waterfall, all
       on-site generation then each fuel, colored by role.
Shows: 185.0 GW split into 60.4 primary, 2.1 curtailment, 93.2 backup and 29.3
       undetermined; all 71.4 GW of diesel is backup.
Crop:  keep the title bar, the legend, all eight rows, the source note (it says
       roles are derived by ERCOT) and the respondent box (332 loads, 140.7 GW).
       Omit Figure B.3.4 below, which is a separate text box worth quoting
       rather than capturing. Gas-row labels are small, so capture at high
       resolution.
```

```text
Asset: FIGURE B.3.6, "Loads with on-site generation, by coverage of 2032 gross
       peak demand, count", p40. Horizontal bars 332, 256, 148, then a dashed
       divider and 76, 51, 14 under "Primary generation only".
Shows: the self-supply funnel; the dashed line separates backup-inclusive
       capacity from normal-operations generation.
Crop:  keep the title, all six bars with labels, the "Primary generation only"
       marker, footnote 1 (329 assessed), the source note defining "no draw"
       (within 0.5 MW of zero) and the respondent box. Omit the paragraph above.
```

```text
Asset: FIGURE F.1.1, "Establishment of end-use customer by load type and by
       requested energization date, # of facilities", p122. Left panel:
       grouped bars by Large/Medium for Yes/Partially/No, with GW ovals. Right
       panel: stacked bars pre-2028 and 2028+.
Shows: 137 Large and 149 Medium facilities with no known customer; the right
       panel shows the 2028+ cohort is mostly "No" (191 of 260).
Crop:  keep both panels, the titles, the GW ovals and the legend. The footnote
       must stay, because it gives the F-1d "known" definition. Keep the
       respondent box. Omit the F.2 text below.
```

```text
Asset: FIGURE B.1.2, "Requested grid demand by load zone, GW", p34. A Texas map
       with pie charts per zone, sized by GW, splitting Large and Medium.
Shows: 41% of requested demand in the West zone, almost all Large Loads.
Crop:  keep the map, the four zone labels with GW values, the legend and
       footnote 1 (NOIE zones excluded). Omit the B.2 text below. Optional:
       the commission did not ask for a map.
```

```text
Asset: FIGURE 2, "RFIs issued and received by ERCOT, # of loads", p21. A
       waterfall: 465 issued, 32 not submitted, 16 late, 417 by deadline.
Shows: the 93% response, and that every non-respondent is a Medium Load.
Crop:  the whole figure with its source line; omit the text below.
```

```text
Asset: FIGURE B.3.2, "Nameplate capacity of on-site generation, GW", p37. Bars by
       fuel, split Large/Medium, with circled requested-demand values.
Shows: fuel mix by load size (diesel 71.4, battery 50.8 ...).
Crop:  the whole figure with source note and respondent box. Secondary to B.3.3.
```

### S6, the preliminary forecast (PUCT 58777)

```text
Asset: Attachment A slide 2, "LTLF Peak Demand plus TSP RFI Submissions – 2026
       to 2032" (PDF p5), and slide 3, "TSP Data Center Submissions Comparison
       2025 to 2026" (PDF p6). Clean slide renders.
Shows: slide 2 sets the base forecast (98 to 111 GW) against forecast plus loads
       (112 to 368 GW). Slide 3 shows data-center requests for 2032 rising from
       87 GW (2025 RFI) to 236 GW (2026 RFI).
Crop:  each slide with its title, the in-slide definition box and the legend.
       Omit the PUC filing-receipt page. The cover letter's Table 1 (PDF p3) is
       a degraded scan and should not be captured.
```

### S7, the adjustment proposal (PUCT 59772)

```text
Asset: "Table 1: Historical Realization Adjustment to LTLF", filing p4 (PDF p5).
       Two lines, 2026-2032.
Shows: ERCOT's own realization-based cut, from 367,790 to 201,662 MW in 2032.
Crop:  the chart box with its title and legend. Omit the "32% reduction"
       sentence unless it is quoted with the caveat in Contradictions 8. The
       scan is legible but low resolution.
```

### S11, the October 2026 operational overview

```text
Asset: slide 9, "Loads Approved to Energize - Observations". Stacked bars of
       observed non-simultaneous peak against remaining approved MW, Dec 2025 to
       Oct 2026.
Shows: energized large loads drawing 44%-54% of approved capacity.
Crop:  the full slide, including the definition bullets (sum of each load's
       monthly maximum).
```

### No visual assets

S2 (news release): None found. S3 (Batch Zero report): None found; Table 1 is
text and charts better from the Numbers above. S4: None found. S5: None found.
S8: None found. S9: slide 6 is a dense stacked chart and is not recommended.
S10: None found. S12: None found. S13: None found. S14: None found.

## Discarded

```text
https://www.ascendanalytics.com/blog/texas-hits-new-peak-demand-record-but-supply-constraints-will-limit-growth:
  an independent forecaster's 120 GW-by-2030 view. Rejected because the page is
  dated 12 Aug 2026 but compares against "208 GW" TSP-reported and "138 GW"
  adjusted 2030 figures, which match ERCOT's 2025 forecast, not the 2026 one
  (319,650 MW for 2030). The vintage is unreliable.
https://communityimpact.com/central-austin/texas-legislature/data-centers-could-triple-texas-power-demand-in-5-years-here-are-5-things-to-know-about-ercot-s-findings/:
  no outside voice on the power figures; everything is repeated from the ERCOT
  reports.
https://mlq.ai/news/ercot-texas-data-center-plans-add-184-gw-could-triple-grid-demand-by-2032:
  an aggregator summary of the report; it adds nothing first-hand (seen only in
  search results).
https://unbiasedheadlines.com/article/ercots-data-center-queue-hits-200-gw-ascend-analytics-says-only-120-gw-will-actually-get-built:
  an aggregator retelling of the Ascend item above (seen only in search results).
```
