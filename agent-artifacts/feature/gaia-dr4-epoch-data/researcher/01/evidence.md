# Evidence record: feature/gaia-dr4-epoch-data (researcher 01)

Read on 2026-12-03, the day after release. The commissioned angle holds. DR4
publishes epoch astrometry for 2.79 billion sources (129.6 billion field-of-view
transit records), the DPAC documentation and two DPAC papers say what the
records are and how to refit them, and DPAC fitted astrometric orbits to a
chosen subset (150,830 orbit solutions from the exoplanet pipeline, 3.4 million
`Orbital` solutions from the unresolved-binary pipeline, about 8,300 astrometric
exoplanet candidates). The thin parts are three. First, the exoplanet and
brown-dwarf catalogue papers (Sozzetti, Ségransan) sit on a SharePoint folder I
could not open, so their numbers come from ESA's story page and the
documentation's chapter 24 summaries, and those disagree with each other (see
Contradictions). Second, DR4's total volume is stated three ways (about 400 TB,
426 TB, 418 TB summed from the table) and the DR3 comparison figure (10 TB) is a
different file format. Third, DPAC's own papers say the orbit catalogues are
contaminated by spurious solutions at short periods and that the filters removed
real signals to an unknown extent, so the number of "planets" is a candidate
count. Two commission wordings need correcting before drafting: "5-parameter"
(DR4 has no five-parameter solutions) and "first to publish per-transit
measurements" (DR3 already published epoch photometry and solar-system epoch
astrometry; DR4 is the first to publish epoch astrometry for stars).

A possible stronger angle, for the orchestrator to decide: DPAC searched only a
chosen slice for orbits (the exoplanet pipeline processed 5,798,902 sources,
mostly within 200 pc; the unresolved-binary pipeline about 118 million), so most
of the 2.8 billion sources have a time series nobody has modelled for companions
yet. DPAC says so directly (Sahlmann et al., section 6).

## Sources

URL:         https://www.esa.int/articles/about-us/directorates/science/gaia/gaia-unveils-two-billion-star-map-of-our-galaxy-and-beyond
Kind:        primary for what ESA announced and who said it; secondary for every number, which it repeats from DPAC (ESA is part of DPAC, but the figures are owned by the documentation and tables).
Establishes: Release date 2 December 2026 (page dated 02 Dec. 2026); archive open from 2 Dec 12:00 CET; 66 months of data; "more than 400 TB"; "1.5 trillion observations of 2.8 billion stars and other celestial objects"; 23 new dormant black holes (three known before); "several thousand possible exoplanets, hundreds of which are as good as confirmed"; DR5 "not before the end of 2030" with 10.5 years of data.
Paraphrase:  ESA calls DR4 the mission's first principal data release, gathered over 66 months, 25 July 2014 to 20 January 2020. The dormant black holes are found from the periodic wobble they impose on a companion star's measured position. The footnote on the exoplanet census names the "brown dwarf desert" (few brown dwarfs close to stars compared with planets and stellar companions). Prof. Carole Mundell is ESA's Director of Science. Johannes Sahlmann is ESA's Gaia Project Scientist. Antonella Vallenari (INAF) and Anthony Brown (Leiden University) are described as leading members of the Gaia consortium. The DPAC is described as 450 people strong.
Locators:    headline block; "Further information" paragraph (dates, DR5); footnote [1] (black holes, wobble) and [2] (brown dwarf desert).
Quote:       "a colossal 1.5 trillion observations of 2.8 billion stars and other celestial objects" (the unit of "observation" is not defined on the page; see Contradictions). Footnote [4] says the LMC 3D shape "was first mapped earlier this year using data ... released as part of Gaia Data Release 3 (June 2022)", which is stale text, a sign the page was assembled from older drafts. Do not cite it for anything beyond the quoted figures.

URL:         https://www.cosmos.esa.int/web/gaia/dr4
Kind:        primary. ESA/DPAC's own contents page, owner of the per-table row counts and volumes.
Establishes: The table of every DR4 archive table with row count and volume; the 66-month span and reference epoch J2017.5; the comparison spans (DR3 34 months, DR2 22, DR1 14); about 400 TB total versus 10 TB for DR3; 2.8 billion sources total, about 2 billion in `gaia_source`.
Paraphrase:  Intro text: "approximately 400 TB with the largest fraction associated to the lower-level (epoch) products. In comparison, the total data volume of Gaia DR3 is 10 TB." `gaia_source` is a high-quality subset of about 2 billion of 2.8 billion sources, with parameters "consolidated from several different processing modules such that the best-suited model has been applied for a given source (e.g., a binary-star model instead of the default single-star model as was the case in Gaia DR3)". Data levels: DL1 images, DL2 epoch data "usually per CCD transit", DL3 source level, DL4 derived. "Size" means rows in a TAP table or records in a DataLink product. Epoch products are served by DataLink, not TAP. Table caveats: "Last update: 14 September 2026" and "pending one final update", which is stale against the 30 November documentation. Three performance-verification tables are marked "Expected in 2027" (`cluster_members`, `cluster_means`, `epoch_photometry_time_delays`).
Locators:    "Significant changes compared to previous Gaia data releases"; "Summary of expected tables" (rows 01.01 to 18.20 and the 22 performance-verification tables); "Background of the data".
Quote:       none needed.

URL:         https://www.cosmos.esa.int/web/gaia/data-release-4
Kind:        primary, but visibly stale.
Establishes: Landing page headed "Gaia Data Release 4, 2 December 2026". Its blurbs still read "End of June 2026 an update can be expected" and "Few pre-release papers are available", and describe known issues as "will be published". It does link the ESA press release.
Paraphrase:  Use it only to confirm the date and the link tree. Do not cite it for contents.
Locators:    top of page.
Quote:       none.

URL:         https://gea.esac.esa.int/archive/documentation/GDR4/
Kind:        primary. "Gaia Data Release 4 Documentation release 1.0", European Space Agency and Gaia DPAC, dated 30 November 2026.
Establishes: Executive summary: 2.8 billion sources; `gaia_source` about 2 billion, 85 million with a radial velocity; "some 426 TB"; the epoch products listed (astrometry, photometry, radial velocity, BP/RP spectra, RVS spectra, images); span 25 July 2014 to 20 January 2020; nominal phase ran 25 July 2014 to 16 July 2019 plus six months of the extension; the ~60 processing papers complement the 2,500-page documentation.
Paraphrase:  "With the release of all the time series data (astrometry, photometry, BP/RP and RVS spectra) as well as image data, Gaia DR4 is a significant qualitative expansion in the richness of the Gaia data products." Non-single-star work is split across pipelines: Arenou (generic unresolved astrometric binaries), Dsilva (resolved pairs), Sahlmann (substellar and exoplanet astrometric orbits), Pinamonti and Sozzetti (exoplanet orbits with radial-velocity constraints), Binnenfeld (transits). Table 1 lists the DataLink products.
Locators:    "Executive summary", "Data release overview", Table 1.
Quote:       none.

