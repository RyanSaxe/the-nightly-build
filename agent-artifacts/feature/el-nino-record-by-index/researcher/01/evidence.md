# Evidence: feature, 2026-12-07 (researcher 01)

The record supports one claim well: the 2026 El Niño is the strongest since 1950 only on the Oceanic Niño Index (ONI), which NOAA stopped using for official monitoring on 1 February 2026. On the index NOAA now uses, the Relative Oceanic Niño Index (RONI), it is fourth. Both tables were updated on 3 December 2026, the same day the World Meteorological Organization (WMO) called the event "the strongest El Niño since the start of modern datasets in 1950" without naming an index. The numbers come straight from NOAA Climate Prediction Center (CPC) data files, and every ranking and gap below is recomputed from them. The evidence is thin in three places. The WMO does not say which index or dataset backs its claim. The latest monthly values are provisional, and CPC says they can be revised for up to two months. And the event has not peaked, so the RONI ranking for October–December and November–January is still open, although the November data make a RONI record arithmetically hard (see Numbers).

## Selection

**Topic.** The 2026 "record" El Niño: the record holds on the Oceanic Niño Index NOAA retired and fails, so far, on the Relative Oceanic Niño Index it adopted.

**Proposed slug.** `el-nino-record-by-index`

**Original work.** Ranking the 2026 peak against every El Niño since 1950 on the four CPC tables (ONI and RONI, each on ERSST v5 and v6), showing that the record exists only on the retired index and the newer dataset, and computing that the official index would need a December value about 0.5°C above any month since 1950 to reach CPC's own +2.5°C record threshold for October–December.

**Visuals the material supports.**
1. Mechanism diagram with an annotated equation. The Niño-3.4 box (5°N–5°S, 170°W–120°W) inside the 20°S–20°N tropical band, and RONI = (N34 − T) / (1 − A), where T is the tropical-mean SST anomaly and A is the regression of T on Niño-3.4. Sources: NWS PNS 26-05, the CPC RONI circular, and van Oldenborgh et al. 2021, section 4.
2. Dumbbell or slope chart of event peaks. For 1957-58, 1965-66, 1972-73, 1982-83, 1991-92, 1997-98, 2015-16, 2023-24 and 2026: peak ONI against peak RONI, both ERSSTv6 (from `oni.ascii.txt` and `RONI.ascii.txt`), plus the ERSSTv5 ONI peak for 2015-16 (2.8, ONI v5 table) to show the dataset change. The table is under Numbers.
3. Line chart of the annual-mean ONI − RONI gap, 1950–2026 (series under Numbers). It stays between −0.37 and +0.09°C in every year before 2010 except 1988 (+0.28) and 1998 (+0.23), and has been between +0.25 and +0.64°C in every year since 2016. This offset is the part of the ONI that RONI treats as background tropical warming.
4. "What December needs" chart. The monthly relative Niño-3.4 index for 2026 (`Rnino34.ascii.txt`, January to November) with two marks: the December value needed for an October–December RONI of +2.45/+2.5 (2.97/3.12°C), and the highest month on record (2.50°C, January 1983). An optional second panel would show CPC's published chances of a record October–December (69%, 75%, 83%, ~60% in the August to November discussions).

**Runners-up.**
- *VP ≠ VNP, proved in Lean separately by Anthropic and OpenAI (23 November; Quanta update 3 December).* It lost because the result is an AI-lab story against today's balance instruction, its news date falls outside the window, and both proofs are self-published by the labs, with independent human checking still thin. `nb history` shows no prior coverage.
- *The 2026 hurricane seesaw (season ended 30 November).* The Atlantic had one hurricane, and its first formed on 8 October, tying 1905 for the latest first hurricane. The eastern Pacific set a record for accumulated cyclone energy. It lost because NOAA's final season totals and the accumulated cyclone energy figures are not yet published as primary data. Final best tracks arrive in spring, and the secondary reports disagree on counts and dates. It could serve as a single impact line in this piece.

Also scanned and rejected: the OECD Economic Outlook of 4 December (forecast revisions, with little firsthand material to draw from), IEA *Energy Efficiency 2026* (iea.org returned a Cloudflare challenge and the PDF fetch was refused, so it is unread), and plozasiran SHASTA-3/4 (the trial was presented in August, and I found no December NEJM publication). `nb history` for "El Niño", "ENSO", "RONI", "Niño" and "hurricane" finds no prior coverage. The only hit is a passing El Niño mention in `feature/carbon-budget-oil-dip` (2026-11-17).

