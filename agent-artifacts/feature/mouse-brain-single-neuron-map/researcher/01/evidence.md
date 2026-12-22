# Evidence: feature/mouse-brain-single-neuron-map (researcher 01)

The paper's own text supports the three funnel figures exactly as the scout read them. In the "Single-neuron reconstructions" section the consortium "imaged an estimated 200,000 neurons", "reconstructed approximately 25,000" and "manually proofed 10,000 of these from nearly 100 distinct brain regions". The two prelimbic injections also check out: 43% PL / 30% infralimbic, and 46% PL / 34% anterior cingulate. Three findings limit the angle. First, the paper does not break the funnel down by method at the imaged or proofread stage. It gives per-method counts for reconstructions only (Fig. 2a–h), so a funnel "by method" cannot come from the paper. A companion paper (Liu et al. 2024) shows that 15,441 of the 25,012 reconstructions were produced automatically, and the remaining 9,571 sit close to the 10,000 proofread figure. That match is an inference, and the paper never states it. Second, the "25,000 reconstructed" figure mixes kinds. Only 4,107 are brain-wide neurons with full axons. The other 20,905 are local tracings, many of them dendrites only. Third, the paper does not argue that the single neuron has replaced the injection. It says injections "remain the primary method" for mesoscale mapping. It also says single neurons have their own limits: they are stochastic and give only "potential" connectivity. Its stated move is to put both data types in one coordinate space and drop region-to-region matrices. The angle holds if the writer frames it as "from the region matrix to the coordinate frame, with the single neuron as the new resolution", and does not claim the injection was displaced. Thin spots: the injection-spill numbers cover only two injections and appear only in the text, with no figure or table behind them. The 200,000 figure is labelled an estimate, with no method given. The paper never calls proofreading "the bottleneck". The companion Perspective (paywalled; abstract only) says "more than 100,000 complete single-neuron reconstructions", which contradicts the flagship's 25,000. Fig. 1b's caption gives about 10^5 reconstructions.

## Sources