URL:         https://gea.esac.esa.int/archive/documentation/GDR4/Data_processing/chap_cu3ast/sec_cu3ast_intro/ssec_cu3ast_intro_motion.html
Kind:        primary. Section 4.1.5 "Standard model of stellar motion", authors Lennart Lindegren and Ulrich Bastian.
Establishes: The astrometric model for the mechanism diagram.
Paraphrase:  The standard model gives a source uniform motion relative to the solar-system barycentre. Six parameters define it: position (α, δ) at the reference epoch, proper motion (μα*, μδ), parallax, and a sixth, radial motion. The Gaia-centric direction is u(t) = ⟨r + (tB − tep)(p μα* + q μδ + r μr) − bG(t) ϖ/AU⟩ (Eq. 4.7), where bG is Gaia's barycentric position. In practice only α, δ, ϖ, μα*, μδ are fitted ("the five astrometric parameters"); the radial velocity comes from spectroscopy. Perspective acceleration is negligible for nearly all stars; the largest within the DR4 baseline is Barnard's star, about 4.9 mas.
Locators:    Eqs. 4.1 to 4.8 and the paragraph after Eq. 4.8.
Quote:       none.

URL:         https://gea.esac.esa.int/archive/documentation/GDR4/Data_processing/chap_cu3ast/sec_cu3ast_epoch_data/ssec_cu3ast_epoch_astrom.html
Kind:        primary. Section 4.5.1 "Epoch astrometry", author Ulrich Bastian (4.5.1.2 with Lennart Lindegren).
Establishes: What an epoch astrometry row is, the local plane coordinates (w, z), the orbit model in those coordinates, and what the data can and cannot do.
Paraphrase:  Measurements are mostly one-dimensional, so they are not given as (RA, Dec) but as local plane coordinates oriented to the instantaneous scan direction: w along scan, z across scan, rotated by the scan position angle θ from local (a, d): w = a sin θ + d cos θ, z = −a cos θ + d sin θ. Proper motion, parallax and a Keplerian orbit in Thiele–Innes elements combine as a = aT + (tB − T) μα* + fa(t) ϖ + B X + G Y and d = dT + (tB − T) μδ + fd(t) ϖ + A X + F Y (Eq. 4.140), where X, Y are orbit-geometry terms and fa, fd are parallax factors. LPCs are corrected for aberration, solar-system light bending and instrument calibration, so they cannot be used to determine Gaia's own orbit or planet masses. They can be used for annual parallax, proper motion, acceleration, orbits of short-period binaries, variability-induced movers, astrometric microlensing and unresolved duplicity. Tangent-plane validity: microarcsecond accuracy within about 1 arcmin of the reference point. For most sources, epoch astrometry reproduces the published parameters "with negligible deviations". Caveat 4.5.1.4: SM centroid uncertainties are clearly underestimated.
Locators:    4.5.1.1 (use cases), 4.5.1.2 (Eqs. 4.137 to 4.145, Fig. 4.16), 4.5.1.3 (three epoch tables), 4.5.1.4 (SM caveat, Fig. 4.17), 4.5.1.5 (Python tool `gaiasupdate`).
Quote:       on the SM centroids: "it is, apart from the underestimate, anyway strongly recommended not to use SM centroids whenever this can be avoided". Exact wording matters because every row carries an SM entry.

URL:         https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_astrometry/ssec_dm_epoch_astrometry.html
Kind:        primary. Data model section 25.3.1.
Establishes: One row per source-transit pair, ten per-CCD entries per row, DataLink delivery.
Paraphrase:  "The table epoch_astrometry contains one row per source_id-transit_id matching pair." Per-CCD fields are arrays of ten (the SM CCD then AF1 to AF9; row 4 has no AF9). The table is not available through TAP; it is delivered through DataLink (retrieval type `EPOCH_ASTROMETRY`), selected by joining `all_source_flags` on `has_epoch_astrometry`. `epoch_image` has about 128 million more records than `epoch_astrometry`, mostly from AGIS gaps with no final attitude.
Locators:    table description, paragraphs 1 to 7; `transit_id`, `scan_pos_angle`, `parallax_factor_al`.
Quote:       none.

URL:         https://arxiv.org/abs/2612.03167
Kind:        primary. Hernández, Lindegren, Klioner, Bastian et al., "Gaia Data Release 4: The astrometric solution" (arXiv 2 Dec 2026, A&A manuscript aa62345-26, DPAC authors).
Establishes: The counts behind epoch astrometry, the astrometric baseline, the DR4 precision, and that this is the first publication of individual observations.
Paraphrase:  Section 5: epoch astrometry made 129,625,750,708 records for 2,793,008,451 sources; each record is one field-of-view transit and typically holds ten CCD observations (one SM, nine AF). Records with empty fields are kept to show an observation was made. Abstract: full astrometry (position, parallax, proper motion, pseudocolour) for 1855 million sources (1835 million high-confidence) and mean positions for 865 million more (147 million); median formal parallax uncertainty about 0.01 mas at G = 9 to 14 and about 0.4 mas at G = 20; proper motion about 0.005 mas/yr and 0.2 mas/yr. The DR4 data span 2005.5 days, but the astrometric solution starts on 11 October 2014 and covers 1927.8 days (5.28 yr) because the first 77.7 days (ecliptic-pole scanning plus an ice-contamination period) were not used; the DR3 astrometric solution covered 1009 days (2.76 yr).
Locators:    Abstract; section 2.2 "Observations used" (2005.5 days; 1927.8 days astrometric baseline); section 5, 5.1, 5.1.4 (caveat on SM epoch astrometry).
Quote:       "With DR4, data on Gaia's individual astrometric observations are for the first time published, in addition to the summary astrometric data per source presented in previous data releases." The exact words establish the "first" claim, scoped to astrometric observations.

URL:         https://arxiv.org/abs/2612.02820
Kind:        primary. Sahlmann, Delisle, Holl, Ségransan, Sozzetti, Pinamonti et al., "Gaia Data Release 4: Astrometric orbit determination for exoplanet discovery" (arXiv 1 Dec 2026; "Received 24 September 2026; accepted 7 November 2026"). Sahlmann is at ESA (ESAC); the paper describes the DPAC exoplanet pipeline.
Establishes: How companions are fitted to the epoch astrometry, what was and was not processed, and the pipeline's limits.
Paraphrase:  Input is the `epoch_astrometry` product, along-scan only; SM data discarded; per-CCD measurements combined into one weighted-mean point per field-of-view transit (about a factor of ten fewer points); a filter on data before 29 November 2014 that the authors say users should drop. Single-source model: w = (Δα* + μα* t) sin ψ + (Δδ + μδ t) cos ψ + ϖ fϖ (Eq. 1), with acceleration and jerk terms (Eqs. 2 and 3) and Keplerian orbits with seven parameters; 21 models are tested per source and the best is chosen by the Bayesian information criterion. Input list: 5,798,902 sources (parallax + error > 5 mas, about 200 pc, plus about 20,000 DR3-processed sources); the unresolved-binary pipeline ran on about 118 million stars out to 500 pc or G < 16.5. Output: 150,830 orbit solutions in four tables; "Roughly 1 %" have mass functions compatible with exoplanet companions. An error in the first run's filters discarded essentially all observations of stars brighter than G = 5.7 (about 3,400 stars), so a supplementary run was published. After DR3, four false-positive orbits (three exoplanet candidates, one binary) were published as known issues; none appears as a significant orbit in DR4, and the DR4 epoch astrometry of HIP 66074 shows no excess signal.
Locators:    abstract; section 2.1 to 2.2.3; section 3.1 (Eqs. 1 to 3); section 4.4; section 5.4; section 6 and 6.1.
Quote:       "Inevitably, these filters also eliminated genuine orbital signals to an extent that has not been fully characterised." (6.1) and "contamination with spurious solutions with P < 10 d" (6.1). Exact wording is the limit on any planet count.

