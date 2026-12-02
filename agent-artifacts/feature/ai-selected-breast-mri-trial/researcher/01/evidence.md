# Evidence record: ScreenTrustMRI (researcher/01)

The commission's angle holds, and the authors' own abstract states it. The Lancet abstract says "AI was used only to identify women eligible for randomisation", the interpretation is limited to "women identified as high risk by AI", and the 2024 Nature Medicine paper says its AI-versus-density comparison can be made "only with results using traditional density in other studies, not within this study." The primary result (4.8 vs 26.1 per 1,000, difference -21.3, 95% CI -34.9 to -7.7) is confirmed verbatim from the PubMed abstract. The funnel is supported through the abstract (59,810 screened, 4,555 flagged, 4,103 invited, 1,315 agreed, 663 and 652 randomised, 559 scanned), but the full text, the Lancet flow diagram and the outcome table are not openly available. Absent from anything I could open: event counts and per-arm denominators for the primary outcome, the per-protocol result, the MRI-arm cancer stage and size at the final analysis, false-positive and biopsy counts for the final analysis, and the authors' limitations section. Those exist only for the 2024 interim report (559 scanned women). Two figures in the funnel conflict between the 2024 and 2026 papers (see Contradictions). Nothing found breaks the angle. One thing sharpens it: the primary outcome excludes cancers found at the baseline MRI itself, so the arms are not counted the same way (see Numbers).

## Sources

### 1. Lancet abstract, PubMed record (the article's own abstract and declarations)

```text
URL:         https://pubmed.ncbi.nlm.nih.gov/43112877/  (DOI 10.1016/S0140-6736(26)01728-9)
Kind:        primary. The abstract and the declarations of interest are written by the authors.
Establishes: The trial's design, funnel counts, primary result and the authors' interpretation, firsthand.
Paraphrase:  Pragmatic randomised trial at Karolinska University Hospital. Women aged 40-74 with negative screening mammograms
             in the national programme were scored by AISmartDensity. Women with a high score were invited and randomised 1:1 to
             supplemental MRI or no MRI. The randomisation sequence was generated in Microsoft Excel by a study administrator,
             with no stratification or blocking. Outcomes were taken from linkage to the Swedish National Breast Cancer
             Registry. The trial is complete. Published online 30 Nov 2026, ahead of print. Received 24 Apr 2026, accepted
             21 Aug 2026.
Locators:    Abstract, Methods and Findings paragraphs; Declaration of interests (CoiStatement). I read the record through
             the NCBI E-utilities XML for PMID 43112877 and the text below is checked against it. The full text is behind a
             subscription (see Limits).
Quote:       "AI was used only to identify women eligible for randomisation, not to localise image findings." (Methods)
Quote:       "The primary analysis was by modified intention to treat, including all randomly assigned women not diagnosed with
             breast cancer at the baseline examination, regardless of whether those assigned to MRI underwent it." (Methods)
Quote:       "We screened 59 810 women between April 1, 2021, and April 7, 2023; 4555 (7.6%) were deemed high risk and
             55 255 (92.4%) low risk. After exclusion of women recalled for further assessment at screening, 4103 women
             (6.9% of those screened) remained eligible and were invited to participate. Among women in the high-risk group,
             1315 agreed to participate; 663 were assigned to supplemental MRI, of whom 559 (84%) underwent MRI, and 652
             were assigned to no MRI." (Findings)
Quote:       "...early detection failure occurred in 4.8 (95% CI 1.0 to 13.9) per 1000 women in the supplemental MRI group
             and 26.1 (15.3 to 41.4) per 1000 women in the no-MRI group, yielding an absolute risk difference of -21.3
             (-34.9 to -7.7; p=0.0021) per 1000 women." (Findings)
Quote:       "Among women identified as high risk by AI, supplemental MRI resulted in a reduction in early detection failure
             compared with mammography alone. These findings support consideration of AI-guided selection for supplemental
             MRI in population-based breast screening programmes, enabling MRI resources to be targeted towards women most
             likely to benefit." (Interpretation)
```