```text
URL:         https://www.nature.com/articles/s41586-026-11381-y
Kind:        primary. Authored by the BICCN anatomy and morphology working group (Mitra, Tecuatl,
             Manubens-Gil … Dong, Peng, Ascoli; 65 authors); it owns every consortium count below.
             Nature 660, 785–799 (2026); published 16 December 2026; open access, CC BY 4.0.
Establishes: funnel counts, per-method reconstruction counts, injection-landing percentages,
             CCFv3 mapping share, region counts, the pipeline components, the paper's own
             argument about connectivity matrices vs a coordinate-system-centred approach.
Paraphrase:  The flagship summarizes the working group's whole-brain mouse work as a gateway
             to open data ("No new life sciences studies were performed for this manuscript",
             Methods). The primary advance is an order-of-magnitude increase in brain-wide
             single-neuron reconstructions, "from thousands to tens of thousands", which lets
             tracer-injection projection patterns be decomposed into single-axon
             morphologies (Main, para 4).
             Funnel ("Single-neuron reconstructions", para 1): imaged an estimated 200,000
             neurons across several hundred mouse brains; reconstructed approximately 25,000 in
             SWC format; manually proofed 10,000 of these from nearly 100 distinct brain regions.
             Composition (same section, para 2): 4,107 quality-controlled brain-wide projection
             neurons with full dendritic and axonal arbours; 20,905 local tracings (complete
             interneurons, dendrite-only cases, and axon-collateral-only cases). "Over 90%" of
             both were mapped to Allen CCFv3. Reconstructions concentrate in the telencephalon
             (cortex, thalamic nuclei, amygdala, striatum).
             Injection spill ("Mesoscale projections", paras 3–4): Fig. 1 shows two PL-targeted
             injections, one cell-type-non-specific and one in a plexin-D1 transgenic mouse.
             Both were "not precisely co-localized and did not strictly follow the atlas
             boundaries". Atlas-mapped quantification: non-specific injection 43% PL, 30%
             infralimbic area (ILA); plexin-D1 injection 46% PL, 34% anterior cingulate area,
             each "with smaller percentages in the neighbouring regions". "This spread is not
             uncommon for tracer injections and shows the limitation of using atlas-defined
             regional connectivity matrices to interpret tracer-injection data." Atlas regions
             also "suffer from the false concreteness of sharp boundaries".
             Counterweight (same section, para 5): single-neuron reconstruction "has its own
             limitations. Individual morphologies are stochastic"; the proposed fix is "a
             coordinate-system-centred approach. Mapping individual tracer injections and
             single-neuron reconstructions into a common coordinate space … without resorting
             to connectivity matrices."
             Injections "remain the primary method for brain-wide mapping of mesoscale
             connectivity in larger vertebrates" (Mesoscale projections, para 1).
             Reconstructed neurons "do not directly provide information about brain
             connectivity, but allow inferring potential connectivity based on axonal–dendritic
             overlaps" (Advances section, para 8).
             Pipeline ("Single-neuron reconstruction platforms"; Fig. 3; Methods "Neuron
             tracing", "Cloud-based platforms"): deep-learning soma detection; automated and
             interactive tracing; proofreading on desktop, web (HortaCloud, nTracer2), mobile and
             VR clients joined by the CAR cloud platform, where "AI-assisted algorithms were
             implemented to automatically detect and flag potential reconstruction errors for
             interactive correction"; registration to CCFv3 (fMOST via mBrainAligner or
             DeepMAPI); SWC standardization (xyz2swc); portals (NeuroXiv, MouseLight browser,
             NeuroMorpho.Org, Brain Architecture).
             Bottleneck evidence: public volumes "contain many neurites suitable for
             skeletonization that have not yet been reconstructed … potential to increase the
             number of reconstructions by another order of magnitude"; "The difficult and
             resource-intensive work of data collection has been accomplished" (Platforms
             section, para 2). Conclusions: "approximately 10^5" single neurons remain to be
             reconstructed from released data, with "around 10^3 tracer-injected brains";
             tool development "has focused on automating or accelerating … atlas mapping and
             neuron skeletonization, previously dependent on painstaking manual work".
             BIL hosts "approximately 800,000 neuronal morphology reconstructions at different
             proofreading stages" and about 1,200 BICCN datasets (New resources, para 2).
             Registration survey: of 17 BICCN studies, 77% required image registration and 46%
             required new tools (Mapping section; Extended Data Fig. 2c).
             Single-neuron findings beyond matrices (Advances section): 93 MouseLight
             presubiculum neurons fall into five projection classes, rejecting the null that
             projections vary randomly within regional constraints (Fig. 6c). A single-neuron
             connectivity study found inferred circuits "correlated better with gene
             co-expression when analysing single-neuron data instead of tracer-injection-
             labelled populations" (Single-neuron reconstructions, para 4). Neurons with similar
             morphology in the same region and layer can have distinct projection patterns (same
             para).
Locators:    Main paras 1–4; Fig. 1 caption; Fig. 2 caption; Fig. 3 caption; sections
             "Mesoscale projections" (paras 1–6), "Single-neuron reconstructions" (paras 1–2,
             4, 10), "Single-neuron reconstruction platforms" (paras 1–2), "Mapping whole-brain
             datasets into a common space" (para 3), "Advances in mouse whole-brain circuit
             architecture" (presubiculum and potential-connectivity paras), "New resources"
             (BIL para), Conclusions paras 1–2, Methods, Data availability, Rights and
             permissions.
Quote:       "manually proofed 10,000 of these from nearly 100 distinct brain regions" (the
             verb is the paper's; the NIH release says "manually reviewed by human hands").
```

```text
URL:         https://www.nature.com/articles/s41586-026-11381-y#MOESM4
             (file: https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-026-11381-y/MediaObjects/41586_2026_11381_MOESM4_ESM.xlsx)
Kind:        primary. Supplementary Table 3 of the flagship, consortium-authored metadata.
Establishes: which reconstructions are individually listed, by lab and technique; soma
             coordinates in CCFv3; a QC column.
Paraphrase:  Three tabs. Full_neurons: 2,828 fMOST neurons (SEU-Allen Joint Center/Peng
             1,876; Huazhong University of Science and Technology/Luo 662; Allen Institute/
             Sorensen 290), all with CCFv3 soma coordinates; QC column "pass" for 467 of the
             662 HUST neurons, "incomplete" for 4, blank elsewhere. Allen_refined_full_neurons:
             52 fMOST neurons. 290 + 52 = 342 = Fig. 2b. Local_tracings: 5,464 (MORF/UCLA Yang
             lab 3,833; Patch-seq/Allen 691; light-sheet/CSHL Osten 456; MORF/UCLA Dong 417;
             Brainbow/Michigan Cai 67). Patch-seq QC column splits 389 "Manual Neuron
             Morphology" and 302 "Automated Neuron Morphology". Local tabs other than Patch-seq
             carry no CCF soma coordinates. Total listed: 8,344. Not listed: MouseLight's 1,227
             (Fig. 2d) and the 15,441 automated local reconstructions in Fig. 2g.
Locators:    Tabs Full_neurons, Allen_refined_full_neurons, Local_tracings; columns
             Technique, Organization, QC, Soma_X/Y/Z(CCFv3).
```