URL:         https://arxiv.org/abs/2612.02792
Kind:        primary. Fabricius et al., "Gaia Data Release 4 Catalogue validation" (arXiv 1 Dec 2026, DPAC).
Establishes: Overall quality caveats and an independent check that the single-star fit can be redone from epoch astrometry.
Paraphrase:  Abstract: "a tendency towards underestimated uncertainties and a systematic shift towards smaller parallax values". Section 4.5: using BINARYS on the epoch astrometry and discarding outliers flagged `used_by_agis_al=false`, the authors "find the same astrometric parameters within the numerical uncertainties", with a higher excess noise. Section 4.2: for sources with `Orbital` solutions the single-star parallax uncertainty is underestimated by a factor up to about 4 and that underestimation is still present in DR4.
Locators:    abstract; section 4.2 (Fig. 10); section 4.5.
Quote:       none.

URL:         https://gea.esac.esa.int/archive/documentation/GDR4/Data_processing/chap_cu3ast/sec_cu3ast_proc/ssec_cu3ast_accel_solutions.html
Kind:        primary. Section 4.4.9 "Acceleration solutions", author Ulrich Bastian.
Establishes: DR3 comparison for companions and what DR4's acceleration solutions did.
Paraphrase:  DR3 acceleration solutions were made inside the non-single-star pipeline from a heavy pre-selection; DR4 ran a ten-parameter fit (five astrometric, pseudocolour, four acceleration and jerk) on all sources, 2.793 billion treated and 1.716 billion valid. A "10p release candidate" of 14,253,041 sources was passed to the non-single-star team after cuts (parallax > 0.5 mas, G < 18, 3σ significance, more than 11 visibility periods, parallax S/N > 20 and others). The text says a catalogue of astrometric binaries "cannot possibly aim at completeness": equal-mass twins give zero signal.
Locators:    4.4.9.1 and 4.4.9.2.
Quote:       none.

URL:         https://gea.esac.esa.int/archive/documentation/GDR4/Data_processing/chap_cu3ast/sec_cu3ast_intro/ssec_cu3ast_intro_overview_products.html
Kind:        primary. Section 4.1.1 "Overview of the public astrometric data products", author Ulrich Bastian.
Establishes: The DR3 versus DR4 contrast in published astrometric products.
Paraphrase:  "Up to Gaia DR3, there were two public data products from the astrometric processing": `gaia_source` and the list of reference-frame quasars. DR4 has 24 public astrometric products, including `epoch_astrometry`, which gives "source by source" the individual measurements. The DR4 `all_source_astrometry` has about 2.8 billion entries.
Locators:    4.1.1 opening and 4.1.1.1.
Quote:       "Up to Gaia DR3, there were two public data products from the astrometric processing" (the sentence scopes the DR3 comparison to astrometry).

URL:         https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu4nss/sec_cu4nss_intro/ssec_cu4nss_intro_sourcepertype.html
Kind:        primary. Section 11.1.2 "Break-down of source numbers per model type" (Table 11.1), non-single-star chapter led by Frédéric Arenou (Documentation chapter 11).
Establishes: DR4 counts by NSS solution type (original and supplementary tables combined where starred).
Paraphrase:  See Numbers. Notable rows: `Orbital` 3,421,010; `OrbitalPoorlyConstrained` 551,418; `OrbitalAlternative` 135,859; `JerkColour` 3,365,820; `ResolvedPairFixed` 20,032,214; `SB1` 350,915; `EclipsingBinary` 1,182,252. A late-found bug in the flags used for epoch astrometric processing meant solutions "mainly for bright sources" were published in separate `_supp` tables.
Locators:    Table 11.1; 11.1.3.4 (supplementary run).
Quote:       none.

URL:         https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu4nss/sec_cu4nss_astrobin/ssec_cu4nss_astrobin_overview.html
Kind:        primary. Section 11.2.1 "Astrometric binaries" (Arenou).
Establishes: The photocentre-orbit mechanism for unresolved binaries and why twins mimic planets.
Paraphrase:  For an unresolved binary Gaia measures the flux-weighted centroid, which moves on an ellipse around the barycentre with semi-major axis a0 = (M2/(M1+M2) − F2/(F1+F2)) (a1 + a2), with a1 M1 = a2 M2 (Eq. 11.3, 11.4). If the companion is faint, a0 ≈ a1. For an equal-mass, equal-luminosity pair a0 approaches zero, and "this minimal astrometric wobble can mimic the signature of an exoplanet orbiting a single host star". Orbits shorter than the baseline are fitted with a full Keplerian (the model is chosen by BIC); longer ones appear as an open arc, fitted with acceleration and jerk.
Locators:    11.2.1, Eqs. 11.3 and 11.4. Sections 11.2.4.1 to 11.2.4.3 (same chapter, same URL family) give the scan-angle model and the orbital model.
Quote:       as above (the twin-binary sentence), since it is the exact caveat.

URL:         https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu4nss/sec_cu4nss_substellar/ssec_cu4nss_substellar_sf.html
Kind:        primary. Section 11.3.5 "Solution filtering procedure" (exoplanet pipeline).
Establishes: The five filters and the published counts.
Paraphrase:  Filters: parallax significance > 2; semi-major-axis significance > 0.5; period robust against scan-angle terms; astrometric mass function < 0.5 solar masses; ΔBIC > 0. Table 11.7: `OrbitalAlternative` 132,616 + 3,243 supp; `OrbitalAlternativeAcceleration` 8,680 + 732; `OrbitalAlternativeJerk` 4,073 + 384; `OrbitalAlternativeMultiple` 1,065 + 37 (sum 150,830, matching the Sahlmann abstract).
Locators:    11.3.5 and Table 11.7.
Quote:       none.

URL:         https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_cu9pvp/
Kind:        primary. Chapter 24 "Performance verification", author Antonella Vallenari; sections 24.5, 24.7, 24.8 and 24.11 are the summaries I read (subpages `sec_cu9pvp_dpacp248`, `...dpacp225`, `...dpacp226`, `...dpacp292`).
Establishes: The abstracts of the Ségransan, dormant-black-hole, nearest-stars and Sozzetti papers, which I could not open directly.
Paraphrase:  24.11 (Sozzetti, "The first Gaia exoplanet catalogue"): astrometric candidates ">8300", ">400 in multiple systems", "∼100 known exoplanets"; ">2500 ... high-confidence"; "More than 40 new short-period spectroscopic candidates"; transit candidates ">1000, ∼50 % of which are new"; the catalogue "more than doubles the number of confirmed, validated, and candidate exoplanets known to date". Candidates are selected with a <30 Jupiter-mass threshold plus statistical confidence measures, period searches and visual inspection. 24.5 (Ségransan): exoplanet pipeline orbits for 150,059 distinct sources with mass function < 0.5 solar masses, 1088 with two Keplerians; 1149 `Gaia-ASOI` candidates (< 30 Jupiter masses) and 2269 `Gaia-BDASOI` (30 to 100); a "gold sample of 1801 companions within 200 pc and with 300 ≤ P < 3000 d" with a mass distribution minimum near 20 Jupiter masses. 24.7: 26 high-confidence black-hole binaries, 23 previously unknown. 24.8: Proxima Centauri photocentric motion possibly from a 3.3 ± 0.5 Earth-mass planet with a period of 3.9 ± 0.2 yr; the tangential velocity of Proxima to ±33 cm/s.
Locators:    24.5, 24.7, 24.8, 24.11.
Quote:       none.