People as the record prints them. Authors, in order: Mattie Salim (Dept of Oncology and Pathology and Dept of Medical Epidemiology and Biostatistics, Karolinska Institutet; Dept of Radiology, Karolinska University Hospital; Dept of Radiology, Sodersjukhuset; corresponding author), Alessio Crippa (Dept of Medical Epidemiology and Biostatistics, Karolinska Institutet), Hossein Azizpour (Division of Computational Science and Technology, Royal Institute of Technology [KTH]), Martin Eklund (Medical Epidemiology and Biostatistics, Karolinska Institutet), Kevin Smith (Division of Computational Science and Technology, KTH), Fredrik Strand (Dept of Oncology and Pathology, Karolinska Institutet; Dept of Radiology, Karolinska University Hospital; last-listed author; principal investigator on the registry record). PubMed does not label anyone "senior author". Funding: Swedish Cancer Society, Swedish Breast Cancer Society, Region Stockholm, MedTechLabs.

Declarations as printed (Lancet CoiStatement):
- Kevin Smith: "stock in ClearScanAI".
- Fredrik Strand: "consulting fees from Voio"; "appointment to an advisory board for the EDITH Trial, UK, with no active participation to date"; "leadership roles as a board member of the Swedish Society of Breast Imaging and ClearScanAI"; "minority shareholdings in Voio and ClearScanAI".
- Alessio Crippa: "declares no competing interests."
- The others report grants only.
- The 2024 Nature Medicine paper (source 2) prints: "F.S. and K.S. are shareholders of ClearScanAI AB", and F.S. speaker fees from Lunit and Pfizer.
- None of the pages I opened says what ClearScanAI sells or whether it holds rights to AISmartDensity. The 2024 paper says AISmartDensity was "developed in-house (patent pending)" and lacks CE mark and FDA approval. The conflicts bear on a claim only if the article says the tool is ready to adopt, or names who would commercialise it.

### 2. Nature Medicine 2024, first report (full text, open access)

```text
URL:         https://pmc.ncbi.nlm.nih.gov/articles/PMC11405258/  (Salim M, Liu Y, Sorkhei M, et al. Nat Med 2024;30(9):2623-2630;
             DOI 10.1038/s41591-024-03093-5; PMID 38977914)
Kind:        primary for the interim secondary endpoint (cancers found by MRI) and for the AISmartDensity description. Authored
             by the trial team, who hold the stakes noted above. It reports no primary-outcome data.
Establishes: The AI tool, the threshold, the funnel to 559 scanned women, MRI yield, PPV, cancer size and stage, the DENSE
             comparison and the authors' limitations.
Paraphrase:  The interim report is an MRI-arm-only analysis: 559 women scanned, 36 cancers, 64.4 per 1,000 MRI examinations
             (95% CI 46.8-88.1). The abstract says "the primary endpoint of ScreenTrustMRI is advanced breast cancer defined as
             either interval cancer, invasive component larger than 15 mm or lymph node positive cancer, based on a 27-month
             follow-up" and that the secondary endpoints, including MRI-detected cancer, were prespecified to be reported first.
Locators:    Abstract; Results, "Study population" and Fig. 1 (CONSORT diagram); Results, "Diagnostic outcomes" and Table 3;
             Results, "Cancer characteristics" and Table 4; Methods, AI tool description; Discussion (DENSE comparison,
             limitations); Competing interests. I read the full text through the Europe PMC full-text XML for PMC11405258 and
             checked the figures below against it.
Quote:       "A key limitation of the present report is that the cancer detection rate using this method can be compared only
             with results using traditional density in other studies, not within this study." (Discussion)
Quote:       "our study exclusively reports on the prevalence round of supplemental MRI screening, that is, the first time this
             approach is used. For our study, as for any prevalence screening, one would expect a higher cancer detection rate
             compared with previous and subsequent screening rounds." (Discussion)
```

Funnel, as the paper states it (Results, "Study population", Fig. 1):
- 59,354 women screened with AISmartDensity.
- 4,103 eligible with a "very high" score (top 6.9%).
- 282 not invited because of "an invitation error caused by delayed image processing".
- 3,821 invited.
- 1,315 accepted ("34% of 3,821").
- 663 randomised to MRI ("50% of 1,315").
- 104 of those 663 (16%) did not undergo MRI.
- 559 (84%) were scanned.