```text
URL:         https://www.nature.com/articles/s41586-026-11381-y#MOESM3
             (file: …/41586_2026_11381_MOESM3_ESM.xlsx)
Kind:        primary. Supplementary Table 2, consortium injection metadata.
Establishes: the injection list has one target label per injection and no landing percentages.
Paraphrase:  Tab Dong: 1,341 injection rows across 386 brains (retrograde 705 + 28,
             Cre-dependent retrograde 291, anterograde 163, Cre-dependent anterograde 154);
             69 rows have region "failed". Tab Huang: 246 STPT cell-type-specific cases,
             including four PL-targeted plexin-D1/Fezf2 cases. No per-region landing fractions
             anywhere.
Locators:    Tabs Dong, Huang; column "Anatomical Region".
```

```text
URL:         https://www.nature.com/articles/s41586-026-11381-y/tables/1
Kind:        primary. Extended Data Table 1 of the flagship.
Establishes: the package structure (26 papers in five resource categories).
Paraphrase:  Groups the package papers into brain-wide connectivity, multi-scale
             integration, single-neuron morphology and connectivity, common coordinate
             framework, and technology development. No counts.
Locators:    Table image, all rows.
```

```text
URL:         https://www.nature.com/articles/s41586-026-11366-x
Kind:        primary for what the consortium leads claim. Perspective by Mitra, Dong, Peng,
             Ascoli; Nature 660, 659–667 (2026). Subscription only; I read the abstract and
             figure titles, not the body.
Establishes: a conflicting reconstruction count from the same leadership.
Paraphrase:  The abstract credits the consortium with "more than 100,000 complete single-neuron
             reconstructions". Figure titles: Fig. 1 "Space–time landscape of brain circuit
             mapping"; Fig. 2 "Multiscale circuit refinement of anterior thalamic nuclei". The
             flagship says the Perspective quantifies the information carried by the five
             presubiculum classes "using an information-theoretic measure" (flagship,
             presubiculum para).
Locators:    Abstract.
Quote:       "more than 100,000 complete single-neuron reconstructions"
```

```text
URL:         https://braincircuits.info/ (data page https://braincircuits.info/pages/data)
Kind:        primary. Consortium data portal named in the flagship's Data availability.
Establishes: where the data lives; the data licence.
Paraphrase:  Hub linking single-neuron reconstructions, tracer injections, cell-density data
             and BIL datasets, mirroring the Supplementary Tables as Google Sheets. It labels
             them S2, S4, S5, S6, which differs from Nature's numbering (Nature ST3 =
             reconstructions). States "All datasets are available under CC BY-SA 4.0 license."
Locators:    Home; /pages/data "Access".
```

```text
URL:         https://doi.org/10.5281/zenodo.23669551 (resolves to https://zenodo.org/records/25204330)
Kind:        primary. Consortium code/data deposit.
Establishes: the code release behind the flagship.
Paraphrase:  "ppmitra/BICCN-Anatomy-Paper-Package: BICCN Anatomy and Morphology Papers Data and
             Code", version Flagship_Dec26, published 14 December 2026, software, CC BY 4.0,
             one 12.4 MB zip mirrored from GitHub ppmitra/BICCN-Anatomy-Paper-Package. The
             commission's DOI is the concept DOI. The current version DOI is
             10.5281/zenodo.25204330.
Locators:    Record page header, Files, Rights.
```

```text
URL:         https://www.nature.com/articles/s41467-024-54745-6
Kind:        primary. Liu, Y. et al., "Neuronal diversity and stereotypy at multiple scales
             through whole brain morphometry", Nat. Commun. 15, 10269 (2024). Flagship ref. 16,
             SEU-Allen authors; owns the 15,441 and 1,876 figures. CC BY 4.0.
Establishes: how the largest block of the 25,000 was produced; a likely basis for "200,000
             imaged".
Paraphrase:  Registered 204 brains to CCF; annotated 182,497 neuronal somata from 122 fMOST
             brains (45,664 manually in Vaa3D-TeraFly, 136,833 semi-automatically in CAR).
             SEU-D15K "contains 15,441 automatically reconstructed 3D dendritic morphologies".
             These were cross-validated against the dendrites of 1,876 manually curated full
             neurons by comparing feature distributions, not by proofreading each one.
             Detected 2.63 million axonal varicosities; benchmark on 1,450 manually annotated
             varicosities reports 99% precision.
Locators:    Abstract; Results (soma annotation; SEU-D15K); Methods (soma protocol,
             varicosity benchmark).
```

