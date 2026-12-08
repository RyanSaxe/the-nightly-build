# Evidence record: feature/east-asia-offshore-turbine-count (researcher 01)

The EA-OWT release (figshare v7) supports a by-country, by-year turbine breakdown, and official figures exist to set beside it. Three findings change the commissioned angle. First, the file has only three values in its Country field (China, Korea, Japan). All 450 turbines off Taiwan's west coast are labelled "China", and Vietnam lies outside the study area. A country breakdown therefore has to split Taiwan out by coordinates, and this record does that with a stated rule. Second, the satellite record and the official record agree closely. For Taiwan the satellite count at end-2024 is 371 turbines against an official 374 installed. For mainland China, the summed rated capacity of detected turbines is within 2.5–3.9% of NEA's cumulative grid-connected capacity at every year-end from 2022 to September 2025. The one large gap runs against the expected direction. At end-2021 the satellite record is 6.9% below NEA, and its 2021 additions are 16.3% below NEA's, even though a tower should be visible before it is grid-connected. A likely mechanism is that the method averages a whole year of imagery per pixel and NEA's 2021 connections fell 87% in the second half. That mechanism is this researcher's inference and the paper does not state it. Third, the paper validates turbine locations in 2025 and never validates the year a turbine is assigned, so every by-year claim rests on an unvalidated field. The policy cause of the 2021 jump is documented in two primaries (NDRC 2019 No. 882 and MOF/NDRC/NEA 2020 No. 4). Official China statistics are reported in capacity (万千瓦), not turbines. The capacity comparison relies on the dataset's own Cap_MW attribute, which the authors compiled from government and project records, so it is not fully independent of the official side. The evidence is thin on official turbine counts for China, Japan and Korea, on an NEA year-end figure for 2022 and 2023 (derived here from quarterly releases), and on whether intertidal turbines fall inside the study frame.

## Sources

```text
URL:         https://www.nature.com/articles/s41597-026-08879-5
Kind:        primary. The authors' own data descriptor; owns the method, the counts, the validation and the stated limits.
Establishes: EA-OWT method, cumulative counts 2019–2025, accuracy metrics, definition of First_Year, attribute completeness.
Paraphrase:  Wang F., Hu X., Hou Y., Xi B., Zhang S., Zhang T. & Yang X., "East Asian offshore wind turbine dataset", Scientific Data (2026), published 7 December 2026 (received 6 April 2026, accepted 16 November 2026). Authors at the School of Geography and the Institute of Marine Sustainable Development, Liaoning Normal University (Dalian), and the School of Geodesy and Geomatics, Wuhan University. Corresponding author: Yingzi Hou. Funded by NSFC grant 42502295. The page carries an accelerated-preview notice: "We're sharing this article early ... This version is subject to further edits and will be replaced automatically by the final Version of Record."
             Method: study area is a 200-km seaward buffer from the Natural Earth 1:50m Admin-0 coastline, "covering the main offshore wind development waters of China, Japan, and South Korea". Sentinel-2 L2A harmonized imagery in Google Earth Engine, 0.5° grid; per cell and year, scenes with <5% scene cloud, SCL-masked, then "a pixel-wise arithmetic mean was calculated from the remaining valid observations". 2019–2024 windows ran 1 January to 30 December; the 2025 window ended in September. RGB (B4, B3, B2) at 10 m fed to YOLOv5 (v6.0), fine-tuned from COCO yolov5s on 2,978 training and 300 validation patches annotated by three experts on 2024 imagery.
             Three detection stages: screening at confidence 0.80 cut 1,362 cells to 84; detailed detection at 0.75 produced the finalized 2025 layer; temporal detection at 0.50 searched each 2019–2024 composite in the same 84 cells. First_Year "was assigned to the earliest composite in which these criteria were satisfied"; no fixed number of consecutive detections required; once confirmed, a turbine is kept in later layers even if undetected. "Foundations and incomplete construction-stage structures were excluded."
             Validation: 30 of 84 cells sampled at random; 2,781 reference turbines interpreted from 2025 Sentinel-2 imagery; TP 2,780, FP 1, FN 1 at 200 m (Precision/Recall/F1 99.96%); 99.89% at 50 m. 2019 comparison on 1,193 reference turbines in 21 cells: EA-OWT 99.92/99.83/99.87%; DeepOWT 94.98/96.81/95.89%; GOWT v1.3 83.88/95.05/89.12%; Global_OWT 81.60/98.49/89.25%.
             The paper never mentions Taiwan, Vietnam, intertidal turbines, or any official installation statistic (text search of the full HTML for those terms returns nothing).
Locators:    Abstract; Methods > Study area and image selection (para 1); Methods > Temporal detection; Methods > Post-processing and attribute compilation (para 2, Country assignment); Technical Validation > Accuracy evaluation (paras 1–3, Table 4); > Comparison with published offshore wind turbine datasets (paras 1–3); Data Overview (para 1); Usage Notes (paras 1–2); Tables 1–4 at /tables/1–4.
Quote:       "First_Year represents imagery-inferred first appearance rather than installation, commissioning, or operational status." (Methods > Temporal detection)
Quote:       "these values should not be interpreted as full-domain accuracy" (Usage Notes, para 2)
Quote:       "the historical reconstruction is conditional on this screening frame; a turbine that existed historically only in a cell outside the retained frame could therefore be omitted." (Methods > Temporal detection)
```