URL:         https://www.cosmos.esa.int/web/gaia/dr4-exoplanets
Kind:        primary (DPAC-authored story page).
Establishes: DPAC's headline exoplanet numbers and the DR3 comparison.
Paraphrase:  "In Gaia data release 3 a set of 297 exoplanet candidates came out, with this release a huge sample of ~9,600 exoplanet candidates are published, of which ~550 as good as confirmed." About 8,200 astrometric candidates with masses below 30 Jupiter masses; a subsample of 2,300 below 13 Jupiter masses is "high-confidence"; the full catalogue also holds 1,007 transit candidates and 40 radial-velocity candidates. About 1% of the astrometric candidates are previously known planets. Newly confirmed: Gaia-14 b, 20 Jupiter masses orbiting the binary HD 224810 every 3.7 years (the inner binary orbits in 34.5 days); "the only confirmed case so far". PDS 70e is a ~9 Jupiter-mass, 865-day candidate recovered by two pipelines and checked against HARPS spectra to exclude a near-equal companion. A 5-Jupiter-mass, ~1.3-year candidate around HR 8799 has a wobble amplitude of 127 microarcseconds. The Proxima Centauri signal (5 to 6 Earth masses) comes from two papers that "present only preliminary analyses". Most of the ~550 gold-sample planets sit between 1 and 3 au; larger orbits fall outside Gaia's view for now.
Locators:    opening paragraph; "Gaia's own Tatooine"; PDS 70 section and Figure 2; Figure 3 to 4 paragraphs; HR 8799 and Figure 6; Proxima paragraph; transit paragraph and Figure 7.
Quote:       none.

URL:         https://www.cosmos.esa.int/web/gaia/dr4-binary-stars
Kind:        primary (DPAC-authored story page, with CU4 non-single-star team members quoted).
Establishes: DPAC's DR4 versus DR3 binary headline numbers and the Gaia BH3 wobble figure.
Paraphrase:  "leaping from 800,000 systems in Gaia DR3 to more than 28 million resolved and unresolved binary and multiple systems". The astrometric pipeline analysed 118.5 million stars; about 3.6 million full astrometric orbital solutions; about 3.3 million acceleration and jerk solutions; "nearly 30 times more than in Gaia DR3". Resolved binaries: 22.8 million physical pairs from 170 million candidates. The page notes dedicated filtering to remove "spurious periodic signals caused by Gaia's rotating scan angle across asymmetric sources". Figure 3 shows Gaia BH3's CCD positions against the single-star and binary models.
Locators:    section 1 (resolved binaries), section 2 (astrometric binaries, Figure 3), section 4.
Quote:       none.

URL:         https://www.cosmos.esa.int/web/gaia/dr4-time-series
Kind:        primary (DPAC-authored story page).
Establishes: DPAC's description of the time-series products and the observation-count figure across DR1 to DR4.
Paraphrase:  "On average over 5 years, Gaia observes each source 70 times" (the scanning-law average); some sources are observed more than 1,600 times in 66 months; sources observed once were filtered in earlier releases and are published in DR4. The processing handles "almost 1.5 trillion individual observations".
Locators:    paragraphs 1 to 4; Figures 1 to 3.
Quote:       none.

URL:         https://www.cosmos.esa.int/web/gaia/scanning-law
Kind:        primary. ESA scanning-law page.
Establishes: The scanning law for the mechanism diagram.
Paraphrase:  Gaia spins at 60 arcsec per second (a 6-hour period); the two fields of view are separated by a basic angle of 106.5 degrees, so a source crosses the second field 106.5 minutes after the first. The spin axis is held about 45 degrees from the Sun and precesses in 63 days; the parallactic displacement scales with sin ξ. "On average, each object on the sky is observed about 70 times" (nominal 5-year design, two fields combined, 20% dead time assumed).
Locators:    paragraphs 1 to 4.
Quote:       none.

URL:         https://www.cosmos.esa.int/web/gaia/dr4-prerelease
Kind:        primary.
Establishes: The June 2026 pre-release of epoch astrometry.
Paraphrase:  Epoch astrometry for 12 sources: three parallax-group stars, three magnitude-group stars, three quasars, and three with known orbits (HD 114762, Gaia-4, Gaia BH3). Gaia source-update Python tool and tutorial notebooks were provided.
Locators:    page body and the table of identifiers.
Quote:       none.

URL:         https://www.cosmos.esa.int/web/gaia/gaia-source-update
Kind:        primary.
Establishes: The public refit tool.
Paraphrase:  `gaiasupdate`, an open-source Python package that loads the epoch astrometry for a source and recomputes astrometric parameters under the single-star model, with perspective acceleration, for crowded fields, and with a change of reference position to merge several sources. "For most sources, the epoch_astrometry makes it possible to reproduce the astrometric parameters of the Gaia DR4 core astrometric solution with negligible deviations."
Locators:    page body.
Quote:       none.

URL:         https://www.cosmos.esa.int/web/gaia/dr4-known-issues
Kind:        primary.
Establishes: What DPAC itself lists as wrong at release.
Paraphrase:  About 3 million sources whose astrometry was selected from the non-single-star pipeline have no parallax or proper motion in `gaia_source` (a table-generation bug; recoverable from `nss_acceleration_astro` and `nss_two_body_orbit`). Epoch astrometric flags were inverted, so non-single-star solutions "mainly for bright sources" are in `_supp` tables, which are not counted in the `non_single_star` flag and have no `nss_epoch_flags` entries. `nss_resolved_pair_supp` lacks the 274 pairs brighter than G = 7. For 560 `EclipsingSpectroSBx` solutions the F2 statistic should have excluded them; 686 need component swaps. 471,765 `DiverseAcceleration` and 473,758 `DiverseJerk` resolved pairs have no epoch flags. Scanning-law signals: among 252,327,141 variable-classified sources with at least 10 transits, the excess near scan-law frequencies is 40.9 million (16.2%), and 30% of the 112,960,508 sources with FAP below 1%; a low false-alarm probability "offers no protection".
Locators:    items "Astrometry: Missing proper motion and parallax for nearly 3 million binary sources", "Non-single-stars: Missing NSS bright sources solutions published in NSS supplementary tables", "Variability: Variables affected by scanning-law related and scan-angle-dependent signals". Entries are stamped "Published: 2 December 2026".
Quote:       none.

