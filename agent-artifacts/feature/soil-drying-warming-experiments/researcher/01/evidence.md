# Evidence record: feature/soil-drying-warming-experiments (researcher 01)

Checked 2026-12-09. Every figure below comes from a document I opened. "By eye" marks a value read off a published figure, because the paper prints no table for it.

## Summary

The paper supports the depth-by-method story, and the data can show it better than the paper does. It does not support "drying scaled with the warming applied" as a general result, and the commission's "forests most" rests on one experiment. The paper's own Results say moisture change "was not strongly related to the degrees of imposed temperature change, in contrast to our expectations". Only boreal forest has a per-°C slope whose credible interval excludes zero (−0.42 % VWC per °C). The only two experiments classed "boreal forest" in Fig. 4 are SPRUCE (an enclosed peatland heated with forced warm air plus deep rods) and B4WarmED Ely. SPRUCE alone shows drying of about 3 to 4 % VWC per realized °C, three to four times anything else I recomputed. The paper itself attributes this to the air-heating method's effect on humidity. The depth claim is also weaker in the model than in the abstract: §3.1 says neither the aboveground decline nor the belowground rise with depth was significant. The site-level profiles in Fig. 2 and the raw data show the contrast clearly (SPRUCE realized warming at a nominal +9 °C rises from about 4.5 °C at the surface to 8.1 °C at 2 m). The Zenodo dataset is open and downloadable (1.05 GB zip, 8.7 GB unpacked), and a per-site recompute is feasible. I reproduced the paper's SPRUCE Fig. 4 moisture means to within 0.1 % VWC. Thin spots: the site papers for B4WarmED (Rich 2015) and Blodgett (Hicks Pries 2017) were reachable only as abstracts, and the GitHub repository was read only through a fetch summary.

## Sources

### 1. The paper

```text
URL:         https://essd.copernicus.org/articles/18/9205/2026/  (DOI 10.5194/essd-18-9205-2026; PDF .../essd-18-9205-2026.pdf, opened in full)
Kind:        primary. Beem-Miller et al. own the database, the analysis and the claims. Corresponding author Jeffrey Beem-Miller; first-listed affiliations University of Michigan Institute for Global Change Biology and Lawrence Berkeley National Laboratory. CC BY 4.0.
Establishes: firsthand: experiment list and methods (Table 1), the temperature-by-depth results, the moisture model. Repeats from other papers: SPRUCE humidity mechanism (Hanson et al. 2017), B4WarmED canopy interference (Rich et al. 2015).
Paraphrase:  23 experiments pooled; analysis uses 19 for temperature and moisture (Point Reyes, Stillberg, Lyon Arboretum, ForHot excluded, §2.4) and 16 for moisture (the three salt-marsh experiments GENX, MERIT, SMARTX excluded, §2.5; the 16 is my count from Fig. 4, not a stated figure). Warming is nominal +1 to +9 °C (§3.1). Mean duration 11 y, median 9 y; FutureClim shortest at 2 y, Harvard Forest longest at 34 y (§2.2; Table 1 prints 35 y and 3 y for these, see Contradictions).
Locators:    Abstract p.9206; §2.1 (inclusion: mean ΔT ≥ +1 °C at depth ≥ 0.2 m over ≥ 1 y, with case-by-case exceptions; passive-OTC-only experiments excluded); §2.2 p.9208 (ecosystem and method counts); Table 1 p.9210; §2.4 p.9211; §2.5-2.6 pp.9211-9212; §3.1 p.9212; §3.2 pp.9212-9214; Table 2 p.9213; Figs 2-5 pp.9213-9216; §4 pp.9214-9218; §6 p.9218.
Quote:       see the quotation block below.
```

#### Exact quotations (paper's own conclusions and caveats)

- Abstract, depth: "Warming attenuated with depth at sites with aboveground warming only but increased with depth at sites with belowground warming only."
- Abstract, moisture: "Warming led to soil drying at most sites, and drying was positively correlated with the magnitude of warming. However, the relationship between soil warming and soil drying diverged across ecosystems: forest soils dried the most, while tundra soils became wetter with warming."
- Abstract, moisture and ambient state: "with more drying per degree of warming observed in soils with higher ambient moisture."
- Abstract, nominal vs realized: "many experiments warm soil modestly or negligibly during much of the growing season and only report growing season or annual averages."
- §3.1: "Observed warming tended to be cooler than nominal warming on average, but the magnitude of the divergence varied by degrees of warming, warming method, and depth (Fig. 2)."
- §3.1: "The Bayesian generalized linear model for residual warming estimated a slight decrease in soil warming with depth with above ground only methods, and a slight increase in warming with depth in experiments warmed with belowground methods, although neither of these trends were significant (Fig. 3)."
- §3.1: "achieving nominal soil warming targets becomes more difficult with increasing degrees of warming, at a rate of −0.4 °C per degree of warming (Table S3)."
- §3.2: "Forest soils dried the most when compared across ecosystems, although this likely also reflects that degrees of warming tended to be higher in these ecosystems."
- §3.2: "ecosystem type was not a strong predictor of soil moisture change in the model (Table 2). The estimated median change in soil moisture with warming did not significantly differ from zero for any of the ecosystems when evaluated at the mean site conditions."
- §3.2: "The change in observed soil moisture with warming was not strongly related to the degrees of imposed temperature change, in contrast to our expectations. It was only in the boreal forest soils that we observed a significant decrease in soil moisture with warming, at a rate of −0.4 % VWC °C⁻¹ (95 % HPD: −0.6, −0.2 % VWC °C⁻¹) (Table 2)."
- §3.2: "The conditional R² for the soil moisture model was 0.44"; variance partition 74 % across sites, 21 % within sites, 5 % from site-specific responses to degrees of warming.
- §4: "all warming methods were effective at warming soils, despite the relatively greater divergence from nominal warming temperatures (particularly at depth) observed with above ground only warming."
- §4: "at the KAEFS site with above ground IR warming only, the soil temperature difference between warmed and ambient temperature plots reached the nominal warming target of +2 °C at 0.1 m, but, notably, consistently measured > +1 °C at 0.7 m."
- §4: "This analysis revealed that the magnitude of warming varied with depth regardless of the warming methodology applied at individual experiments. This is not to be interpreted as a failure of experimental design, but rather as another reminder to quantify warming responses using observed, depth-resolved soil temperature data."
- §4, on the method confound: "In line with this expectation, we observed the most substantial soil drying response at the SPRUCE experimental site." and, for passive OTCs, "we observed increased soil moisture with warming at both sites that employed passive OTCs for above ground warming (CiPEHR, FutureClim)."
- §4: "A database with a relatively small number of sites will inevitably run into situations in which methodological effects cannot be effectively separated from site-specific variability."
- §4, on the boreal result: "This may reflect the fact that this was the only ecosystem in which we had multiple experiments with more than a single warming level."
- §4, tundra: "The mechanisms behind the increase in soil moisture at these tundra sites, and the FutureClim grassland site, are not clear from the current dataset".
- §6: "belowground methods warmed deeper soils more effectively and consistently."

### 2. The supplement

```text
URL:         https://essd.copernicus.org/articles/18/9205/2026/essd-18-9205-2026-supplement.pdf  (DOI 10.5194/essd-18-9205-2026-supplement; opened in full, 12 pp.)
Kind:        primary, same authors.
Establishes: model equations and fitted coefficients the main text cites; ecosystem and location per experiment; key references per site.
Paraphrase:  Table S1 gives country, coordinates, MAT, MAP, PET, ecosystem and soil order per experiment. Table S2 gives each experiment's key reference with DOI. Table S3 is the residual-warming model summary. Table S4 is the soil-moisture model summary.
Locators:    Eq. S2 and S3; Table S1 (ecosystem column), S2, S3, S4.
Quote:       none needed.
```

### 3. The dataset record and the files