```text
URL:         https://doi.org/10.6084/m9.figshare.31742200.v7  (landing page https://figshare.com/articles/dataset/EA-OWT/31742200/7)
Kind:        primary. The released dataset itself; owns every per-turbine record.
Establishes: Per-turbine Turb_ID, Class, Country, Type, Cap_MW, Rotor_m, First_Year, Longitude, Latitude; the seven cumulative annual layers.
Paraphrase:  Version 7 (of 7), published 2026-09-07, figshare author "Xinyue HU". Files used: EA-OWT_2019.csv … EA-OWT_2025.csv. EA-OWT_2025.csv is figshare file 68280124, 730,601 bytes, MD5 d55bdd1e121bdc76e15d482fa4086973 (checksum verified locally). The figshare API returns license = null for v7; the paper states the release is CC BY 4.0. The figshare description repeats the cumulative counts and says users needing commissioning dates should "cross-check the imagery-inferred records against authoritative project documentation". VALIDATION_README.md (file 68280154) restates the 2025 validation and calls the metrics "conditional agreement metrics ... not an absolute full-domain accuracy or screening-completeness estimate".
Locators:    figshare API v2 /articles/31742200/versions/7 (description, files); VALIDATION_README.md "Matching rule and final result".
             Local copies: researcher/01/data/figshare/. Analysis: researcher/01/analysis.py -> analysis_output.txt; researcher/01/taiwan_check.py -> taiwan_check_output.txt.
```

```text
URL:         https://www.nea.gov.cn/2022-01/28/c_1310445390.htm
Kind:        primary. National Energy Administration (国家能源局) transcript of its Q1 2022 online press conference; NEA owns China's grid-connected statistics.
Establishes: 2021 offshore wind additions and end-2021 cumulative, mainland China, grid-connected capacity.
Paraphrase:  In 2021 national wind additions were 47.57 GW, of which onshore 30.67 GW and offshore 16.90 GW (1690万千瓦). At end-2021 offshore cumulative was 26.39 GW (2639万千瓦).
Locators:    Section on wind construction and operation (paragraph beginning "2021年，全国风电新增并网装机4757万千瓦").
Quote:       "海上风电新增装机1690万千瓦 ... 海上风电累计装机2639万千瓦"
```

```text
URL:         http://www.nea.gov.cn/2023-04/27/c_1310714655.htm
Kind:        primary. NEA Q2 2023 press conference transcript.
Establishes: Q1 2023 offshore additions 0.51 GW; cumulative offshore at end of Q1 2023 30.89 GW.
Locators:    "（二）风电建设和运行情况" paragraph.
```

```text
URL:         https://www.nea.gov.cn/2023-10/31/c_1310748132.htm
Kind:        primary. NEA Q4 2023 press conference transcript.
Establishes: Q1–Q3 2023 offshore additions 1.43 GW; cumulative offshore at end-September 2023 31.89 GW.
Locators:    "（二）风电建设和运行情况" paragraph.
```

```text
URL:         https://www.nea.gov.cn/2024-04/29/c_1212357856.htm ; http://www.nea.gov.cn/2024-07/31/c_1310783334.htm ; http://www.nea.gov.cn/2024-10/31/c_1212406333.htm
Kind:        primary. NEA quarterly press-conference releases, 2024.
Establishes: Offshore additions Q1 2024 0.69 GW (cum. 38.03 GW end-March); H1 2024 0.83 GW (cum. 38.17 GW end-June); Q1–Q3 2024 2.47 GW (cum. 39.10 GW end-September).
Locators:    the "风电建设和运行情况" paragraph in each.
Note:        These cumulative figures are not additive with the year-to-date additions (end-June 38.17 + 1.64 ≠ 39.10), so NEA revises between releases. Use the stated cumulative points, not sums.
```

```text
URL:         https://www.nea.gov.cn/20251114/b6fcf289426c41fc88c1aa12f1ebaeae/c.html
Kind:        primary. NEA website news item (reporting a Dalian industry conference).
Establishes: End-2024 offshore cumulative grid-connected capacity 41.27 GW, 49.6% of the world's.
Locators:    paragraph 1.
Quote:       "截至2024年底，累计并网容量达4127万千瓦，占全球累计容量的49.6%。"
```