## Sources

```text
URL:         https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt
Kind:        primary. NOAA CPC publishes and owns the ONI.
Establishes: 3-month ONI values (ERSSTv6; identical when rounded to the ONI v6 web table) from DJF 1950 to SON 2026. The file is stamped Last-Modified: Thu, 03 Dec 2026 19:31:56 GMT.
Paraphrase:  Columns SEAS, YR, TOTAL, ANOM. SON 2026 ANOM = 2.73, the highest value in the file. The previous maximum was NDJ 2015 = 2.59.
Locators:    last row (SON 2026); row NDJ 2015.
Quote:       none needed
```

```text
URL:         https://www.cpc.ncep.noaa.gov/data/indices/RONI.ascii.txt
Kind:        primary. NOAA CPC owns the official ENSO index.
Establishes: 3-month RONI from DJF 1950 to SON 2026 (ERSSTv6). Last-Modified: Thu, 03 Dec 2026 19:31:55 GMT. Values round to the RONI v6 web table; 7 of 922 cells differ only by the rounding convention at .x5.
Paraphrase:  SON 2026 = 2.15. Higher seasons: DJF 1983 2.40, NDJ 1982 2.36, NDJ 1997 2.28, OND 1997 2.25, NDJ 2015 2.25, OND 1982 2.24, SON 1997 2.22, OND 2015 2.18, JFM 1983 2.15 (tie). By event peak, 2026 ranks fourth, behind 1982-83, 1997-98 and 2015-16.
Locators:    last row; rows for 1982-83, 1997, 2015.
```

```text
URL:         https://www.cpc.ncep.noaa.gov/data/indices/Rnino34.ascii.txt
Kind:        primary. CPC's monthly relative Niño-3.4, the input to RONI, named as such in PNS 26-05.
Establishes: Monthly relative anomalies. 2026: Jan −1.09, Feb −0.69, Mar −0.50, Apr −0.13, May 0.52, Jun 1.07, Jul 1.33, Aug 1.67, Sep 2.07, Oct 2.29, Nov 2.09. The highest month on record is Jan 1983 = 2.50, then Dec 1982 2.48, then Nov 1997, Jan 1998 and Oct 2026 at 2.29.
Paraphrase:  The mean of Sep, Oct and Nov 2026 is 2.15, which reproduces the SON RONI. RONI is therefore the plain 3-month mean of this file.
Locators:    rows 2026 1–11; rows 1982 12, 1983 1.
```

```text
URL:         https://www.cpc.ncep.noaa.gov/data/indices/detrend.nino34.ascii.txt
Kind:        primary. CPC monthly Niño-3.4 against the ONI's shifting climatology (columns TOTAL, ClimAdjust, ANOM).
Establishes: The ONI-convention monthly anomalies for 2026: Aug 2.17, Sep 2.54, Oct 2.83, Nov 2.82. Their 3-month mean for Sep–Nov is 2.73, which reproduces the SON ONI. Earlier peaks on this convention: Jan 1983 2.23, Nov 1997 2.42, Jan 2016 2.67.
Locators:    rows 2026 8–11.
```

```text
URL:         https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso/roni/
Kind:        primary. CPC's official RONI table and definition page.
Establishes: The official definition and the rounded table. RONI is the "3 month running mean of ERSST.v6 SST anomalies in the Niño 3.4 region (5°N–5°S, 120°–170°W) with average tropical mean (20°N–20°S) SST anomalies subtracted. The difference is then adjusted so the variance equals the original Niño 3.4 index", on a 1991–2020 base. The page notice says it "is updated by the 5th of each month" and that "RONI values may change up to two months after the initial 'real time' value is posted". 2026 row: −0.9 −0.8 −0.4 0.0 0.5 1.0 1.4 1.7 2.0 2.2 (DJF to SON). Peaks: 1982 NDJ 2.4, 1983 DJF 2.4; 1997 OND and NDJ 2.3; 2015 NDJ 2.3.
Locators:    header paragraph; "Notice" paragraph; table rows 1982, 1983, 1997, 2015, 2026.
Quote:       "the most recent RONI values should be considered an estimate."
```

```text
URL:         https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso/roni/v5/
Kind:        primary. CPC's superseded RONI table on ERSSTv5.
Establishes: On ERSSTv5 the RONI peaks were 1982 NDJ 2.5, 1983 DJF 2.5, 1997 SON–OND 2.4, 2015 NDJ 2.4. The table stops at AMJ 2026 (0.5), and the page links to "NEW! ... RONI ... based on ERSST version 6".
Locators:    table rows 1982, 1983, 1997, 2015, 2026; link line above the notice.
```