```text
URL:         https://www.nature.com/articles/s41592-024-02401-8
Kind:        primary. Zhang, L. et al., "Collaborative augmented reconstruction of 3D neuron
             morphology in mouse and human brains", Nat. Methods 21, 1936–1946 (2024).
             Flagship ref. 31; the CAR platform's authors. CC BY 4.0.
Establishes: why human proofreading matters for whole-brain neurons; what the ML does in
             the loop.
Paraphrase:  "The current convention for obtaining accurate neuronal reconstructions on a large
             scale primarily relies on manual labor-dominant methods." On 20 mouse projection
             neurons (projection lengths about 1.90 to 11.19 cm; about 300 to 1,300
             bifurcations), collaborative reconstruction gave 84.8 cm total neurite length.
             Comparing with non-collaborative versions by the same annotators, edits totalled
             37.3 cm: "nearly 44% of the structures of these projection neurons underwent
             cross-editing". The non-collaborative versions had "numerous instances of
             erroneously connected or missing neurites". Accuracy exceeded 90% for all test
             neurons, "validated by additional expert gatekeepers". Two CNN classifiers, a
             branching point verifier (BPV) and a terminal point verifier (TPV), run on the
             server and push suspected errors to human annotators. Average accuracy over the
             reconstruction stages was over 90% (TPV) and 85% (BPV).
Locators:    Main para 2; "Reconstruction of complete mouse neurons" (Fig. 2 text);
             "Branch and terminal classifiers" (Fig. 3).
Note:        The "7% to 18% less time" and "error from above 15% to 7%" figures in this paper
             are from its human-neuron experiments (Fig. 4). The commission bars human-brain
             claims, so they are not for use.
```

```text
URL:         https://www.nature.com/articles/s41592-025-02784-2
Kind:        primary. Xiong, F., Liu, L. & Peng, H., Nat. Methods 22, 2670–2683 (2025).
             Flagship ref. 25. CC BY-NC-ND 4.0.
Establishes: the "single-neuron beats mesoscale" comparison, and how its network was built.
Paraphrase:  Built an arbor-net by "probabilistically pairing dendritic and axonal arbors of
             20,247 neurons" and a bouton-net from 2.57 million putative boutons on 1,877 full
             neurons. "Single-neuron connections correlated more strongly with gene coexpression
             than the full-brain mesoscale connectome". The comparison was against the
             population-based Allen mesoscale connectome. Networks show nonrandom subnetwork
             motifs. The method is probabilistic spatial pairing. The abstract does not
             describe training a machine-learning model.
Locators:    Abstract; Results on Fig. 5 (gene coexpression).
```

```text
URL:         https://www.nature.com/articles/s41467-024-45741-x
Kind:        primary. Wheeler, D. W. et al., "Unsupervised classification of brain-wide axons
             reveals the presubiculum neuronal projection blueprint", Nat. Commun. 15, 1555
             (2024). Flagship ref. 71. CC BY 4.0.
Establishes: the clearest concrete case of single-neuron data resolving what a region-level
             projection cannot.
Paraphrase:  Clustering of the 93 MouseLight presubicular neurons gives five classes with
             distinct divergence, convergence and specificity. All hypothalamic targets are
             reached by one class only. Cornu Ammonis receives input from a single class. Class
             abundances are highly non-uniform and somata are topographically segregated. The
             flagship's class labels encode sizes: A38, B27, C3, D19, E6 (sum 93; flagship
             Fig. 6c).
Locators:    Abstract; Results "Classification of projection neuron types in the presubiculum"
             (Fig. 4); Fig. 8 summary diagram.
```

