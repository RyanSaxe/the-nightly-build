# Evidence record: feature/kdd-2024-recommender-baselines (researcher 01)

The record supports the core of the angle. Of the seven KDD 2024 methods, one (SGFCF) holds its claimed lead against the audit's 13 tuned baselines, one (BoxGNN) wins on two of three datasets and loses badly on the third, and five do not hold up. The preprint's Table 2 gives every stage and share needed for a method-by-stage chart, and I re-derived all six of its rows from the 41 per-dataset result tables in its appendix (match is exact). The record breaks the angle in one place: the three stages are not a funnel in which a claim survives reproduction and then dies against baselines. For POGCN, DCF, RGCL and SCCF the paper's own published numbers already lose to the tuned baselines (Table 2, "Best (paper)": 4.5%, 4.2%, 0.0%, 20.8%), so reproduction failure and baseline loss are separate findings, and perfect reproduction would not rescue those claims. The comparison with 2019 is thinner than the commission assumes. The 2019 and 2021 audits counted a paper as "reproducible" if its code ran and its data was available. By that test all seven KDD 2024 papers would pass (7/7, against 7/18 in 2019). The 2026 audit uses a stricter test, a mean absolute relative error of at most 2% per metric value, so its reproducibility shares cannot be set beside the 2019 counts. The mechanism of a baseline win can be shown from primary numbers in four cases. In two of them the cause is the setup, not tuning: POGCN's per-behaviour baselines saw only that behaviour's interactions, and CDR's comparison left out a popularity baseline in a near-cold-start split. Two cases are special. RGCL could be run on only one of its five datasets, with default hyperparameters. DCF claims to improve its backbone models, not to be state of the art, and the audit did not test that claim. The preprint is unrefereed, two weeks old, covers one venue's 2024 research track, and comes from the lab that wrote the 2019 and 2021 audits and built the baseline framework it uses. I found no public response from any of the seven author teams.

## Sources

### A. The audit

```text
URL:         https://arxiv.org/abs/2612.20728 (HTML full text: https://arxiv.org/html/2612.20728v1)
Kind:        primary. The authors own the audit's method, measurements and conclusions. They are also
             an interested party: three of the six (Ferrari Dacrema, Cremonesi, Jannach) wrote the
             2019 and 2021 audits it updates; Benigni and Ferrari Dacrema wrote two 2026 TOIS/ToRS
             reproducibility studies it builds on, and it uses their own evaluation framework and baseline set.
Establishes: firsthand. The reproduction and benchmark results for seven KDD '24 methods, the artifact
             audit (Table 1), the per-method summary (Table 2), the threshold-sensitivity curve
             (Figure 1), and 41 per-dataset result tables (Appendix C, Tables 10-17, 27-29, 31, 33-36, 38-48, 50-51, 53-64; Tables 8-9, 18-26, 30, 32, 37, 49, 52 are hyperparameter or validation tables).
Paraphrase:  See per-topic entries below.
Locators:    Abstract; §1 Introduction; §2 Methodology; §3.1 (Tables 1, 2); §3.2.1-3.2.7; §3.3 (Fig. 1);
             §4 Discussion; Appendix A (baselines), B (ranges, Tables 3-7), C (Tables 8-64).
```

Authors and affiliations as the preprint states them: Michael Benigni, Andrea Pisani, Matteo D'Agostino, Paolo Cremonesi, Maurizio Ferrari Dacrema (all Politecnico di Milano, Milan, Italy); Dietmar Jannach (University of Klagenfurt, Klagenfurt, Austria). The HTML author block misspells Jannach's first name as "Ditemar". v1 was submitted Sun 13 Dec 2026 13:06:14 UTC (arXiv submission history), category cs.IR, licence CC BY-NC-SA 4.0. The ACM template fields are unfilled placeholders ("DOI: XXXXXXX.XXXXXXX", "ISBN: 978-1-4503-XXXX-X/2018/06", "Conference: ; ;"). No venue is named, so it is unrefereed.

**Method, as the preprint states it (§2, Appendix A-B).** Selection: the authors scanned the KDD '24 Research Track. They say it has 18 recommendation-related papers and keep the ones that propose a new model for a task compatible with top-n recommendation: standard CF, tag-aware, multi-behaviour, group and bundle. They excluded CTR prediction, sequential, session-based, social, off-policy estimation, LLM-embedding methods for non-top-n tasks, and domain-specific methods (§2 para 1, footnote 2). That left 7 papers. They chose KDD '24 rather than KDD '25 because the study began before KDD '25 took place (§2). They chose KDD because it has "general reproducibility guidelines and voluntary artifact-sharing measures" but no dedicated reproducibility track like RecSys's, which was introduced in 2020 (§1).

Three stages per paper (§2):
1. Artifact check. Runnable code, plus original splits consistent with the paper's statistics, or public data with enough preprocessing detail. The authors fixed minor environment issues (footnote 3). They removed duplicate or overlapping interactions where found (footnote 4). They emailed authors when artifacts were missing: "Out of the 7 candidate papers, we contacted the authors of 4 but received a response from only one" (footnote 5).
2. Porting and three-way comparison. Each method is ported into the Ferrari Dacrema et al. (2019) framework. The port is validated against the original code on one dataset with all randomness removed, and outputs must match exactly. The original code is then run once, and the port five times. The three-way comparison is (i) published value, (ii) original code, (iii) mean of five ported runs.
3. Benchmark. The comparison is against 13 baselines: Random, TopPop, Global Effects; User KNN, Item KNN (cosine with shrinkage); P3alpha, RP3beta, GF-CF; SLIM, EASE-R; PureSVD, iALS; MultVAE (§2, Appendix A). Each is tuned by Bayesian search with Scikit-Optimize over 50 configurations, the first 30% random, selected on validation data, using the same ranges as the 2021 TOIS and 2026 TOIS studies (§2; Appendix B, Tables 3-7). Each is evaluated under the original paper's protocol, with its metrics, cutoffs and seen-item policy. EASE-R is omitted in some settings because it needs more than the server's 64 GB of memory (Appendix A).

Definition of "reproduced" (§2): MARE = (1/R) Σ |x_i − r| / r over R = 5 runs of the port, against the published value r. A measurement counts as reproduced when MARE ≤ 0.02. The authors call the 2% threshold "necessarily pragmatic" and test its sensitivity in §3.3.

Definition of "significantly best" and "significantly behind" (§2): paired, one-sided Wilcoxon signed-rank tests at the user level, on per-user scores averaged over the five runs. "Significantly best" means p < 0.05 against every baseline, with no correction. "Significantly behind" means at least one baseline is significantly better after a Holm correction across baselines (family-wise α = 0.05). The authors state that "Significantly best" can exceed "Best (ours)" because the test uses the distribution of per-user differences (Table 2 note e). They also state that a non-significant difference is not evidence of equivalence (§2, last paragraph). Measurements from the same dataset are correlated, so the shares "should be interpreted as descriptive summaries" (§3.1, Benchmark para 2).

Scale: about 484 models trained, 12,587 including hyperparameter search (§3 intro). Code is shared at https://anonymous.4open.science/r/repro-kdd-24/ (footnote 11). The link loads an "Anonymous GitHub" shell, and I could not list its contents.

**Headline findings (Abstract; §1 para 7; §3.1).** Every paper released runnable method code. Six of seven released splits or the code and data to generate them. Three (SGFCF, BoxGNN, SCCF) gave complete method hyperparameters. Two (BoxGNN, SCCF) released baseline code. None documented the baseline tuning protocol well enough "to assess methodological fairness" (§3.1 Artifacts; Table 1). "Only one of the seven proposed models outperformed all traditional baselines in a majority of the evaluated settings under both mean effectiveness and statistical significance" (§1 para 7). "With the exception of He et al. (2024), all analyzed papers claim state-of-the-art effectiveness across every reported setting" (§3.1 Benchmark para 2). The authors add, of the specialised methods: "This does not imply that these methods are ineffective; rather, it indicates that the empirical evidence provided in the original publications is often insufficient to support their reported claims" (§3.1 Benchmark, last para).