```text
URL:         https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso/oni/v6/  and  https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso/oni/v5/
Kind:        primary. CPC's ONI tables on ERSSTv6 and ERSSTv5.
Establishes: The v6 page describes "centered 30-year base periods updated every 5 years". Its 2026 row runs −0.4 to 2.7 (SON), and its 2015-16 peak is NDJ 2015 2.6. The v5 page gives 2015 NDJ 2.8 and 2016 DJF 2.6, and its 2026 row stops at MJJ 1.0. The v6 page states: "This page will continue to be updated by the 5th of each month, but per NWS Public Information Statement 26-05, the Relative Oceanic Niño index (RONI) is used for official monitoring and prediction".
Paraphrase:  Moving from ERSSTv5 to v6 lowered the 2015-16 ONI peak from 2.8 to 2.6. The 2026 ONI (2.7 rounded, 2.73 unrounded) beats 2015-16 on v6 and would not have beaten v5's 2.8. No v5 value exists for 2026 after MJJ.
Locators:    v6 header and notice; v6 rows 2015, 2026; v5 rows 2015, 2016, 2026.
```

```text
URL:         https://www.weather.gov/media/notification/pdf_2026/pns26-05_Relative_ONI.pdf
Kind:        primary. NWS Headquarters Public Information Statement 26-05, issued 13 January 2026 by Marina Timofeyeva, Supervisory Physical Scientist.
Establishes: The switch to RONI took effect on 1 February 2026. Its definition: "This anomaly is computed by subtracting the average SST anomaly of the global tropics (20 degrees N to 20 degrees S) from the Niño 3.4 regional anomaly. After the subtraction, the relative index is rescaled to match the amplitude of the traditional index." The statement says "the legacy Niño 3.4 and Oceanic Niño Index files will continue to be updated" and names the contacts Michelle L'Heureux (ENSO Team Lead, CPC Operational Monitoring Branch) and Wanqiu Wang (Chief, Operational Monitoring Branch, CPC).
Locators:    paragraphs 1–4; contacts at the end.
Quote:       "the relative sea surface temperature index better identifies current and past El Niño and La Niña events because it is less sensitive to the chosen base climatology period." (benefit 1)
```

```text
URL:         https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso/roni/pdf/roni-info-may-2026.pdf
Kind:        primary. CPC and NWS Climate Services information circular on RONI. The identical file is served at weather.gov/media/climateservices/RONI.pdf.
Establishes: NOAA's stated rationale. ONI "relies on a departure from 30-year average that struggles to keep pace with anomalous changes in tropical sea surface temperature (SST), which is particularly problematic in real-time when using a time lagged climatology." The FAQ says the 2023-24 El Niño reads "+1.5°C vs +2.1°C" on RONI against ONI. Reclassifications: three weak El Niño winters are lost (1958-59, 2014-15, 2019-20) and 1992-93 is gained. It also says "RONI simply removes the portion of that temperature spike that was caused by general oceanic trends rather than the ENSO cycle itself."
Locators:    "What's Changing"; "How is RONI Calculated?"; "Reclassification"; FAQ items 2 and 5.
```

```text
URL:         https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso_disc_nov2026/ensodisc.shtml
Kind:        primary. CPC ENSO Diagnostic Discussion, 12 November 2026. The archive address is used because the live ensodisc.shtml page is replaced on 10 December.
Establishes: The official record threshold and the current odds: "Chances for a historic event exceeding previous El Niños dating back to 1950 (+2.5°C or more for a 3-month RONI value) are now ~60% for the October-December and November-January periods". Also "The Niño indices increased, reaching +2.5C in Niño-3.4". Fig. 2 shows relative indices from OISSTv2.1, so this +2.5 is a relative OISST value, not ERSSTv6. The next discussion is on 10 December 2026.
Locators:    paragraphs 1–2; Fig. 2 caption.
```

```text
URL:         https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso_disc_aug2026/ensodisc.shtml ; .../enso_disc_sep2026/ensodisc.shtml ; .../enso_disc_oct2026/ensodisc.shtml ; .../enso_disc_jul2026/ensodisc.shtml
Kind:        primary. Earlier CPC discussions of 9 July, 13 August, 10 September and 8 October 2026.
Establishes: How CPC's record odds moved. July: "an 81% chance of a very strong El Niño during October-December ... that would rank among the largest El Niño events in the historical record going back to 1950". August: 69% for OND ≥ +2.5 RONI. September: 75%. October: "54% for September-November, 83% for October-December, and 70% for November-January". November: ~60% for OND and NDJ. The SON outcome is now published at 2.15, short of +2.5.
Locators:    paragraph 2 of each discussion.
```