```text
URL:         https://www.nea.gov.cn/2024-11/22/c_1212407828.htm
Kind:        primary. NEA website news item (People's Daily reporter Wang Hao).
Establishes: End-Q3 2024 cumulative 39.10 GW; states cumulative installed capacity grew "from under 5 GW in 2018 to 37.70 GW in 2023" (累计装机容量, a different basis from the quarterly grid figures).
Locators:    paragraphs 1 and 3.
```

```text
URL:         https://www.nea.gov.cn/20251031/7be6728f6d8a48a4955a24a45013b37f/c.html
Kind:        primary. NEA press conference release on Q1–Q3 2025 renewables grid operation.
Establishes: Q1–Q3 2025 offshore additions 3.50 GW; cumulative offshore at end-September 2025 44.61 GW. This is the point that matches the EA-OWT 2025 cut-off.
Locators:    "（二）风电建设和运行情况" paragraph.
Quote:       "海上风电350万千瓦。截至2025年9月底 ... 海上风电4461万千瓦"
```

```text
URL:         https://www.nea.gov.cn/20260212/742b8c6a078347b0b39de676c05c5d58/c.html
Kind:        primary. NEA "2025年可再生能源并网运行情况".
Establishes: 2025 offshore additions 6.59 GW; end-December 2025 offshore cumulative 0.47 亿千瓦 (47 GW, rounded).
Locators:    "（二）风电建设和运行情况", paragraphs 1–2.
```

```text
URL:         https://www.nea.gov.cn/20251121/e3643b0d5442484e932ad29b65fa3833/c.html
Kind:        primary for the restated NEA figure; the feature is NEA-site journalism.
Establishes: Repeats 44.61 GW at end-September 2025; repeats the industry target of 15 GW/yr offshore additions in the 15th Five-Year Plan from the "Beijing Wind Energy Declaration 2.0".
Locators:    paragraphs 1 and 5.
```

```text
URL:         https://www.ndrc.gov.cn/xxgk/zcfb/tz/201905/t20190524_962453.html
Kind:        primary. NDRC notice 发改价格〔2019〕882号, "关于完善风电上网电价政策的通知", dated 21 May 2019, effective 1 July 2019.
Establishes: The tariff deadline behind the 2021 rush.
Paraphrase:  Offshore benchmark tariff becomes a guide price, and newly approved offshore projects set tariffs by competition. The 2019 guide price for new near-shore projects is 0.80 yuan/kWh and the 2020 price 0.75. Projects approved before end-2018 keep their approval-time tariff only if all turbines are grid-connected by end-2021. Projects fully connected in 2022 or later get the guide price of the year of connection.
Locators:    Section 二 (关于海上风电上网电价), items (一)–(四).
Quote:       "对2018年底前已核准的海上风电项目，如在2021年底前全部机组完成并网的，执行核准时的上网电价；2022年及以后全部机组完成并网的，执行并网年份的指导价。"
```

```text
URL:         https://www.gov.cn/zhengce/zhengceku/2020-02/03/content_5474144.htm
Kind:        primary. State Council policy library copy of 财建〔2020〕4号, "关于促进非水可再生能源发电健康发展的若干意见", issued by the Ministry of Finance, NDRC and NEA, dated 20 January 2020 (source given as the MOF website).
Establishes: Central subsidy cut-off for offshore wind.
Paraphrase:  New offshore wind and solar-thermal projects no longer enter central fiscal subsidy. Existing offshore wind projects that were approved and have all turbines grid-connected by 31 December 2021 receive subsidy under the corresponding price policy.
Locators:    Section 一, item (一), final two sentences.
Quote:       "新增海上风电和光热项目不再纳入中央财政补贴范围，按规定完成核准（备案）并于2021年12月31日前全部机组完成并网的存量海上风力发电和太阳能光热发电项目，按相应价格政策纳入中央财政补贴范围。"
```

```text
URL:         https://www.gwec.net/reports  (PDF read from https://gowa-energy.org/files/media/document/GWEC%20Global%20Offshore%20Wind%20Report%202025.pdf)
Kind:        primary for GWEC's own market-intelligence figures (an industry body's dataset). Secondary for China, where GWEC draws on national sources. The PDF is hosted by the Global Offshore Wind Alliance. gwec.net gates the download behind a form.
Establishes: End-2024 cumulative and 2024 additions by Asian market.
Paraphrase:  End-2024: Asia 46.3 GW, of which China 41.8 GW (90%), Taiwan (China) 3.0 GW, Vietnam (intertidal) 0.8 GW, Japan 0.3 GW, South Korea 0.2 GW. In 2024 Taiwan commissioned 107 units (933 MW) across Yunlin, Greater Changhua 1 & 2a, Changfang Phase 2 & Xidao, and ZhongNeng. Japan's 112 MW Ishikari Bay New Port (14 SGRE SG8.0-167) began commercial operation in early 2024. South Korea commissioned 18 Doosan 5.56 MW turbines at the 100 MW Jeju Hallim farm. China added 4.04 GW grid-connected in 2024. As of May 2025, South Korea's installed offshore capacity "remains under 0.2 GW".
Locators:    PDF p.49 (printed p.47) for Taiwan/Japan/Korea 2024; PDF p.50 (printed p.48) for end-2024 cumulative by market; PDF p.55 (printed p.53) for China 4.04 GW and Korea under 0.2 GW.
```