Results (Table 3, "Diagnostic outcomes", "Cancer characteristics"):
- 36 cancers in 559 scans: 64.4 per 1,000 (95% CI 46.8-88.1).
- 95 women recalled (BI-RADS 3-5).
- PPV1 37.9% (28.6-48.1).
- PPV3 50.7% (39.0-62.3).
- 24 BI-RADS 3-5 women had incomplete follow-up.
- Cancer characteristics (Table 4): MRI lesion size median 12 mm (IQR 8-18); 13 of 36 (36%) larger than 20 mm, which is my sum of the paper's size categories, so check it against Table 4 before use. Lymph node metastasis 3 (8%). Invasive component in 30 of 36: 22 invasive with in situ and 8 invasive only. In situ only 5 (14%). HR-positive 33 (92%).
- BI-RADS 3 PPV is 13%, which the authors say exceeds the expected value for mammography.

Model (Methods; Discussion):
- AISmartDensity "comprises three types of AI models": an inherent-risk model (EfficientNetB3), a masking-potential model (ResNet34) and a cancer-signs model (in-house, combined with the commercial Lunit Insight MMG).
- The score is "the age-adjusted sum of the standardized scores from each model."
- The "very high" category was calibrated on retrospective data to the top 8%, "corresponding to a cut-off value of 1.97." The trial realised 6.9% of screened women.
- Retrospective development result: "up to 29 cancers per 1,000 examinations in an 8% selection of the population."

Density overlap (Supplementary Table, quoted in Results): women scored "very high" within each BI-RADS density class were BI-RADS D 12% (682 of 5,515), C 11% (3,055 of 27,742), B 1.9% (358 of 19,170), A 0.1% (8 of 6,927). The 4,103 therefore split D 682, C 3,055, B 358, A 8. My arithmetic: 682 of 4,103 is 16.6%, so about five in six AI-selected women were not in the densest class. Note that these counts come from the 59,354-woman source population.

Authors' framing: "using an AI-based score to select a small proportion (6.9%) of individuals for supplemental MRI after negative mammography detects many missed cancers, making the cost per cancer detected comparable with screening mammography." The paper puts the yield at "about 3.8 times higher supplemental cancer detection rate compared with the traditional density method used in the DENSE trial."

Limitations printed in the Discussion:
- Compared with density only across studies.
- No patient parameters to compute traditional risk-model scores.
- Trained only on Hologic images.
- In-house software with no CE mark or FDA approval.
- No explicit assessment in women with a history of cancer (22 of 559, 4%, reported a history of breast cancer).
- Small cancer count limits subgroup analyses.
- Incomplete follow-up of the 24 lesions "have the potential to bias results towards more conservative estimates".
- Applicability limited to similar programmes and intervals.
- Participants "may have a higher incidence" (volunteer effect).
- Prevalence round only.
- Strong family history and genetic mutation carriers excluded.
- Reader study is planned, with no multiple-testing adjustment.

### 3. Trial registration record, ClinicalTrials.gov NCT04832594

```text
URL:         https://clinicaltrials.gov/study/NCT04832594  (read through the registry's v2 API record for the same study)
Kind:        primary for the prespecified design. The sponsor (Karolinska University Hospital; PI Fredrik Strand) writes it.
Establishes: Prespecified arms, primary outcome definition, eligibility, and that the registry entry is stale.
Paraphrase:  Interventional, randomised, parallel assignment, no masking. Arms: supplemental MRI (shortened protocol, two
             radiologists, BI-RADS) and no MRI (standard of care). Primary outcome: "significantly delayed breast cancer
             detection per 1,000 women", a composite of interval cancer, cancer with lymph node metastasis, or invasive
             component over 15 mm, up to 27 months from inclusion, excluding cancers found at the initial mammogram or MRI.
             Age 40-74. Excluded: surveillance-programme referrals, implants, prior breast cancer, breastfeeding, MRI
             contraindications, and mammograms the AI tool could not process. Status shown "Unknown" (last verified Oct 2023),
             estimated enrolment 2,500, no results posted, Nature Medicine 2024 listed as a derived publication.
Locators:    Study record: Arms and Interventions; Outcome Measures; Eligibility; Status (record last submitted 4 Oct 2023).
```

The registry's estimated enrolment of 2,500 and "Unknown" status are out of date. The Lancet abstract says "complete" and reports 1,315 randomised. Do not cite the registry for enrolment.

### 4. Protocol and Statistical Analysis Plan (registry document)