```text
URL:         https://www.nature.com/articles/s41586-025-08790-w
Kind:        primary. MICrONS Consortium, "Functional connectomics spanning multiple areas of
             mouse visual cortex", Nature (2025). Only for the commission's allowed one-sentence
             EM contrast.
Establishes: scale of the EM alternative.
Paraphrase:  Calcium imaging of about 75,000 neurons, co-registered with an electron
             microscopy reconstruction of more than 200,000 cells and 0.5 billion synapses in
             visual cortex. Proofreading of a subset gave complete dendrites and local and
             inter-areal axons.
Locators:    Abstract.
```

```text
URL:         https://www.nih.gov/news-events/news-releases/expansive-blueprint-neuronal-circuitry-reveals-hidden-rules-brain-architecture
Kind:        secondary. NIH funder press release (the funder has a stake but did not author the
             paper); context only, no figures taken from it.
Establishes: what the coverage headline count is; one mischaracterization.
Paraphrase:  "More than 25,000 digitally traced … neurons. Of these, 10,000 reconstructions from
             nearly 100 different brain regions have been manually reviewed by human hands." It
             also says researchers "used these reconstructions to train a machine learning
             model to accurately predict the location of untraced neuronal connections". The
             cited study (Xiong et al.) describes probabilistic arbor pairing, not a trained
             predictor.
Locators:    Paras 5–6.
```

```text
URL:         https://www.eurekalert.org/news-releases/1156127
Kind:        secondary. Cold Spring Harbor Laboratory release quoting the first author.
Establishes: the first author's own framing, usable as attributed quotation.
Paraphrase:  Mitra: "We're moving beyond simple regional connectivity matrices to more complex
             data structures that capture neurons' many different branching patterns." Says the
             open data lets "anyone … reconstruct roughly 100,000 neurons without conducting new
             experiments". Says reconstruction covered "more than 25,000 individual neurons
             spanning both local regions and entire brains".
Locators:    Paras 4–6.
Quote:       "We're moving beyond simple regional connectivity matrices to more complex data
             structures that capture neurons' many different branching patterns."
```

```text
URL:         https://www.eurekalert.org/news-releases/1156088
Kind:        secondary. Allen Institute release.
Establishes: package size as stated by an institution; the "around 25,000" headline.
Paraphrase:  Headline "reconstructs around 25,000 neurons"; describes "a package of 26
             publications in the Nature journals" (matches Extended Data Table 1's 26 papers).
Locators:    Headline; para 1.
```

```text
URL:         https://www.sovereignmagazine.com/article/biccn-mouse-brain-wiring-map-open-data
Kind:        secondary. Independent news report.
Establishes: that at least one outlet already reports the funnel and the injection spill, which
             weakens the commission's "coverage reports only the headline count"; one error;
             the BIL outage.
Paraphrase:  Reports 200,000 imaged, "reconstructed about 25,000 of them in full and checked
             10,000 of those by hand". "In full" is wrong: only 4,107 are full brain-wide
             reconstructions. Notes tracer spill and "false concreteness". Notes the BIL site
             says most systems are unavailable during a data-center move.
Locators:    Paras 3, 9, 12.
```

```text
URL:         https://www.brainimagelibrary.org/
Kind:        primary for its own status. Brain Image Library, the designated BICCN repository.
Establishes: current access caveat on the open-data claim.
Paraphrase:  Banner (checked 22 Dec 2026): "Most BIL systems are currently unavailable"
             (migration to a new PSC data center), and "This repository is under review for
             potential modification in compliance with Administration directives." The direct
             download server still served a dataset directory listing from Supplementary
             Table 2 (…/84aa97d12a6c17ba/170506_KM_PlexLSLflpS1ABC1female_processed/) on the
             same day. A NeuroXiv SWC download link from Supplementary Table 3 also returned
             the file.
Locators:    Home page banner.
```

## Contradictions