```text
URL:         https://www.gwec.net/reports  (PDF read from https://gowa-energy.org/files/media/document/GWEC%20Global%20Offshore%20Wind%20Report%202026.pdf ; PDF created 3 June 2026)
Kind:        primary for GWEC's market figures, as above.
Establishes: End-2025 cumulative and 2025 additions by Asian market.
Paraphrase:  Global additions in 2025 were 9.3 GW; China 71% of new installations (the APAC outlook chart gives China 6,592 MW for 2025). Taiwan commissioned 600 MW in 2025 across Hai Long 2 & 3 and Greater Changhua 2b & 4, "Both projects used SG 14.0 wind turbines, but with different rotor diameters". South Korea commissioned the 99 MW Jeonnam 1 (nine SGRE SG11.0-200) plus one Unison U151-4.3 MW at Yeonggwang Yaksu. End-2025 APAC 53.5 GW: China 48.4 GW, Taiwan (China) 3.6 GW, Vietnam 0.9 GW (intertidal), Japan 0.3 GW, South Korea 0.3 GW. The 16.8 MW Goto floating project's turbines were all installed before end-2025 and commissioned in early 2026.
Locators:    PDF p.38 (printed p.36) pie charts; PDF p.39 (printed p.37) Taiwan/Korea 2025; PDF p.40 (printed p.38) cumulative; PDF p.41 (printed p.39) floating/Goto; PDF p.88 (printed p.86) APAC chart.
```

```text
URL:         https://ea02.moeaea.gov.tw/d0308/news/more.aspx?cid=198&id=7397
Kind:        secondary. A reprint, on the Energy Administration's renewable-energy information site, of an Economic Daily News (UDN) report dated 5 Feb 2025. It reports a Ministry of Economic Affairs (MOEA) statement. The MOEA's own press pages (moea.gov.tw) returned 403 to every request and are gated, not dead.
Establishes: That MOEA said, as of end-2024, 374 offshore turbines installed totalling 3.04 GW, of which 367 grid-connected totalling 3 GW.
Paraphrase:  Same article reports BNEF's figure that Taiwan added 1,783 MW in 2024 across six projects with "more than 200" turbines (a BNEF figure on a different basis from GWEC's 933 MW commissioned).
Locators:    paragraphs 1 and 4.
Quote:       "累計至2024年底，離岸風機共安裝374座，總裝置容量3.04百萬瓩（GW），其中已併網的風機有367座，裝置容量達到3GW"
```

```text
URL:         https://www.cna.com.tw/news/afe/202506040258.aspx
Kind:        secondary. Central News Agency (CNA) report dated 4 June 2025, quoting MOEA.
Establishes: That MOEA said, at end-May 2025, 7 wind farms complete, "more than 400" turbines installed, 374 grid-connected, >3 GW grid-connected; forecast 4.7 GW by end-2025.
Locators:    paragraph 1 (reporter Liu Chien-ling).
```

```text
URL:         https://www.chinatimes.com/realtimenews/20251229002561-260410
Kind:        secondary. China Times report dated 29 Dec 2025, quoting an Energy Administration (能源署) statement.
Establishes: That the Energy Administration said 474 turbines installed (4.4 GW) as of 26 December 2025, with 7 farms complete and connected.
Locators:    final paragraph of the article body.
Quote:       "截至114年12月26日，已累積474 座風力機安裝(裝置容量4.4 GW)"
```

```text
URL:         https://www.ctwant.com/article/478298/
Kind:        secondary. CTWANT report (2026) quoting the Energy Administration.
Establishes: That the Energy Administration said 100 turbines were installed in 2025 (ROC year 114), cumulative 4.43 GW; and 490 turbines, 4.6 GW as of 22 April 2026.
Locators:    paragraphs beginning "經濟部能源署說明" and "最後，經濟部能源署強調".
```

```text
URL:         https://www.kigyorichi.pref.fukuoka.lg.jp/en/news/detail/250804_3.html
Kind:        primary for the prefecture's statement of project status (Fukuoka Prefecture investment site), 4 Aug 2025.
Establishes: Kitakyushu Hibikinada: 25 turbines, 220 MW, "currently under construction", operation planned within FY2025. Commercial operation on 2 March 2026 is reported by trade press (not opened beyond search results).
Locators:    page body.
```