URL:         https://www.cosmos.esa.int/web/gaia/dr3
Kind:        primary. DR3 contents page.
Establishes: The DR3 comparison series.
Paraphrase:  DR3 released 13 June 2022; data 25 July 2014 to 28 May 2017, 34 months; total sources 1,811,709,771; "The total size is about 10 TB" as "compressed ECSV files". Epoch data in DR3: photometric time series for 10,509,536 variable sources; solar-system epoch astrometry, 23,336,467 CCD transits for 154,741 orbits; 813,687 non-single stars (169,227 astrometric orbits, 186,905 spectroscopic orbits, 87,073 eclipsing).
Locators:    "Contents of Gaia DR3", "This is an overview of Gaia Data Release 3 in numbers", "Background of the data", "Accessing the data".
Quote:       "compressed ECSV files" and "about 10 TB": exact format wording matters because DR4 sizes are Parquet.

URL:         https://www.cosmos.esa.int/web/gaia/dr1
Kind:        primary.
Establishes: DR1 span and count.
Paraphrase:  "Gaia DR1 is based on observations collected between 25 July 2014 and 16 September 2015." Total sources 1,142,679,769; 2,057,050 in the Tycho-Gaia (TGAS) five-parameter solution.
Locators:    "Gaia DR1 is based on observations..." line; source-numbers table.
Quote:       none.

URL:         https://www.cosmos.esa.int/web/gaia/dr2
Kind:        primary.
Establishes: DR2 span and count.
Paraphrase:  Released 25 April 2018; data 25 July 2014 to 23 May 2016, 22 months (668 days); total sources 1,692,919,135.
Locators:    page opening; "Background of the data".
Quote:       none.

URL:         https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_archive/sec_cu9arch_changes_compared_with_previous_version/ssec_cu9arch_bulk_download.html
Kind:        primary. Section 23.2.3.
Establishes: The practical access limit for the epoch products.
Paraphrase:  Six epoch products are left out of the bulk-download repository and quoted with their own sizes: `epoch_astrometry` 75 TB, `epoch_image` 136 TB, `epoch_photometry_ccd` 29 TB, `xp_epoch_spectrum` 144 TB, `xp_epoch_crowding` 1 TB, `rvs_epoch_spectrum` 58 TB; SFTP access by request through the Gaia Helpdesk. These sizes differ from the contents page (62, 113, 23, 119, 1.1, 49 TB); see Contradictions.
Locators:    first paragraph.
Quote:       none.

URL:         https://gea.esac.esa.int/archive/documentation/GDR4/Catalogue_consolidation/chap_cu9cva/sec_cu9cva_ingestion/ssec_cu9cva_ingestion_counts.html
Kind:        primary. Table 18.19 "Counts per table", Parquet sizes (SI units).
Establishes: The same row counts and volumes as the contents page, plus "golden sample" subsets of the epoch products (for example `epoch_astrometry_golden_sample`, 7,213,483,663 rows, 3.6 TB).
Paraphrase:  I summed all 148 rows to 452.2 TB, which includes the golden-sample subsets; excluding them gives 417.9 TB. The documentation does not say what the golden sample is on this page.
Locators:    Table 18.19.
Quote:       none.

URL:         https://arxiv.org/abs/2511.04673
Kind:        secondary. Lammers and Winn, "On the Exoplanet Yield of Gaia Astrometry" (arXiv 6 Nov 2025; IOP, AJ). A pre-release forecast by authors outside the DPAC release pipeline. Abstract read, not the full text.
Establishes: An independent expectation to test DR4 against.
Paraphrase:  Predicts 7,500 ± 2,100 planet discoveries in the 5-year (DR4) dataset; about 1,900 ± 540 with masses and periods better than 20%; genuine planets outnumber unresolved-binary impostors "by a factor of 5 or more", except around M dwarfs with a < 1 au, where the false-positive rate is about 50%.
Locators:    abstract.
Quote:       none.

URL:         https://arxiv.org/abs/2611.06915
Kind:        secondary. "Preparing for the Gaia DR4 Epochalypse: Simulated Epoch Astrometry for Substellar Companion Orbit-Modeling Benchmarks" (submitted 4 Nov 2026). Abstract read, not the full text.
Establishes: An outside view of the refit workflow and its limit.
Paraphrase:  Simulated DR4-like epoch astrometry for 15,120,984 injected systems around 5,040,328 stars within 500 pc. Finding: "signal detection and period localization decouple beyond the DR4 baseline", so long-period companions can show significant curvature while their periods and masses stay poorly constrained, and the "detectable but not characterizable" population will far outnumber the fully characterizable one.
Locators:    abstract.
Quote:       none.

URL:         https://arxiv.org/abs/2611.13770
Kind:        secondary. "ExoPlanetLab: Bayesian orbit fitting of Gaia-DR4 epoch astrometry, radial velocities and relative astrometry" (10 Nov 2026). Abstract read, not the full text.
Establishes: A community refit tool validated on pre-release data.
Paraphrase:  Open-source Bayesian orbit fitting; on DR4 pre-release data it recovers the Gaia BH3 orbit within 1.4 sigma of the published solutions; no false detections in 30 companion-free data sets; 90% of true periods lie within their 95% credible intervals, below nominal coverage. Limits stated: an uncorrelated noise model and a computing cost that grows with the number of measurements.
Locators:    abstract.
Quote:       none.

URL:         https://arxiv.org/abs/2612.03385
Kind:        primary. Binnenfeld, Zucker, Mazeh, Damerdji, Audard, Chaudet et al., "Gaia Data Release 4: New transiting planet candidates and Gaia's view of known exoplanets" (2 Dec 2026). Abstract read only.
Establishes: The transit-candidate sample behind the 1,007 figure is a different count from the paper's.
Paraphrase:  436 sources in a known-planet reference group, 355 previously reported transit candidates, 448 unmatched sources of which 86 were excluded, leaving 362 candidates; 155 of those (more than 40%) show repeated transit-like dimming in TESS apertures.
Locators:    abstract.
Quote:       none.

## Contradictions