```text
URL:         https://doi.org/10.5281/zenodo.18237778  (Zenodo record 18237778; API https://zenodo.org/api/records/18237778)
Kind:        primary: the archive the paper cites for its analysed data.
Establishes: "Global deep soil warming experiment soil temperature and moisture data from the Soil Warming to Depth Data Integration Effort", version 1.0.0, published 2026-01-14, creator Beem-Miller, Jeffrey (ORCID 0000-0003-0955-6622), CC BY 4.0, access "open". One file: sweddie.zip, 1,053,446,268 bytes, md5 6e65fcfc47e08b1ed50d08634f0b2b9d (I downloaded it, md5 matches). Concept DOI 10.5281/zenodo.18237777 (this is what the GitHub README cites).
Paraphrase:  The record says it holds CSV tables per experiment: experiment, site and plot core tables plus one table per variable with a data dictionary and a file-level metadata table.
Locators:    Zenodo record page, Files and Description.
```

What I found on opening it (my inspection, 2026-12-09):

- The zip unpacks to 8.7 GB and 397 files in 24 folders: the 23 experiments of Table 1 plus an empty DWFP folder. Referee 2 raised the empty DWFP folder; the authors replied it is a placeholder for a soil-monolith transplant experiment excluded from this analysis.
- Five folders hold no data files in v1.0.0: DWFP, ForHot, LyonHI, PtReyes, Stillberg. That matches the paper's exclusions. The other 19 folders hold temperature and/or moisture CSVs, again matching "19 experiments".
- Largest files: CiPEHR soil temperature 2.5 GB, TeRaCON Sentek temperature 1.0 GB and moisture 1.0 GB, SPRUCE temperature 705 MB, ACBB 645 and 654 MB. Many sites are small: SWAMP 1.1 MB, TEAM 3.5 MB, Achenkirch 1.9 MB, KAEFS 2 to 16 MB, Sanming 0.9 MB, SWELTR 30 MB, TRACE 17 MB.
- Not harmonised across sites: moisture is a fraction (0 to 1) at SPRUCE, TEAM, SWELTR, TRACE, FutureClim and 185 Experiment Station but percent at KAEFS, SWAMP, Sanming and Achenkirch; date formats differ (day-first at SWELTR and FutureClim, month-first at 185 Experiment Station); the Sanming moisture file is named `swdy_st_TRL_MOIS_2024.csv`; TRACE temperature has no depth column; plots carrying extra treatments (N addition, clipping, drought, eCO2) must be filtered out via the plot table; `plt_heat_level` in the plot table is the nominal level.
- Download speed from this sandbox was 0.7 to 3 MB/s (about 8 minutes).

### 4. The R package record and repository

```text
URL:         https://doi.org/10.5281/zenodo.18190035  (concept DOI named in the paper; resolves to version record https://doi.org/10.5281/zenodo.18247581, "jb388/sweddie: v1.1.0", 2026-01-14, jb388/sweddie-v1.1.0.zip 42,997 bytes, CC BY 4.0; read through the Zenodo API)
URL:         https://github.com/jb388/sweddie  (read through a fetch summary, not the raw README; the GitHub API was refused in this session)
Kind:        primary, same author.
Establishes: Zenodo: v1.1.0 changelog "Changes to file directory structure and dependent updates to all functions, added default compression for data files and capacity to read CSV or compressed GZ files." Related identifier points at https://github.com/jb388/sweddie/tree/v1.1.0. GitHub (summary): description "Tools for the Soil Warming Experiment to Depth Data Integration Effort (SWEDDIE)", MIT license, 116 commits on main, README states the package "is still in beta with testing ongoing", gives `devtools::install_github("https://github.com/jb388/sweddie")`, and says to download and unzip the Zenodo data before using the package functions.
Paraphrase:  The package handles ingestion, query and reporting. I did not run it (no R in this sandbox) and found no named function that computes warmed-minus-control differences.
Locators:    Zenodo version record; GitHub README.
```

The fetch summary reported no tags or releases on GitHub, which conflicts with the Zenodo link to tag v1.1.0, so treat the summary as incomplete. The paper's own data-access text (§2.3.5) says the latest version lives on the GitHub site, so the Zenodo v1.0.0 file is a snapshot.

### 5. The preprint and its public review

```text
URL:         https://doi.org/10.5194/essd-2026-23  (preprint PDF https://essd.copernicus.org/preprints/essd-2026-23/essd-2026-23.pdf; discussion page https://essd.copernicus.org/articles/18/9205/2026/essd-18-9205-2026-discussion.html; author responses .../essd-2026-23-AR1.pdf, -AR2.pdf, -AR3.pdf, all opened)
Kind:        primary for what changed (the authors' own drafts and replies); the referee comments are first-hand reviews by anonymous referees.
Establishes: Preprint "Discussion started: 20 February 2026". Final paper received 14 January 2026, revised 3 August 2026, accepted 4 August 2026, published 2 December 2026.
Paraphrase:  see Contradictions and the change list below.
Locators:    Preprint abstract lines 45-62; RC1 (Referee #1, 29 Mar 2026); RC2 (Referee #2, 6 Apr 2026); AC1 and AC2 (author replies, 3 Jun 2026); AR2 (3 Aug 2026); AR3 (14 Aug 2026).
```

What changed from preprint to final, from the documents:

- The preprint abstract said "across 26 distinct soil warming experiments"; the preprint body said 23. Referee 1: "the abstract incorrectly reports 26." Referee 2: "the number of warming sites in the abstract is incorrect." Authors' reply to Referee 1: "We have corrected the abstract to 23." Authors' reply to Referee 2 gives a different reason: "the abstract text originally stated 26 sites, as a few of the experiments in SWEDDIE contain multiple warming sites within a given experiment (e.g., Harvard Forest, B4WarmED)." So 26 was a site-level count, 23 is experiments. The count is not a change in what was analysed.
- The preprint abstract said warming attenuated with depth at aboveground-only sites and increased at belowground-only sites "as hypothesized". The final abstract drops "as hypothesized". The body sentence "neither of these trends were significant" is in both versions.
- Referee 1 asked why combined above/below treatments "perform worse than below-only warming" in Fig. 3. Authors: "We have simplified Fig. 3 to compare experiments utilizing only aboveground vs belowground methods to avoid misinterpretation of this." The preprint Fig. 3 showed three methods; the final shows two.
- Referee 1 called the weak moisture-vs-warming relationship "unexpected". Authors: "Yes, this was unexpected for us as well. We expanded on this puzzling finding by adding additional text in the discussion section."
- Referee 1 asked what Table 2's credible intervals mean; the authors added text defining Bayesian credible intervals. Referee 1 asked for key references per site; Table S2 was added.
- Referee 2 noted the data exclude ecosystem structure and function variables. Authors: "A substantial amount of data has already been added to SWEDDIE including soil CO2 fluxes, local climate and meteorological data, soil properties, vegetation properties, etc."
- Round 2 (3 Aug 2026): the only comment was "I think the revised manuscript has addressed the reviewer's comments." AR3 (14 Aug 2026): authors updated the supplement equations; "No other changes have been made to the text or figures."

### 6. SPRUCE heating method