```text
URL:         https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso/roni/strengths/
Kind:        primary. CPC strength probabilities, issued November 2026.
Establishes: Verified against RONI. The chance of RONI ≥ 2.0°C is 100% for OND, 96% for NDJ, 79% for DJF and 35% for JFM. The top bin is "≥ 2.0", so this table does not show the +2.5 record odds.
Locators:    data table.
```

```text
URL:         https://wmo.int/media/news/record-breaking-el-nino-set-continue-until-least-march-2027
Kind:        primary for what the WMO and the UN Secretary-General claim, not for the ranking itself, since the release names no index.
Establishes: The record claim being tested. The release is dated 3 December 2026. It quotes WMO Secretary-General Celeste Saulo and UN Secretary-General António Guterres. It forecasts Niño-region SST anomalies of "a record 3.6 °C above normal during December 2026–February 2027" with "about 3.7°C in December, 3.8°C in January, and 3.4°C in February". No index, dataset or baseline is named.
Locators:    paragraphs 1, 4, 7, 8.
Quote:       "The 2026/2027 El Niño has broken away from the rest of the pack. It is the strongest El Niño since the start of modern datasets in 1950." (Saulo); "The strongest El Niño on record is turning an already overheated world into a planetary pressure cooker." (Guterres)
```

```text
URL:         https://wmo.int/resources/publication-series/el-ninola-nina-updates/november-2026  (factsheet: https://wmo.int/sites/default/files/2026-12/Factsheet-ENSO-Update-November-2026_en.pdf)
Kind:        primary. The WMO El Niño/La Niña Update for November 2026, prepared with the International Research Institute for Climate and Society (IRI) and released on 3 December.
Establishes: "This is the strongest event since start of modern records in 1950." The update says El Niño reached "exceptional intensity in August–October 2026", and gives a near-100% chance of El Niño through January–March 2027, 90% for February–April and 80% for March–May. It does not name an index.
Locators:    key-messages bullets; first paragraph; factsheet right column.
```

```text
URL:         https://iopscience.iop.org/article/10.1088/1748-9326/abe9ed
Kind:        primary. The peer-reviewed method paper behind RONI: van Oldenborgh, Hendon, Stockdale, L'Heureux, Coughlan de Perez, Singh and van Aalst, "Defining El Niño indices in a warming climate", Environ. Res. Lett. 16 044003 (2021). L'Heureux is the CPC ENSO team lead named in PNS 26-05.
Establishes: The abstract says "global warming has caused warm El Niño events to seem bigger than they are, while cold La Niña events seem smaller". Section 4 gives the relative index as the Niño-3.4 anomaly minus the contemporaneous 20°S–20°N tropical-mean anomaly, renormalized by multiplying by 1/(1 − A). A is the regression of the tropical-mean anomaly on Niño-3.4 after year-on-year differencing, computed month by month. Section 3 gives the Niño-3.4 trend as 0.64 ± 0.18 K/100 ppm against 0.90 ± 0.05 K/100 ppm for the tropical band, and the authors say the central value "seems to be somewhat overcorrected". Section 6 says the 2015/16 peak "contained a contribution from global warming of about 0.3 °C relative to 1997/98 and 0.5 °C relative to 1982/83".
Locators:    abstract; sections 3, 4 and 6. Read through WebFetch extraction; a direct PDF download returned 403.
```

```text
URL:         https://www.cpc.ncep.noaa.gov/data/indices/sstoi.indices ; https://www.cpc.ncep.noaa.gov/data/indices/rel_mthsst9120.txt ; https://www.cpc.ncep.noaa.gov/data/indices/rel_wksst9120.txt
Kind:        primary. CPC monthly and weekly OISSTv2.1 Niño indices, absolute on the fixed 1991–2020 base and relative.
Establishes: The same ocean on a second dataset. The absolute Niño-3.4 anomaly for 2026 is Oct 3.25 and Nov 3.20, the highest in the OISST record (from 1982). The previous high was Nov 2015 at 2.72. Relative OISST: Oct 2026 2.45, Nov 2.29, against Dec 1982 2.51 and Nov 2015 2.41. The weekly relative Niño-3.4 read 2.4 for the weeks of 18 Nov, 25 Nov and 2 Dec 2026.
Locators:    rows 2026 8–11; rows 1982 12, 2015 11; weekly rows 18NOV2026–02DEC2026.
```