Quote (the framing the piece is about; the wording is itself evidence of the authors' stance):
> "Our findings are sobering." (Abstract)
> "Since authors in most cases do not discuss systematic hyperparameter tuning of the baselines, we might speculate that baselines are often run with their default hyperparameter settings." (§4 para 1)

The second quote is the authors' labelled speculation and should not be reported as a finding.

**Per-method findings (§3.2, Appendix C).**

- **SGFCF** (Peng, Liu, Sugiyama, Mine; "How Powerful is Graph Filtering for Recommendation", KDD '24, pp. 2388-2399, doi:10.1145/3637528.3671789). A graph-filtering CF method. Artifacts largely complete. The release has train/test splits only, with no validation set. Overlapping train/test interactions exist, especially in Pinterest and Yelp, and the audit removed them. The original code has an off-by-one error that evaluates "@10" at cutoff 11 (§3.2.1 footnote 13; Appendix C.1). The unmodified code reproduces the published numbers exactly. After the cutoff fix, the port is reproducible in most settings, with near-zero run-to-run variance. The remaining misses are systematic and come from the overlap removal. Benchmark: best in most settings. EASE-R slightly ahead on CiteULike dense, MultVAE slightly ahead on Pinterest dense. Strongest on the sparse splits. Significantly beats all baselines in 81.3% of measurements. Appendix C.1.1: re-tuning SGFCF with the audit's own 50-trial search gives configurations "typically in the range of 5-15%" weaker. With those, SGFCF beats all baselines in 2 of 16 measurements, against 12 of 16 with the released hyperparameters. The released hyperparameters also score better on the audit's internal validation splits, "providing no evidence from this check that they were selected improperly using test set information" (Appendix C.1.1).
- **BoxGNN** (Lin et al.; "When Box Meets Graph Neural Network in Tag-aware Recommendation", KDD '24, pp. 1770-1780, doi:10.1145/3637528.3671973). Artifacts complete. The paper reports a single run. Embedding size and batch size are fixed across baselines. The baselines are mostly recent GCN models, with MF-BPR the only exception (§3.2.2). Reproducibility: close to the published values with the released seed, but seed variance is non-negligible. 4/4 reproduced on E-Shop, 1/4 on LastFM, 0/4 on MovieLens, though the MovieLens means are close (Recall@10 mean 2.25% above the paper). Benchmark: best on MovieLens; competitive on LastFM, where MultVAE wins Recall@10; loses on E-Shop, where SLIM's Recall@10 is 16% above the audit's BoxGNN and 15% above the paper value. The audit notes its baselines do not use tags (§3.2.2 Summary).
- **SCCF** (Wu, Zhang, Mo, Zhu, Ma, Nie; "Unifying Graph Convolution and Contrastive Learning in Collaborative Filtering", KDD '24, pp. 3425-3436, doi:10.1145/3637528.3671840). Splits are generated by RecBole (80/10/10 per user) and are reproducible. Pinterest has duplicate interactions despite RecBole. The search space and the baseline tuning protocol are not given. Reproducibility: fully reproduced on Beauty and partly on Gowalla. Systematically lower on Yelp, where the original code agrees with the audit's port, and on Pinterest, where Recall@20 falls 13.6% after overlaps are removed (§3.2.3). Benchmark: SLIM's Recall@20 on Gowalla is 13% above the audit's SCCF and 11% above the paper value. MultVAE beats SCCF on Yelp, by both the audit's and the paper's numbers. Significantly best 25.0%, significantly behind 62.5%.
- **RGCL** (Tang et al.; "Towards Robust Recommendation via Decision Boundary-aware Graph Contrastive Learning", KDD '24, pp. 2854-2865, doi:10.1145/3637528.3671661). None of the five datasets or splits is released. Preprocessing notebooks exist for most datasets but not Kuaishou. Optimal hyperparameters are not given, only a search space. The authors did not reply to email (§2 footnote 5; §3.2.4). Only the MovieLens-1M split could be rebuilt, and its statistics match except the item count (footnote 15). The audit ran default hyperparameters. The port matches the original code, and both are about 87% below the paper on Recall@20. The audit therefore compares only the paper's values with its tuned baselines on ML-1M: EASE-R is 4.7% higher on Recall@20 and 8.2% higher on NDCG@20. The audit says this comparison "should be interpreted with caution" (§3.2.4 Benchmark).
- **POGCN** (Zhang et al.; "Multi-Behavior Collaborative Filtering with Partial Order Graph Convolutional Networks", KDD '24, pp. 6257-6268, doi:10.1145/3637528.3671569). Splits are released only for Taobao. Beibei and Tenrec come with splitting code but no fixed seed, so the audit generated new splits. Overlaps exist in the regenerated Tenrec split. Optimal hyperparameters are given only for Taobao, and the audit reused them for Beibei and Tenrec (§3.2.5). The original code does not reproduce the paper, "despite the paper stating that results are averaged over five seeds". Beibei-buy Recall@20 is about 8.5% below the paper; Tenrec-share is about 51% above. The audit's baselines are behaviour-agnostic and "ignore behavior labels". Taobao-buy: RP3beta's Recall@20 is about 253% above the paper value. Beibei-cart: SLIM is 27.8% above the paper value (§3.2.5 Benchmark). Never significantly best; significantly behind 72.7%.
- **CDR** (Guo, Zhu, Gao, Tao, Yu, Chen; "Consistency and Discrepancy-Based Contrastive Tripartite Graph Learning for Recommendations", KDD '24, pp. 944-955, doi:10.1145/3637528.3672056). Mafengwo and Youshu are in the repository with seeded splitting code. The LastFM dataset, used in CDR's appendix, is not shared, and the authors "responded that they could no longer provide us the preprocessed data" (§3.2.6 footnote 16). The dataset statistics are inconsistent: Mafengwo has 539 items, not 1,513; Youshu has 4,433 users, not 8,039. The split is unusual, 5% train, 75% validation, 20% test, chosen to simulate near cold-start. Hyperparameter tuning is not described for CDR or its baselines (§3.2.6 Artifacts). Not reproduced. Youshu Recall@20 is 5.1% below the paper. Mafengwo is 17.8% below, with a relative SD of 9.8% and tied scores. Benchmark, Youshu: MultVAE is about 47.9% above the paper's CDR on Recall@20, and TopPop about 46.7% above. Mafengwo: CDR's paper values are best on Recall@20 and @30, but the audit's runs lose to MultVAE by about 9.8%. Several of the audit's own baselines collapse on the 5% split (§3.2.6 Benchmark).
- **DCF** (He et al.; "Double Correction Framework for Denoising Recommendation", KDD '24, pp. 1062-1072, doi:10.1145/3637528.3671692). Code runs but lacks the NGCF initialisation. All datasets contain duplicate and overlapping data. In ML-100K the validation set is fully replicated inside the test set, so the audit built a new validation split. No tuning strategy is given. Hyperparameters for 4 of 12 experiments were recovered from GitHub issue #6, and defaults were used for the rest. eval_freq was lowered from 2,000 to 100 on ML-100K to avoid models keeping random weights. No reply to email (§3.2.7; Appendix C.7). Benchmark: "DCF does not outperform our baselines on any dataset". On Adressa, TopPop beats DCF in almost all cases, and the closest case is the audit's DCF-NeuMF at 0.4% below TopPop on Recall@20. On Yelp, NGCF-DCF is 54.4% below MultVAE. The audit states: "Although the paper does not claim state-of-the-art results, it claims that DCF improves its backbone models" (§3.2.7 Summary).

**Threshold sensitivity (§3.3, Figure 1).** BoxGNN reaches 100% reproducibility at a tolerance of about 4-5%. SGFCF is high at strict tolerances and rises slowly after that. "None of SCCF, RGCL, POGCN, CDR, DCF reaches 100% reproducibility even at a 10% tolerance, while RGCL remains at 0%."

**Recommendations (§4).** Use fewer baselines, each tuned rigorously and transparently, drawn from methods that reproducibility studies have repeatedly found strong. Add a KDD reproducibility track. Adopt reporting guidelines covering hypothesis, justification of baselines, tuning for all methods, and significance testing. Use AI tools to check artifact completeness.

### B. The seven KDD 2024 papers (what each claimed, in its own terms)

I read the arXiv versions. Each one predates the audit; the last revision is from July 2024. The audit's "(paper)" rows match the arXiv numbers I checked: SCCF Table 8, CDR Table 3, RGCL Table 1, POGCN Table 1, BoxGNN Table 2 and SGFCF Tables 3-4, the last before the cutoff correction. The ACM DOIs return 403 to automated requests, which means gated, not dead. The arXiv abstract pages are the open copies.

```text
URL:         https://arxiv.org/abs/2406.08827 (SGFCF; v1 13 Jun 2024, comment "Accepted to KDD'24")
Kind:        primary for SGFCF's claims and its reported baseline numbers. Owned by Peng et al.
Establishes: firsthand. Its claim and its baseline set.
Paraphrase:  Compares against BPR, DirectAU, seven GCN methods (LightGCN, SGL-ED, LightGCL, XSimGCL,
             DCCF, GDE, JGCF) and four training-free methods (EASE, GF-CF, PGSP, BPSM). States that
             baseline "hyperparameters are properly set after conducting tuning for them on the datasets
             used in this work" (§5.1.3). Claims SGFCF "significantly outperforms competitive baselines
             almost across all datasets" (§5.2.1). Tables 3-4 report Improv.% over the best baseline
             from +0.00% (Gowalla x=80% nDCG@10) to +14.45% (Yelp x=80% Recall@10).
Locators:    §5.1.3 Baselines; §5.2.1; Table 3 (CiteULike, Yelp); Table 4 (Pinterest, Gowalla).
```

```text
URL:         https://github.com/tanatosuu/sgfcf (file sgfcf.py, cal_score; commit e573621, 30 Jun 2026)
Kind:        primary. SGFCF authors' released code. It is the artifact the off-by-one claim is about,
             recorded deliberately for that reason.
Establishes: firsthand. The evaluation loop runs `for k in range(trunc)` over 0-based ranks and counts
             @10 hits under `if k<=10:` (sgfcf.py line 241; sgfcf_wo_igf.py line 167). That counts ranks
             1-11, as the audit says. The bug is still present at the current HEAD. The repo's later
             commits (Jun 2026) add new files and README hyperparameters and do not touch this.
Locators:    sgfcf.py lines 236-247.
```

```text
URL:         https://arxiv.org/abs/2406.12020 (BoxGNN; v1 17 Jun 2024)
Kind:        primary for BoxGNN's claims. Owned by Lin et al.
Establishes: firsthand.
Paraphrase:  Baselines are BPR, NFM, IFM, LightGCN, NGCF, KGIN, KGRec, DSPR and LFGCF (§5.1.3). "Our
             proposed BoxGNN outperforms all of baselines across all datasets" (§5.2.1). Embedding size
             is fixed at 64 and batch size at 1024 "for all methods" (Appendix A.2). Grid search covers
             lr, regularisation and dropout. The paper says E-shop tags "are produced by LLMs" (§5.2.1).
             E-shop Recall@20: best baseline NGCF 0.4976, BoxGNN 0.5744 (Table 2).
Locators:    §5.1.3; §5.2.1; Table 2; Appendix A.2.
```

```text
URL:         https://arxiv.org/abs/2406.13996 (SCCF; v2 21 Jun 2024, comment "KDD 2024")
Kind:        primary for SCCF's claims and for the Mult-VAE numbers it reported.
Establishes: firsthand.
Paraphrase:  Baselines are BPR, DirectAU, LightGCN-BPR, LightGCN-DirectAU, Mult-VAE, SimpleX, NGCF,
             DGCF and SGL. All are run in RecBole with embedding size "fixed at 64" for all models
             (§6.1.3-6.1.4). "Across all evaluated datasets, our method, SCCF, consistently outperforms
             competing approaches" (§6.2). Table 3 marks significance with ‡ (t-test p<0.05). Pinterest
             Recall@20 is not marked significant (0.1776 vs SGL 0.1775).
Locators:    §6.1.3; §6.1.4; §6.2; Table 3 (Recall@20, NDCG@20); Appendix Table 8 (all cutoffs).
```

```text
URL:         https://arxiv.org/abs/2407.10184 (RGCL; v2 22 Jul 2024, comment "KDD 2024")
Kind:        primary for RGCL's claims.
Establishes: firsthand.
Paraphrase:  Five datasets: ML-1M, Alibaba, Kuaishou, Gowalla, Yelp. Twelve baselines (BPRMF, NeuMF,
             GCMC, NGCF, GCCF, LightGCN, GraphCL, SGL, LightGCL, RocSE, CGI, SimGCL). "RGCL yields a
             consistent boost across all datasets" (§5.2). ML-1M Recall@20: RGCL 0.2901, best baseline
             SimGCL 0.2798 (+3.69%) (Table 1). Gowalla R@50 p-value is 1.31e-1, so not every cell is
             significant. Points to https://tangjiakai.github.io/RGCL/ for implementation details.
Locators:    §5.1; §5.2; Table 1.
```

```text
URL:         https://tangjiakai.github.io/RGCL/ and its "Code & Dataset" file
             https://drive.google.com/file/d/1MV07_PK9GwfWUVBV-G9cAdHMso9XbC8q/view
Kind:        primary. RGCL authors' released artifacts.
Establishes: firsthand (I downloaded and listed the zip without running it). RGCL.zip (41 KB) contains
             code/ and data/pro_code/ with notebooks for gowalla, yelp2020, alibaba and ml-1m. It
             contains no Kuaishou notebook and no data files. The page's separate dataset "download
             link" (drive file 1jLU1PRUUdoX96jRSH5itm1AX8TWU9-AY) returned "Page Not Found" on
             2026-12-26. The page gives search ranges and fixes embedding size 64 and batch size 4096,
             but gives no per-dataset optimal values. This confirms the audit's description.
Locators:    project page §4 "DownLoad", §8 "Detailed parameter search ranges".
```

```text
URL:         https://arxiv.org/abs/2402.07659 (POGCN; v2 20 Jun 2024, comment "Accepted by KDD2024")
Kind:        primary for POGCN's claims and baseline set.
Establishes: firsthand.
Paraphrase:  Compares against six multi-behaviour CF models (MC-BPR, NMTR, GHCF, MB-GMN, MB-CGCN, IMGCF),
             three multi-task models (ESMM, MMoE, PLE) and four single-behaviour CF models (MF-BPR, NCF,
             NGCF, LightGCN) (§4.1.2). Embedding size fixed at 64 for all models (§4.1.3). Claims
             "significant improvements across all types of behaviors over state-of-the-art methods"
             (§4.2). The single-behaviour baselines are "single-behavior models with separate training
             for each behavior" (§4.2). Taobao-buy Recall@20: LightGCN 0.0059, NGCF 0.0054, best
             multi-behaviour baseline 0.0324, POGCN 0.0396 (+22.07%) (Tables 1, 3).
Locators:    §4.1.2; §4.1.3; §4.2; Table 1; Table 3.
```

```text
URL:         https://github.com/Wings236/POGCN (data/; issue https://github.com/Wings236/POGCN/issues/1)
Kind:        primary. POGCN authors' artifacts and the owner's own statement in the issue.
Establishes: firsthand. The repo holds a Taobao split (train/valid/test per behaviour) and raw
             beibei.csv and tenrec.csv with data_process.py. The splitting code calls np.random.choice
             with no seed set anywhere in the file, which matches the audit. Data was uploaded
             2025-01-09. In issue #1 (opened by marqu22, 30 Aug 2024) the owner Wings236 replied on
             14 Oct 2024: "In the future, we will make the data set public", and said the split "is
             spilt by user and item interactions" (not leave-one-out). On 6 Jan 2025 the opener wrote
             that replication "feels difficult".
Locators:    data/data_process.py lines 62, 69; issue #1 comments.
```

```text
URL:         https://arxiv.org/abs/2407.05126 (CDR; v1 6 Jul 2024)
Kind:        primary for CDR's claims.
Establishes: firsthand.
Paraphrase:  Datasets are Mafengwo (group), Youshu (bundle) and Last-FM (social, in the appendix).
             Baselines are general CF (BPR, LINE, NGCF, LightGCN, BUIR, SGL, SimGCL, XSimGCL), cold-start
             (ColdNAS, ALDI) and group/bundle-specific (AGREE, HCR, GroupIM, ConsRec; DAM, CrossCBR, BGCN,
             AGFN) (§4.1.2; Table 3). No popularity or non-personalised baseline is listed. "CDR
             significantly surpasses baselines in group and bundle recommendations, averaging 18.88% and
             31.92% improvement on the Mafengwo and Youshu datasets respectively" (§4.2). Youshu Recall@20:
             BPR 0.0337, LightGCN 0.0573, best AGFN 0.0981, CDR 0.1299 (+32.42%) (Table 3).
Locators:    §4.1.2; §4.2; Table 3.
```

```text
URL:         https://github.com/foodfaust/CDR (tree at commit ccdbc8f, 23 Jun 2024)
Kind:        primary. CDR authors' artifact.
Establishes: firsthand. data/ contains only mafengwo/ and youshu/, with no Last-FM. No commits after
             23 Jun 2024. The repo has no issues. This confirms the scout's note and the audit's
             footnote 16.
```

```text
URL:         https://arxiv.org/abs/2405.11272 (DCF; v3 28 May 2024, comment "Accepted by KDD 2024")
Kind:        primary for DCF's claims.
Establishes: firsthand.
Paraphrase:  Goal: "to weaken the adverse impact of noisy interactions on model performance" (§4.1.3).
             Uses four backbones (GMF, NeuMF, NGCF, LightGCN). Compares against other training or
             denoising schemes on the same backbones: Normal BCE, WBPR, WRMF, T-CE, DeCA, BOD (§4.1.3).
             "DCF achieves good performance on all backbones and datasets" (§4.2). No claim against
             general-purpose recommenders. Clean test sets filter by dwell time or rating, and the
             split is 8:1:1 (§4.1.1-4.1.2).
Locators:    §4.1.1-4.1.3; §4.2; Table 3.
```

```text
URL:         https://github.com/bruno686/DCF/issues/6
Kind:        primary. A DCF author's own statement, made before the audit.
Establishes: firsthand. The issue "关于超参数选择和可复现性" (on hyperparameter selection and
             reproducibility) was opened by bachml on 8 Jan 2025 after default settings gave results
             "well below the paper". The repo owner bruno686 replied that tuning is needed per dataset
             and backbone, that a student had earlier got mixed results with defaults, and posted
             settings for four configurations (GMF and NeuMF on ML-100K and Adressa). The opener tried
             them and still could not match. The owner then gave hardware details (Titan RTX, CUDA 12.4)
             and a tuning procedure. Closed the same day. These are the four configurations the audit
             reused (§3.2.7 footnote 17).
```

### C. The earlier audits (headline counts)

```text
URL:         https://arxiv.org/abs/1907.06902 (RecSys '19, doi:10.1145/3298689.3347058)
Kind:        primary for the 2019 audit. By Ferrari Dacrema, Cremonesi and Jannach, so the same lab as
             the 2026 preprint.
Establishes: firsthand. The 2019 counts and the criterion behind them.
Paraphrase:  18 deep-learning top-n algorithms from long papers at KDD, SIGIR, WWW and RecSys, 2015-2018.
             "Only 7 of them could be reproduced with reasonable effort." Of those, "6 of them can often
             be outperformed with comparably simple heuristic methods". "The remaining one clearly
             outperformed the baselines but did not consistently outperform a well-tuned non-neural
             linear ranking method" (Abstract). Reproducible meant working source code (only minimal
             modification allowed) plus at least one dataset available with reconstructable splits (§2).
             Table 1: KDD 3/4 (75%), RecSys 1/7 (14%), SIGIR 1/3, WWW 2/4; total 7/18 (39%).
Locators:    Abstract; §2 (reproducibility conditions); Table 1.
```

```text
URL:         https://arxiv.org/abs/1911.07698 (TOIS 39(2), Article 20, Jan 2021, doi:10.1145/3434185)
Kind:        primary for the 2021 audit. Ferrari Dacrema, Boglio, Cremonesi, Jannach; same lab.
Establishes: firsthand.
Paraphrase:  26 relevant papers (2015-2018; KDD, IJCAI, WWW, SIGIR, RecSys, WSDM). 12 (46%) had a
             reproducible setup (Table 1; KDD 3/4). "11 out of the 12 reproducible neural approaches can
             be outperformed by conceptually simple methods" (Abstract). In 8 of the 12, nearest-neighbour
             style methods won. Including linear and MF models, "only 1 out of 12 recent neural methods
             was clearly better than the non-neural baselines", and "only for one of the considered
             datasets" (§1). Baselines were tuned by Bayesian search with Scikit-Optimize, 50 cases per
             algorithm (§3), the same budget the 2026 study uses.
Locators:    Abstract; §1 pp. 20:2-20:3; §2 Table 1; §3 hyperparameter optimisation; §5.1.
```

### D. Outside work on baseline tuning

```text
URL:         https://arxiv.org/abs/1905.01395 (Rendle, Zhang, Koren 2019, "On the Difficulty of Evaluating
             Baselines: A Study on Recommender Systems"; authors at Google)
Kind:        primary, and independent of the Milan/Klagenfurt group.
Establishes: firsthand. Re-running baselines on MovieLens 10M changes the leaderboard.
Paraphrase:  Results reported for baselines on ML10M over five years were "suboptimal". A carefully set
             up SGD matrix factorisation reached RMSE 0.7720 (512-d), against reported RSVD 0.8256 and
             Biased MF 0.803, and beat several newer methods (LLORMA 0.7815, AutoRec 0.782). Bayesian MF
             reached 0.7633, against a previously reported BPMF 0.8197 and the best method ever
             reported, MRMA 0.7634. Stronger classic models reached 0.7485 (§2.1). Conclusion: findings
             "are questionable unless they were obtained on standardized benchmarks where baselines have
             been tuned extensively by the research community" (Abstract).
Locators:    Abstract; §2.1 "Rerunning Baselines"; Figure 1 (reported progress); Figure 2 / Table 1
             (rerun baselines).
```

```text
URL:         https://arxiv.org/abs/2005.09683 (Rendle, Krichene, Zhang, Anderson; RecSys 2020,
             doi:10.1145/3383313.3412488)
Kind:        primary, independent of the Milan/Klagenfurt group.
Establishes: firsthand. With proper hyperparameter selection a dot-product MF beats the NCF paper's MLP
             and NeuMF. "The simple matrix factorization model substantially outperforms NeuMF on all
             metrics and datasets" (§3.4 "Further comparison", Table 1). It adds that MF was one of the
             baselines in [Dacrema 2019], "but our experiment shows a much larger margin". This
             corroborates from outside that a re-tuned old baseline can overturn a published neural win.
Locators:    Abstract; §3 (Fig. 2); §3.4 "Further comparison" and Table 1.
```

```text
URL:         https://arxiv.org/abs/2308.00404 (Anelli, Malitesta, Pomo, Bellogín, Di Sciascio, Di Noia;
             RecSys '23, "Challenging the Myth of Graph Collaborative Filtering"; Politecnico di Bari and
             Universidad Autónoma de Madrid)
Kind:        primary, independent of the Milan/Klagenfurt group. Included because it partly cuts the
             other way.
Establishes: firsthand. Adding UserKNN, ItemKNN, RP3beta and EASE-R to replicated graph-CF models on
             Gowalla, Yelp 2018 and Amazon Book: "none of these baselines gets the best results in any
             of the three datasets". They beat NGCF, DGCF and LightGCN, and RP3beta is second on Yelp
             2018 (§4, Table 4 discussion). It also notes that "none of these baselines were included in
             the original papers".
Locators:    §1 (contributions); §4 Table 4 discussion.
```

## Contradictions

1. **The stage funnel the commission imagines does not exist for most methods.** The angle pictures claimed improvements disappearing stage by stage: did not reproduce, or reproduced and then lost to baselines. In fact Table 2's "Best (paper)" row already puts the published numbers against the tuned baselines. For POGCN (4.5%), DCF (4.2%), RGCL (0.0%) and SCCF (20.8%) the claim fails even if the published numbers are taken as given. Reproduction failure is an additional, separate problem. Only CDR shows a real two-step loss: 33.3% best on paper values (Mafengwo), 0.0% on reruns. SGFCF goes the other way, 62.5% to 75.0%, because overlap removal raised some of its scores (Table 2; Tables 14, 16).
2. **The 2019 comparison is not like-for-like.** In 2019 and 2021, "reproducible" meant code that runs and data that is available (RecSys '19 §2; TOIS §2). In 2026 it means within 2% MARE per metric value. Under the old criterion all seven KDD '24 papers would count as reproducible, since all released runnable code and RGCL's ML-1M setup could be rebuilt. That is 7/7, against 7/18 overall and 3/4 for KDD in 2019. The 2026 authors themselves call artifact availability "encouraging" (§3.1). The comparable finding is the baseline one: 2019 had 1 of 7 that beat the simple baselines without consistently beating a tuned linear method; 2021 had 1 of 12 clearly better, on one dataset; 2026 has 1 of 7 that beats all baselines in most settings. The units also differ: 2019 and 2021 count methods, while 2026 Table 2 shares count metric values.
3. **The 2026 preprint's summary of 2019 is slightly stronger than 2019's own abstract.** The 2026 intro says only "a single model consistently outperformed a set of older, conceptually simpler, but properly tuned baselines". The 2019 abstract says the remaining model "clearly outperformed the baselines but did not consistently outperform a well-tuned non-neural linear ranking method." Cite 2019 in its own words.
4. **The authors' "state-of-the-art claim" framing does not fit DCF.** The audit tests DCF against general baselines, but DCF claims to improve its backbones over other denoising schemes (DCF §4.1.3, §4.2). The audit acknowledges this (§3.2.7 Summary) but did not run the backbones without DCF. So "DCF loses to TopPop" is a finding about the backbone-plus-DCF systems as configured, not a refutation of DCF's stated claim.
5. **RGCL's 100% "significantly behind" is an artifact of the run's configuration.** It comes from a default-hyperparameter run that scored about 87% below the paper (Table 31: Recall@20 0.0378 against a published 0.2901). It is not evidence that a properly configured RGCL loses. The meaningful RGCL finding is narrower: on ML-1M its published numbers sit below EASE-R on all six metrics (Table 31; Best (paper) 0.0%). Even there the split was rebuilt from GroupLens data, and its item count does not match (footnote 15).
6. **Baseline setups differ for reasons other than tuning.** Two cases:
   - POGCN's single-behaviour baselines were trained separately on each behaviour (POGCN §4.2). The audit's baselines are "behavior-agnostic and ignore behavior labels" (§3.2.5), which I read as training on all behaviours pooled. The preprint does not spell out the pooling. The 253% Taobao gap is therefore at least partly about what data a baseline sees.
   - CDR's 5%-train split makes popularity strong. TopPop reaches Youshu Recall@20 0.1905, and several audit baselines collapse to degenerate values (Tables 50-51; §3.2.6). CDR's comparison had no popularity baseline.
   Both still support the commission's "weak baselines" mechanism. Neither is the "untuned defaults" mechanism the authors speculate about in §4.
7. **The tuning is asymmetric, and the asymmetry flatters the proposed methods.** The new methods ran with their authors' released hyperparameters. The baselines got the audit's 50-trial Bayesian search. When the audit applied that same budget to SGFCF, the configurations came out 5-15% weaker, and SGFCF's win share fell from 12/16 to 2/16 (Appendix C.1.1). Read one way, 50 trials under-tunes, so the tuned baselines are a lower bound and the proposed methods' losses are not exaggerated. Read the other way, "properly tuned" in the preprint means a fixed modest budget, not exhaustive tuning.
8. **Simple baselines do not always win.** Anelli et al. (2023) found the classic baselines best on none of three standard datasets once strong graph models (UltraGCN, SGL, GF-CF) were replicated. In the 2026 audit itself, SGFCF and, on MovieLens, BoxGNN beat every tuned baseline. The finding is about these papers' evidence, which the audit says itself: "This does not imply that these methods are ineffective" (§3.1).
9. **The audit's own description of the venue is inconsistent.** The abstract calls KDD "a premier venue for recommender systems research". §1 calls it "one of the leading conferences in data mining and machine learning".
10. **Author responses.** I found none. As of 2026-12-26 there were no issues or comments on the seven repositories mentioning the preprint. BoxGNN and CDR have no issues at all. SGFCF has 3 closed issues (latest closed 16 Dec 2025). SCCF has 1. POGCN has 1. DCF has 6, all closed by Jan 2025. No arXiv revisions of the seven papers after July 2024. A web search for the preprint's title and ID returned only aggregator listings. The pre-audit author statements that bear on the findings are in Sources B: DCF #6, POGCN #1, SGFCF #1 and SCCF #1, in which owners gave tuning advice. The audit reports one email reply in four contacts (CDR, which could not supply LastFM). It does not name the fourth paper it contacted.
11. **An open question in the SGFCF off-by-one.** The bug inflates SGFCF's own published @10 values by 4.6-7.6% on Recall@10 and 2.3-4.5% on NDCG@10 (computed below). In 5 of 8 settings that exceeds SGFCF's claimed Recall@10 margin over its best baseline. Neither SGFCF's paper nor the audit says whether SGFCF's baselines were scored with the same buggy loop, so no source supports saying the bug manufactured the claimed margin. The audit's corrected comparison still finds SGFCF the strongest method.

## Numbers

### Table 2 of the preprint, full (method by stage). Denominator: metric values ("measurements") per method.

| Row | SGFCF | BoxGNN | SCCF | RGCL | POGCN | CDR | DCF |
|---|---|---|---|---|---|---|---|
| Measurements | 16 | 12 | 24 | 6 | 22 | 12 | 48 |
| Available test datasets | 8 | 3 | 4 | 1 (of 5 reported) | 11 behaviour-specific (3 datasets) | 2 (of 3 reported) | 3 (x 4 backbones) |
| Reproducibility (MARE ≤ 2%) | 62.5% | 41.7% | 33.3% | 0.0% | 0.0% | 0.0% | 14.6% |
| Best (paper values vs tuned baselines) | 62.5% | 58.3% | 20.8% | 0.0% | 4.5% | 33.3% | 4.2% |
| Best (audit reruns vs tuned baselines) | 75.0% | 58.3% | 8.3% | 0.0% | 0.0% | 0.0% | 0.0% |
| Significantly best (ours) | 81.3% | 50.0% | 25.0% | 0.0% | 0.0% | 0.0% | 2.1% |
| Significantly behind (ours) | 0.0% | 33.3% | 62.5% | 100.0% | 72.7% | 83.3% | 81.3% |

```text
Owner:  arXiv:2612.20728 Table 2 (§3.1). SGFCF figures use cutoff-corrected @10 (note a).
Scope:  KDD '24 research track, 7 papers; metric values at the paper's own cutoffs; α = 0.05.
```

Researcher check: I parsed the 41 result tables in Appendix C and recomputed every count. The result is identical to Table 2. The counts behind the percentages are SGFCF 10/10/12/13/0 of 16; BoxGNN 5/7/7/6/4 of 12; SCCF 8/5/2/6/15 of 24; RGCL 0/0/0/0/6 of 6; POGCN 0/1/0/0/16 of 22; CDR 0/4/0/0/10 of 12; DCF 7/2/0/1/39 of 48 (order: reproduced / best-paper / best-ours / sig-best / sig-behind).

**Extra stage, researcher-computed (not in the preprint): original code within 2% of the published value.**

Figure: SGFCF 16/16 (trivial by construction: the appendix "paper" row is the original code's corrected output, and §3.2.1 says the unmodified code reproduces the published values exactly); BoxGNN 6/12 (50.0%); SCCF 14/24 (58.3%); RGCL 0/6; POGCN 5/22 (22.7%); CDR 1/12 (8.3%); DCF 13/48 (27.1%).
Owner: computed from "(paper)" and "(original code)" rows of arXiv:2612.20728 Tables 10-64. Label it as the paper's own computation if used.
Scope: single run of original code, released configs. DCF ML-100K original code ran on the leaky released split.

**Reproducibility by tolerance (preprint Figure 1 is an SVG without numeric labels; this is recomputed from the appendix MARE rows; values are rounded to 0.1%, so counts at a threshold can differ by one measurement from the preprint's).**

| Tolerance | 1% | 2% | 3% | 4% | 5% | 6% | 8% | 10% | 15% | 20% |
|---|---|---|---|---|---|---|---|---|---|---|
| SGFCF | 50.0 | 62.5 | 62.5 | 68.8 | 75.0 | 75.0 | 87.5 | 100 | 100 | 100 |
| BoxGNN | 33.3 | 41.7 | 66.7 | 83.3 | 100 | 100 | 100 | 100 | 100 | 100 |
| SCCF | 29.2 | 37.5 | 41.7 | 58.3 | 75.0 | 75.0 | 79.2 | 79.2 | 83.3 | 87.5 |
| RGCL | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| POGCN | 0 | 0 | 18.2 | 22.7 | 31.8 | 40.9 | 72.7 | 81.8 | 81.8 | 86.4 |
| CDR | 0 | 0 | 0 | 0 | 25.0 | 41.7 | 50.0 | 58.3 | 58.3 | 75.0 |
| DCF | 6.2 | 14.6 | 33.3 | 43.8 | 50.0 | 54.2 | 68.8 | 70.8 | 75.0 | 79.2 |

At 2% my SCCF figure (37.5%) is one measurement above Table 2's 33.3%, because Table 34 shows a 2.0% MARE that the authors did not mark reproduced. Use Table 2 for the 2% column. This matches §3.3's prose: BoxGNN reaches 100% at about 4-5%; none of SCCF, RGCL, POGCN, CDR or DCF reaches 100% at 10%.

### Per dataset, one headline metric (chart-ready). Recall@20 where reported, else Recall@10. Values from preprint Appendix C; "vs paper" = (value − published)/published.

| Method | Table | Dataset | Metric | Published | Original code | Audit mean (5 runs) | Best tuned baseline | Best baseline vs published |
|---|---|---|---|---|---|---|---|---|
| SGFCF | 10 | CiteULike dense | R@10 | 0.2655* | 0.2655 | 0.2656 | EASE-R 0.2704 | +1.8% |
| SGFCF | 11 | CiteULike sparse | R@10 | 0.1373* | 0.1373 | 0.1370 | iALS 0.1276 | −7.1% |
| SGFCF | 12 | Gowalla dense | R@10 | 0.1457* | 0.1457 | 0.1457 | MultVAE 0.1408 | −3.4% |
| SGFCF | 13 | Gowalla sparse | R@10 | 0.1653* | 0.1653 | 0.1653 | MultVAE 0.1546 | −6.5% |
| SGFCF | 14 | Yelp dense | R@10 | 0.0940* | 0.0940 | 0.1016 | MultVAE 0.0950 | +1.1% |
| SGFCF | 15 | Yelp sparse | R@10 | 0.0862* | 0.0862 | 0.0827 | MultVAE 0.0765 | −11.3% |
| SGFCF | 16 | Pinterest dense | R@10 | 0.0986* | 0.0986 | 0.1060 | MultVAE 0.1066 | +8.1% |
| SGFCF | 17 | Pinterest sparse | R@10 | 0.1279* | 0.1279 | 0.1256 | MultVAE 0.1194 | −6.6% |
| BoxGNN | 27 | E-Shop | R@20 | 0.5744 | 0.5780 | 0.5734 | SLIM 0.6339 | +10.4% |
| BoxGNN | 28 | LastFM | R@20 | 0.1934 | 0.1893 | 0.1910 | MultVAE 0.1881 | −2.7% |
| BoxGNN | 29 | MovieLens | R@20 | 0.1226 | 0.1216 | 0.1221 | MultVAE 0.1173 | −4.3% |
| RGCL | 31 | MovieLens-1M | R@20 | 0.2901 | 0.0359 | 0.0378 | EASE-R 0.3039 | +4.8% |
| SCCF | 33 | Amazon-Beauty | R@20 | 0.1470 | 0.1473 | 0.1477 | MultVAE 0.1483 | +0.9% |
| SCCF | 34 | Gowalla | R@20 | 0.2185 | 0.2156 | 0.2142 | SLIM 0.2424 | +10.9% |
| SCCF | 35 | Yelp | R@20 | 0.1160 | 0.1110 | 0.1112 | MultVAE 0.1194 | +2.9% |
| SCCF | 36 | Pinterest | R@20 | 0.1776 | 0.1788 | 0.1534 | MultVAE 0.1810 | +1.9% |
| POGCN | 38 | Beibei buy | R@20 | 0.2029 | 0.1856 | 0.1871 | SLIM 0.2169 | +6.9% |
| POGCN | 39 | Beibei cart | R@20 | 0.1542 | 0.1470 | 0.1467 | SLIM 0.1970 | +27.8% |
| POGCN | 40 | Beibei click | R@20 | 0.0935 | 0.0911 | 0.0913 | SLIM 0.1393 | +49.0% |
| POGCN | 41 | Taobao buy | R@20 | 0.0396 | 0.0472 | 0.0422 | RP3beta 0.1398 | +253.0% |
| POGCN | 42 | Taobao cart | R@20 | 0.0555 | 0.0566 | 0.0589 | RP3beta 0.1502 | +170.6% |
| POGCN | 43 | Taobao click | R@20 | 0.0424 | 0.0414 | 0.0403 | RP3beta 0.0915 | +115.8% |
| POGCN | 44 | Taobao favourite | R@20 | 0.0633 | 0.0678 | 0.0584 | RP3beta 0.1452 | +129.4% |
| POGCN | 45 | Tenrec click | R@20 | 0.1627 | 0.1612 | 0.1579 | MultVAE 0.1797 | +10.4% |
| POGCN | 46 | Tenrec follow | R@20 | 0.0697 | 0.0754 | 0.0662 | User KNN 0.0935 | +34.1% |
| POGCN | 47 | Tenrec like | R@20 | 0.1221 | 0.1221 | 0.1285 | EASE-R 0.1440 | +17.9% |
| POGCN | 48 | Tenrec share | R@20 | 0.1324 | 0.2000 | 0.1925 | SLIM 0.2292 | +73.1% |
| CDR | 50 | Mafengwo | R@20 | 0.3833 | 0.3775 | 0.3150 | MultVAE 0.3460 | −9.7% |
| CDR | 51 | Youshu | R@20 | 0.1299 | 0.1220 | 0.1233 | MultVAE 0.1921 (TopPop 0.1905) | +47.9% |
| DCF | 53-56 | Adressa (GMF/NGCF/NeuMF/LightGCN) | R@20 | 0.2183/0.2275/0.3134/0.2274 | 0.2150/0.2245/0.3071/0.2260 | 0.2251/0.2337/0.3285/0.2347 | MultVAE 0.4470 (TopPop 0.3297) | +104.8/+96.5/+42.6/+96.6% |
| DCF | 57-60 | ML-100K (same order) | R@20 | 0.1175/0.1037/0.1210/0.1050 | 0.0645/0.0715/0.0676/0.0685 | 0.1296/0.1382/0.1392/0.1391 | MultVAE 0.2013 | +71.3/+94.1/+66.4/+91.7% |
| DCF | 61-64 | Yelp (same order) | R@20 | 0.0458/0.0503/0.0411/0.0523 | 0.0421/0.0516/0.0395/0.0510 | 0.0422/0.0517/0.0379/0.0516 | MultVAE 0.1134 | +147.6/+125.4/+175.9/+116.8% |

\* SGFCF "published" in this table is the audit's cutoff-corrected value. SGFCF's actual published values are given below. The DCF ML-100K audit means use a corrected split, so they are not comparable to the original-code column. POGCN's Beibei and Tenrec audit runs use regenerated splits and Taobao hyperparameters.

```text
Owner:  arXiv:2612.20728 Appendix C, Tables 10-64 (table number per row).
Scope:  one metric per dataset; full per-metric data is in the appendix tables.
```

### Mechanism: the same baseline as reported in the original paper and as tuned by the audit (SCCF)

| Dataset | Mult-VAE in SCCF paper (R@20) | MultVAE tuned by audit (R@20) | Change | SCCF published (R@20) |
|---|---|---|---|---|
| Beauty | 0.1114 | 0.1483 | +33.1% | 0.1470 |
| Gowalla | 0.1775 | 0.2303 | +29.7% | 0.2185 |
| Yelp | 0.0922 | 0.1194 | +29.5% | 0.1160 |
| Pinterest | 0.1692 | 0.1810 | +7.0% | 0.1776 |

NDCG@20, same order: 0.0541→0.0727 (+34.4%), 0.1008→0.1373 (+36.2%), 0.0559→0.0752 (+34.5%), 0.1010→0.0947 (−6.2%).

```text
Owner:  SCCF arXiv:2406.13996 Table 3 / Table 8 (left); arXiv:2612.20728 Tables 33-36 (right).
Scope:  the same datasets and RecBole 80/10/10 per-user protocol. The audit regenerated the splits with
        SCCF's released procedure and removed Pinterest overlaps, so the data are equivalent, not
        identical. SCCF ran all models with embedding size fixed at 64 (SCCF §6.1.3).
Reading: on Beauty, Gowalla and Yelp the tuned MultVAE moves from below SCCF to above it.
```

### Mechanism: what the original paper's baselines saw (POGCN, Taobao buy, Recall@20)

Figure: in POGCN's paper, LightGCN scores 0.0059, NGCF 0.0054, MF-BPR 0.0013 and NCF 0.0066 (single-behaviour baselines trained separately per behaviour). The best multi-behaviour baseline scores 0.0324 and POGCN 0.0396. In the audit, behaviour-agnostic RP3beta scores 0.1398, SLIM 0.1340 and Item KNN 0.1257.
Owner: POGCN arXiv:2402.07659 Tables 1 and 3 and §4.2; arXiv:2612.20728 Table 41.
Scope: Taobao, released split (the one dataset with a full release), released hyperparameters.

### Mechanism: a missing popularity baseline in a near-cold-start split (CDR, Youshu, Recall@20)

Figure: in CDR's paper, BPR scores 0.0337, LightGCN 0.0573, best baseline AGFN 0.0981 and CDR 0.1299. In the audit, TopPop scores 0.1905 and MultVAE 0.1921. Audit kNN, graph and linear baselines score 0.018-0.023, and EASE-R 0.0232.
Owner: CDR arXiv:2407.05126 Table 3; arXiv:2612.20728 Table 51.
Scope: 5% train / 75% validation / 20% test tuple split, reconstructed from released seeded code.

### SGFCF off-by-one: published @10 vs corrected @10 (researcher-computed)

| Setting | Recall@10 published → corrected | NDCG@10 published → corrected | SGFCF's claimed Improv.% (R / N) |
|---|---|---|---|
| CiteULike x=80% | 0.2797 → 0.2655 (−5.1%) | 0.2663 → 0.2582 (−3.0%) | +9.17 / +8.69 |
| CiteULike x=20% | 0.1478 → 0.1373 (−7.1%) | 0.1542 → 0.1478 (−4.2%) | +3.43 / +1.58 |
| Yelp x=80% | 0.0998 → 0.0940 (−5.8%) | 0.0824 → 0.0798 (−3.2%) | +14.45 / +14.29 |
| Yelp x=20% | 0.0930 → 0.0862 (−7.3%) | 0.0963 → 0.0921 (−4.4%) | +3.56 / +7.60 |
| Pinterest x=80% | 0.1052 → 0.0986 (−6.3%) | 0.0923 → 0.0890 (−3.6%) | +4.80 / +5.36 |
| Pinterest x=20% | 0.1384 → 0.1279 (−7.6%) | 0.1437 → 0.1373 (−4.5%) | +2.44 / +2.42 |
| Gowalla x=80% | 0.1527 → 0.1457 (−4.6%) | 0.1432 → 0.1399 (−2.3%) | +2.97 / +0.00 |
| Gowalla x=20% | 0.1762 → 0.1653 (−6.2%) | 0.1973 → 0.1906 (−3.4%) | +6.92 / +5.85 |

```text
Owner:  published values and Improv.% from SGFCF arXiv:2406.08827 Tables 3-4; corrected values from
        arXiv:2612.20728 Tables 10-17 "SGFCF (paper)" rows.
Scope:  the "Recall" in the audit's SGFCF tables is labelled "Recall Normalized", computed by SGFCF's own
        code with the cutoff fixed, so the two are like-for-like. Whether SGFCF's baselines shared the
        bug is unknown (Contradiction 11).
```

### SGFCF under the audit's own tuning budget

Figure: SGFCF beats all baselines in 12 of 16 measurements with the released hyperparameters and 2 of 16 with the audit's 50-trial re-tuning. Re-tuned configurations are typically 5-15% weaker on test.
Owner: arXiv:2612.20728 Appendix C.1.1 (Tables 10-25).
Scope: 8 dataset-density settings × Recall@10 and NDCG@10.

### Earlier audits

Figure: 7 of 18 reproducible (39%). Of those 7, 6 "can often be outperformed" by simple heuristics, and the remaining one did not consistently beat a tuned linear method. KDD subset: 3 of 4.
Owner: RecSys '19, arXiv:1907.06902, Abstract and Table 1.
Scope: deep-learning top-n papers, KDD/SIGIR/WWW/RecSys long papers, 2015-2018; "reproducible" = runnable code and an available dataset.

Figure: 12 of 26 reproducible (46%). 11 of 12 outperformed by simple methods; 1 of 12 clearly better than non-neural baselines, on one dataset.
Owner: TOIS 2021, arXiv:1911.07698, Abstract, §1, Table 1.
Scope: neural CF papers 2015-2018, six conference series; same criterion; baselines tuned with 50 Bayesian trials.

Figure: 0 of 7 reproduced by 2026's stricter test as whole papers. Per measurement, 0-62.5% (Table 2). By the 2019 criterion, 7 of 7 (researcher's reading, Contradiction 2).
Owner: arXiv:2612.20728 Table 1, Table 2.

### Outside: Rendle et al. 2019, MovieLens 10M RMSE (lower is better)

Figure: RSVD as reported 0.8256; Biased MF as reported 0.803; SGD-MF rerun 0.7720 (512-d) and 0.7756 (64-d); BPMF as reported 0.8197; Bayesian MF rerun 0.7633; best newer method ever reported, MRMA, 0.7634; strongest rerun, a flipped timeSVD++, 0.7485.
Owner: arXiv:1905.01395 §2.1.
Scope: ML10M, global random 90:10 split.

### Artifacts (Table 1 of the preprint, full)

| | SGFCF | BoxGNN | SCCF | RGCL | POGCN | CDR | DCF |
|---|---|---|---|---|---|---|---|
| Method code | Full | Full | Full | Full | Full | Full | Full |
| Data splits | Full | Full | Full | Missing | Full | Partial | Full |
| Method hparams | Full | Full | Full | Partial | Partial | Partial | Partial |
| Baseline code | Missing | Full | Full | Missing | Missing | Missing | Missing |
| Baseline hparams | Missing | Missing | Missing | Missing | Missing | Missing | Missing |

Owner: arXiv:2612.20728 Table 1. Note: Table 1 marks POGCN's splits as "Full" although §3.2.5 says fixed splits were released for Taobao only. The writer should give the prose version.

## Limits

- **No author responses.** I found no public reply from any of the seven teams to the preprint: no repository issues, no arXiv revisions, nothing in a web search as of 2026-12-26. Email exchanges are reported only by the audit (1 reply of 4 contacts) and cannot be checked. The fourth contacted paper is not named.
- **The tuned baselines' configurations.** The preprint gives the search ranges (Tables 3-7) but, in the text I read, not the selected hyperparameters per dataset. The anonymous repository (https://anonymous.4open.science/r/repro-kdd-24/) did not render its file list for me, so I could not verify the selected configurations or rerun anything.
- **How the original papers tuned their baselines.** No paper documents it fully, which is the audit's own Table 1 finding. So "the original baselines were untuned or at defaults" is the audit's speculation (§4) and cannot be shown. What can be shown: fixed embedding size 64 in BoxGNN, SCCF and POGCN; per-behaviour training in POGCN; no popularity baseline in CDR; SCCF's Mult-VAE 7-33% below the audit's tuned MultVAE.
- **Whether SGFCF's baselines were scored with the off-by-one loop.** Unknown (Contradiction 11).
- **How the audit fed multi-behaviour data to its baselines.** It says "behavior-agnostic and ignore behavior labels". That they were trained on pooled interactions is my inference.
- **Whether DCF improves its backbones.** The audit does not test DCF's actual claim (Contradiction 4).
- **Generality.** One venue, one year, the research track only. 7 of 18 recommendation papers in scope, by the authors' count, which I did not verify against the KDD '24 programme.
- **Peer review.** None. The preprint is v1 with an unfilled ACM template.
- **Independence.** The 2019, 2021 and 2026 audits come from the same group, with the same framework and baseline set. Outside corroboration of the general pattern comes from Rendle et al. 2019/2020 (Google). Anelli et al. 2023 shows the pattern is not universal. I found no independent re-check of this specific preprint.
- **Figure 1's exact curve values.** The SVG has no numeric labels. My recomputed table is within one measurement of rounding.

## Source assets

**arXiv:2612.20728 (audit)**
```text
Asset: Table 2, "Summary of reproducibility and benchmark outcomes" (§3.1), with notes a-e.
Shows: every method by stage in one grid: reproducibility, best on paper values, best on reruns,
       significantly best, significantly behind.
Crop:  keep the full grid and the footnotes b and d (RGCL 1 of 5 datasets; CDR 2 of 3), and note a
       (SGFCF cutoff). Without them the RGCL and CDR columns mislead.
```
```text
Asset: Table 1, "Summary of the artifacts released by the papers" (§3.1).
Shows: all seven released method code; none released baseline hyperparameters.
Crop:  the full 5 x 7 grid with the column headers.
```
```text
Asset: Figure 1, reproducibility vs relative-error tolerance (§3.3; SVG at
       https://arxiv.org/html/2612.20728v1/reproducibility_threshold_curves.svg).
Shows: that the 2% cut is not hiding near-misses for most methods; BoxGNN saturates at 4-5%; RGCL stays at 0.
Crop:  the whole plot with legend and axis labels.
```
```text
Asset: Appendix Table 51 (CDR, Youshu) and Table 41 (POGCN, Taobao buy).
Shows: TopPop above CDR; RP3beta at 3.5x POGCN, with paper, original-code and five-seed rows together.
Crop:  keep the baseline rows and the three CDR/POGCN row groups; the MAE/Std rows can go.
```
```text
Asset: Appendix Table 31 (RGCL, MovieLens-1M).
Shows: the paper value next to an original-code run at about 1/8 of it, which is the "missing hyperparameters" failure.
Crop:  keep the RGCL (paper), (original code) and (ours) rows plus EASE-R, SLIM and MultVAE.
```

**SCCF, arXiv:2406.13996**
```text
Asset: Table 3 (main text) or Table 8 (appendix).
Shows: the Mult-VAE numbers SCCF reported. Set beside the audit's Tables 33-36, it is the clearest
       same-baseline-reported-vs-tuned comparison in the record.
Crop:  keep the Mult-VAE and SCCF columns and the dataset/metric labels.
```

**POGCN, arXiv:2402.07659**
```text
Asset: Table 3, "Comparison results with the single behavior recommendation models".
Shows: per-behaviour LightGCN/NGCF at 0.005-0.007 Recall@20 on Taobao buy against POGCN 0.0396.
Crop:  the Taobao block.
```

**CDR, arXiv:2407.05126**
```text
Asset: Table 3, "Comparison of CDR and baselines on group and bundle recommendation datasets".
Shows: the baseline list has no popularity method; Youshu CDR 0.1299 Recall@20 with "Impro." row.
Crop:  the Youshu block.
```

**SGFCF, arXiv:2406.08827**
```text
Asset: Tables 3-4 with the Improv.% row.
Shows: the margins (0-14%) against which the 2.3-7.6% cutoff inflation can be set.
Crop:  the SGFCF and Improv.% rows plus headers.
```

**BoxGNN, arXiv:2406.12020**: Table 2. It shows the E-shop baseline set (best NGCF 0.4976) that the audit's SLIM 0.6339 exceeds. Keep the E-shop columns.

**RGCL, arXiv:2407.10184**: Table 1, ML-1M block, showing the claimed +3.69% Recall@20 over SimGCL. Keep the ML-1M rows and the Improv./p-value columns.

**DCF, arXiv:2405.11272**: None found that carries the argument. Its tables compare denoising schemes, not general recommenders.

**RecSys '19, arXiv:1907.06902**
```text
Asset: Table 1, "Reproducible works ... per conference series from 2015 to 2018".
Shows: 7/18 overall, KDD 3/4, under the artifact-availability criterion.
Crop:  the whole table; caption must keep the criterion or the comparison with 2026 misleads.
```

**TOIS 2021, arXiv:1911.07698**: Table 1 (12/26, KDD 3/4). Same crop rule.

**Rendle et al. 2019, arXiv:1905.01395**
```text
Asset: Figure 1 (reported ML10M progress, inventors vs baselines-run-by-others) and Figure 2 (with
       re-run baselines).
Shows: the mechanism of baseline-driven "progress" outside this lab's work: reported baselines sit well
       above their properly run versions.
Crop:  keep the legend distinguishing inventor-reported, baseline-reported and rerun points.
```

**Rendle et al. 2020, arXiv:2005.09683**: Figure 2 (dot product vs MLP across embedding sizes). Optional context and less direct than the above.

**Anelli et al. 2023, arXiv:2308.00404**: None needed; it is used for a counterpoint in prose.

## Discarded

- https://www.opentrain.ai/papers/keep-defeating-defaults-an-update-to-a-worrying-analysis-of-reproducibility-and--arxiv-2612.20728/ : aggregator summary of the preprint; repeats the abstract and adds nothing firsthand.
- https://arxivsignals.io/papers/2612.20728 and https://readsearch.ai/paper/arxiv/2612.20728v1 : aggregator listings; no commentary from parties to the study.
- https://github.com/JyiHUO/arxiv_daily_recommendation_system/releases/tag/2612.20728 : automated arXiv digest; no content beyond the listing.
- https://github.com/tanatosuu/sgfcf/issues (issues #2 "PGSP issue" and #3 "Why q=k+200 in svd ?") : titles concern a baseline and an SVD parameter; neither concerns the evaluation cutoff or the audit. Issue #1 (Sep 2024, tuning advice from the owner) was read but does not bear on the findings beyond showing owner engagement.
- https://github.com/wu1hong/SCCF/issues/1 : owner tuning advice (Feb 2025: tau grid 0.1-1.0, large batches); read, kept out because it concerns SCCF on new datasets, not the paper's numbers.
- https://github.com/critical88/BoxGNN/issues and https://github.com/foodfaust/CDR/issues : no issues exist; recorded only as the negative result in Contradiction 10.
- https://doi.org/10.1145/3298689.3347058, https://doi.org/10.1145/3434185 and the seven KDD '24 DOIs : ACM returns 403 to automated requests (gated). The arXiv versions were read instead and are the cited copies. The DOIs remain the venue records.