```text
URL:         https://doi.org/10.5194/bg-14-861-2017  (Hanson, P. J., Riggs, J. S., Nettles, W. R., Phillips, J. R., Krassovski, M. B., Hook, L. A., Gu, L., Richardson, A. D., Aubrecht, D. M., Ricciuto, D. M., Warren, J. M., Barbier, C.: Biogeosciences 14, 861-883, 2017; PDF opened in full; first author Climate Change Science Institute, Oak Ridge National Laboratory)
Kind:        primary for how SPRUCE is heated; Hanson is a SPRUCE investigator and the paper is the design paper the SWEDDIE authors cite as the SPRUCE key reference (Table S2).
Establishes: SPRUCE heats 10 open-topped enclosures (115 m²) with warm air to about 6 m height plus a deep peat heating array of 3 m vertical resistance elements. Targets are +0, +2.25, +4.5, +6.75, +9 °C. Relative humidity is allowed to fall in warmed plots.
Paraphrase:  §2.4: the deep-peat heater array is "an array of 3 m vertical low-wattage-heating (100 W) elements" in circles of 48, 12 and 6 heaters at 5.42, 4 and 2 m radii plus one at the plot centre; interior heaters apply power only to the bottom third. §3.2: "During DPH, air temperatures were not different, and surface peat temperatures did not achieve the full target warming temperatures due to heat losses to the atmosphere (Fig. 5a). With the addition of air warming, target temperature differentials were approximated from the tops of the enclosed trees to peat depths of at least −2 m (Fig. 5b)." Belowground control sensor sits at −2 m and aboveground control at +2 m (§3.3.2). §4.2.3: warming with constant absolute humidity "led to proportionate reductions in relative humidity (Table 4)", and the authors chose not to add steam because it would need 9.7 m³ of water a day at +9 °C; they expected "greater proportional surface evaporation from Sphagnum" and a lower water table with warming.
Locators:    §2.3, §2.4, §2.5, §3.2, §3.3.2, §3.4 (RH is "only 51 to 55 % of the control for the most extreme warming treatment"), §4.2.3; Table 4; Figs 2b, 5.
Quote:       Table 4 row (c), mean daily RH during heating, %: ambient 81.8, +0 °C 78.1, +2.25 °C 66.3, +4.5 °C 60.1, +6.75 °C 51.1, +9 °C 45.1.
```

SPRUCE is described by Hanson et al. as a "black spruce - Sphagnum peatland forest", and Table S1 of the supplement lists its ecosystem as "peatland". The paper's text calls it a "boreal ombrotrophic peatland" (§2.2), yet Fig. 4 colours SPRUCE as boreal forest (see Contradictions).

### 7. B4WarmED heating method (abstract only)

```text
URL:         https://doi.org/10.1111/gcb.12855  (Rich, R. L., Stefanski, A., Montgomery, R. A., Hobbie, S. E., Kimball, B. A., Reich, P. B.: Global Change Biology 21, 2334-2348, 2015)
Kind:        primary for the B4WarmED design (Reich is a SWEDDIE co-author). I could read only the abstract (via Europe PMC); the Wiley page returned 403 and no open copy was found.
Establishes: B4WarmED has two forested sites in northern Minnesota, 72 plots of 7.0 m², aboveground infrared heaters plus buried resistance cables, with separate feedback control of each.
Paraphrase:  Treatments ambient, +1.7 and +3.4 °C. For 2009-2011 growing seasons mean differences at 10 cm soil depth were +1.84 and +3.66 °C, and at the plant canopy +1.82 and +3.45 °C. The authors report "measured soil warming to at least 1 m depth". Heating efficacy in open canopy areas "was reduced with increasing canopy complexity and size".
Locators:    abstract only.
```

SWEDDIE's Table 1 lists B4WarmED cable depth as 0.1 m, so the 1 m soil warming must be conduction from 10 cm cables plus IR.

### 8. Blodgett heating method (abstract only)

```text
URL:         https://doi.org/10.1126/science.aal1319  (Hicks Pries, C. E., Castanha, C., Porras, R. C., Torn, M. S.: "The whole-soil carbon flux in response to warming", Science 355, 1420-1423, 2017; Torn is a SWEDDIE co-author)
Kind:        primary for the Blodgett Forest experiment; abstract only (via Europe PMC, PMID 28280251). The paywalled full text and an eScholarship PDF were not retrievable.
Establishes: "CO2 production from all soil depths increased with 4°C warming; annual soil respiration increased by 34 to 37%"; "Whole-soil warming reveals a larger soil respiration response than many in situ experiments (most of which only warm the surface soil) and models."
Paraphrase:  the abstract does not state the heater depth. SWEDDIE Table 1 gives Blodgett: rods and cables, max depth 2.4 m, +4 °C, year-round, 12 y. The DOE search snippet I saw said 22 heating cables reaching 2.4 m, but I did not open it and it conflicts with another snippet that said 100 cm, so do not cite a heater depth from anywhere but Table 1.
Locators:    abstract only.
```

## Contradictions

1. **"Drying scaled with warming" (commission) versus the paper's own Results.** The abstract says drying "was positively correlated with the magnitude of warming". §3.2 says the relationship "was not strongly related to the degrees of imposed temperature change, in contrast to our expectations", and only boreal forest has a per-°C slope whose interval excludes zero. In Table 2, slopes are −0.42 (boreal forest), −0.17 (temperate forest), +0.11 (subtropical forest), +0.08 (tropical forest), +0.43 (grassland), +0.13 (cropland), −0.02 (tundra). The §4 explanation is that boreal forest was "the only ecosystem in which we had multiple experiments with more than a single warming level". Write "drying scaled with warming" only for boreal forest, and attribute the broader statement to the abstract.
2. **"Forests dried most" (commission).** The paper adds that this "likely also reflects that degrees of warming tended to be higher in these ecosystems", and Table 2 puts only boreal forest, not temperate (−0.17, interval −0.71 to 0.37), tropical or subtropical forest, away from zero. Within forests the paper says drying was "greatest in boreal forest soils and least in tropical forest soils" (§3.2).
3. **Depth behaviour: abstract versus model.** The abstract states attenuation and increase as findings. §3.1 says "neither of these trends were significant". Table S3 reports the belowground-by-depth coefficient as 0.01 (interval 0.01 to 0.01 at two decimals) and the aboveground depth coefficient as 0.00 (0.00 to 0.00), which does not settle significance because of rounding. Depth units are not stated in Table S3; the Fig. 3 magnitudes (below rises about 0.55 °C from 0.05 to 1.0 m) imply the coefficient is per cm. The honest reading: the method contrast is clear in the profiles of Fig. 2 and the raw data, and weak in the pooled model. The preprint said "as hypothesized"; the final does not.
4. **What Fig. 3 actually shows.** Residual warming is observed minus expected at a nominal +4 °C. From Table S3 (intercept 0.19, nominal slope −0.38 per °C, below offset +0.79) the aboveground residual is about −1.3 °C at the surface and drifts to about −1.6 °C at 1 m (by eye from Fig. 3: −1.4 at 0.05 m to −1.6 at 1.0 m); belowground is about −0.5 at 0.05 m rising to about +0.05 at 1.0 m (by eye). So the aboveground gap is a large offset that barely changes with depth, and the belowground curve climbs to the target. §2.4 also says "expected" warming was the thermostat set point at some experiments but the mean observed warming across depths at others. For the second group the residual measures profile shape, not shortfall, so the two groups are not strictly comparable.
5. **Method counts.** Text (§2.2): belowground only n = 11, aboveground only n = 4, both n = 8. Table 1 as printed gives 12, 4 and 7 (below only: ACBB, Achenkirch, Blodgett, ForHot, GENX, Harvard Forest, Lyon Arboretum, Point Reyes, Sanming, Stillberg, SWELTR, TEAM; above only: 185 Exp. Station, CiPEHR, KAEFS, TRACE; both: B4WarmED, FutureClim, MERIT, SMARTX, SPRUCE, SWAMP, TeRaCON). Do not state the split as 11/4/8 without noting the disagreement.
6. **KAEFS target.** §4 says KAEFS's "nominal warming target of +2 °C at 0.1 m"; Table 1 and Fig. 4 give nominal +3 °C (Fig. 4 label "KAEFS_3 (1.4)", realized 1.4 °C averaged over depth). The preprint also said +2 °C. In the same §4 passage, TRACE and 185 Experiment Station are given observed warming of +2.5 and +1.9 °C against nominal surface targets of +4 and +2.5 °C; Table 1 gives 185 Experiment Station nominal +1.5, and Fig. 4 gives realized 2.8 (TRACE) and 2.5 (185 Experiment Station).
7. **Durations.** §2.2 says FutureClim is shortest at 2 years and Harvard Forest longest at 34 years; Table 1 prints 3 and 35 (Point Reyes shows "<1").
8. **Which experiments are "boreal forest".** §2.2 lists boreal forest n = 2 and boreal ombrotrophic peatland n = 1. Table S1 lists ForHot as "boreal forest" (excluded from the analysis), SPRUCE as "peatland" and B4WarmED as "temperate forest; boreal forest". Fig. 4's legend colours SPRUCE and B4WarmED Ely as boreal forest. From Fig. 4 the boreal forest in the moisture model is therefore SPRUCE plus B4WarmED Ely, which is my inference from the legend, not a statement in the text.
9. **The ambient-moisture claim.** The abstract: "more drying per degree of warming observed in soils with higher ambient moisture". The number behind it (Table 2 row "ambient soil moist." −0.07, interval −0.08 to −0.06) is the effect of ambient moisture on the warmed-minus-control moisture difference at mean warming, not on the per-°C slope. In Table S4, the warming-by-ambient-moisture interaction (`st_mean:control_mean.sm`) is +0.01 (0.01 to 0.01), which read literally means less drying per °C in wetter soil. Whether covariates were centred is not stated. §3.2 then says "an additional 1 % of soil moisture loss for a relatively dry soil with 15 % VWC, but a 6 % increase for a relatively wet soil with 85 % VWC", where "increase" reads as a typo for loss (0.07 × 15 ≈ 1.05, 0.07 × 85 ≈ 5.95). Do not repeat the abstract's per-degree wording without checking this against the data.
10. **Labelling slips in the paper.** Table 2 columns are headed "5 %" and "95 %" but the values equal Table S4's l-95 % and u-95 % interval limits, and the text calls them "95 % HPD". Table 2's caption says "ΔST is the observed change in soil moisture" (should be ΔSM). §3.2 and §4 cite a "Table 3" that does not exist. §4 cites "Fig. 3" for site-to-site moisture variation where Fig. 5 or 4 is meant.
11. **Table S4 versus Table S3 site counts.** Table S3 reports 240,287 observations and 23 `sit_name` levels (temperature); Table S4 reports 61,315 observations and 19 levels (moisture). These are sites, not experiments, so they do not map one to one onto the 19 and 16 experiments.
12. **Per-°C scale.** Table 2's boreal forest slope (−0.42 % VWC per °C) is a within-site model slope on daily plot-and-depth differences. The treatment-level contrast in Fig. 4 for SPRUCE, divided by realized warming, is about −2.5 to −3.8 % VWC per °C (below). These are different quantities, and the paper does not reconcile them. A writer who divides Fig. 4 by realized warming gets a figure nearly ten times the model slope.