## Contradictions

- **Country labels against the obvious reading of "country".** EA-OWT's Country field labels all 450 turbines at 119.7–120.8°E, 23.5–24.8°N "China". These are the farms off Changhua, Yunlin and Miaoli (turbine types HTW5.2-127, SWT-6.0-154, SG 8.0-167 DD, V174-9.5MW, SG 14-222 DD, SG 14-236 DD), which GWEC lists under "Taiwan (China)" and Taiwan's MOEA counts as its own. The paper says only "Country was assigned from turbine coordinates" and does not say how Taiwan's waters were treated. NEA's releases give no Taiwan figure, and GWEC reports Taiwan separately from a China total that sits close to NEA's (41.8 GW against NEA's 41.27 GW at end-2024), so NEA's figures exclude Taiwan's farms and comparing the dataset's "China" total with NEA double-counts about 450 turbines and about 4.1 GW of rated capacity. The split rule used here is a clean geographic gap in the data: Fujian's farms sit at 117.0–118.2°E, 23.2–23.9°N and at 119.3–120.0°E, 25.1–25.9°N, with no turbines between them and Taiwan's cluster (taiwan_check_output.txt).
- **Direction of the 2021 gap.** The commission expects the satellite record to run ahead of official commissioning ("a turbine 'appears' in imagery when its tower is visible, not when it is commissioned"). That holds for Taiwan, Japan and Korea, where the dataset dates turbines a year before GWEC's commissioning year (details in Numbers). For mainland China in 2021 the dataset runs behind: 14,143 MW of first-seen rated capacity against NEA's 16,900 MW grid-connected (−16.3%), and an end-2021 stock 6.9% below NEA. In 2022 the dataset adds 6,675 MW. NEA's derived 2022 addition is about 4.0 GW (30.38 − 26.39 GW). CWEA's installation figure of 5.157 GW is known here only from search-result relays. The researcher's inference is that turbines erected in late 2021 were diluted in the 2021 annual mean composite and first passed the detector in 2022. The paper itself says only that "Differences in usable imagery could delay the earliest observable year". 87% of NEA's 2021 offshore grid additions came in the second half: H1 2021 was 2.146 GW (NEA figure as reported by The Paper, secondary), against 16.90 GW for the full year.
- **Jeonnam 1 turbine model.** EA-OWT records 10 turbines of "SG 10.0-193 DD" (10 MW each) at 125.9–126.0°E, 35.0°N. GWEC 2026 says Jeonnam 1 is nine SG11.0-200 turbines (99 MW). The location count matches; the Type/Cap_MW attribute disagrees. Treat per-turbine attributes as compiled, not verified.
- **NEA's own figures disagree with one another.** End-2023 cumulative is 37.34 GW derived from the H1 2024 release (38.17 − 0.83) but 37.70 GW in NEA's November 2024 news item ("累计装机容量", likely installed rather than grid-connected). Quarterly cumulative values are not additive with year-to-date additions. End-2021 is 2639万千瓦 in NEA's transcript, while 2,693万千瓦 appears in a China Renewable Energy Engineering Institute report as relayed by People's Daily (secondary, not opened).
- **Taiwan 2024 additions differ by source and basis.** GWEC: 107 units, 933 MW commissioned. BNEF (via UDN): 1,783 MW, "more than 200" turbines. EA-OWT: 93 turbines first seen in 2024, 817.5 MW. Cumulative figures agree more closely than annual ones.
- **The paper's README and the release disagree on one detail.** VALIDATION_README.md says "no 2019 validation file is included in this package", yet figshare v7 contains a Validation-19 set (DeepOWT, GOWT v1.3, Global_OWT, 1,193 reference turbines, 21 cells). This is cosmetic. It does not affect counts.

## Numbers

### EA-OWT release (computed by analysis.py from figshare v7 CSVs)

```text
Figure: cumulative turbines 2019–2025 (Sep): 1,714; 2,488; 5,039; 6,120; 6,981; 7,544; 7,919
Owner:  EA-OWT paper (Data Overview para 1) and figshare v7; reproduced exactly from CSV row counts
Scope:  all turbines within the 84 retained cells; 2019 layer includes everything built before 2019; 2025 = January–September
```

```text
Figure: each annual CSV equals the 2025 CSV filtered to First_Year <= year (checked: exact Turb_ID match for all seven years)
Owner:  analysis.py consistency check
Scope:  so the 2025 file alone carries the full series
```

New turbines by First_Year, with Taiwan split out (Taiwan = Country "China", Latitude < 25.0, Longitude >= 119.5):

```text
year  Mainland China  Taiwan  Korea  Japan  total
2019  1658            22      32     2      1714   (stock at end of 2019 composite, not 2019 additions)
2020  772             2       0      0      774
2021  2523            28      0      0      2551
2022  972             77      0      32     1081
2023  697             149     6      9      861
2024  450             93      14     6      563
2025  287             79      8      1      375    (January–September)
total 7359            450     60     50     7919
```