- **Angle vs paper, on "moved from the injection".** The commission says the map's unit "has moved from the tracer injection … to the single reconstructed neuron". The paper says injections "remain the primary method" for mesoscale mapping. It says single-neuron reconstruction "has its own limitations" (stochastic morphologies) and that mesoscale projections help constrain single-neuron stochasticity ("Single-neuron reconstructions", final para). Its stated proposal is a coordinate-system-centred approach that puts both data types in one space "without resorting to connectivity matrices". What it moves away from is the region-to-region matrix, not the injection.
- **Single neurons do not give connectivity directly.** The paper says reconstructed neurons "do not directly provide information about brain connectivity", only potential connectivity from axon–dendrite overlap. The writer must not say single-neuron data shows which neurons connect.
- **Reconstruction count, within the consortium.** Flagship text: about 25,000 (4,107 + 20,905 = 25,012). Flagship Fig. 1b caption: single-neuron reconstructions "approximately 10^5". Perspective abstract: "more than 100,000 complete single-neuron reconstructions". Flagship Conclusions: about 10^5 "remains to be reconstructed". BIL (flagship New resources): about 800,000 reconstructions "at different proofreading stages". The 10^5 figures appear to mix done and possible reconstructions, but no document says so. For "reconstructed", use the flagship text's 25,000.
- **"Reconstructed" vs "in full".** About 25,000 reconstructed, but only 4,107 are full brain-wide arbors. Fig. 2's right-hand brackets label panels g–h "Dendrites". Coverage that says "25,000 in full" (Sovereign) is wrong.
- **CCFv3 mapping share.** Text: "over 90%" of local and whole-brain reconstructions mapped to CCFv3. Fig. 2i–l maps 3,877 projection and 17,827 local cells: 21,704 of 25,012 (86.8%), 94.4% of projection and 85.3% of local. The figure may show a subset. The text claim holds only for projection neurons on these counts. Supplementary Table 3 gives CCF soma coordinates for Patch-seq and fMOST rows but not for the MORF, light-sheet or Brainbow local rows.
- **Injection count.** The text says "thousands of tracer injections", and the Fig. 1b caption gives about 10^4. Supplementary Table 2 lists 1,587 injection rows (1,341 + 246), 69 marked failed. The "thousands" likely include injections outside Supplementary Table 2. The paper does not reconcile these.
- **Machine learning in the press release.** NIH says the reconstructions trained "a machine learning model to accurately predict the location of untraced neuronal connections". The cited study (Xiong et al. 2025) builds networks by probabilistic spatial pairing of arbors. Use the paper's description.
- **Commission's "Why now" premise.** At least one outlet (Sovereign) already reports the 200,000/25,000/10,000 funnel and the injection spread. The NIH, CSHL and Allen releases report only the 25,000 and 10,000.
- **Licence of data vs paper.** Paper: CC BY 4.0. Portal: datasets "CC BY-SA 4.0". Zenodo code: CC BY 4.0.
- **1,876 vs 1,877 full SEU neurons.** Liu 2024 and Fig. 2a say 1,876. Xiong 2025 and flagship Fig. 6h say 1,877. Immaterial unless quoted.

## Numbers