```text
URL:         https://cdn.clinicaltrials.gov/large-docs/94/NCT04832594/Prot_SAP_001.pdf
Kind:        primary. Trial team's own protocol and SAP, document date 8 March 2023, with a March 2023 amendment. The SAP
             states it was written by a statistician and investigator blinded to assessments.
Establishes: Where the model sits in the pathway, prespecified analysis populations, and the design assumptions the result can
             be checked against.
Paraphrase:  Every woman screened is scored. Women above the threshold, minus exclusions, are invited, give written consent,
             then are randomised. The Fig. 1 flow chart runs Recall/No Recall, AI Computer, bottom ~92% not eligible, top ~8%
             eligible and invited, signed written informed consent, randomisation (rate varies per week to fill available MRI
             slots), MRI or No MRI. Primary analysis is intention-to-treat type (by arm), plus a per-protocol analysis (by
             whether MRI was undergone). Absolute-scale difference with Wald CI is the primary analysis. No correction for
             multiplicity. Follow-up for the primary endpoint begins after the initial examination, so cancers diagnosed at the
             initial mammogram or MRI are outside it.
Locators:    Study Type and Fig. 1 flow chart (p. 4-5); Primary Outcome(s) (p. 7); Sample size, with the March 2023 amendment
             (p. 6-7); SAP 5.3 (threshold and 14 per 1,000 expectation), 5.4 (primary analysis), 5.7 (sample size), 5.9
             (ITT and per-protocol), 5.10 (non-invited women). Page numbers are for the PDF as I extracted it.
Quote:       "The reason behind selecting approximately 8% is that it roughly corresponds to the proportion of women having the
             highest BI-RADS density score of extremely dense breasts." (SAP 5.3)
```

Notes from the protocol and SAP:
- The model is "three equally weighted component AI models", with the joint score multiplied by (110 minus age) / 70 so MRI is spread across age groups.
- The masking-score cut-off was "the median" of the first 24 days (1-24 March 2021). The joint-score cut-off was the 92nd percentile of that initial population.
- The SAP expected "around 14 per 1000 women" with the primary endpoint in the selected group, and the amended sample-size text assumed 28.6 per 1,000, 84% of delayed cancers averted "based on DENSE", and 90% power.
- Observed no-MRI rate: 26.1 per 1,000. Relative reduction: (26.1 - 4.8) / 26.1 = 82% (my arithmetic).
- SAP 5.10: an interim analysis in March 2023 found 423 women above the threshold not invited because of technical errors. They planned to compare age and density of invited and non-invited women, and to use randomisation and imputation if the two groups differed. The 2024 paper reports 282 non-invited. I found no published outcome of this check in the open material.
- Recruitment ended May 2023, short of the planned 1,000 scans.

### 5. DENSE trial, NEJM 2019 (PubMed abstract)

```text
URL:         https://pubmed.ncbi.nlm.nih.gov/31774954/  (Bakker MF et al., N Engl J Med 2019;381:2091-2102; DOI 10.1056/NEJMoa1903986;
             NCT01315015)
Kind:        primary for DENSE's own figures. Read through the NCBI E-utilities XML for PMID 31774954, abstract only.
Establishes: The density-selected comparator trial: population, allocation, primary outcome, interval-cancer rates, MRI yield.
Paraphrase:  Netherlands, multicentre. 40,373 women aged 50-75 with extremely dense breasts and normal mammography, assigned 1:4
             to an MRI invitation (8,061) or mammography only (32,312). Primary outcome: interval-cancer incidence over a
             2-year screening period. 2.5 per 1,000 (MRI invitation) vs 5.0 per 1,000 (mammography only), difference 2.5
             (95% CI 1.0 to 3.7). 59% of invitees accepted. Interval cancers in the invitation group: 20, of which 4 in women
             who had MRI (0.8 per 1,000) and 16 in women who did not accept (4.9 per 1,000). MRI cancer-detection rate among
             women scanned: 16.5 per 1,000 (95% CI 13.3 to 20.5). PPV 17.4% for recall, 26.3% for biopsy. False-positive
             rate 79.8 per 1,000.
Locators:    Abstract (Methods, Results). Full text not read.
```

## Contradictions