As labelled in the file (no split): China 7,809; Korea 60; Japan 50.

Cumulative turbines by region:

```text
year  Mainland  Taiwan  Korea  Japan
2019  1658      22      32     2
2020  2430      24      32     2
2021  4953      52      32     2
2022  5925      129     32     34
2023  6622      278     38     43
2024  7072      371     52     49
2025  7359      450     60     50
```

Sum of rated capacity (Cap_MW) of turbines by First_Year, MW (Cap_MW present for 7,917 of 7,919 records; the two missing are mainland China, First_Year 2019):

```text
year  Mainland  Taiwan  Korea  Japan
2019  6561.9    132.0   96.0   4.8
2020  3854.0    10.4    0.0    0.0
2021  14143.1   173.6   0.0    0.0
2022  6674.5    619.2   0.0    134.4
2023  7175.9    1252.0  33.0   72.0
2024  4483.3    817.5   86.0   43.0
2025  2853.8    1094.0  80.0   3.0
```

Cumulative Cap_MW, MW: Mainland 6,561.9 / 10,416.0 / 24,559.1 / 31,233.6 / 38,409.5 / 42,892.8 / 45,746.6; Taiwan 132.0 / 142.4 / 316.0 / 935.2 / 2,187.2 / 3,004.7 / 4,098.7; Korea 96 / 96 / 96 / 96 / 129 / 215 / 295; Japan 4.8 / 4.8 / 4.8 / 139.2 / 211.2 / 254.2 / 257.2 (2019–2025).

```text
Figure: mean rated capacity of newly seen mainland turbines: 3.96 MW (2019 stock), 5.61 MW (2021), 10.30 MW (2023), 9.94 MW (2025 Jan–Sep)
Owner:  computed from EA-OWT Cap_MW
Scope:  explains why new-turbine counts fall 2022–2025 while official capacity additions hold at 4–7 GW/yr
```

Mainland China new turbines by latitude band (approximate province proxy, judgment; bands at 23.5°, 27.2°, 31.0°, 35.2°N):

```text
band                                 2019  2020  2021  2022  2023  2024  2025  total
S of 23.5N (Guangdong/Guangxi/Hainan)  67   161   633   389   256   254   155   1915
23.5–27.2N (Fujian)                    86    40   287   119    29    22     0    583
27.2–31N (Zhejiang/Shanghai)          182    61   307   145   154    62    36    947
31–35.2N (Jiangsu)                   1182   467  1101    25     1     0     4   2780
N of 35.2N (Shandong/Hebei/Liaoning)  141    43   195   294   257   112    92   1134
```

Jiangsu contributed 1,101 of 2,523 mainland turbines first seen in 2021 and almost none afterwards.

Coordinate extents in the file: China label 108.17–123.50°E, 20.06–39.61°N; Korea 125.93–126.79°E, 33.35–35.50°N; Japan 137.52–141.27°E, 35.68–43.22°N. No turbine west of 137.5°E is labelled Japan.

### Official and industry figures

```text
Figure: China offshore wind added 16.90 GW grid-connected in 2021; cumulative 26.39 GW at end-2021
Owner:  NEA, Q1 2022 press conference transcript
Scope:  mainland China, grid-connected capacity, calendar 2021
```

```text
Figure: China offshore cumulative grid-connected: 30.89 GW end-Q1 2023 (Q1 adds 0.51); 31.89 GW end-Sep 2023; 38.03 GW end-Mar 2024 (Q1 adds 0.69); 38.17 GW end-Jun 2024 (H1 adds 0.83); 39.10 GW end-Sep 2024; 41.27 GW end-2024; 44.61 GW end-Sep 2025 (Q1–Q3 adds 3.50); ~47 GW end-2025 (2025 adds 6.59)
Owner:  NEA releases listed in Sources
Scope:  grid-connected capacity; end-2022 ≈ 30.38 GW and end-2023 ≈ 37.34 GW are derived here by subtraction, not stated by NEA
```

Satellite (mainland, cumulative Cap_MW) against NEA (cumulative grid-connected):

```text
point       EA-OWT MW   NEA MW            difference
end-2021    24,559      26,390            −6.9%
end-2022    31,234      ~30,380 (derived) +2.8%
end-2023    38,410      ~37,340 (derived) +2.9%
end-2024    42,893      41,270            +3.9%
end-Sep 25  45,747      44,610            +2.5%
2021 adds   14,143      16,900            −16.3%
```

The comparison multiplies counts by the dataset's own Cap_MW. Cap_MW was compiled from "government, project, EIA, manufacturer, and public technical records" (Table 1), so it is partly built from the official side.