```text
Figure: an estimated 200,000 neurons imaged with their arborizations
Owner:  flagship, "Single-neuron reconstructions" para 1
Scope:  "across several hundred mouse brain samples"; consortium-wide, cumulative; method of
        estimate not stated

Figure: approximately 25,000 neurons reconstructed (SWC); itemized 25,012 = 4,107 + 20,905
Owner:  flagship, same section paras 1–2; Fig. 2 caption
Scope:  consortium cumulative; 4,107 brain-wide projection neurons + 20,905 local tracings

Figure: 10,000 manually proofed, from nearly 100 distinct brain regions
Owner:  flagship, same section para 1
Scope:  subset of the ~25,000; no per-method breakdown given

Figure: funnel ratios, derived: 25,000/200,000 = 12.5%; 10,000/25,000 = 40%; 10,000/200,000 = 5%
Owner:  derived from the flagship's three figures (state as approximate; inputs are rounded)

Figure: projection reconstructions by method: fMOST transgenic sparse 1,876 (Fig. 2a);
        fMOST transgenic sparse, Patch-seq-classified 342 (2b); fMOST local injections 662 (2c);
        MouseLight two-photon block-face, local injections 1,227 (2d). Sum 4,107
Owner:  flagship Fig. 2 caption and panel labels
Scope:  brain-wide projection neurons, full dendrites and axons

Figure: local reconstructions by method: Thy1 / confocal Airy beam oblique light-sheet 456 (2e);
        ETV-MORF confocal 417 (2f); sparse dendritic labelling 19,965 (2g) = confocal MORF 3,833
        + confocal Patch-seq 691 + transgenic across fMOST/STPT/LSFM 15,441; Brainbow expansion
        microscopy 67 (2h). Sum 20,905
Owner:  flagship Fig. 2 caption and panel labels

Figure: 15,441 of the 19,965 in Fig. 2g are "automatically reconstructed" dendritic morphologies
Owner:  Liu et al. 2024, Results (SEU-D15K)
Scope:  validated as a population against 1,876 manually curated neurons

Figure: 25,012 − 15,441 = 9,571 non-SEU-D15K reconstructions (inference: close to "10,000
        proofed"; the paper does not state this decomposition, and 302 of the 691 Patch-seq
        cells are labelled "Automated" in Supp. Table 3)
Owner:  derived

Figure: 182,497 neuronal somata annotated (45,664 manual + 136,833 semi-automatic via CAR)
Owner:  Liu et al. 2024, abstract and Methods
Scope:  122 fMOST brains; a plausible but unconfirmed basis for the flagship's "200,000 imaged"

Figure: injection 1 (cell-type-non-specific, PL target): 43% PL, 30% ILA, ~27% other neighbours
        (remainder derived, not itemized)
Owner:  flagship, "Mesoscale projections" para 4
Scope:  one brain, atlas-mapped injection volume; Brain Architecture Project dataset

Figure: injection 2 (plexin-D1 transgenic, PL target): 46% PL, 34% anterior cingulate area,
        ~20% other neighbours (remainder derived)
Owner:  flagship, same para
Scope:  one brain; BICCN STPT dataset (Methods)

Figure: reconstructed somata by region, projection (Fig. 2j): CP 249, VPM 291, VPL 102, MOs 342,
        MOp 119, VISp 772; local (Fig. 2l): CP 547, VPM 220, VPL 123, MOs 57, MOp 134, VISp 0
Owner:  flagship Fig. 2j,l legends (adapted from Liu et al. 2024, CC BY 4.0)
Scope:  six highlighted regions only, out of 3,877 projection and 17,827 local cells mapped

Figure: 3,877 projection and 17,827 local reconstructed cells mapped to CCFv3 in Fig. 2i–l
Owner:  flagship Fig. 2 caption

Figure: ~10^5 single neurons remain reconstructable from released data; ~10^3 tracer-injected
        brains remain to be analysed
Owner:  flagship Conclusions para 1

Figure: ~800,000 reconstructions at BIL "at different proofreading stages"; ~1,200 BICCN
        datasets; >14,000 public datasets across 14 species
Owner:  flagship "New resources" para 2

Figure: 44% of the structure of 20 projection neurons cross-edited under collaborative
        proofreading (37.3 cm of 84.8 cm)
Owner:  Zhang et al. 2024 (CAR), Fig. 2 text
Scope:  20 test neurons, mouse

Figure: presubiculum classes A 38, B 27, C 3, D 19, E 6 (n = 93 MouseLight neurons)
Owner:  Wheeler et al. 2024; flagship Fig. 6c

Figure: 77% of 17 surveyed BICCN studies needed image registration; 46% built new tools
Owner:  flagship "Mapping" section para 3; Extended Data Fig. 2c

Figure: Supplementary Table 2: 1,341 injection rows over 386 brains (Dong) + 246 STPT cases (Huang)
Owner:  flagship Supplementary Table 2

Figure: Supplementary Table 3: 2,828 + 52 full neurons, 5,464 local tracings (8,344 listed)
Owner:  flagship Supplementary Table 3
```

## Limits

- No per-method funnel. The paper gives imaged and proofread counts only as consortium totals. Per-method counts exist for reconstructions alone (Fig. 2a–h). A three-stage chart by method cannot come from the paper.
- The source of the 200,000 "estimated" imaged neurons is not stated. Liu et al.'s 182,497 annotated somata is a likely contributor, but this is unconfirmed.
- Which 10,000 were proofread is not stated. The 9,571 non-automated subtraction is my inference and should be presented that way if used.
- Injection spill rests on two injections, given in the text only. No figure panel or table quantifies landing fractions, and no consortium-wide spill statistic exists. The neighbour remainder (27%, 20%) is not broken down. "Not uncommon" is the paper's only general claim.
- The paper never calls proofreading "the bottleneck". It supports "tracing, not imaging, is the open work" (data collection "accomplished"; ~10^5 neurons left to reconstruct; tools aimed at automating skeletonization). The proofreading-as-label-bottleneck framing rests on CAR's 44% cross-edit result and Liu's automated-vs-curated validation, not on a flagship statement.
- Coverage by brain region exists only as six highlighted regions (Fig. 2j,l) and the "nearly 100 regions" total. Per-region counts for all regions would need computing from Supplementary Table 3. That table covers only 8,344 of the 25,012, and most local rows have free-text region labels without CCF coordinates.
- The Perspective body was not read (paywalled). Its 100,000 claim stands unreconciled.
- The flagship gives no time or cost per reconstructed or proofread neuron. CAR reports accuracy, not hours per whole-brain neuron.