## Numbers

### Counts and design (paper)

```text
Figure: 23 experiments in the database; 19 in the temperature and moisture analysis; 16 experiments in the moisture analysis (my count from Fig. 4)
Owner:  Beem-Miller et al. 2026, Abstract; §2.2; §2.4; §2.5
Scope:  v1.0.0 database; analysis excludes Point Reyes, Stillberg, Lyon Arboretum, ForHot, and for moisture GENX, MERIT, SMARTX

Figure: ecosystem counts: temperate grassland 5, forest 5, saline wetland 3, tropical forest 3, tundra 3, temperate cropland 2, boreal forest 2, boreal ombrotrophic peatland 1, subtropical forest 1
Owner:  §2.2 (the sum is 25 against 23 experiments; my reading is that ACBB, listed grassland and cropland, and B4WarmED, listed temperate and boreal forest, each count twice)
Scope:  experiments

Figure: nominal warming +1 to +9 °C across experiments (§3.1); Table 1 also lists ForHot's gradient up to 20 °C. Ten experiments are +4 °C nominal (ACBB, Achenkirch, Blodgett, FutureClim, Lyon Arboretum, Point Reyes, Stillberg, SWELTR, TEAM, TRACE; my count from Table 1)
Owner:  §3.1; Table 1
Scope:  Table 1 "temp. range" column

Figure: all but two experiments still warming (Lyon Arboretum and Stillberg ended); 16 warm year-round, 6 warm only in the growing season (Achenkirch, B4WarmED, FutureClim, Stillberg, SWAMP, TeRaCON); CiPEHR warms mainly in winter
Owner:  §2.1; §2.4
Scope:  Table 1 "season"

Figure: heater depth (max depth of belowground cables or rods, m): Achenkirch 0.0, Stillberg 0.0, B4WarmED 0.1, Harvard Forest 0.1, Sanming 0.1, SWAMP 0.6, FutureClim 0.8, MERIT 1.0, TEAM 1.0, TeRaCON 1.0, SWELTR 1.4, GENX 1.5, SMARTX 1.5, ACBB 2.0, Blodgett 2.4, Point Reyes 2.4, Lyon 2.5, SPRUCE 3.0, ForHot >3.0; above-only experiments (185 Exp. Station, CiPEHR, KAEFS, TRACE) have none
Owner:  Table 1 footnote 2
Scope:  physical heater depth, not warmed depth
```

Table 1 in full (experiment, nominal °C with n levels, season, years, aboveground, belowground, max heater depth m), usable as a chartable table:

185 Exp. Station 1.5, all year, 17, IR, none. ACBB 4, all year, 7, none, rods+cables, 2.0. Achenkirch 4, grow. seas., 21, none, cables, 0.0. B4WarmED 1.7-3.4 (2), grow. seas., 17, IR, cables, 0.1. Blodgett 4, all year, 12, none, rods+cables, 2.4. CiPEHR 3, winter, 18, snow fence+pOTC, none. ForHot 1-20 (5), all year, 18, none, geothermal, >3.0. FutureClim 4, grow. seas., 3, pOTC, rods, 0.8. GENX 0.7-6.0 (8), all year, 3, none, cables, 1.5. Harvard Forest 5, all year, 35, none, cables, 0.1. Lyon Arb. 4, all year, 8, none, rods, 2.5. KAEFS 3, all year, 17, IR, none. MERIT 1.5-3.0 (2), all year, 7, pOTC, cables, 1.0. Point Reyes 4, all year, <1, none, rods+cables, 2.4. Sanming 5, all year, 11, none, cables, 0.1. SMARTX 1.7-5.1 (3), all year, 9, IR, cables, 1.5. SPRUCE 2.3-9.0 (4), all year, 10, aOTC (forced warm air), rods+cables, 3.0. Stillberg 4, grow. seas., 19, none, cables, 0.0. SWAMP 2, grow. seas., 4, IR, rods, 0.6. SWELTR 4, all year, 9, none, rods, 1.4. TEAM 4, all year, 7, none, rods+cables, 1.0. TeRaCON 2.5, grow. seas., 14, IR, rods, 1.0. TRACE 4, all year, 9, IR, none.