```text
Figure: Taiwan offshore turbines installed: 374 (3.04 GW) at end-2024, of which 367 grid-connected (3 GW); >400 installed and 374 grid-connected at end-May 2025; 474 installed (4.4 GW) at 26 Dec 2025; 100 installed during 2025; 490 (4.6 GW) at 22 Apr 2026
Owner:  Taiwan MOEA / Energy Administration statements, as reported by UDN (reprinted on the Energy Administration's site), CNA, China Times, CTWANT. MOEA originals gated (403)
Scope:  turbine counts. This is the only official turbine-count series found
```

```text
Figure: EA-OWT Taiwan: 371 turbines / 3,004.7 MW at end-2024 composite; 450 / 4,098.7 MW at September 2025
Owner:  computed from EA-OWT
Scope:  against 374 / 3.04 GW (end-2024 official) the turbine count is 99.2% and the capacity 98.8%
```

```text
Figure: End-2025 cumulative (GWEC): China 48.4 GW, Taiwan 3.6 GW, Vietnam 0.9 GW (intertidal), Japan 0.3 GW, South Korea 0.3 GW. End-2024: China 41.8 GW, Taiwan 3.0 GW, Vietnam 0.8 GW, Japan 0.3 GW, South Korea 0.2 GW
Owner:  GWEC Global Offshore Wind Report 2026 / 2025
Scope:  GWEC counts commissioned / grid-connected capacity; Taiwan's 3.6 GW is commissioned capacity, below MOEA's 4.4 GW installed
```

Project-level spot checks (dataset count and First_Year against GWEC commissioning year):

```text
Ishikari Bay (Japan): EA-OWT 14 SG 8.0-167 (9 first seen 2023, 5 in 2024); GWEC: 14 turbines, commercial operation early 2024
Jeju Hallim (Korea): EA-OWT 18 WinDS5500/140 (6 in 2023, 12 in 2024); GWEC: 18 Doosan 5.56 MW commissioned 2024
Jeonnam 1 (Korea): EA-OWT 10 turbines (2 in 2024, 8 in 2025); GWEC: 9 SG11.0-200 commissioned 2025 (+1 Unison 4.3 MW at Yeonggwang Yaksu)
Hai Long 2/3 + Greater Changhua 2b/4 (Taiwan): EA-OWT 25 SG 14-222 DD + 52 SG 14-236 DD first seen 2025 (1,078 MW); GWEC: 600 MW commissioned in 2025 at these projects
Kitakyushu Hibikinada (Japan, ~130.8E): absent from EA-OWT; 25 turbines, 220 MW, under construction Aug 2025, commercial operation 2 March 2026 (trade press)
Goto floating (Japan, ~129E): absent; GWEC says all turbines installed before end-2025, commissioned early 2026
```

```text
Figure: 2021 subsidy deadline: approved-before-end-2018 offshore projects keep the approval-time tariff only if all turbines are grid-connected by end-2021; new offshore projects get no central subsidy; existing ones connected by 31 Dec 2021 do
Owner:  NDRC 发改价格〔2019〕882号 (21 May 2019); MOF/NDRC/NEA 财建〔2020〕4号 (20 Jan 2020)
Scope:  mainland China offshore wind
```

```text
Figure: EA-OWT accuracy: Precision = Recall = F1 = 99.96% (TP 2,780, FP 1, FN 1) at 200 m; 99.89% at 50 m; median offset 7.20 m
Owner:  EA-OWT paper, Technical Validation; Table 4
Scope:  2,781 reference turbines in 30 of 84 retained cells, 2025 imagery only; references interpreted by humans from the same Sentinel-2 imagery
```

## Limits