## Source assets

```text
Asset: Flagship Fig. 1b (3D render: red non-specific PL injection fragments, green plexin-D1
       fragments, three whole reconstructed PL neurons from MouseLight/fMOST, Allen CCFv3 atlas
       outlines, MRI/CT stereotactic grid from BAP-RAF)
       https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41586-026-11381-y/MediaObjects/41586_2026_11381_Fig1_HTML.png
Shows: the paper's own picture of the argument: injection-labelled populations and single
       neurons from different labs in one coordinate frame
Crop:  panel b only; keep the PL injection-site inset and the two whole-neuron insets with their
       labels. Omit panel a, which is "reproduced with permission from T. Mitra" and outside the
       CC BY licence. Reusable under CC BY 4.0 with credit.
```

```text
Asset: Flagship Fig. 2a–h (imaging plus SWC reconstruction per method, each panel labelled with
       its n)
Shows: the per-method reconstruction counts and what each method's output looks like
       (whole-brain projection neuron vs dendrite-only local tracing)
Crop:  keep the per-panel "n reconstructions" labels and the side brackets "Dendrites + axons"
       / "Dendrites". Panel g is "reproduced from ref. 17, Springer Nature Limited" and is
       outside the CC BY licence, so omit it from a capture. a–f and h are under the article's
       CC BY 4.0. For a chart, use the numbers in Numbers rather than capturing.
```

```text
Asset: Flagship Fig. 2i–l (dorsal-view soma density and six-region distribution for projection
       and local reconstructions)
Shows: telencephalic concentration of coverage; projection vs local imbalance by region
       (VISp 772 projection vs 0 local)
Crop:  keep legends with n values and the density colour bars. "Adapted from ref. 16 under a
       CC BY 4.0 licence": reusable with credit to Liu et al. 2024 and the flagship.
```

```text
Asset: Flagship Fig. 3 (tool catalogue in four rows: cell-body annotation, morphology tracing,
       analyses, portals)
Shows: the pipeline components, from ML soma detection (3a) through mobile/VR/cloud proofreading
       (3b–e) and automated tracing (3f–g) to portals (3k–m)
Crop:  a catalogue, not a flow diagram. The pipeline is better drawn as inline SVG from the text.
       If captured, panels a, b, e–k, m are under the article licence; c and d are CC BY 4.0
       from refs 14, 31 (credit). Omit l (logos under mixed licences including CC BY-NC and
       permission-only).
```

```text
Asset: Flagship Fig. 6c (presubiculum classes A38, B27, C3, D19, E6 with divergent and
       convergent targets)
Shows: what single-neuron data adds over a region-level projection: one region, five distinct
       output programmes
Crop:  keep class labels and target parcels. No credit line excludes it, so it falls under the
       article's CC BY 4.0. (Fig. 6a, b, d, f, h are CC BY via their source papers.)
```

```text
Asset: CAR (Zhang et al. 2024) Fig. 2b, collaborative vs non-collaborative contrast map
Shows: how much of a whole-brain neuron gets changed in proofreading (44% cross-edited)
Crop:  keep the contrast colouring and scale. CC BY 4.0 with credit.
```

```text
Asset: Wheeler et al. 2024 Fig. 8 summary diagram of presubicular class connectivity
Shows: same content as flagship Fig. 6c from the owning paper. CC BY 4.0.
Crop:  whole diagram.
```

```text
Asset: Liu et al. 2024 Fig. 1 (multiscale morphometry overview, including the 182,497-soma map)
Shows: soma detection at the top of the funnel
Crop:  the soma-distribution subpanel with its count label. CC BY 4.0.
```

- Xiong et al. 2025 figures: CC BY-NC-ND 4.0. Do not capture or adapt.
- Perspective figures: Springer Nature exclusive rights. Do not capture.
- Injection-landing stacked bar: no source figure. Chart it from the two text percentages with an "other neighbours (not itemized)" segment.

## Discarded

```text
https://www.eurekalert.org/news-releases/1155877: verbatim repost of the NIH release; adds nothing
https://neurosciencenews.com/25000-neuron-brain-map-32491/: rewrite of the CSHL release, no independent reporting
https://zenodo.org/api/records/23669551: API returned 403; used the DOI-resolved record page instead
https://braincircuits.info/papers (and /data-links, /tools, /use-cases): 404; the live paths are under /pages/
```