- **Invited count.** The Lancet abstract says 4,103 women "remained eligible and were invited". The Nature Medicine paper says 4,103 were eligible, 282 were not invited because of an invitation error, and 3,821 were invited, of whom 1,315 accepted (34%). If the Lancet's 4,103 is the invited population, consent is 32.0% (1,315 / 4,103). If the Nature Medicine reading is right, it is 34.4% (1,315 / 3,821). The writer should use one pair, state it, and not mix them. I cannot resolve this without the Lancet flow diagram.
- **Screened count.** 59,810 (Lancet, 1 April 2021 to 7 April 2023) vs 59,354 (Nature Medicine "source screening population"). The 1,315 randomised is the same in both. The two papers may cover different windows. The density table (5,515 D, 27,742 C and so on) sums to 59,354, so it belongs to the smaller population.
- **Threshold.** "Top 6.9%" (Nature Medicine, and the Lancet's 4,103 of 59,810) vs 4,555 (7.6%) "deemed high risk" (Lancet). The Lancet text says the 4,103 is what remains "after exclusion of women recalled for further assessment at screening". The difference, 452 (my subtraction), is therefore the recalled women. The protocol aimed for roughly 8%. All three figures are right for different steps.
- **Randomisation ratio.** The Lancet says randomised 1:1 "without stratification or blocking". The protocol says the randomisation rate "varies per week to fill available MRI slots". The result, 663 vs 652, is close to 1:1. A weekly-varying ratio without stratification could differ from a fixed 1:1 in principle. I found no discussion of it in what I could open. It is a question for the editor only if the piece describes randomisation in detail.
- **Secondary reports on the unflagged group.** Two secondary pages (CASRAI; Superpower Daily) say women scored low risk had "just under three" delayed detections per 1,000, outside the randomised comparison. Two others (MLQ; Diagnostic Imaging) say no such rate is reported. The PubMed abstract gives no low-risk rate. I could not trace the figure to a primary. Do not use it. If it is real it would appear in the Lancet full text and would show the tool concentrating events in the flagged group, but it would still say nothing about what MRI does for unflagged women.
- **Diagnostic Imaging versus DENSE.** Diagnostic Imaging says ScreenTrustMRI showed "an absolute reduction in interval cancer of 19.4 per 1,000" against "4.1 per 1,000 in the DENSE study". DENSE's own abstract gives an interval-cancer difference of 2.5 per 1,000 (5.0 vs 2.5, 95% CI 1.0 to 3.7), not 4.1. The 19.4 does not match any Lancet abstract figure. Treat both as unverified. The primary outcomes also differ: ScreenTrustMRI's early detection failure includes large invasive and node-positive cancers, and DENSE's primary outcome was interval cancers only.
- **Commission, CASRAI and others on conflicts.** CASRAI says Strand and Smith "co-founded" ClearScanAI. The Lancet declaration says Smith holds stock and Strand is a board member and minority shareholder. Use the declaration's wording.
- **Nothing contradicts the commission's angle.** The commission's scout figures match the abstract exactly.

Counter-evidence worth knowing, not a contradiction of the trial: an independent retrospective cohort (Lamb et al., JAMA Netw Open 2026;9(5):e2610559, abstract read via PubMed PMID 42081242, reported by AJMC) compared the Mirai deep-learning risk model with BI-RADS density in 123,091 mammograms from 67,019 women. Discrimination for future cancer: AUROC 0.71 vs 0.53. False-negative rate per 1,000 exams: 2.1 in the high-risk DL group vs 1.0 and 0.6 in the intermediate and low groups. Dense breasts 1.7 vs nondense 0.6 per 1,000 (P < .001). The AJMC summary says DL was "not significantly more accurate than density for predicting false negatives". I did not open the JAMA Network Open full text, so that sentence comes from the summary and not the paper. This is a different model (Mirai, not AISmartDensity) and a different cohort (US, 2009-2018), so it speaks to the broader question of whether a model beats density at picking women, and not to this trial.

## Numbers

```text
Figure: 59,810 women screened, 1 April 2021 to 7 April 2023
Owner:  Lancet abstract (PubMed 43112877), Findings
Scope:  Karolinska University Hospital, national programme, women aged 40-74 with negative screening mammograms. The 2024
        paper gives 59,354 for its source population.

Figure: 4,555 high risk (7.6% of screened); 55,255 low risk (92.4%)
Owner:  Lancet abstract, Findings
Scope:  All screened women. High-risk count is before excluding recalled women.

Figure: 4,103 eligible and invited (6.9% of screened) after excluding recalled women
Owner:  Lancet abstract, Findings. Nature Medicine says 4,103 eligible and 3,821 invited.
Scope:  See Contradictions. 4,555 minus 4,103 = 452 recalled at screening (my subtraction).

Figure: 1,315 agreed; 663 randomised to MRI; 652 to no MRI; 559 of 663 (84%) scanned
Owner:  Lancet abstract, Findings; same counts in Nature Medicine Fig. 1 and the text
Scope:  Consent happens before randomisation (protocol Fig. 1). 1,315 is 32.0% of 4,103 or 34.4% of 3,821.
        2,788 of the 4,103 did not take part (my subtraction). The reasons (declined, no response, contraindication) are
        not in the open material.

Figure: Early detection failure 4.8 per 1,000 (95% CI 1.0 to 13.9) with supplemental MRI
Owner:  Lancet abstract, Findings
Scope:  Modified intention to treat: all randomised women not diagnosed with breast cancer at the baseline examination,
        regardless of MRI uptake. 27-month follow-up. Composite: interval cancer, or invasive cancer larger than 15 mm, or
        node-positive disease.

Figure: Early detection failure 26.1 per 1,000 (95% CI 15.3 to 41.4) with no MRI
Owner:  Lancet abstract, Findings
Scope:  Same population, endpoint and follow-up.

Figure: Absolute risk difference -21.3 per 1,000 (95% CI -34.9 to -7.7; p=0.0021)
Owner:  Lancet abstract, Findings
Scope:  MRI minus no MRI, absolute scale, as the SAP specifies.

Figure: Event counts and denominators behind 4.8 and 26.1 (NOT PUBLISHED in the abstract)
Owner:  My reconstruction, not a published figure
Scope:  3 events in 627 reproduces 4.8 (exact binomial 95% CI 1.0 to 13.9) and 17 events in 652 reproduces 26.1 (15.3 to
        41.4), matching both published intervals. 627 is 663 minus the 36 baseline MRI cancers from the 2024 report. A Wald
        difference from these counts gives -21.3 (-34.7 to -7.9), close to the published CI. This is strongly suggestive
        and I could not confirm it, so the writer should not print "3 of 627" or "17 of 652" as fact. The reading it
        supports is that the MRI arm's rate rests on very few events.

Figure: Reduction in early detection failure, MRI vs no MRI, about 82%
Owner:  My arithmetic: (26.1 - 4.8) / 26.1. Not a published figure.
Scope:  Point estimate only. The SAP's sample-size assumption was 84% averted, "based on DENSE".

Figure: 64.4 cancers per 1,000 MRI examinations (95% CI 46.8 to 88.1); 36 cancers in 559 scanned
Owner:  Nature Medicine 2024, Results, "Diagnostic outcomes", Table 3
Scope:  MRI arm women who were scanned; baseline (prevalence) round; the interim, MRI-arm-only analysis.

Figure: DENSE: 16.5 cancers per 1,000 MRI examinations (95% CI 13.3 to 20.5)
Owner:  Bakker et al., NEJM 2019, Abstract
Scope:  Women who underwent MRI among 8,061 invited (59% accepted). 40,373 women aged 50-75 with extremely dense breasts and
        normal mammography. First-round MRI.

Figure: DENSE interval cancers 2.5 per 1,000 (MRI invitation, n=8,061) vs 5.0 per 1,000 (mammography only, n=32,312);
        difference 2.5 (95% CI 1.0 to 3.7)
Owner:  Bakker et al., NEJM 2019, Abstract
Scope:  Intention-to-treat by invitation, over a 2-year screening period. Primary outcome: interval cancers only. Among
        invitees who had MRI: 0.8 per 1,000 vs 4.9 per 1,000 in invitees who declined.

Figure: AI selection vs density: 64.4 vs 16.5, "about 3.8 times"
Owner:  Nature Medicine 2024, Discussion
Scope:  Two different trials, two populations (ages 40-74 vs 50-75), selection rules (top 6.9% AI score vs BI-RADS D
        extremely dense, about 8-10% of women), and denominators (559 scanned vs the DENSE scanned group). The authors'
        own pooled benchmark across three MRI studies is 25.7 per 1,000 (PPV1 27.7%, PPV3 34.1%). Against that, the ratio
        is 64.4 / 25.7 = 2.5 (my arithmetic). Any "times" ratio depends on which comparator is chosen.

Figure: Density overlap: of 4,103 AI-selected women, 682 BI-RADS D, 3,055 C, 358 B, 8 A
Owner:  Nature Medicine 2024, Results, "Study population" and Supplementary Table
Scope:  The paper's denominators are 5,515 (D), 27,742 (C), 19,170 (B), 6,927 (A), summing to 59,354.
```

Two points the writer must not blur:
- **Outcome mismatch.** 64.4 and 16.5 are yield at the first MRI round (cancers found by the scan). 4.8 and 26.1 are 27-month early detection failure among women who were healthy after baseline. DENSE's matching figure is 2.5 vs 5.0 interval cancers, a narrower endpoint. The only like-for-like pair in the open material is yield per 1,000 scans, 64.4 against 16.5, and it crosses two trials.
- **Counting asymmetry in the primary outcome.** The primary analysis excludes women diagnosed at the baseline examination. In the MRI arm, the scan itself finds cancers at baseline (36 in the 2024 report), and these are removed from the denominator and the numerator. In the no-MRI arm, the same kind of cancer cannot be found at baseline and appears later as an interval cancer, a screen-detected larger cancer or a node-positive cancer, where it counts as a failure. The design therefore measures what remains undetected after the scan against what comes up later without it. It does not show that the cancers MRI found would have been harmful, or that survival improves. The Lancet abstract claims only that MRI "resulted in a reduction in early detection failure". The abstract reports no mortality, and no source I opened does either.

## Limits

- **Full text not openly available.** Europe PMC lists the Lancet paper as "Subscription required", not in PMC, not open access. I did not try to get past the paywall. I therefore have not read the Lancet flow diagram, outcome table, the per-protocol result, the supplementary material, or the authors' limitations. The record rests on the PubMed abstract.
- **Unavailable from the abstract:** event counts and per-arm analysis denominators; the per-protocol analysis; stage and size of cancers in the final analysis; false-positive, recall and biopsy counts for the final analysis; the breakdown of the primary composite (interval vs large invasive vs node-positive); the reasons women declined; the invited-versus-eligible figure (see Contradictions); and the outcome of the planned analysis of the 282 or 423 non-invited women.
- **Whether the trial compares AI selection against another selection rule: it does not, on the evidence I have.** The abstract names two arms, MRI and no MRI, both inside the AI-selected group, and the 2024 paper says the density comparison is across trials. The Lancet full text could contain a post hoc density analysis. I cannot rule that out from the abstract.
- **What the unflagged 92.4% would gain** is outside the design. The abstract gives no outcome rate for the 55,255 low-risk women. A "just under three per 1,000" figure in two secondary pages is untraced (Contradictions).
- **Model name, threshold, funnel:** established (AISmartDensity; top 6.9% of screened, with a calibrated 8% cut-off of 1.97 in the development data), but the Lancet text may describe a final version. The 2024 paper says the tool and settings were fixed before the study (protocol: "will remain the same during the study").
- **Authors' framing and limitations for the Lancet paper:** only the abstract's Interpretation is available. The limitations in Source 2 belong to the 2024 interim report.
- **RSNA release or programme entry:** I found no open RSNA press release or programme page for this presentation. The AuntMinnie RSNA 2026 preview returned HTTP 403 and I did not open it. Search snippets give session details (Monday 30 November, 9:30 to 10:30, Room S402, code M3-SSBR04-1) and figures that match the abstract. These are secondary and I did not verify the session code at the RSNA site, so do not cite them.
- **A Karolinska/KTH 2026 release** was not found openly. The July 2024 Karolinska release (Cision, 9 July 2024) concerns the interim report only.
- **Independent commentary** on the Lancet paper (an accompanying Comment, or outside experts) was not found. The secondary pages I opened quote only the authors.
- **Lancet 2026 MASAI final results:** not pursued. They concern AI-supported reading, not selection for MRI, so they do not bear on this angle.
- **DENSE full text** not read. The 4,783 women scanned are not in the abstract and I have not used the figure.

## Source assets

- **Asset:** Fig. 1, CONSORT study-population diagram, Nature Medicine 2024 (https://pmc.ncbi.nlm.nih.gov/articles/PMC11405258/, Results, "Study population"). Open access.
  **Shows:** The funnel from the source population to 559 scanned women: 59,354 screened, 4,103 eligible, 3,821 invited, 1,315 accepted, 663 randomised to MRI, 104 not scanned, 559 scanned.
  **Crop:** Keep every box with its count and the "invitation error" exclusion. Drop nothing that carries a denominator. It stops at the interim MRI cohort, so it does not show the 652-woman no-MRI arm or the primary outcome.
- **Asset:** Fig. 1, study flow chart until randomisation, protocol and SAP (https://cdn.clinicaltrials.gov/large-docs/94/NCT04832594/Prot_SAP_001.pdf, p. 4-5).
  **Shows:** Where the model sits: every screened woman is scored, the top ~8% are invited, consent follows, and randomisation comes after consent.
  **Crop:** Keep the AI Computer box, the below-threshold branch, the exclusion list, and the consent and randomisation boxes in order. The article's own SVG should redraw this with the paper's counts.
- **Asset:** Table 3 and Table 4, Nature Medicine 2024 (same PMC page).
  **Shows:** MRI yield, recall and PPV by BI-RADS category; cancer size, nodes and histology for the 36 MRI-detected cancers.
  **Crop:** Keep the All row (559, 36, 64.4) and the PPV columns. Table 4 supplies the stage and size evidence.
- **Lancet figures and tables** (flow diagram, outcome table): not openly viewable, so none can be recorded as a capture source. The article's charts should be drawn from the abstract's numbers, with the arm denominators left out unless the writer confirms them.

## Discarded

```text
https://www.auntminnie.com/resources/conference/rsna/2026/womens-imaging-preview/article/16425476/ai-risk-tool-targets-supplemental-breast-mri-to-cut-early-detection-failures: HTTP 403, not opened. Secondary preview in any case. Search-result text only.
https://www.epocrates.com/online/article/ai-finds-high-risk-women-via-normal-mammograms: HTTP 500 on fetch, not read. Secondary.
https://casrai.org/news/lancet-karolinska-ai-guided-breast-cancer-mri-screening-trial-2026: secondary summary of the abstract. Its figures match the abstract. Rejected for the low-risk-group rate (untraced) and for "co-founded", which the declarations do not say. No independent commentators.
https://mlq.ai/news/ai-picked-mri-cuts-missed-breast-cancers-to-48-per-1000-from-261-in-a-swedish-trial/: secondary. Repeats the abstract. No limitations section, gives no low-risk rate.
https://superpowerdaily.com/posts/supplemental-mri-cuts-delayed-breast-cancer-detection-in-ai-selected-trial-group: secondary. Repeats the abstract and adds a low-risk figure I could not trace. Its quoted "not a head-to-head randomized comparison of the two selection methods" is the site's wording, not the authors'.
https://www.diagnosticimaging.com/view/ai-risk-prediction-optimize-use-supplemental-mri-breast-cancer-screening-: secondary. Its "19.4 vs 4.1 per 1,000" interval-cancer comparison contradicts DENSE's own abstract (2.5 per 1,000). No limitations, no independent commentary.
https://news.cision.com/karolinska-universitetssjukhuset/r/breakthrough-ai-method-to-select-women-for-mri-enhances-breast-cancer-detection-and-outperforms-trad,c4012406: July 2024 Karolinska press release on the interim report. Confirms 36 cancers among 559 women and 64 vs 16.5, and a Strand quote on a pause pending EMA approval. Superseded by the paper, adds nothing the paper lacks.
https://www.rsna.org/media/press/i/2565: February 2025 RSNA release about a different, retrospective Radboudumc study on AI-selected MRI. Not ScreenTrustMRI.
https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5603777/: Lancet Oncology correction notice from an earlier search, unrelated.
https://jclub.com.au/a/43112877 and https://www.lifescience.net/publications/2330499/supplemental-mri-screening-for-breast-cancer-in-wo/: mirrors of the PubMed abstract. Not opened, since I read the PubMed record itself.
https://www.ajmc.com/view/rethinking-supplemental-screening-deep-learning-surpasses-breast-density-in-breast-cancer-risk-prediction: secondary report on Lamb et al. Used only to locate the JAMA Network Open paper, whose abstract I read through PubMed. The AJMC line on false negatives is not independently checked.
```