```text
URL:         https://www.cpc.ncep.noaa.gov/data/indices/soi
Kind:        primary. CPC Southern Oscillation Index (standardized Tahiti − standardized Darwin sea-level pressure), Last-Modified 2 Dec 2026.
Establishes: An atmospheric check that needs no SST baseline. Standardized-block minima, as monthly and 3-month means: 1982-83 −3.6 and −3.17 (centred Feb 1983); 1997-98 −2.7 and −2.37 (Feb 1998); 1991-92 −2.9 and −1.93; 2015-16 −2.2 and −1.60; 2026 so far −2.4 (Jul) and −1.83 (centred Aug). 2026 monthly values: Jun −1.4, Jul −2.4, Aug −1.1, Sep −2.0, Oct −1.1, Nov −1.1.
Locators:    second block ("STANDARDIZED DATA"); rows 1982, 1983, 1997, 1998, 2015, 2016, 2026.
```

```text
URL:         https://www.drought.gov/news/new-noaa-el-nino-southern-oscillation-index-supports-drought-early-warning-2026-03-11
Kind:        primary for NOAA's stated position. Published by NOAA's National Integrated Drought Information System and reviewed by Michelle L'Heureux (CPC) and Andrew Hoell (NOAA Physical Sciences Laboratory).
Establishes: "in most cases, RONI will dampen the strength of El Niños and amplify La Niñas when compared to the traditional ONI." It gives the 2023-24 El Niño as "0.6 ºCelsius cooler" on RONI. The 2020-23 "triple-dip" La Niña becomes one continuous event on RONI.
Locators:    paragraphs 2, 7 and 8; acknowledgement at the end.
```

```text
URL:         https://www.carbonbrief.org/analysis-super-el-nino-reaches-remarkable-all-time-record/
Kind:        secondary. Analysis by Zeke Hausfather (per page metadata), not the index owner.
Establishes: That by 21 September 2026 the record claims rested on the ONI convention. The daily Niño-3.4 anomaly was 3.11°C against the previous record of 3.08°C (18 Nov 2015). The article puts RONI "at around 2.5C in mid-September, some 0.7C below the 1982 record" (a daily RONI). Its model summary: a peak monthly anomaly "of around 4.1C", with 80% of 674 runs from 14 models between 3.4 and 4.6°C, and "Every single model run peaks above the 2015-16 record."
Locators:    sections on daily Niño-3.4, RONI and forecasts. Published 21 Sep 2026, updated 23 Sep.
Note:        Its forecast is contradicted by the observed monthly peaks so far (see Contradictions). Use it only for the forecast and framing, never for an index value.
```

```text
URL:         https://www.sciencenews.org/article/super-el-nino-historic-effect-hurricane
Kind:        secondary. Science News, Nikk Ogasa, 20 November 2026.
Establishes: The press framing ("unlike any other on record"). It reports a daily Niño-3.4 average above 30°C on 18 October and a September daily anomaly above 3.03°C, both citing Climate Reanalyzer, and an eastern Pacific accumulated cyclone energy of 331 by mid-October against the 2018 record of 318. It names no index for the record claim.
Locators:    paragraphs on the 18 October reading and the Pacific season.
```

## Contradictions