- No validation of First_Year exists. Every validation in the paper is of 2025 locations (and of 2019 locations against other products). The year a turbine is assigned is never checked against a reference, so the by-year series is unvalidated.
- The reported accuracy measures agreement with human interpreters of the same Sentinel-2 imagery inside retained cells. It cannot detect turbines invisible in that imagery or in the 1,278 cells dropped at screening; the paper calls that full-grid review "qualitative".
- The EA-OWT Country field cannot be used as-is for a country breakdown: Taiwan is labelled China. The Taiwan split here is a coordinate rule chosen by this researcher (stated above), not the authors' classification.
- Vietnam is outside the study area. GWEC counts 0.9 GW of Vietnamese intertidal offshore wind at end-2025. The commission's "Vietnam as relevant" cannot be met from EA-OWT.
- Japan coverage is incomplete in the release: no turbines west of 137.5°E, so Hibikinada (25 turbines) and Goto (floating) are absent. Whether Hibikinada's towers were visible before September 2025 was not established.
- Official China statistics come in capacity (万千瓦), never turbines. The only like-for-like turbine comparison found is Taiwan. China's industry body CWEA publishes installation ("吊装") figures, but its site would not serve its pages. The CWEA figures seen (2022 5.157 GW, 2023 7.183 GW, 2024 5.619 GW offshore installation) come only from search-result relays and are not usable here.
- NEA end-2022 and end-2023 cumulative values were not found as stated figures. They are derived from quarterly releases, and NEA revises between releases.
- The China comparison in MW uses EA-OWT's compiled Cap_MW. It tests count × compiled rating against NEA, not detection alone. Dividing NEA capacity by a typical turbine rating would be a further judgment and was not done.
- The specific approval-time tariff (0.85 yuan/kWh near-shore, 0.75 intertidal, from NDRC's 2014 notice) appears only in a law-firm commentary in search results. The 2019 notice itself says only "核准时的上网电价". The 2014 notice was not opened.
- Whether near-shore and intertidal turbines (for example Jiangsu Rudong tidal flats) fall landward of the coarse Natural Earth 1:50m coastline, and so outside the buffer, was not tested.
- The mechanism for the 2021 shortfall (late-year turbines diluted in an annual mean composite) is this researcher's inference from the stated method and NEA's half-year split. The paper does not test or state it.
- The paper is an accelerated preview "subject to further edits". Figures could change in the Version of Record.
- The GitHub code repository (huxinyue499/EA-OWT-GEE-postprocessing) was not opened: this session has no access. The brief did not require it.

## Source assets

```text
Asset: Fig. 8, "Imagery-inferred first appearance and cumulative turbine presence from 2019 to 2025" — https://www.nature.com/articles/s41597-026-08879-5/figures/8
Shows: map coloured by first-appearance year plus seven panels of one wind-farm area filling in year by year
Crop:  keep the year colour legend and at least the 2020, 2021 and 2022 panels; the caption's "not verified annual commissioning" belongs beside it
```

```text
Asset: Fig. 5, three-stage detection workflow (screening 0.80, detailed 0.75, temporal 0.50) — https://www.nature.com/articles/s41597-026-08879-5/figures/5
Shows: how a 2025 detection becomes a dated multi-year record; basis for a drawn pipeline
Crop:  keep all three stages and the thresholds; a redrawn SVG should add the annual mean composite step from Methods
```

```text
Asset: Fig. 2, study area and eight Sentinel-2 examples — https://www.nature.com/articles/s41597-026-08879-5/figures/2
Shows: what a turbine looks like at 10 m (bright dot plus shadow, regular array), turbid versus clear water
Crop:  one or two example tiles (C or H, where structures and shadows are distinct) plus the overview map; omit the rest
```

```text
Asset: Fig. 7 panel ii, grouped Precision/Recall/F1 bars for EA-OWT, DeepOWT, GOWT v1.3, Global_OWT — https://www.nature.com/articles/s41597-026-08879-5/figures/7
Shows: the 2019 cross-product comparison
Crop:  panel ii only, with axis
```

```text
Asset: GWEC Global Offshore Wind Report 2026, PDF p.38 (printed 36), pie charts of new and total installations by country
Shows: China 71% of 2025 additions; Taiwan (China) 6.5%; total 92.5 GW
Crop:  the two country pies; omit region pies
```

```text
Asset: NDRC 882 notice, Section 二 item (四); 财建〔2020〕4号 Section 一 item (一)
Shows: the deadline wording
Crop:  None found as visuals; text only
```

Chartable series from the verified CSV: annual new turbines by region (stacked, table above); cumulative Cap_MW for mainland against NEA cumulative points (line plus markers); latitude/longitude scatter coloured by First_Year (the CSV carries WGS 84 coordinates for all 7,919 turbines).

## Discarded

```text
https://www.thepaper.cn/newsDetail_forward_14415343: secondary relay of NEA H1 2021 figure (214.6万千瓦); kept only as the reported H1 value in Contradictions, flagged secondary; the NEA original was not found
https://paper.people.com.cn/zgnybwap/html/2022-06/27/content_25925794.htm: secondary (People's Daily relaying CREEI report, 2,693万千瓦 end-2021); not opened, figure is not NEA's
https://wind.in-en.com/html/wind-2415018.shtml and other in-en.com pages: trade relays of NEA numbers; NEA originals used instead
https://www.gov.cn/xinwen/2023-02/14/content_5741481.htm: NEA Feb 2023 press conference; read in full, gives 2022 total wind but no offshore split
http://www.cwea.org.cn/: CWEA site loads content by JavaScript and resets HTTPS connections; installation (吊装) briefs not retrievable
https://www.moea.gov.tw/MNS/populace/news/News.aspx?kind=1&menu_id=40&news_id=122229 (and news_id 121502, 118877): MOEA press pages return 403 to all requests; gated, reported via CNA/UDN/China Times instead
https://github.com/huxinyue499/EA-OWT-GEE-postprocessing: repository not reachable from this session (access not enabled); not needed for counts
```