(Table 1 prints "n" levels only where an experiment has more than one; Table 1 prints SPRUCE as "2.3-9.0 (4)" while the Hanson design paper gives +2.25, +4.5, +6.75, +9; the rounding is Table 1's.)

### Moisture model, Table 2 and Table S4

```text
Figure: slope of warmed-minus-control moisture per °C of warming (% VWC per °C), estimated marginal means at +3.3 °C, 0.31 m depth, 38 % VWC ambient moisture, 9.9 °C ambient soil temperature (interval limits are 95 % credible limits): boreal forest −0.42 (−0.61, −0.23); temperate forest −0.17 (−0.71, 0.37); subtropical forest 0.11 (−0.33, 0.56); tropical forest 0.08 (−0.26, 0.43); grassland 0.43 (0.00, 0.88); cropland 0.13 (−0.17, 0.42); tundra −0.02 (−0.23, 0.20); ambient soil moisture −0.07 (−0.08, −0.06); ambient soil temperature 0.01 (−0.02, 0.04); depth 0.01 (0.00, 0.03)
Owner:  Beem-Miller et al. 2026, Table 2 (p.9213); same values in Table S4 of the supplement
Scope:  16 experiments, 19 sites, 61,315 daily plot-and-depth observations while heating active; boreal forest is SPRUCE + B4WarmED Ely (inferred)

Figure: variance in ΔSM: 74 % across sites, 21 % within sites, 5 % from site-specific responses to warming; conditional R² 0.44
Owner:  §3.2; Table S4
Scope:  same model

Figure: interaction contrasts against the boreal forest slope (Table S4): cropland +0.55 (0.25, 0.84), grassland +0.85 (0.42, 1.30), subtropical forest +0.53 (0.09, 0.98), temperate forest +0.25 (−0.29, 0.79), tropical forest +0.50 (0.16, 0.85), tundra +0.40 (0.19, 0.62); warming × ambient moisture +0.01 (0.01, 0.01); warming × ambient temperature +0.01 (0.00, 0.02)
Owner:  Table S4 rows st_mean:eco*, st_mean:control_mean.*
Scope:  boreal forest is the reference level; this is why every other ecosystem differs from boreal forest while few differ from zero
```

### Residual-warming model, Table S3

```text
Figure: residual warming = observed − expected ΔT. Intercept 0.19 (−0.58, 0.96); nominal warming −0.38 per °C (−0.38, −0.38); below-only offset +0.79 (−0.11, 1.70); above+below offset +0.04 (−0.93, 0.98); depth 0.00; below × depth 0.01 (0.01, 0.01); above+below × depth 0.01 (0.01, 0.01); site random intercept SD 0.76 (0.55, 1.08); residual SD 1.37
Owner:  Table S3, supplement
Scope:  240,287 observations, 23 sites; depth unit not stated (probably cm from Fig. 3 magnitudes)
```

Derived by me from Table S3 at +4 °C nominal: aboveground about −1.33 °C at the surface; belowground about −0.54 °C at the surface. Fig. 3 values by eye: above −1.4 °C (0.05 m), −1.4 (0.2), −1.45 (0.4), −1.5 (0.6), −1.55 (0.8), −1.6 (1.0); below −0.5 (0.05), −0.4 (0.2), −0.3 (0.4), −0.15 (0.6), −0.05 (0.8), +0.05 (1.0). The 5 to 95 % intervals for belowground span zero at every depth; for aboveground they sit below zero at every depth.

### Fig. 4 realized warming and moisture change by site (read by eye from the figure; realized warming is the printed parenthetical)

Order in the figure, realized warming in °C, mean ΔVWC in % (by eye): SPRUCE_9 (5.1) −13.7; Harvard Forest_5 (4.6) −1.2; SWELTR_4 (4.2) −4.3; Sanming_4 (3.9) −1.0; ACBB grassland_4 (3.9) −3.7; SPRUCE_6.75 (3.8) −15; ACBB cropland_4 (3.8) −0.8; Achenkirch_4 (3.8) −2; FutureClim_4 (3.7) +3; Blodgett_4 (3.6) −5; TEAM_4 (3.4) +4.6; B4WarmED Ely open_3.6 (3.3) −3.7; Ely closed_3.6 (3.2) −3; TRACE_4 (2.8) −1.4; 185 Exp. Station_1.5 (2.5) −1.8; SPRUCE_4.5 (2.5) −8.3; TeRaCON_2.5 (2.4) −1.7; B4WarmED Cloquet closed_3.6 (2.2) −1.2; Cloquet closed_1.8 (2.1) −1.2; SWAMP_2 (1.9) +5; Cloquet open_3.6 (1.9) −4.5; Ely open_1.8 (1.9) −1.2; Cloquet open_1.8 (1.9) −3.8; Ely closed_1.8 (1.8) +0.9; KAEFS_3 (1.4) −1.2; SPRUCE_2.25 (1.3) −5.1; CiPEHR_3 (0.8) +6.3. Error bars are ±SD and span zero for most rows; the tundra rows TEAM and SWAMP have SD bars from roughly −6 to +15 and −4 to +14. Fig. 4 shows 27 rows over 16 experiments.

### Recomputed from the dataset (mine, not the paper's)

Scripts and outputs are in `recompute/` beside this file (`recompute.py`, `spruce.py`, `out2.csv`, `spruce_out.csv`). Method: for each experiment, keep control plots and plots at one heating level with no extra treatment, average by date, depth and group, subtract, then average the daily differences by depth. I did not apply the heating-season filter at seasonally heated sites, so SWAMP, FutureClim, Achenkirch and TeRaCON-type values differ from Fig. 4 and should not be quoted as the paper's.

SPRUCE ΔT by depth, one warmed plot per level (plots 20, 13, 8, 17; eCO2 plots excluded), °C; columns are depth in cm:

| nominal | 0 | 5 | 10 | 20 | 30 | 40 | 50 | 100 | 200 |
|---|---|---|---|---|---|---|---|---|---|
| +2.25 | 1.45 | 1.20 | 1.25 | 1.14 | 1.13 | 1.32 | 1.34 | 1.38 | 1.78 |
| +4.5 | 2.28 | 2.14 | 2.18 | 2.29 | 2.45 | 2.64 | 2.79 | 3.18 | 3.92 |
| +6.75 | 3.56 | 3.37 | 3.43 | 3.52 | 3.74 | 3.87 | 4.09 | 4.79 | 6.11 |
| +9 | 4.53 | 4.41 | 4.54 | 4.71 | 5.03 | 5.37 | 5.66 | 6.67 | 8.08 |

SPRUCE ΔVWC in % (8 cm and 20 cm are the only moisture depths): +2.25: −3.12, −7.03; +4.5: −13.44, −3.09; +6.75: −21.22, −8.95; +9: −19.59, −7.85. Their means over the two depths are −5.08, −8.26, −15.08, −13.72, which match the Fig. 4 SPRUCE points (−5.1, −8.3, −15, −13.7). Averaging ΔT over all temperature depths gives realized warming of 1.33, 2.65, 4.05, 5.44 °C, against 1.3, 2.5, 3.8, 5.1 in Fig. 4. The ratio of mean ΔVWC to realized warming is −3.8, −3.1, −3.7 and −2.5 % VWC per °C.

Other sites (my recompute; ΔT averaged over temperature depths, ΔVWC over moisture depths, whole record, no heating-season filter):

| experiment | method | nominal °C | ΔT mean | ΔVWC mean, % | per °C | control VWC, % |
|---|---|---|---|---|---|---|
| 185 Exp. Station | above (IR) | 1.5 | 2.67 | −2.43 | −0.91 | 21.1 |
| KAEFS | above (IR) | 3 | 1.26 | −1.19 | −0.94 | 26.0 |
| TRACE | above (IR) | 4 | 1.08 | −1.45 | −1.34 | 40.6 |
| SWELTR | below (rods) | 4 | 4.25 | −4.76 | −1.12 | 48.0 |
| Sanming | below (cables) | 4 | 4.06 | −1.04 | −0.26 | 25.4 |
| Achenkirch | below (surface cables) | 4 | 3.45 | −3.68 | −1.07 | 40.6 |
| TEAM | below (rods+cables) | 4 | 3.43 | +4.56 | +1.33 | 32.4 |
| FutureClim | above+below | 4 | 2.76 | +3.05 | +1.10 | 23.7 |
| SWAMP | above+below | 2 | 0.97 | +2.71 | +2.79 | 28.5 |

Achenkirch moisture has only 58 paired days at 7.5 cm; treat it as thin. TRACE has no depth column in its temperature file, so its ΔT is a single value.

Temperature difference by depth at four non-SPRUCE sites (mine, °C; depth in cm in brackets):

- KAEFS, above (IR), nominal +3: 1.61 (7.5), 1.29 (20), 0.90 (30), 1.37 (45), 1.15 (70). The text says "consistently measured > +1 °C at 0.7 m" and the recompute agrees.
- 185 Exp. Station, above (IR), nominal +1.5, N-unfertilised plots only: 3.75 (5), 2.50 (20), 1.75 (40). The surface value is well above the nominal 1.5 and the profile falls with depth, the aboveground pattern. Fig. 4 gives 2.5 °C realized for this site; §4 gives "+2.5 and +1.9 °C respectively" for TRACE and 185 Experiment Station, which disagrees with Fig. 4 (TRACE 2.8, 185 Experiment Station 2.5).
- SWELTR, below (rods to 1.4 m), nominal +4: 2.86 (10), 4.27 (50), 5.61 (100).
- Sanming, below (cables at 0.1 m), nominal +5 in Table 1 but plots coded 4: 4.11 (10), 4.82 (20), 3.42 (40), 3.90 (60).

Note on Sanming: Table 1 gives nominal +5 and the dataset plot table codes the heated plots as `plt_heat_level` 4.

## Limits

- **Per-°C drying rate by ecosystem**: established only as the Table 2 model slopes. The paper prints no per-site per-°C rate. The writer can compute treatment-level rates from Fig. 4 (by eye) or from the dataset, but these are not the model slopes and differ from them by a large factor for SPRUCE (Contradictions 12).
- **Numeric series the writer can chart from printed values**: Table 1 (all 23 experiments), Table 2 (seven slopes with intervals), Table S3 and S4 coefficients. Fig. 2, 3, 4 and 5 are figures only. Fig. 4's realized warming values are printed in the axis labels, but its ΔVWC means are not tabulated anywhere. They need extraction from the dataset or reading by eye.
- **Dataset recompute**: feasible, partly demonstrated. I reproduced SPRUCE's Fig. 4 moisture means and realized warming to within about 0.3 °C. Nine other experiments were recomputed without the heating-season filter or the temperature-to-moisture depth interpolation (§2.6 describes a cubic spline), so their numbers are approximations. The three largest experiments (CiPEHR, TeRaCON, ACBB) and Blodgett and B4WarmED were not run; they are 0.2 to 2.5 GB per file and need chunked reads. The full dataset is 1.05 GB to download and 8.7 GB unpacked, so it is not small, but a one-experiment comparison (a few MB to 150 MB) is a few seconds of pandas. I did not fit the paper's Bayesian model and did not run the R package.
- **Which experiments are in the boreal forest class**: inferred from Fig. 4's legend colours. The text and Table S1 do not list them for the moisture model.
- **Whether a re-sort changes the story**: I did not test the paper's ecosystem ranking without SPRUCE. The rough per-site ratios above suggest drying of about 1 % VWC per realized °C at the non-wetting sites against 2.5 to 3.8 at SPRUCE, which the writer can say only as a recomputed approximation.
- **Rich 2015 and Hicks Pries 2017**: abstracts only. The writer cannot quote their methods or give a Blodgett heater depth from them; Table 1 is the citable source for heater depths.
- **GitHub repository**: read through a fetch summary only (API refused). Whether v1.1.0 is tagged and what functions the package exports are unverified.
- **No claims were sought or found** on global soil-moisture projections or climate feedbacks, per the boundaries. The paper's §4 mentions soil carbon model disagreement, and I recorded none of it as a finding.

## Source assets

```text
Asset: Fig. 2, "Depth profiles of soil temperature differences", p.9213 of the PDF (https://doi.org/10.5194/essd-18-9205-2026). Eight small panels by ecosystem, each a line of warmed-minus-control means by depth, marker shape = method (above triangle up, above/below square, below triangle down).
Shows: aboveground-only profiles lean toward the surface; belowground-only profiles lean toward depth, e.g. the boreal forest panel (SPRUCE) climbs from about 2 to 8 °C over 2 m. Several sites sit well short of nominal.
Crop: keep the axes, the panel titles, the method legend and the "y-axis values differ across plots" note; omit the saltmarsh panel (h) if the article does not discuss it.

Asset: Fig. 3, "Model estimated marginal means for residual warming (observed – expected °C) with depth by warming method", p.9214.
Shows: the model-level contrast between aboveground and belowground at a nominal +4 °C, with intervals; the aboveground series is offset below zero at every depth, the belowground series climbs to zero.
Crop: keep both series, the intervals, the legend and the "+4 °C nominal" caption note.

Asset: Fig. 4, "Observed difference in soil moisture between warmed (trt) and ambient (ctl) temperature plots", p.9215.
Shows: 27 site-by-treatment rows ordered by realized warming, coloured by ecosystem with method as marker shape; SPRUCE at the top with the largest drops, tundra and FutureClim as the positive rows, nominal and realized warming in the labels.
Crop: keep the full axis labels, because the parentheses carry realized warming; keep the ecosystem and warming legends and the ±SD note.

Asset: Fig. 5, "Observed soil moisture differences by depth", p.9216.
Shows: ΔVWC by depth for each ecosystem, coloured by realized warming.
Crop: keep the colour scale for °C and the single-depth-sites exclusion note.

Asset: Table 1, "SWEDDIE experiments", p.9210.
Shows: for each experiment, nominal temperatures, season, duration, aboveground method, belowground method and the maximum heater depth. This is the numeric source for a drawn diagram of heating methods by depth.
Crop: whole table with the footnotes, since footnote 2 defines "max. depth".

Asset: Hanson et al. 2017, Fig. 2 (enclosure and heater layout) and Fig. 5 (peat temperature profiles with and without air warming), https://doi.org/10.5194/bg-14-861-2017. CC BY 3.0.
Shows: how SPRUCE's 3 m vertical heaters and warm-air system impose the temperature profile; Fig. 5a shows deep heating alone leaves the surface cooler than target.
Crop: keep depth axis and the treatment labels. I did not open the figures themselves, only read the text that describes them; check before use.
```

The paper and Hanson 2017 are open licence (CC BY 4.0 and CC BY 3.0). Rich 2015 and Hicks Pries 2017 are not, so do not crop from them.

## Discarded

```text
https://onlinelibrary.wiley.com/doi/full/10.1111/gcb.12855: gated (HTTP 403), not dead; only the abstract was reachable, recorded above.
https://escholarship.org/content/qt1b60g2n2/qt1b60g2n2.pdf: returned HTTP 202 with an empty body on four tries; never read.
https://api.github.com/repos/jb388/sweddie: refused in this session (no repository access); the web page summary was used instead.
https://essd.copernicus.org/preprints/essd-2026-23/: a redirect stub; the discussion page and PDF were used.
DOE and Berkeley Lab news pages on Blodgett (energy.gov, newscenter.lbl.gov): seen only as search snippets, not opened; secondary and conflicting on heater depth, so nothing from them is recorded.
```

## Appendix: recompute scripts and outputs (folded in by the orchestrator)

These were files under researcher/01/recompute/; the artifact contract allows only brief.md and evidence.md, so they are reproduced here verbatim.

### recompute.py

```
import sys, glob, os
import pandas as pd, numpy as np
ROOT = sys.argv[1]
SITES = {  # folder: (method class, files patterns)
 'KAEFS':'above','185ExperimentStation':'above','TRACE':'above',
 'SWELTR':'below','TEAM':'below','Sanming':'below',
 'SWAMP':'both','FutureClim':'both','Achenkirch':'below'}
def load(path):
    df = pd.read_csv(path, encoding='utf-8-sig', low_memory=False)
    cols = list(df.columns)
    low = [c.lower() for c in cols]
    dcol = cols[0]
    pcol = cols[low.index('plt_name')]
    dep = [c for c in cols if c.lower() in ('depth',)]
    vcols = [c for c in cols if c not in (dcol,pcol)+tuple(dep)]
    out = pd.DataFrame({'date':df[dcol].astype(str).str.slice(0,10),'plt':df[pcol].astype(str),
                        'depth': df[dep[0]] if dep else np.nan,'val':pd.to_numeric(df[vcols[0]],errors='coerce')})
    return out
def plots(site):
    p = pd.read_csv(os.path.join(ROOT,site,'plot.csv'), encoding='utf-8-sig')
    p['plt']=p['plt_name'].astype(str)
    if 'plt_treat_add_name' in p: 
        p = p[p['plt_treat_add_name'].isna() | (p['plt_treat_add_name'].astype(str).str.strip()=='') | (pd.to_numeric(p['plt_treat_add_level'],errors='coerce')==0)]
    return p
res=[]
for site,meth in SITES.items():
    p = plots(site)
    ctl = set(p[p.plt_heat_level==0].plt); 
    for lvl in sorted(p[p.plt_heat_level>0].plt_heat_level.unique()):
        trt = set(p[p.plt_heat_level==lvl].plt)
        for kind in ('st','sm'):
            allf = glob.glob(os.path.join(ROOT,site,'data','swdy_*.csv'))
            def isk(f):
                b=os.path.basename(f)
                if 'MOIS' in b: return 'sm'
                return b.split('_')[1]
            fs=[f for f in allf if isk(f)==kind]
            if not fs: continue
            parts=[load(f) for f in fs]
            d = pd.concat(parts)
            d = d[d.plt.isin(ctl|trt)].dropna(subset=['val'])
            d['grp']=np.where(d.plt.isin(trt),'t','c')
            g = d.groupby(['date','depth','grp'],dropna=False).val.mean().unstack('grp').dropna()
            g['diff']=g['t']-g['c']
            by = g.groupby('depth',dropna=False)['diff'].agg(['mean','std','count'])
            by['kind']=kind; by['site']=site; by['lvl']=lvl; by['method']=meth
            by['ctl_mean']=g.groupby('depth',dropna=False)['c'].mean()
            res.append(by.reset_index())
r=pd.concat(res)
r.to_csv(sys.argv[2],index=False)
print(r.to_string())

# summary
rows=[]
for (site,lvl),g in r.groupby(['site','lvl']):
    st=g[g.kind=='st']; sm=g[g.kind=='sm']
    if len(st)==0 or len(sm)==0: continue
    scale = 100 if sm.ctl_mean.max()<=1.5 else 1
    dT=st['mean'].mean(); dS=sm['mean'].mean()*scale
    rows.append(dict(site=site,lvl=lvl,method=g.method.iloc[0],dT=round(dT,2),dSM=round(dS,2),perC=round(dS/dT,2),ctlSM=round(sm.ctl_mean.mean()*scale,1)))
print(pd.DataFrame(rows).to_string())
```

### spruce.py

```
import sys, pandas as pd, numpy as np, os
R=sys.argv[1]
p=pd.read_csv(f'{R}/SPRUCE/plot.csv'); p['plt']=p.plt_name.astype(str)
noadd=p[p.plt_treat_add_name.isna()]
print(noadd[['plt','plt_treat_heat','plt_heat_level']].to_string())
ctl=set(noadd[noadd.plt_heat_level==0].plt)
def go(f, kind):
    d=pd.read_csv(f, usecols=[0,1,2,3]); d.columns=['date','plt','depth','val']
    d['plt']=d.plt.astype(str); d['date']=d.date.astype(str).str.slice(0,10)
    d=d.dropna(subset=['val'])
    out=[]
    for lvl in sorted(noadd[noadd.plt_heat_level>0].plt_heat_level.unique()):
        trt=set(noadd[noadd.plt_heat_level==lvl].plt)
        x=d[d.plt.isin(ctl|trt)].copy(); x['grp']=np.where(x.plt.isin(trt),'t','c')
        g=x.groupby(['date','depth','grp']).val.mean().unstack('grp').dropna()
        g['diff']=g.t-g.c
        by=g.groupby('depth')['diff'].agg(['mean','std','count']); by['lvl']=lvl; by['kind']=kind
        out.append(by.reset_index())
    return pd.concat(out)
a=go(f'{R}/SPRUCE/data/swdy_sm_allYears_soilW.csv','sm')
print(a.to_string())
b=go(f'{R}/SPRUCE/data/swdy_st_allYears_soilT.csv','st')
print(b.to_string())
pd.concat([a,b]).to_csv(sys.argv[2],index=False)
```

### spruce_out.csv

```
depth,mean,std,count,lvl,kind
8,-0.031209316797074303,0.05370821166218765,1245,2.25,sm
20,-0.07029425849566993,0.06235342278832201,1245,2.25,sm
8,-0.13438493785449523,0.10527565895360838,1323,4.5,sm
20,-0.03086444690650762,0.07914459074304944,1323,4.5,sm
8,-0.21215706624675681,0.12729247555412065,1328,6.75,sm
20,-0.08950581159666778,0.1103614057153129,1328,6.75,sm
8,-0.1959282112534077,0.11831536579776403,1328,9.0,sm
20,-0.07850792932581122,0.11591412523604509,1328,9.0,sm
0,1.4500270343368769,2.362816090831975,2185,2.25,st
5,1.1973207337819998,2.010323907677957,2185,2.25,st
10,1.2549697529690291,1.4019156644586066,2185,2.25,st
20,1.1365932685043703,1.1129719469923627,2185,2.25,st
30,1.1312684589913637,1.0020774063354057,2185,2.25,st
40,1.3157930267770792,0.8946494193870069,2185,2.25,st
50,1.3361261680413241,0.792350465974267,2185,2.25,st
100,1.3839306016143313,0.36796612724982036,2185,2.25,st
200,1.7797861859164965,0.26755206514067126,2185,2.25,st
0,2.2846673396196766,2.2313152792022564,2190,4.5,st
5,2.136821216987256,1.9541495975665393,2190,4.5,st
10,2.1797313592217433,1.5478837902947944,2190,4.5,st
20,2.2886824044450895,1.4453525063737016,2190,4.5,st
30,2.4513843512262965,1.2990761208677557,2190,4.5,st
40,2.6378689994035085,1.1493665682854861,2190,4.5,st
50,2.794252103085591,0.9985073764902738,2190,4.5,st
100,3.175487641526938,0.4463886267254387,2190,4.5,st
200,3.9153742519501593,0.3174513033280664,2190,4.5,st
0,3.5628558179073164,2.6274385064744092,2190,6.75,st
5,3.3656337020180724,2.53898204655608,2190,6.75,st
10,3.427499680711504,2.2345336164976906,2190,6.75,st
20,3.5236870243933507,2.123291336116097,2190,6.75,st
30,3.7393598749839168,1.7279395288014305,2190,6.75,st
40,3.8730051381426462,1.9933441495141087,2190,6.75,st
50,4.091782931209667,1.5392796954283345,2190,6.75,st
100,4.785836118376792,0.7691147092316477,2190,6.75,st
200,6.111676710322977,0.39258512702491477,2190,6.75,st
0,4.531230497292962,3.267630205699657,2185,9.0,st
5,4.410715023603814,3.0214644997515014,2185,9.0,st
10,4.537418498407834,2.725480804460923,2185,9.0,st
20,4.707992851537617,2.469813596870829,2185,9.0,st
30,5.032215918132599,2.2203152522046063,2185,9.0,st
40,5.36849580380572,2.0253282576698046,2185,9.0,st
50,5.662186707339979,1.801293560261689,2185,9.0,st
100,6.670466308037128,0.9102969402188074,2185,9.0,st
200,8.07734005414232,0.38397278309893523,2185,9.0,st
```

### out2.csv

```
depth,mean,std,count,kind,site,lvl,method,ctl_mean
7.5,1.6127591218641735,1.3692347869710508,2567,st,KAEFS,3.0,above,17.633473386078627
20.0,1.2865983179587066,1.1350847936640682,2567,st,KAEFS,3.0,above,17.551773429308565
30.0,0.8978158793028922,0.9573392341120783,1902,st,KAEFS,3.0,above,17.489360099131776
45.0,1.3667419424630243,0.8473321635966865,2567,st,KAEFS,3.0,above,17.37090421176766
70.0,1.1485642548114205,0.7903223422345246,2567,st,KAEFS,3.0,above,17.464306022898423
15.0,-3.952956273848055,4.452941994324116,1902,sm,KAEFS,3.0,above,23.46599042389897
30.0,-0.3456400697572731,4.798201575584163,1902,sm,KAEFS,3.0,above,24.190353598891342
45.0,-0.8292356189023835,5.749131688917547,1902,sm,KAEFS,3.0,above,26.213180568240624
60.0,-0.15471252750462197,6.711276613647759,1785,sm,KAEFS,3.0,above,27.798837336085995
75.0,-0.6732108473694767,6.434546750053431,1803,sm,KAEFS,3.0,above,28.503993848162647
5.0,3.749017412770689,2.375893540402961,6868,st,185ExperimentStation,1.5,above,19.646218331391964
20.0,2.4989247315329153,1.6544687799261681,15768,st,185ExperimentStation,1.5,above,17.17670600214358
40.0,1.7518391145601044,1.291458970286234,15380,st,185ExperimentStation,1.5,above,17.357982250795263
5.0,-0.022611539683380102,0.07641084706642735,6868,sm,185ExperimentStation,1.5,above,0.1865117144067348
20.0,-0.021553742206508752,0.015474423922226043,15768,sm,185ExperimentStation,1.5,above,0.19250042906543877
40.0,-0.028606666407251773,0.10009089247620558,15380,sm,185ExperimentStation,1.5,above,0.2525268302626642
,1.079240190926177,1.3505979107832875,963,st,TRACE,4.0,above,24.268178129074002
10.0,0.006310394731833724,0.0258631425532761,963,sm,TRACE,4.0,above,0.35494238693754954
20.0,-0.02357820997258451,0.012911098519115236,743,sm,TRACE,4.0,above,0.4386909421104122
40.0,-0.026243941095629594,0.01226608950926542,743,sm,TRACE,4.0,above,0.42311082595734395
10.0,2.8628899370790832,0.4898426910003881,681,st,SWELTR,4.0,below,26.132497389464717
50.0,4.2653116217713,0.5038432159913673,681,st,SWELTR,4.0,below,26.096582490026243
100.0,5.6109882327952265,0.5228413711736102,681,st,SWELTR,4.0,below,26.30405570331944
10.0,-0.10620562677790317,0.10188209214101293,681,sm,SWELTR,4.0,below,0.4850557270506997
50.0,0.01920191545131404,0.10224312123189536,672,sm,SWELTR,4.0,below,0.4832014700598735
100.0,-0.05583906276063177,0.053923591553103056,680,sm,SWELTR,4.0,below,0.471575388607509
5.0,2.3201059879999564,0.7980696924670772,1899,st,TEAM,4.0,below,3.3468871805981655
10.0,3.594521906294848,1.2213639219690249,1899,st,TEAM,4.0,below,2.7595614739323766
20.0,3.525913191223802,1.0009601165134376,1899,st,TEAM,4.0,below,3.3223363325621817
30.0,3.3735424228041513,1.0201761689079705,1899,st,TEAM,4.0,below,3.5862949360190015
40.0,3.9599157334608126,0.9532718129814999,1899,st,TEAM,4.0,below,3.215391282474109
60.0,3.8583619738878796,0.795487113054721,1899,st,TEAM,4.0,below,3.51191564896994
80.0,3.3136983055885993,0.9317796923660846,1899,st,TEAM,4.0,below,3.7764404700375636
100.0,3.466709984071222,0.8131996681484913,1899,st,TEAM,4.0,below,3.4898514753426366
10.0,0.027710113401662174,0.12879696575393246,1855,sm,TEAM,4.0,below,0.5068567463896676
20.0,0.09816833950324903,0.10739545956666187,1898,sm,TEAM,4.0,below,0.3045768058104584
30.0,0.10731547345361593,0.09081509087485652,1899,sm,TEAM,4.0,below,0.31025311144949097
40.0,0.03828299300017553,0.06933464332863,1899,sm,TEAM,4.0,below,0.2764598839863086
60.0,0.018631517079998244,0.05458747714012371,1899,sm,TEAM,4.0,below,0.23126679530204494
100.0,-0.016794190242583818,0.10322010549261697,1899,sm,TEAM,4.0,below,0.312524796346937
10.0,4.114870375846237,0.18892681473899953,415,st,Sanming,4.0,below,18.324264082969293
20.0,4.816324764629585,0.32684770511457983,415,st,Sanming,4.0,below,18.360915343859975
40.0,3.4243682917940763,0.35253302905373646,415,st,Sanming,4.0,below,19.452286389961746
60.0,3.8969305887924848,0.28501808172474785,415,st,Sanming,4.0,below,19.01431288219707
10.0,-0.3290566110409057,0.2702097857237635,398,sm,Sanming,4.0,below,23.35477203914727
20.0,-0.8367540037315416,0.4492215443084027,396,sm,Sanming,4.0,below,24.325119433449377
40.0,-1.3211061691325756,0.4168380101869365,396,sm,Sanming,4.0,below,26.83071013698106
60.0,-1.6607301379990806,0.5347087408607955,397,sm,Sanming,4.0,below,27.006397399335892
5.0,1.137123287671233,0.8769179772987874,365,st,SWAMP,2.0,both,0.9830593607305936
10.0,1.2939269406392695,0.7710806884516689,365,st,SWAMP,2.0,both,0.9745205479452055
20.0,1.2250228310502282,0.8046791811909557,365,st,SWAMP,2.0,both,0.6377625570776255
40.0,1.1632876712328766,1.0636615597360657,365,st,SWAMP,2.0,both,0.13255707762557078
60.0,1.1421461187214612,1.3565877759036011,365,st,SWAMP,2.0,both,-0.31333333333333335
80.0,0.7995433789954337,1.0993080178697758,365,st,SWAMP,2.0,both,-0.4227397260273973
100.0,0.5571689497716895,0.9518840438714522,365,st,SWAMP,2.0,both,-0.5326940639269406
120.0,0.454703196347032,0.5347864920400569,365,st,SWAMP,2.0,both,-0.5425570776255708
10.0,0.6269406392694061,4.852316383306754,365,sm,SWAMP,2.0,both,33.08931506849315
20.0,1.460730593607306,6.25420149979624,365,sm,SWAMP,2.0,both,33.0837899543379
40.0,3.4431963470319635,5.24837452126783,365,sm,SWAMP,2.0,both,28.492785388127853
60.0,5.299315068493151,10.188116011457334,365,sm,SWAMP,2.0,both,19.45470319634703
10.0,2.758901777881495,1.6545614492472662,647,st,FutureClim,4.0,both,8.477723296367344
45.0,2.7660399229419372,1.6587966557727984,647,st,FutureClim,4.0,both,8.349994052124819
10.0,0.021701560334521836,0.01102987262625921,647,sm,FutureClim,4.0,both,0.26775824138607685
45.0,0.03927193486435976,0.01306557855924159,647,sm,FutureClim,4.0,both,0.20688554351702904
5.0,3.7910350210365737,0.8523944808880308,3662,st,Achenkirch,4.0,below,9.804314994418169
15.0,3.1080268289993174,0.5998420490019039,1099,st,Achenkirch,4.0,below,9.21008048308482
7.5,-3.6759755744942533,2.730818161901209,58,sm,Achenkirch,4.0,below,40.61544961672414
```