- **WMO against NOAA's official index, same day.** On 3 December the WMO release and update call the event "the strongest El Niño since the start of modern datasets in 1950". The RONI table CPC posted that day puts SON 2026 at 2.15 (2.2 rounded), below 1982-83 (2.40), 1997-98 (2.28) and 2015-16 (2.25). The WMO names no index. Its claim matches the ONI (2.73, a record) and the OISST absolute monthly anomaly (3.25, a record). It does not match RONI on either dataset.
- **CPC's own odds against the November data.** On 12 November CPC put the chance of an OND or NDJ RONI of at least +2.5 at about 60%. The November relative Niño-3.4 published on 3 December (2.09) fell from October (2.29). For an OND RONI of +2.5, December would need 3.12; for one that rounds to 2.5 (≥2.45), it would need 2.97. The highest month in the 1950–2026 record is 2.50 (Jan 1983). For NDJ, December and January would have to average 2.71 (or 2.63). CPC's odds were issued before the November value existed, and recent values can be revised for two months. In October, CPC gave SON 54%, and SON came in at 2.15.
- **Forecasts against outcomes.** Carbon Brief (21 Sep) summarized model forecasts of a monthly peak "around 4.1C", with every run above 2015-16. The observed monthly Niño-3.4 peaks are 2.83 (ERSSTv6, ONI convention, Oct) and 3.25 (OISST, 1991–2020 base, Oct). The WMO now forecasts 3.7°C for December and 3.8°C for January. The weekly OISST absolute anomaly was 3.3–3.4 through the week of 25 November.
- **ERSSTv5 against v6.** The 2026 ONI is a record only on ERSSTv6. On v6, 2015-16 peaks at 2.6; on v5 it peaked at 2.8 (NDJ 2015). The v5 ONI stopped after MJJ 2026, so no v5 2026 peak exists to compare. I could not find a CPC notice dating the v6 switch.
- **Different "+2.5" figures.** CPC's November discussion says Niño-3.4 reached "+2.5C". That is a relative OISSTv2.1 value (Fig. 2 caption). The ERSSTv6 relative value for October is 2.29, and the official RONI is built on ERSSTv6.
- **The atmosphere.** The SOI, which uses no SST baseline, has 2026 at a 3-month minimum of −1.83. That is weaker than 1982-83 (−3.17) and 1997-98 (−2.37), slightly stronger than 2015-16 (−1.60), and close to 1991-92 (−1.93). So far this matches RONI's ordering better than the ONI's. This is my comparison, not CPC's. The SOI is noisy month to month, and the atmospheric peak of past events came in January–February, which 2026 has not reached.
- **The case for the absolute index, in its holders' words.** The WMO (Saulo) and the UN Secretary-General (Guterres) use the absolute framing ("strongest El Niño on record"). Carbon Brief adds a narrower version: the event is record-setting for its time of year even on RONI. I found no published argument, in the words of a named scientist, that absolute Niño-3.4 is the better measure of ENSO strength. The WMO gives no reason for its choice.

## Numbers