1. Total DR4 volume. ESA release: "more than 400 TB". Contents page: "approximately 400 TB". Documentation executive summary: "some 426 TB". My sum of the contents-page volume column (117 tables): 417.8 TB. My sum of documentation Table 18.19 without golden-sample subsets: 417.9 TB; with them 452.2 TB. The bulk-download section gives sizes for the six largest epoch products (75, 136, 29, 144, 1, 58 TB, total 443 TB) that exceed the table sizes for the same products (62, 113, 23, 119, 1.1, 49 TB, total 367 TB) and would by themselves exceed 426 TB. Unreconciled. For the writer: "about 400 TB" is the safe, attributable figure.
2. DR3 versus DR4 volume. DR3's "about 10 TB" is compressed ECSV; DR4's table sizes are Apache Parquet (Table 18.19 header). A 40-fold ratio compares two serialisations. Say so, or avoid the ratio.
3. "5-parameter solution". Documentation section 4.6.1 (https://gea.esac.esa.int/archive/documentation/GDR4/Data_processing/chap_cu3ast/sec_cu3ast_results/ssec_cu3ast_results_overviewData.html): "Gaia DR4 contains no five-parameter solutions, because the pseudocolour is now always estimated along with the five astrometric parameters". DR4's standard fit is six parameters. Of the high-confidence astrometric subset, 1,835,244,762 sources have six-parameter solutions and 147,185,303 two-parameter (position only); 439,906,205 (23.97%) of the six-parameter solutions are flagged `unreliable_astrometry`. (DR3 had 585,416,709 five-parameter and 882,328,109 six-parameter sources.)
4. "First to publish per-transit measurements". The documentation and Hernández et al. support "first epoch astrometry", scoped to astrometry. DR3 already published epoch photometry for 10,509,536 variable sources and 23,336,467 epoch CCD transits for solar-system objects. DR1 published photometric time series for selected RR Lyrae and Cepheids (DR1 page), and the DR3 page lists a DR2 variability analysis of 550,737 sources. DR3 also published 169,227 astrometric orbits and a set of acceleration solutions, which DPAC derived from epoch astrometry that stayed unpublished. So wobble detection of companions is not new in DR4. What is new is that the time series is public, the baseline is 5.28 years against 2.76, and the orbit count is about 20 times larger (3,421,010 `Orbital` against 169,227, my division; ESA's binary page says "nearly 30 times", which I could not reproduce).
5. What "records" and "observations" count. Epoch astrometry has 129,625,750,708 records; each record is one field-of-view transit holding about ten CCD measurements (Hernández et al., section 5). The documentation's `epoch_image` has 129,754,155,338 records. ESA's "1.5 trillion observations" and the time-series page's "almost 1.5 trillion individual observations" do not say what is counted; ten CCD entries on 129.6 billion records gives about 1.3 trillion, which is my arithmetic and not a DPAC statement.
6. How many times a source is seen. Scanning-law page and time-series page: "about 70 times" on average (the pre-launch nominal for 5 years). DR4 actual: 129,625,750,708 / 2,793,008,451 = 46.4 field-of-view transit records per source (my division); `all_source_astrometry` field `astrometric_matched_transits` has mean 41.1 and maximum 445 (documentation Table 22.3). The DR1 to DR4 map on the time-series page plots "observations per source" up to about 1,600 on a colour bar, which is a different unit from transits. Do not mix them.
7. Exoplanet counts across DPAC's own pages. Story page: "~9,600" candidates; about 8,200 astrometric below 30 Jupiter masses plus 1,007 transit plus 40 radial-velocity (sums to about 9,250, not 9,600; I could not find the other ~350); "2,300 ... high-confidence" below 13 Jupiter masses; "~550 as good as confirmed" called the "gold" sample with companion mass below 13 Jupiter masses. Documentation 24.11: ">8300" astrometric, ">2500" high-confidence, "more than 40" short-period spectroscopic, ">1000" transit. Documentation 24.5: a "gold sample of 1801 companions" with 300 ≤ P < 3000 d within 200 pc, a different selection under the same word. The Binnenfeld abstract gives 362 new transit candidates, 355 previously reported and 436 known-planet reference sources, against 1,007 on the contents page and ESA's "about half previously known". Gaia-14 b is described as a "giant planet" with a mass of about 20 Jupiter masses, above the 13 Jupiter-mass line the same page uses for its "gold" and "high-confidence" subsamples. The writer should quote one source per figure with its definition, and say "candidates".
8. DR3 exoplanet baseline. The DPAC story says DR3 gave "297 exoplanet candidates". The DR3 contents page lists no exoplanet table; the number is DPAC's later compiled list, "no longer maintained" after a last update on 18 November 2026 (https://www.cosmos.esa.int/web/gaia/exoplanets). Describe it as a list compiled after DR3.
9. Binary-count wording. ESA's binary story: "800,000 systems in Gaia DR3" matches the DR3 page (813,687) and "more than 28 million" in DR4. My sum of the DR4 NSS table rows (excluding `nss_multiplicity`, which lists pairs, and `nss_masses`, `nss_epoch_flags`) is 32.2 million, but `nss_resolved_pair` alone is 22.8 million and counts pairs, not systems. Treat the 28 million as DPAC's own aggregate and attribute it.
10. Stale text. `data-release-4` still says an update "can be expected" at "End of June 2026"; `dr4` still says table content "is under development" with a last update of 14 September 2026, while the same page opens with "The original Gaia DR4 data is now available". The documentation (30 November) and the archive are the later state.

## Numbers

### Release and time span (chart: DR1 to DR4)

Figure: DR1 total sources 1,142,679,769. Data 25 July 2014 to 16 September 2015, described as 14 months.
Owner:  https://www.cosmos.esa.int/web/gaia/dr1 and https://www.cosmos.esa.int/web/gaia/dr3 (14 months).
Scope:  all sources in the release.

Figure: DR2 total sources 1,692,919,135. Data 25 July 2014 to 23 May 2016, 22 months (668 days). Released 25 April 2018.
Owner:  https://www.cosmos.esa.int/web/gaia/dr2
Scope:  all sources in the release.

Figure: DR3 total sources 1,811,709,771 (full astrometry 1,467,744,818). Data 25 July 2014 to 28 May 2017, 34 months. Released 13 June 2022 (EDR3 3 December 2020). Astrometric baseline 1009 days = 2.76 yr.
Owner:  https://www.cosmos.esa.int/web/gaia/dr3 ; astrometric baseline from https://arxiv.org/abs/2612.03167
Scope:  all sources in the release.

Figure: DR4 `all_source_astrometry` 2,793,009,568 rows ("2.8 billion"); `gaia_source` 2,000,033,276 rows. Data 25 July 2014 10:30 UTC to 20 January 2020 22:00 UTC, 66 months, 2005.5 days. Astrometric baseline 11 October 2014 to 20 January 2020, 1927.8 days = 5.28 yr. Reference epoch J2017.5 (DR3 J2016.0, DR2 J2015.5, DR1 J2015.0).
Owner:  https://www.cosmos.esa.int/web/gaia/dr4 ; astrometric baseline from https://arxiv.org/abs/2612.03167 section 2.2.
Scope:  2,793,009,568 rows versus 2,793,008,451 sources with epoch astrometry (Hernández) differ by 1,117, a rounding of sources versus table rows that I did not explain. Full astrometry for 1855 million sources (1835 million high-confidence) plus mean positions for 865 million (147 million); 1855 + 865 = 2,720 million against 2,793 million rows (73 million unaccounted for in the sum, my arithmetic).

### Epoch tables and where the volume sits (chart: DR4 per-table rows and volumes)

Owner for every row in this block: https://www.cosmos.esa.int/web/gaia/dr4 (volume column; identical in documentation Table 18.19). Scope: rows in a TAP table or records in a DataLink product.

| Table | Rows or records | Volume |
|---|---:|---:|
| `xp_epoch_spectrum` | 121,070,897,406 | 119 TB |
| `epoch_image` | 129,754,155,338 | 113 TB |
| `epoch_astrometry` | 129,625,750,708 | 62 TB |
| `rvs_epoch_spectrum` | 6,910,785,949 | 49 TB |
| `epoch_photometry_ccd` | 121,845,163,512 | 23 TB |
| `xp_continuous_mean_spectrum` | 1,824,229,813 | 22 TB |
| `mcmc_samples_gsp_phot` | 998,981,564 | 9.3 TB |
| `epoch_photometry` | 121,845,163,512 | 7.2 TB |
| `bam_observation` | 14,611,182 | 2.3 TB |
| `onboard_detection_af_xp` | 154,760,472,468 | 1.9 TB |
| `rvs_mean_spectrum` | 250,022,127 | 1.8 TB |
| `xp_epoch_crowding` | 62,849,341,218 | 1.1 TB |
| `all_source_photometry` | 2,793,009,568 | 755 GB |
| `all_source_astrometry` | 2,793,009,568 | 610 GB |
| `ap_xp_supp` | 998,978,501 | 643 GB |
| `gaia_source` | 2,000,033,276 | 586 GB |
| `ap_xp` | 999,939,280 | 298 GB |
| `rvs_epoch_parameters_single` | 6,910,423,894 | 323 GB |
| `rvs_transit_description` | 9,020,054,046 | 175 GB |
| `spurious_signal` | 1,984,198,752 | 182 GB |

Figure: Sum of the page's volume column over its 117 listed tables: 417.8 TB (my sum). The 20 tables the page labels "Epoch" total 376.9 TB, 90% of that sum; `epoch_astrometry` alone is 62 TB, 14.8%. Epoch astrometry plus epoch images is 175 TB; epoch BP/RP plus RVS spectra is 168 TB (119 + 49). Epoch photometry (FoV level 7.2 TB; CCD level 23 TB) has the same 121,845,163,512 rows in both tables.
Owner:  derived from https://www.cosmos.esa.int/web/gaia/dr4 (arithmetic mine).
Scope:  excludes the 22 performance-verification and five supplementary NSS tables, which list no sizes on the page.

Figure: 129,625,750,708 `epoch_astrometry` records for 2,793,008,451 sources, 46.4 per source on average (my division). Each record is one field-of-view transit with typically ten CCD observations.
Owner:  https://arxiv.org/abs/2612.03167 section 5 and 5.1.4.
Scope:  main astrometric processing only. Crowded-field epoch astrometry: 662,551,394 records (46 GB). Bright-star epoch astrometry: 663 records (410 kB, 49 stars).

Figure: DR3 volume about 10 TB (compressed ECSV). DR3 per-table volumes are not given on the DR3 contents page.
Owner:  https://www.cosmos.esa.int/web/gaia/dr3 ("Accessing the data").
Scope:  full DR3 data set; DR4's 400 TB class numbers are Parquet.

### Companion products, DR3 to DR4 (chart: counts by type)

Figure: DR3 non-single stars 813,687 total; astrometric orbital solutions 169,227; spectroscopic orbital solutions 186,905; eclipsing 87,073.
Owner:  https://www.cosmos.esa.int/web/gaia/dr3 ("in numbers" table).
Scope:  Gaia DR3, 34 months.

Figure: DR4 NSS solution counts by type (original plus supplementary where starred in Table 11.1): `Orbital` 3,421,010; `OrbitalPoorlyConstrained` 551,418; `OrbitalAlternative` 135,859; `OrbitalAlternativeAcceleration` 9,367; `OrbitalAlternativeJerk` 4,418; `OrbitalAlternativeMultiple` 1,099; `JerkColour` (acceleration and jerk) 3,365,820; `AstroSpectroSB1` 262,011; `AstroSpectroSB2` 1,182; `EclipsingBinary` 1,182,252; `SB1` 350,915; `SB2` 6,680; `TrendSB1` 78,400; `ResolvedPairFixed` 20,032,214; `ResolvedPairLinear` 1,844,267; `ResolvedPairAcceleration` 4,932; `ResolvedPairJerk` 2,169; `DiverseAcceleration` 471,765; `DiverseJerk` 473,758; `OpticalPair` 9,915,773; `VIMF` 2,841; `VIML` 934; `VIMO` 200.
Owner:  https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu4nss/sec_cu4nss_intro/ssec_cu4nss_intro_sourcepertype.html (Table 11.1).
Scope:  DR4, 66 months. The full series for all 40-plus solution types is in Table 11.1.

Figure: DR4 NSS table rows on the contents page: `nss_acceleration_astro` 3,365,947; `nss_two_body_orbit` 5,901,111; `nss_multiple_orbits` 16,681; `nss_resolved_pair` 22,829,105; `nss_non_linear_spectro` 79,653; `nss_vim_fl` 3,775; `nss_masses` 4,323,300; `nss_epoch_flags` 2,677,248,510; `optical_pair` 10,487,303.
Owner:  https://www.cosmos.esa.int/web/gaia/dr4
Scope:  original tables only; the `_supp` tables carry no counts on the page.

Figure: Exoplanet pipeline: 150,830 orbit solutions from 5,798,902 input sources (about 3%); roughly 1% compatible with exoplanet-mass companions. Unresolved-binary pipeline input about 118 million stars (out to 500 pc or G < 16.5). 10-parameter release candidate 14,253,041 sources.
Owner:  https://arxiv.org/abs/2612.02820 (abstract, section 2.1, 2.2); https://gea.esac.esa.int/archive/documentation/GDR4/Data_processing/chap_cu3ast/sec_cu3ast_proc/ssec_cu3ast_accel_solutions.html
Scope:  DR4 DPAC pipelines. The 5,798,902 figure is also in Data_analysis/chap_cu4nss/sec_cu4nss_substellar/ssec_cu4nss_substellar_properties.html.

Figure: Exoplanet candidate catalogue: about 8,300 astrometric (documentation 24.11) or about 8,200 below 30 Jupiter masses (story page); 1,007 transit; 40 radial-velocity; about 2,300 to 2,500 high-confidence; about 550 "as good as confirmed"; about 100 (about 1%) previously known planets among the astrometric candidates; Gaia-14 b the only newly confirmed circumbinary case. DR3 comparison "297" (DPAC compiled list).
Owner:  https://www.cosmos.esa.int/web/gaia/dr4-exoplanets and https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_cu9pvp/ (24.11, subpage `sec_cu9pvp_dpacp292`). The paper itself (Sozzetti et al.) was not opened.
Scope:  candidates, not confirmations; see Contradictions 7.

Figure: Dormant black holes: 26 high-confidence black-hole binaries, 23 previously unknown; masses mostly below 20 solar masses, two near 31 (Gaia BH3) and 37; periods mostly about 600 to 3000 days.
Owner:  documentation 24.7 (subpage `sec_cu9pvp_dpacp225` of chapter 24; the paper `Gaia Data Release 4: Dormant black holes discovered in binaries`, arXiv 2612.04279, was not opened).
Scope:  DR4 NSS solutions with companion mass above 5 solar masses.

### Precision and wobble size

Figure: Median formal parallax uncertainty about 0.01 mas at G = 9 to 14 and about 0.4 mas at G = 20; proper motion about 0.005 mas/yr and 0.2 mas/yr. Formal uncertainties are "generally underestimated by a moderate factor, usually in the range 1.05 to 1.3" (documentation 4.6.2); up to a factor of about 4 for sources with orbital solutions (Fabricius 4.2).
Owner:  https://arxiv.org/abs/2612.03167 (abstract); https://gea.esac.esa.int/archive/documentation/GDR4/Data_processing/chap_cu3ast/sec_cu3ast_results/sec_cu3ast_form.html ; https://arxiv.org/abs/2612.02792
Scope:  high-confidence six-parameter solutions; the per-magnitude table (documentation Table 4.7) did not load as text.

Figure: Sun's reflex wobble from a Jupiter analogue at 10 pc is about 0.5 mas (5.2 au × Jupiter-to-Sun mass ratio 9.55e-4 = 4.96e-3 au; 1 au subtends 100 mas at 10 pc); at 100 pc about 0.05 mas. This is my arithmetic from textbook values, not a DPAC figure. DPAC's own example: an HR 8799 candidate has an orbital amplitude of 127 microarcseconds.
Owner:  arithmetic mine; HR 8799 amplitude from https://www.cosmos.esa.int/web/gaia/dr4-exoplanets (Figure 6 caption).
Scope:  illustration only. Check before drafting.

## Limits

- The Sozzetti (exoplanet candidate catalogue), Ségransan (brown dwarf desert) and "Content and properties" papers are on a SharePoint folder I could not open, and the A&A special-issue page returned 403. Their figures come from the DPAC story page and documentation chapter 24 summaries, and those summaries disagree (Contradictions 7). Not established: the exact definition of the "~550 gold" sample.
- I could not get the row count of the `gaia_exoplanet_candidates` table. The archive TAP service returned "429, maximum number of jobs allowed per user in the queue" on release day.
- No DR3 per-table volumes, no DR1 or DR2 volumes, and no DR3 epoch-photometry row count were found. The "how volume grows from DR3 to DR4" series is therefore total (10 TB against about 400 TB, different formats) and not per table.
- I did not download or refit any epoch astrometry, so "anyone can refit" rests on DPAC's statements (documentation 4.5.1.5, Fabricius 4.5, the `gaiasupdate` page) and on the pre-release demonstrations. The 12-source pre-release XML was not opened.
- No outside (non-DPAC) reaction to the release exists yet. The independent items (Lammers and Winn, Epochalypse, ExoPlanetLab) are pre-release forecasts or tools, read at abstract level only.
- Per-magnitude precision of a single along-scan measurement was not found. The wobble amplitude calculation above is mine.
- Whether DR4 applies the "tentative parallax bias" correction by default was not checked beyond the known-issues entry and Fabricius's abstract.
- The one-month ecliptic-pole scanning and an ice-contamination period at the start are outside the astrometric baseline. Hernández gives the dates; I did not find the exact date the nominal scanning law began.
- ESA's "1.5 trillion observations" has no stated unit.

## Source assets

Asset: Figure 3 "Decoding the astrometric binary Gaia BH3 black hole" on the binary-stars story page, file `GaiaBH3.png`, https://www.cosmos.esa.int/web/gaia/dr4-binary-stars (section 2). I opened the image. Four panels: motion on the sky of the photocentre (CCD positions as dots, the single-star model as a red dashed line, the binary model as a blue line); the along-scan residuals of the single-star fit (about ±15 mas, in clumps by transit); the fitted astrometric orbit after parallax and proper motion are removed (about 10 to 15 mas across); the along-scan residuals of the binary fit (about ±0.3 mas).
Shows: how a star's positions on successive scans become a proper motion, a parallax and an orbit, and that adding the companion cuts the residuals by a factor of about 50. It is DPAC's own demonstration on a pre-release source.
Crop:  keep all four panels with their axis labels and the legend, or the bottom-left orbit with the bottom-right residuals; omit the surrounding page chrome. Credit line on the page: ESA/Gaia/DPAC, CC BY-SA 3.0 IGO, CU4/NSS Pasquale Panuzzo.

Asset: "Observation count on the sky for Gaia DR1/2/3/4", Figure 2 of https://www.cosmos.esa.int/web/gaia/dr4-time-series (files `nobs-size0.png`, 1140 × 500, and `nobs-size0.gif`). I opened the PNG. Four all-sky maps, one per release, on one colour bar from 0 to about 1,600 "observations per source".
Shows: how the scanning law and the longer baseline raise the number of looks per source from DR1 to DR4, and where the dense scan tracks lie. Caption credit: ESA/Gaia/DPAC, CC BY-SA 3.0 IGO, Mark Taylor and Tineke Roegiers.
Crop:  keep the four maps, labels and the colour bar with its "observations per source" title. The unit is not "transits" (Contradictions 6).

Asset: The scanning-law diagram at the top of https://www.cosmos.esa.int/web/gaia/scanning-law (`IN_scanning_law.jpg`, 6214 × 5336). I opened it. It labels the Sun, the spin axis at 45 degrees, the 63-day precession, the basic angle between line of sight 1 and 2, and consecutive great circles.
Shows: why a source is seen in bursts at a limited set of scan angles, which sets which direction of its wobble is measured on each visit.
Crop:  keep all labels. No source credit is on the page text, so the reuse terms are not established.

Asset: Figure 4.16 of the documentation, https://gea.esac.esa.int/archive/documentation/GDR4/Data_processing/chap_cu3ast/sec_cu3ast_epoch_data/ssec_cu3ast_epoch_astrom.html (`.../cu3/Figures/Ast/EpochData/LL-061-fig1new.png`, 1406 × 1053). I opened it. Axes a (east) and d (north), the scan-aligned axes w and z, and the angle θ between d and w.
Shows: what one epoch row measures, a single coordinate w along the scan direction at angle θ, not a (RA, Dec) pair. This is the geometry the mechanism diagram needs.
Crop:  keep all four axis labels and θ with its arc. Reuse terms for documentation figures are not established.

Asset: Infographic of DR4 time series, Figure 1 on https://www.cosmos.esa.int/web/gaia/dr4-time-series (`Timeseries DR4 Infographic`, credited Valentin Reichel with Tineke Roegiers and Jos de Bruijne). I did not open the full-size image.
Shows: the kinds of time series (position, G brightness, BP and RP, radial velocity, spectra) published in DR4.
Crop:  not decided; check the image before use.

Asset: The "tiger print" density plot of source transits against mission time (Figures 3 to 5 on the time-series page, credited J. Portell and J. Castañeda). Not opened at full size.
Shows: gaps and scan-law structure in the 66 months.
Crop:  not decided.

Asset: The HR 8799 inset in Figure 6 on https://www.cosmos.esa.int/web/gaia/dr4-exoplanets (`HR8799-orbits_new.png`) shows the Gaia DR4 orbital solution with a 127 microarcsecond amplitude. Not opened; the left panel is credited as made with Google Gemini, so do not reuse it.
Shows: a small-planet orbit as seen in Gaia data.
Crop:  right panel only, if used.

Asset: Figures A.9 to A.11 in https://arxiv.org/abs/2612.02820 ("a few orbit representations") and Figure 8 of https://arxiv.org/abs/2612.03167 (local plane coordinates for epoch astrometry and epoch images). Not rendered.
Shows: fitted orbits from the exoplanet pipeline; the LPC geometry in the published paper.
Crop:  not decided.

## Discarded

https://www.cosmos.esa.int/web/gaia/dr4-overview: returns 404; the working overview page is `data-release-4`.
https://www.aanda.org/component/toc/?task=topic&id=2502: 403 to a scripted request, and it only lists titles; the papers page's other links are a SharePoint folder, not opened.
https://gea.esac.esa.int/tap-server/tap/sync (archive count query): 429, the anonymous job queue was full.
Web search results pages: used to locate the arXiv listings, not cited.