```text
Figure: ONI (ERSSTv6) SON 2026 = +2.73°C; prior record NDJ 2015 = +2.59°C
Owner:  NOAA CPC, oni.ascii.txt (updated 3 Dec 2026)
Scope:  3-month running mean, centred 30-year base periods updated every 5 years, 1950–2026
```
```text
Figure: RONI (ERSSTv6) SON 2026 = +2.15°C (table 2.2); event peaks 1982-83 2.40 (DJF 1983), 1997-98 2.28 (NDJ 1997), 2015-16 2.25 (NDJ 2015)
Owner:  NOAA CPC, RONI.ascii.txt and the RONI v6 table
Scope:  3-month running mean, 1991–2020 base, 1950–2026; 2026 is fourth by event peak
```
```text
Figure: Record threshold = RONI ≥ +2.5°C for a 3-month season; CPC odds for OND: 69% (Aug), 75% (Sep), 83% (Oct), ~60% (Nov); for SON (Oct discussion) 54%, outcome 2.15
Owner:  NOAA CPC ENSO Diagnostic Discussions, Aug–Nov 2026
Scope:  OND and NDJ 2026; SON 2026
```
```text
Figure: Monthly relative Niño-3.4 (ERSSTv6) 2026: −1.09, −0.69, −0.50, −0.13, 0.52, 1.07, 1.33, 1.67, 2.07, 2.29, 2.09 (Jan–Nov); record month Jan 1983 2.50
Owner:  NOAA CPC, Rnino34.ascii.txt
Scope:  monthly, Dec 1949–Nov 2026
```
```text
Figure: December 2026 relative value needed for an OND RONI of 2.5: 3.12°C (2.97°C for ≥2.45, which rounds to 2.5); December and January average needed for NDJ: 2.71°C (2.63°C)
Owner:  computed from Rnino34.ascii.txt (OND = mean of Oct 2.29, Nov 2.09, Dec; NDJ = mean of Nov, Dec, Jan); CPC threshold from the 12 Nov discussion
Scope:  my arithmetic; assumes no revision to the Oct and Nov values
```
```text
Figure: ONI-convention monthly Niño-3.4 (ERSSTv6) 2026: Aug 2.17, Sep 2.54, Oct 2.83, Nov 2.82; past peaks Jan 1983 2.23, Nov 1997 2.42, Jan 2016 2.67
Owner:  NOAA CPC, detrend.nino34.ascii.txt
Scope:  monthly
```
```text
Figure: OISST Niño-3.4, 1991–2020 base: Oct 2026 3.25, Nov 3.20 (record; prior Nov 2015 2.72). Relative: Oct 2026 2.45, Nov 2.29 (record Dec 1982 2.51)
Owner:  NOAA CPC, sstoi.indices and rel_mthsst9120.txt
Scope:  monthly, Sep 1981 / Jan 1982 to Nov 2026
```
```text
Figure: ONI v5 against v6, 2015-16 peak: 2.8 (v5, NDJ 2015) against 2.6 (v6, NDJ 2015). RONI v5 against v6, 1982-83 peak: 2.5 against 2.4
Owner:  NOAA CPC ONI v5/v6 and RONI v5/v6 tables
Scope:  rounded to 0.1°C
```
```text
Figure: Event peaks, ONI v6 / RONI v6 (season): 1957-58 1.69 (DJF58) / 1.89 (DJF58); 1965-66 1.82 (OND65) / 1.99 (OND65); 1972-73 1.84 (OND72) / 1.97 (OND72); 1982-83 2.14 (DJF83) / 2.40 (DJF83); 1991-92 1.54 (DJF92) / 2.12 (DJF92); 1997-98 2.37 (NDJ97) / 2.28 (NDJ97); 2009-10 1.50 (NDJ09) / 1.50 (NDJ09); 2015-16 2.59 (NDJ15) / 2.25 (NDJ15); 2023-24 1.99 (NDJ23) / 1.42 (OND23); 2026 2.73 (SON26) / 2.15 (SON26)
Owner:  computed from oni.ascii.txt and RONI.ascii.txt
Scope:  maximum 3-month value from May of the onset year to April of the next; 2026 runs through SON only
```
```text
Figure: Annual-mean ONI − RONI (°C), 1950–2026: 1950 −0.20, 1951 −0.20, 1952 −0.05, 1953 −0.11, 1954 −0.25, 1955 −0.30, 1956 −0.36, 1957 −0.13, 1958 −0.06, 1959 −0.07, 1960 −0.08, 1961 −0.06, 1962 −0.03, 1963 +0.03, 1964 −0.10, 1965 −0.23, 1966 −0.14, 1967 −0.23, 1968 −0.17, 1969 +0.08, 1970 −0.08, 1971 −0.35, 1972 −0.20, 1973 +0.03, 1974 −0.23, 1975 −0.32, 1976 −0.32, 1977 −0.15, 1978 −0.11, 1979 −0.00, 1980 +0.04, 1981 −0.07, 1982 −0.16, 1983 +0.03, 1984 −0.01, 1985 −0.11, 1986 −0.09, 1987 +0.07, 1988 +0.28, 1989 +0.00, 1990 −0.02, 1991 −0.24, 1992 −0.37, 1993 −0.28, 1994 −0.24, 1995 −0.03, 1996 −0.03, 1997 −0.07, 1998 +0.23, 1999 −0.01, 2000 −0.00, 2001 +0.00, 2002 −0.04, 2003 +0.09, 2004 −0.03, 2005 +0.03, 2006 +0.00, 2007 −0.00, 2008 −0.01, 2009 +0.08, 2010 +0.16, 2011 +0.02, 2012 +0.06, 2013 +0.15, 2014 +0.17, 2015 +0.20, 2016 +0.46, 2017 +0.41, 2018 +0.25, 2019 +0.35, 2020 +0.48, 2021 +0.31, 2022 +0.29, 2023 +0.45, 2024 +0.64, 2025 +0.44, 2026 +0.50 (10 seasons)
Owner:  computed from oni.ascii.txt and RONI.ascii.txt (ERSSTv6)
Scope:  mean of the 12 overlapping seasons per year; the largest single-season gap is FMA 2024 +0.76; SON 2026 gap +0.58
```
```text
Figure: 2023-24 El Niño: RONI +1.5°C against ONI +2.1°C (CPC circular); "0.6 ºCelsius cooler" (drought.gov)
Owner:  NOAA CPC circular; NOAA NIDIS
Scope:  event peak as stated by NOAA (my recomputed v6 peaks: 1.42 against 1.99)
```
```text
Figure: SOI (standardized) 3-month minimum: 1982-83 −3.17; 1997-98 −2.37; 1991-92 −1.93; 2026 −1.83 (to Nov); 2015-16 −1.60; 2023-24 −0.87
Owner:  computed from CPC soi (standardized block)
Scope:  3-month centred means, May of the onset year to April of the next
```
```text
Figure: WMO forecast Niño-region anomaly: 3.7°C Dec 2026, 3.8°C Jan 2027, 3.4°C Feb 2027; DJF mean 3.6°C
Owner:  WMO press release, 3 Dec 2026
Scope:  forecast; baseline and dataset not stated
```

## Limits

- I could not establish which index, dataset or baseline the WMO used for "strongest since 1950". Neither the release nor the update says.
- I could not find a dated CPC notice for the ONI and RONI switch from ERSSTv5 to ERSSTv6. The v5 tables stop at MJJ 2026 (ONI) and AMJ 2026 (RONI), which bounds the switch to mid-2026 or later.
- The coefficient A (month-by-month regression) in RONI = (N34 − T)/(1 − A) is not published in the files I read. The tropical-mean anomaly T for 2026 therefore cannot be backed out exactly, and the article should not state a value for it.
- The October and November 2026 values are provisional and can be revised for up to two months (CPC notice). The OND and NDJ RONI outcomes are unknown until the 5 January and early February updates. CPC's next discussion is on 10 December.
- The SOI comparison is my own. No NOAA document makes it, and the event's atmospheric peak may still be ahead.
- I found no named scientist's published argument that the absolute index measures ENSO strength better. The fair statement of that side rests on the WMO and UN wording.
- I could not read IFLScience's "complicated question" piece (CloudFront 403) or Newsweek's "officially strongest" piece. Neither is cited.

## Source assets

```text
Asset: CPC "compare_RONI_ONI.png", the difference between legacy ONI and RONI and both time series, 1950 to Jan 2026 (https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso_update/compare_RONI_ONI.png, Last-Modified 14 Jan 2026)
Shows: NOAA's own picture of the offset growing in recent decades
Crop:  keep both panels and axis labels; it predates the 2026 event, so redraw with current data rather than reuse
```
```text
Asset: CPC ENSO discussion Fig. 2, "rel_nino_month-hr.png": relative Niño indices (OISSTv2.1) (https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso_update/rel_nino_month-hr.png, updated 3 Dec 2026)
Shows: the four relative Niño indices through November 2026
Crop:  keep the Niño-3.4 panel and its date axis
```
```text
Asset: CPC RONI circular, the figure of ONI, RONI and their difference, plus the reclassification timeline (roni-info-may-2026.pdf, page 1 right column and page 2)
Shows: the reclassified winters (1958-59, 2014-15, 2019-20 lost; 1992-93 gained)
Crop:  keep the legend; omit the circular's marketing text
```
```text
Asset: CPC RONI table page, the colour-coded warm and cold episodes (https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso/roni/)
Shows: where 2026 sits among the red cells
Crop:  rows 1982–83, 1997–98, 2015–16, 2026 only
```
```text
Asset: WMO factsheet, ENSO probability graphic (Factsheet-ENSO-Update-November-2026_en.pdf, page 1)
Shows: the ~100% El Niño probability for DJF
Crop:  none needed; low value for this argument
```
None found for van Oldenborgh et al. 2021 (not opened as a PDF), Carbon Brief or Science News that the argument needs.

## Discarded

```text
https://www.iea.org/reports/energy-efficiency-2026/executive-summary: candidate topic; Cloudflare challenge, PDF download refused; not read
https://www.oecd.org/en/about/news/press-releases/2026/12/oecd-economic-outlook-growth-holds-but-buffers-are-wearing-thin.html: candidate topic (4 Dec); rejected as forecast revisions with little drawable firsthand material; read only via search summary
https://www.quantamagazine.org/update/169766/: VP vs VNP runner-up; AI-lab result, outside the date window, against the balance instruction
https://www.hcplive.com/view/shasta-3-4-plozasiran-could-cut-acute-pancreatitis-risk-by-78-across-shtg-spectrum: plozasiran candidate; results date from August (ESC) and November (AHA); no December NEJM paper found
https://www.wbur.org/news/2026/11/24/there-was-just-one-atlantic-hurricane-this-year-a-repeat-next-year-is-unlikely: hurricane runner-up; secondary reports disagree on dates (Oct 7 vs Oct 8) and no NOAA season summary was found
https://www.iflscience.com/el-nino-is-reaching-its-peak-so-exactly-how-record-breaking-will-it-be-thats-a-complicated-question-85325: CloudFront 403; known only from a search snippet
https://wikifarmer.com/library/en/article/el-nino-2026-oni-roni-indices: secondary table whose figures (RONI +2.46, ONI +1.97 through October) reverse and contradict the CPC files
https://www.psl.noaa.gov/enso/dashboard.html: search snippet reports monthly values (RONI 4.31) inconsistent with CPC files; not opened; not needed
```
