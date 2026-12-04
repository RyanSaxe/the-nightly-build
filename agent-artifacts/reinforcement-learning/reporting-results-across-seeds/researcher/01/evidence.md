# Evidence: reporting results across seeds (researcher 01)

The sources support every component the commission names. Agarwal et al. (2021) define the IQM as the 25% trimmed mean and recommend percentile-bootstrap intervals; their Atari 100k case study shows reported few-run medians landing far from the many-run value. Henderson et al. (2018, Figure 5) split ten TRPO seeds on HalfCheetah-v1 into two groups of five and get curves that a t-test calls different. Efron (1979) defines the bootstrap, and Efron and Gong (1983) describe the percentile method, attributing it to Efron (1981). Colas et al. (2018) and Patterson et al. (2024) give guidance on choosing the number of runs. The evidence is thin where the lesson works: one environment and few seeds. For that case Agarwal et al. (Figure A.18), Colas et al. (Section 5.1, Figure 6), Patterson et al. (Section 2.6) and Hesterberg (2015, Sections 3.2 and 5.2) all report that the percentile bootstrap interval is too narrow below roughly 10 to 30 runs. Agarwal et al. show the interval working well from 10 runs only for aggregates pooled over 26 games. Patterson et al. also argue that the IQM is mainly useful across environments and can hide DQN's catastrophic-failure runs on a single one. The 1/sqrt(n) shrinkage is sourced for the mean only. The rliable repository was archived on 15 October 2025, though version 1.2.0 is still on PyPI. SciPy 1.18 has `scipy.stats.bootstrap` with `method='percentile'`, but its default method is BCa.

## Sources

### Agarwal et al. 2021, "Deep Reinforcement Learning at the Edge of the Statistical Precipice"

```text
URL:         https://arxiv.org/abs/2108.13264 (v4, 5 Jan 2022, the version read)
             Proceedings: https://proceedings.neurips.cc/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html
             (NeurIPS 34, pp. 29304-29320; the main-text figure numbers match. Appendix figures A.x are in the arXiv version.)
Kind:        primary. The authors (Rishabh Agarwal, Max Schwarzer, Pablo Samuel Castro, Aaron Courville,
             Marc G. Bellemare; Google Research Brain Team and MILA, Universite de Montreal) define the IQM
             recommendation, run the Atari 100k case study and validate the coverage. They are secondary
             where Appendix A.3 restates Colas et al. and Henderson et al.
Establishes: firsthand: the IQM definition, the stratified percentile-bootstrap recommendation, the sampling
             distributions of few-run medians, coverage checks of bootstrap intervals and the rliable release.
Paraphrase:  Few-run point estimates of aggregate scores carry large uncertainty, so the authors recommend
             reporting interval estimates from stratified bootstrap confidence intervals, plus performance
             profiles and the IQM. Stratified means runs are resampled with replacement separately within each
             task. The IQM discards the bottom and top 25% of the combined runs and averages the middle 50%. It
             sits between the mean (0% trimmed) and the median (almost 50% trimmed). It is robust to outlier
             scores, needs fewer runs than the median to detect a given improvement and has much smaller bias.
             The Atari 100k study ran 100 runs per game on 26 games for each algorithm and subsampled 3 to 100
             runs with replacement. Medians reported in papers from 5 to 20 runs "severely overestimate or
             underestimate the expected median" (Fig. 2 caption). For pooled aggregates, percentile intervals
             have the best coverage of four bootstrap methods and are good from N = 10 runs. With 3 runs they
             undercover. Per-task bootstrap intervals for one game's mean need 20-30 runs before coverage
             approaches 95%, and many games stay below nominal even at 30 runs (Fig. A.18).
Locators:    Abstract; Sec. 1 (3-10 runs prevalent; 1000+ GPU days for 5 runs on 50+ games); Table 1 (p. 3);
             Sec. 2 (CI definition; note it uses alpha as the coverage rate); Fig. 2 (p. 4); Sec. 3 "High
             variability in reported results" and "Substantial bias in sample medians", Fig. 3 (p. 5);
             "Statistical concerns cannot be satisfactorily addressed with few runs" and footnote 6 (p. 5);
             Fig. 4 and Fig. 6 (p. 6); Sec. 4.1 (pp. 5-6); Sec. 4.3 and Fig. 8 (p. 7); Sec. 6 (fixing seeds
             does not solve the problem, p. 10); footnote 3 (a run is not the same as a fixed seed, p. 2);
             App. A.2 "Comparing performance of two algorithms" and "Analyzing efficiency and bias of IQM",
             Figs. A.14-A.17 (pp. 19-20); App. A.3 (p. 20); Fig. A.18, Fig. A.19 (p. 21); App. A.5 (pp. 21-22).
Quote:       IQM: "Also called 25% trimmed mean, IQM discards the bottom and top 25% of the runs and calculates
             the mean score of the remaining 50% runs (=⌊NM/2⌋ for N runs each on M tasks)." (Sec. 4.3)
             Coverage: "We find that percentile CIs provide good interval estimates for as few as N = 10 runs
             for both median and IQM scores" (Sec. 4.1). "with 3 runs, bootstrap CIs underestimate the true
             95% CIs" (Fig. 6 caption). "3-5 runs is a small sample size for bootstrapping: on Atari 100k, for
             achieving true coverage close to 95%, such CIs require at least 20-30 runs per task (Figure A.18)
             as opposed to 5-10 runs for stratified bootstrap CIs for aggregate metrics" (App. A.3).
```

### Henderson et al. 2018, "Deep Reinforcement Learning that Matters"

```text
URL:         https://arxiv.org/abs/1709.06560 (v3, 30 Jan 2019, the version read)
             Proceedings: https://ojs.aaai.org/index.php/AAAI/article/view/11694 (AAAI-18, vol. 32 no. 1,
             pp. 3207-3214; Figure 5 is on p. 3211 and has the same caption as arXiv v3 p. 5)
Kind:        primary. Peter Henderson, Riashat Islam, Philip Bachman, Joelle Pineau, Doina Precup and David Meger
             (McGill University; Microsoft Maluuba) ran the seed experiment.
Establishes: firsthand: the split-seed experiment and its t-test; the authors' own bootstrap table and their
             power-analysis suggestion.
Paraphrase:  Section "Random Seeds and Trials": 10 trials of TRPO (OpenAI Baselines implementation) on
             HalfCheetah-v1 with one hyperparameter configuration, varying only the random seed. The trials are
             split into two sets of 5, and each set is averaged. The two mean curves separate, and "the
             variance between runs is enough to create statistically different distributions just from
             varying random seeds." The default protocol elsewhere in the paper is five trials per evaluation
             with preset seeds, and the graphs show mean and standard error across seeds (Experimental
             Analysis). The authors decline to recommend a number of trials and point to bootstrap power
             analysis (Random Seeds and Trials, last lines; Reporting Evaluation Metrics, "Power Analysis").
             Table 3 gives bootstrap means with 95% bounds from 10k iterations using the pivotal method.
Locators:    arXiv v3 p. 5, Fig. 5 and "Results" under Random Seeds and Trials; p. 2 Experimental Analysis
             (five trials, mean and standard error); p. 4 Table 3 caption; Reporting Evaluation Metrics,
             "Confidence Bounds" and "Power Analysis"; Discussion and Conclusion.
Quote:       Fig. 5 caption: "TRPO on HalfCheetah-v1 using the same hyperparameter configurations averaged over
             two sets of 5 different random seeds each. The average 2-sample t-test across entire training
             distribution resulted in t = -9.0916, p = 0.0016."
```

### Colas, Sigaud and Oudeyer 2018, "How Many Random Seeds? Statistical Power Analysis in Deep Reinforcement Learning Experiments"

```text
URL:         https://arxiv.org/abs/1806.08295 (v2, 5 Jul 2018; arXiv only, no proceedings version found)
Kind:        primary for its own experiments and power analysis. Cedric Colas, Olivier Sigaud and Pierre-Yves
             Oudeyer are at INRIA Flowers team, Bordeaux, and Sorbonne Universite ISIR, Paris. Secondary where
             Sec. 1 retells Henderson et al.
Establishes: firsthand: a same-algorithm false positive at 5 seeds per group; a power-analysis worked example
             for choosing N; an empirical false-positive rate for the bootstrap test against N.
Paraphrase:  Example 1 (Sec. 2.1, continued in Sec. 3.2): "Algo1" and "Algo2" on Half-Cheetah, 5 seeds each.
             A run's score is the average over the last 10 evaluation points, which is 100 evaluation episodes.
             Welch's t-test gives p = 0.031, and the bootstrap interval on the difference of means is
             [259, 1564]. Both tests call the difference significant. Both algorithms were the same canonical
             DDPG from OpenAI Baselines, so this was a type-I error. Sec. 3.2 describes the bootstrap test:
             resample each algorithm's runs with replacement B times, difference the means, take the 2.5th and
             97.5th percentiles, and check whether 0 is inside. Sec. 4 (Example 2) chooses N by power analysis
             for Welch's t-test from a 5-seed pilot. Sec. 5.1 (Example 3) draws two splits of size N from 42
             runs of one algorithm and measures how often each test rejects. The bootstrap test rejects about
             10% of the time at N = 5 against a nominal 5%. Sec. 5.2: a 5-run pilot underestimates sigma, which
             leads to choosing too few seeds.
Locators:    Sec. 1 and Fig. 1 (p. 2); Sec. 2.1 Example 1; Sec. 3.2 (pp. 9-10); Sec. 4.1-4.3 and Figs. 3-5
             (pp. 11-14); Sec. 5.1 and Fig. 6 (pp. 15-16); Sec. 5.2, Figs. 7-8 (pp. 16-18); Message 4 (p. 18);
             Sec. 6 "Final recommendations" (p. 19).
Quote:       "In our experiment, the bootstrap confidence interval test should not be used with small sample
             sizes (< 10). Even in this case, the probability of type-I error (≈ 10%) is under-evaluated by the
             test (5%)." (Sec. 5.1) "A bootstrap test should not be used with less than 20 samples." (Message 4)
             "Use the Welch's t-test over the bootstrap confidence interval test." (Final recommendations)
```

### Patterson, Neumann, White and White 2024, "Empirical Design in Reinforcement Learning"

```text
URL:         https://jmlr.org/papers/v25/23-0183.html (JMLR 25(318):1-63, published 10/24)
             arXiv: https://arxiv.org/abs/2304.01315 (v2, 29 Oct 2024, the version read; page numbers below are
             the JMLR page numbers printed in it)
Kind:        primary for its own experiments and recommendations. Andrew Patterson, Samuel Neumann, Martha
             White and Adam White are at the Department of Computing Science and Amii, University of Alberta;
             Martha White and Adam White hold Canada CIFAR AI Chairs. Secondary where it restates Agarwal et
             al.'s IQM definition and reports a "personal communication with authors" about the IQM's intent.
Establishes: firsthand: a bimodal DQN run distribution; worked confidence-interval failures with 10 runs;
             guidance on the number of runs; a caution against using the IQM on one environment.
Paraphrase:  Repeated runs on one environment sample a distribution P(M) of run performance. If it is skewed or
             bimodal, more than a dozen runs may be needed, and the sample mean can mislead (Sec. 2.3, Fig. 4:
             DQN on Mountain Car). Sec. 2.5 contrasts confidence intervals, which shrink as sigma-hat/sqrt(n)
             goes to zero, with tolerance intervals and standard deviations, which do not. It gives the
             percentile bootstrap: resample n per-seed scores with replacement m times (e.g. m = 10,000) and
             report the 0.025 and 0.975 percentiles. It recommends defaulting to the bootstrap but checking the
             distribution. Sec. 2.6: with 10 DQN runs on PuddleWorld, the percentile bootstrap, Student t and
             standard-error intervals miss the true mean. The distribution is long-tailed, with low runs about
             5% of the time. About 20 runs gave accurate bootstrap intervals and about 30 an accurate mean. The
             same section cautions that dropping DQN's catastrophic runs (Lunar Lander, Cliff World) through
             the IQM hides the algorithm's shortcomings, and says "IQM is most usefully applied across
             collections of environments". Sec. 4.4 recommends an interval on the per-seed difference with
             paired seeds (repeated measures). Sec. 7 lists "Averaging over 3 or 5 runs" as a common error.
Locators:    Sec. 2.3 and Fig. 4 (p. 9); Fig. 3a, 30 individual E-Sarsa runs (p. 8); Sec. 2.4 and Fig. 5 (p. 9);
             Sec. 2.5 (pp. 10-12) with t multipliers (p. 11); Sec. 2.6 and Fig. 7 (pp. 12-14); "Key insights:
             evaluating a fully-specified algorithm" items 1, 4, 5 (p. 16); Sec. 4.4 and Fig. 12 (pp. 29-32);
             "Key insights: comparing the performance of multiple algorithms" item 1 (p. 33); Sec. 7
             "Averaging over 3 or 5 runs" (p. 42).
Quote:       "It is clear that in almost all cases 5 runs is insufficient to make strong claims, but even 30
             runs can be insufficient if the distribution is heavily skewed." (Key insights, item 5, p. 16)
             "Generally, IQM is most usefully applied across collections of environments." (Sec. 2.6, p. 14)
```

### Efron 1979, "Bootstrap Methods: Another Look at the Jackknife"

```text
URL:         https://doi.org/10.1214/aos/1176344552 (resolves to Project Euclid; The Annals of Statistics
             7(1):1-26, January 1979; the 1977 Rietz Lecture). Project Euclid returned a bot challenge to
             automated fetches. The text was read from a JSTOR scan hosted on a University of Washington course
             page, which is a fetch route and not the record.
Kind:        primary. Bradley Efron (Stanford University) introduces and names the method.
Establishes: firsthand: the bootstrap's definition and the Monte Carlo way of computing it.
Paraphrase:  For a sample x of size n from an unknown F: (1) build the sample distribution F-hat with mass 1/n
             at each point; (2) draw a bootstrap sample of size n from F-hat, with replacement; (3) approximate
             the sampling distribution of the quantity of interest by its distribution over bootstrap samples.
             "Method 2" approximates that distribution by drawing many bootstrap samples and taking the
             histogram of the recomputed statistic. The paper shows the bootstrap estimating the variance of the
             sample median, a case where the jackknife fails. It does not define the percentile interval;
             Remark D shows how a naive interval built from the bootstrap median can come out reflected.
Locators:    Abstract; Sec. 1 (pp. 1-2); Sec. 2, steps 1-3 (eq. 2.4-2.5) and Methods 1-3 (pp. 2-4);
             Sec. 8, Remarks D-E (pp. 21-22).
Quote:       "A general method, called the 'bootstrap,' is introduced" (abstract).
```

### Efron and Gong 1983, "A Leisurely Look at the Bootstrap, the Jackknife, and Cross-Validation"

```text
URL:         https://doi.org/10.1080/00031305.1983.10483087 (The American Statistician 37(1):36-48). Read from
             a JSTOR scan on a University of Washington course page (fetch route, not the record).
Kind:        primary for the percentile method's description and attribution, since Efron co-authored it and
             describes his own method.
Establishes: firsthand: the percentile method's definition and its source, Efron (1981c) and Chapter 10 of
             Efron (1982).
Paraphrase:  Sec. 5 "Nonparametric confidence intervals": the percentile method takes the 100a and 100(1-a)
             percentiles of the bootstrap histogram as a putative 1-2a central confidence interval (eq. 16).
             It is abbreviated from Efron (1981c), "Nonparametric Standard Errors and Confidence Intervals,"
             Canadian Journal of Statistics 9, and Chapter 10 of Efron (1982, SIAM CBMS-NSF monograph 38). The
             authors call the work "highly speculative, though encouraging" and say the percentile interval
             and its bias-corrected version "sometimes perform poorly".
Locators:    Sec. 5, eq. (16)-(17) and following paragraphs; reference list (Efron 1981c, 1982).
Quote:       "The first, called the percentile method, uses the 100a and 100(1-a) percentiles of the bootstrap
             histogram ... as a putative 1-2a central confidence interval for the unknown parameter" (Sec. 5).
```

Efron (1981c) itself was not opened. Crossref lists it as Canadian Journal of Statistics 9(2):139-158, https://doi.org/10.2307/3314608. Efron and Gong cite pp. 139-172, probably including the discussion. Efron and Tibshirani (1993), *An Introduction to the Bootstrap*, Chapter 13 "Confidence intervals based on bootstrap percentiles", is cited by the SciPy documentation (reference [1]). It was not read.

### Hesterberg 2015, "What Teachers Should Know about the Bootstrap: Resampling in the Undergraduate Statistics Curriculum"

```text
URL:         https://arxiv.org/abs/1411.5279 (v1, 19 Nov 2014; published as The American Statistician
             69(4):371-386, 2015, https://doi.org/10.1080/00031305.2015.1089789)
Kind:        primary for its own narrowness-bias derivation and coverage simulations; Tim Hesterberg (Google)
             analyses the percentile interval from outside its authorship. Secondary on bootstrap history.
Establishes: firsthand: why the percentile interval undercovers at small n, with a table of the effect by n;
             the bootstrap standard error of a mean is sqrt((n-1)/n) * s/sqrt(n).
Paraphrase:  The percentile interval is (q_{a/2}, q_{1-a/2}), the quantiles of the bootstrap statistic
             (Sec. 1.1). For the mean, bootstrap distributions are too narrow by sqrt((n-1)/n) because the
             plug-in variance divides by n (Sec. 3.2). For symmetric data the percentile interval is like using
             z*sigma-hat/sqrt(n) in place of t*s/sqrt(n), and random variation in sample skewness lowers coverage
             further (Sec. 5.2). Table 5 gives the combined one-sided non-coverage of a nominal 95% interval for
             normal data: 0.077 at n = 5, 0.048 at n = 10, 0.036 at n = 20 (nominal 0.025). Section 5.6 finds
             that the percentile interval does poorly at small n, and the bootstrap-t does best. With n points
             there are C(2n-1, n) distinct bootstrap samples when order does not matter (Sec. 2.8). Section 3.6
             reports that Efron and Tibshirani (1993) judged 1000 resamples enough for intervals; Hesterberg
             prefers 10^4 or more.
Locators:    Abstract; Sec. 1.1 Notation; Sec. 2.8; Sec. 3.2 "Sample Mean: Small Sample Size"; Sec. 3.6;
             Sec. 5.2 and Table 5; Sec. 5.3; Sec. 5.6.
Quote:       "Sadly, the common bootstrap percentile interval badly under-covers in small samples" (abstract).
```

### rliable on PyPI and GitHub

```text
URL:         https://pypi.org/project/rliable/ and https://github.com/google-research/rliable
Kind:        primary. The package index and the source distribution are the shipped artifact; the GitHub page
             carries the owner's archive banner.
Establishes: firsthand: the package exists, its latest version and date, current function names and
             signatures, and the repository's archived status.
Paraphrase:  Latest PyPI release 1.2.0, uploaded 12 Aug 2024 (1.1.0 the same day; 1.0.8 in June 2022). It
             declares arch<8.0,>=5.3.1, scipy>=1.7.0, numpy>=1.16.4, seaborn, pandas and absl-py. The 1.2.0
             source distribution was read:
             - rliable.metrics.aggregate_iqm(scores) returns
               scipy.stats.trim_mean(scores, proportiontocut=0.25, axis=None), with scores shaped
               (num_runs x num_tasks).
             - Also in metrics: aggregate_mean, aggregate_median, aggregate_optimality_gap,
               probability_of_improvement.
             - rliable.library.get_interval_estimates(score_dict, func, method='percentile',
               task_bootstrap=False, reps=50000, confidence_interval_size=0.95, random_state=None) returns
               (point_estimates, interval_estimates). The intervals have shape (2 x ...): lower bounds in the
               first row, upper in the second. Methods: 'basic', 'percentile', 'bc', 'bca'. It is built on
               library.StratifiedBootstrap, a subclass of arch's IIDBootstrap.
             - Other functions: library.create_performance_profile and plot_utils.plot_interval_estimates.
             The README example imports `from rliable import library as rly` and calls
             rly.get_interval_estimates(score_dict, aggregate_func, reps=50000), where aggregate_func is a lambda
             returning np.array([metrics.aggregate_median(x), metrics.aggregate_iqm(x), ...]). The GitHub page
             shows "Public archive" and the banner "This repository was archived by the owner on Oct 15, 2025.
             It is now read-only." It was read through WebFetch: direct requests and the GitHub API were refused
             in this session.
Locators:    PyPI JSON (info.version, releases, requires_dist); sdist rliable-1.2.0/rliable/metrics.py
             (aggregate_iqm, l. 61-71) and library.py (get_interval_estimates, l. 211-284); GitHub repository
             header and README "Aggregate metrics with 95% Stratified Bootstrap CIs".
```

### SciPy documentation: scipy.stats.bootstrap and scipy.stats.trim_mean

```text
URL:         https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html
             https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.trim_mean.html
             (both pages headed "SciPy v1.18.0 Manual"; PyPI's latest scipy is 1.18.1, uploaded 21 Aug 2026)
Kind:        primary. The SciPy project documents its own API.
Establishes: firsthand: the bootstrap function exists, its signature, the percentile option, the defaults and
             the trim_mean rounding rule.
Paraphrase:  The signature is bootstrap(data, statistic, *, n_resamples=9999, batch=None, vectorized=None,
             paired=False, axis=0, confidence_level=0.95, alternative='two-sided', method='BCa',
             bootstrap_result=None, rng=None, random_state=None). `data` is a sequence of samples, so one
             sample is passed as (x,). Options for `method` are 'percentile', 'basic' (reverse percentile) and
             'BCa'; the default is 'BCa'. The result has confidence_interval (low, high),
             bootstrap_distribution and standard_error. `rng` replaced `random_state` in 1.15.0. The page
             describes the percentile procedure: resample each sample with replacement at the same size,
             compute the statistic, take the interval symmetric about the median of the bootstrap distribution
             that contains confidence_level of it. trim_mean(a, proportiontocut, axis=0) removes the given
             fraction from each end, rounding the count down.
Locators:    bootstrap page: signature, opening description, "method" and "rng" parameters, Returns,
             References [1]; trim_mean page: "proportiontocut" parameter.
Quote:       "While the 'percentile' method is the most intuitive, it is rarely used in practice." (bootstrap
             page, description) trim_mean: "When the specified proportion does not result in an integer number
             of elements, the number of elements to trim is rounded down."
```

## Contradictions

1. **Percentile bootstrap at few seeds.** The commission makes a percentile bootstrap interval over seeds on one environment the main idea, and the opening case uses three seeds. Every source that measured this case found the interval too narrow:
   - Agarwal et al. find per-game intervals below 95% coverage for many games even at 30 runs (Fig. A.18, App. A.3). Their "good from 10 runs" result covers only aggregates pooled over 26 games (Sec. 4.1, Figs. 6 and A.19).
   - Colas et al. measure a bootstrap-test false-positive rate of about 10% at 5 seeds and say not to use it below 10 (Sec. 5.1) or below 20 (Message 4, Conclusion).
   - Patterson et al. report that the percentile bootstrap fails with 10 DQN runs on PuddleWorld and needed about 20 (Sec. 2.6).
   - Hesterberg derives the narrowness and tabulates it (Sec. 3.2, Table 5).

   With 3 seeds there are C(5,3) = 10 distinct resamples (Hesterberg's count, Sec. 2.8). A resampled mean cannot leave [min, max] of the three scores, so neither can the percentile interval of the mean. That bound is this record's arithmetic, not a quoted source. The sources do not overturn the angle that a report needs individual runs and an interval. They do say a percentile interval from 3 to 5 seeds overstates certainty, so a writer who presents it as a valid 95% interval at that n contradicts all four.

2. **Which test or interval to prefer.** Colas et al. recommend Welch's t-test over the bootstrap (Final recommendations). Patterson et al. recommend defaulting to the bootstrap and checking whether a t interval's assumptions hold (Sec. 2.5). Agarwal et al. prefer percentile intervals to basic, bc and bca for aggregates (Fig. 6, App. A.5), and they avoid significance tests altogether (Remark, Sec. 2). SciPy defaults to BCa and calls the percentile method "rarely used in practice". Hesterberg finds the bootstrap-t most accurate at small n (Sec. 5.6). Henderson et al.'s own Table 3 used the pivotal (basic) method, not the percentile method.

3. **IQM on one environment.** Agarwal et al. motivate the IQM by outlier tasks in a suite and by statistical efficiency across combined runs (Sec. 4.3). Patterson et al. say the IQM is "most usefully applied across collections of environments". On a single environment, it can drop exactly the catastrophic DQN runs a report should show (Sec. 2.6, p. 14). Patterson et al.'s claim about the IQM's original intent rests on "personal communication with authors" and is unconfirmed by Agarwal et al.'s text. For a lesson on one environment, the IQM is a different quantity from the mean, and these sources do not show it to be a better estimate of the mean.

4. **IQM count at small n.** Agarwal et al. write the IQM as the mean of ⌊NM/2⌋ runs. rliable's aggregate_iqm calls scipy.stats.trim_mean(..., 0.25), which trims ⌊0.25·n⌋ from each end. At n = 10 the paper's count is 5 runs and rliable averages the middle 6. At n = 3 rliable trims nothing and returns the mean, while ⌊3/2⌋ = 1 is the median. At n = 4 rliable returns the mean of the middle two, which equals the median. These counts are this record's arithmetic from the two definitions.

5. **Percentile-interval formulas with typos.**
   - Agarwal et al. App. A.5 writes the percentile interval as (θ*_(1−α/2), θ*_(α/2)), with the bounds in reverse order, and Sec. 2 uses α for the coverage rate.
   - Colas et al. Sec. 3.2 writes "the 100·α/2 and 100·(1−α)/2 percentiles", which should read 100·(1−α/2).
   - The standard form is [θ*_(α/2), θ*_(1−α/2)] with α = 1 − confidence, as in Hesterberg Sec. 1.1, Patterson et al. Sec. 2.5 (0.025 and 0.975) and Agarwal et al.'s own footnote 6 ([2.5th, 97.5th]).

6. **Henderson as retold by Colas.** Colas et al. Sec. 1 says "all the deep RL papers reviewed by Henderson et al. (theirs included) used 5 seeds or less." Henderson et al. say only that it "is not uncommon" for papers to report top-N trials or to average fewer than 5 trials, and they cite specific papers. Henderson's own default is five trials. Cite Henderson for what Henderson found.

7. **Unit of Henderson's t-test.** The Fig. 5 caption reports "the average 2-sample t-test across entire training distribution". It does not say the test compared per-seed final scores. Colas et al.'s Example 1 compares per-seed final scores, the per-seed scalar the lesson's bootstrap uses. This point is a reading of the caption, not a published critique.

8. **Patterson et al. text against figures.** These are minor, but they matter if a number is quoted:
   - Sec. 2.6 says "four of the confidence intervals" fail on PuddleWorld. Fig. 7a shows four intervals, one of them the Bernstein interval, which the next paragraph says does capture the mean.
   - Sec. 2.3 says some agents reach −250 on Mountain Car. Fig. 4's second mode reads near −310 on its axis, a chart reading.
   - Sec. 2.5 says Fig. 6 uses "the same data as in the last section" (50 runs). The Fig. 6 caption says 30 runs.

9. **Status of rliable.** It is still installable from PyPI as 1.2.0, but its repository has been read-only since 15 October 2025. It pins arch<8.0 while arch's latest release is 9.0.0, so an install resolves an older arch, and whether that works with current NumPy was not tested. The docstring of get_interval_estimates names `metrics.aggregate_IQM`, but the function is `aggregate_iqm`.

## Numbers

```text
Figure: TRPO on HalfCheetah-v1, 10 seeds with one configuration, split 5 and 5; t = -9.0916, p = 0.0016
Owner:  Henderson et al. 2018, Fig. 5 caption
Scope:  two groups of 5 seeds; training to 2 x 10^6 timesteps; test "across entire training distribution"

Figure: group mean returns at 2 x 10^6 steps about 4000 and about 2700 (chart reading, shading is standard error)
Owner:  Henderson et al. 2018, Fig. 5
Scope:  same as above; read off the plot, not tabulated

Figure: same DDPG twice, 5 seeds each: Welch p = 0.031; bootstrap 95% CI on the difference [259, 1564]
Owner:  Colas et al. 2018, Sec. 3.2 (Example 1 continued)
Scope:  Half-Cheetah; score = mean of the last 10 evaluation points (100 episodes) per seed

Figure: bootstrap-test false-positive rate about 10% at N = 5 seeds per group (nominal 5%)
Owner:  Colas et al. 2018, Sec. 5.1 text and Fig. 6
Scope:  splits of size N from 42 runs of one DDPG variant, N = 2 to 21; Fig. 6 curve reads about 0.32 at
        N = 2-3, about 0.15 at N = 4, about 0.07 near N = 20 (chart readings)

Figure: power example: means 3523 vs 4905, s = 1341 vs 990 at n = 5; beta = 0.51 at N = 5; beta = 0.19 at N = 10
Owner:  Colas et al. 2018, Sec. 4.1-4.2 (Example 2)
Scope:  DDPG action vs parameter perturbation, Half-Cheetah, Welch's t-test, alpha = 0.05, effect = 1382

Figure: at N = 10: means 3690 vs 5323, s = 1086 vs 1454; Welch p = 0.0037; bootstrap CI [732, 2612]
Owner:  Colas et al. 2018, Sec. 4.3
Scope:  same comparison, fresh 10 seeds per algorithm

Figure: a 0.40 underestimate of sigma leads to choosing N = 7 where N = 17 is needed (effect 0.9, beta = 0.2)
Owner:  Colas et al. 2018, Sec. 5.2, Fig. 8
Scope:  two normal distributions with sigma = 1; the 0.40 error is mean minus one std of s at n = 5

Figure: reported medians from 5 runs (DER, OTR, DrQ), 10 (SPR) and 20 (CURL) vs their 100-run sampling distributions
Owner:  Agarwal et al. 2021, Fig. 2 left (p. 4)
Scope:  Atari 100k, 26 games, 100 runs per game; 100,000 subsampled sets of N runs drawn with replacement

Figure: SPR's median shifts +0.03 between 5 and 100 runs, about 36% of its +0.08 mean improvement over DrQ(ε)
Owner:  Agarwal et al. 2021, Sec. 3 and Fig. 3 (p. 5)
Scope:  human-normalized median of task means; expected value over 100,000 subsamples

Figure: expected-score change from 3 to 100 runs for SPR: median 0.05 points, IQM 0.006 points
Owner:  Agarwal et al. 2021, Fig. A.17 caption (p. 20)
Scope:  human-normalized, Atari 100k

Figure: median CIs need 50-100 runs on Atari 100k, against the "folk wisdom" of 20-30
Owner:  Agarwal et al. 2021, Sec. 3 (p. 5), with Fig. 2 right
Scope:  95% CIs on sample medians (m/n bootstrap, footnote 6)

Figure: median detects a +25% lift only at 25 runs and a +10% lift at 100 runs; at 0% lift, 20% deviations remain at 100 runs
Owner:  Agarwal et al. 2021, Sec. 3 and Fig. 4 (pp. 5-6)
Scope:  SPR against an artificially inflated copy of itself; IQM needs fewer runs (Fig. 4 right)

Figure: with 5 runs, median improvement DrQ(ε) over DER in (0.01, 0.21); SPR over DrQ in (-0.09, 0.18)
Owner:  Agarwal et al. 2021, App. A.2 "Comparing performance of two algorithms" (p. 19)
Scope:  95% CI of the difference of human-normalized medians

Figure: percentile CIs good from N = 10 runs for pooled median and IQM; undercover at N = 3
Owner:  Agarwal et al. 2021, Sec. 4.1 and Fig. 6 (p. 6)
Scope:  DER, aggregate over 26 games; true coverage from 10,000 sets of K runs drawn without replacement from 200

Figure: per-game bootstrap CIs need at least 20-30 runs per task for coverage close to 95%; many games stay below even at 30
Owner:  Agarwal et al. 2021, App. A.3 (p. 20) and Fig. A.18 (p. 21)
Scope:  DER, per-game mean score, 26 games, Atari 100k

Figure: bootstrap resamples used: 50,000 for aggregate metrics; 2,000 for pointwise bands
Owner:  Agarwal et al. 2021, App. A.5 "Number of bootstrap re-samples" (p. 22)
Scope:  their reported analyses; rliable's get_interval_estimates default reps = 50000

Figure: 3-10 runs prevalent; 5 runs on 50+ Atari games under the standard protocol needs more than 1000 GPU training days
Owner:  Agarwal et al. 2021, Sec. 1 (p. 2)
Scope:  deep RL literature as surveyed in Fig. 1

Figure: t multiplier for a 95% interval: 4.303 at n = 3, 2.262 at n = 10, 1.962 at n = 1000
Owner:  Patterson et al. 2024, Sec. 2.5 (p. 11)
Scope:  Student-t interval M ± t * sigma-hat/sqrt(n), which shrinks as sigma-hat/sqrt(n)

Figure: 10 DQN runs on PuddleWorld: the 10-run mean is far from the true mean; about 20 runs give accurate bootstrap CIs, about 30 an accurate mean
Owner:  Patterson et al. 2024, Sec. 2.6 and Fig. 7 (pp. 13-14)
Scope:  "true" mean estimated from 250 runs; low-return tail about 5% of runs; P(all 10 runs in the upper mode) about 60%

Figure: detecting a DQN difference needed up to 1000 runs with the sample Bernstein interval vs 30 with the percentile bootstrap
Owner:  Patterson et al. 2024, Sec. 2.6 (p. 13)
Scope:  PuddleWorld, DQN against an alternative algorithm

Figure: DQN on Mountain Car: the most likely final return is about -450, the sample mean about -425, with a second mode
Owner:  Patterson et al. 2024, Sec. 2.3 and Fig. 4 (p. 9)
Scope:  1000 independent DQN agents, step size 2^-9, return after 100,000 steps, Gaussian KDE

Figure: one-sided non-coverage of a nominal 95% interval (x-bar ± z * sigma-hat/sqrt(n)): 0.077 at n = 5, 0.048 at n = 10, 0.036 at n = 20 (nominal 0.025)
Owner:  Hesterberg 2015, Table 5 (Sec. 5.2)
Scope:  normal data; the percentile interval behaves like this interval for symmetric data and does worse
        because of skewness noise. Doubling for two-sided coverage gives about 85%, 90% and 93% (this
        record's arithmetic).

Figure: bootstrap standard error of a mean = sqrt((n-1)/n) * s/sqrt(n); the factor is 0.894 at n = 5, 0.949 at n = 10
Owner:  Hesterberg 2015, Sec. 3.2 and Table 5
Scope:  plug-in variance; the factor applies per stratum or per sample in two-sample comparisons

Figure: rliable 1.2.0, uploaded to PyPI 12 Aug 2024; GitHub repository archived 15 Oct 2025
Owner:  PyPI JSON for rliable; github.com/google-research/rliable banner
Scope:  checked 4 Dec 2026

Figure: scipy.stats.bootstrap defaults: n_resamples = 9999, confidence_level = 0.95, method = 'BCa'
Owner:  SciPy v1.18.0 documentation
Scope:  current stable docs as of 4 Dec 2026 (PyPI latest scipy 1.18.1)
```

## Limits

- The 1/sqrt(n) shrinkage is sourced only for intervals on the mean: Patterson et al. Sec. 2.5 for the t interval, Hesterberg Sec. 3.2 for the bootstrap standard error. No source states the rate for IQM or median intervals. Agarwal et al. show them narrowing with N (Fig. 2 right) without a rate. The lesson's run has to show it.
- No source gives the closed-form rule for seeds needed to resolve a gap Δ, such as n ≈ (2·z·σ/Δ)². Colas et al. give the Welch's t power computation (Sec. 4, eq. 8), Henderson et al. and Agarwal et al. describe lift experiments, and Patterson et al. say the required number "depends on your performance distribution". The lesson has to derive the rule from σ/sqrt(n).
- No source measures percentile-bootstrap coverage for a small DQN on a toy environment with 3 to 20 seeds. The nearest are Atari 100k DER per game (Agarwal et al. Fig. A.18), DDPG on Half-Cheetah (Colas et al. Fig. 6) and DQN on PuddleWorld (Patterson et al. Sec. 2.6). The lesson's coverage claim at its own n has to come from its own run.
- rliable and scipy.stats.bootstrap were not executed. A smoke test in an isolated uv environment was refused by this session's permission classifier. The function names and signatures come from the rliable 1.2.0 source distribution and the SciPy 1.18.0 documentation. Whether rliable 1.2.0 installs and runs with current NumPy, given its arch<8.0 pin, is unverified.
- The percentile method's original paper, Efron (1981c, Canadian Journal of Statistics), was not opened. Efron and Tibshirani (1993, Ch. 13) was not opened either. The attribution rests on Efron and Gong (1983, Sec. 5), Efron's own account.
- The two group curves in Henderson et al.'s Fig. 5 (about 4000 and about 2700 at 2M steps) and most points of Colas et al.'s Fig. 6 are chart readings, not printed numbers.
- Henderson et al. do not say how the 10 seeds were assigned to the two groups or whether the split was chosen.

## Source assets

```text
Asset: Agarwal et al. Fig. 2, left panel (arXiv v4 p. 4): histograms of the median human-normalized score from 100,000 resampled sets of N runs per algorithm, with dashed lines at each paper's reported median
Shows: a point estimate from 5-20 runs is one draw from a wide distribution, and some reported values sit in its tails
Crop:  keep the legend (algorithm names and "Reported" dashed line), both axes and the caption's run counts (N = 5, 10, 20); the right panel can be dropped

Asset: Agarwal et al. Fig. 2, right panel (p. 4): 95% CIs of median and IQM for N = 3, 5, 10, 25, 50, 100 runs
Shows: interval width shrinking with the number of runs, and IQM intervals narrower than median intervals at every N
Crop:  keep both columns (Median, IQM) and the N labels on the left axis

Asset: Agarwal et al. Fig. 6 (p. 6): true coverage and average width of 95% CIs for basic, bc, bca and percentile methods against the number of runs, median and IQM
Shows: percentile intervals reach nominal coverage from about 10 runs for pooled aggregates and fall short at 3
Crop:  keep the coverage panel with its 95% reference and the method legend; the caption must stay with it, since the figure is about aggregates over 26 games

Asset: Agarwal et al. Fig. A.18 (p. 21): per-game true coverage of 95% bootstrap CIs for the mean against runs, one panel per method
Shows: for a single task, coverage stays below 95% for many games even at 30 runs
Crop:  keep the "percentile" panel, its axes (3 to 100 runs, 50% to 100% coverage) and the caption

Asset: Agarwal et al. Fig. 8 (p. 7): a performance profile with the IQM drawn as a shaded region
Shows: the IQM as the area of the middle half of the score distribution
Crop:  keep the shaded IQM region and the axis labels; the optimality-gap region is a mention-only topic and can be omitted

Asset: Henderson et al. Fig. 5 (arXiv v3 p. 5; AAAI p. 3211): two mean learning curves with standard-error bands, each from 5 seeds of the same TRPO configuration on HalfCheetah-v1
Shows: two groups of five seeds of one algorithm separating by roughly 1300 return by 2M steps
Crop:  keep the title "HalfCheetah-v1 (TRPO, Different Random Seeds)", both axes, the legend and the caption with the t-test result

Asset: Colas et al. Fig. 6 (p. 16): empirical false-positive rate against sample size N for Welch's t-test and the bootstrap test, with the 5% line
Shows: the bootstrap test rejects a true null far more often than 5% when N is small
Crop:  keep both curves, the dashed alpha line and the N axis from 2 to 21

Asset: Colas et al. Fig. 1 (p. 2): Algo1 vs Algo2 learning curves with 95% CIs over 5 seeds on Half-Cheetah
Shows: two curves with little overlap that come from the same DDPG implementation (revealed in Sec. 3.2)
Crop:  keep both curves and the CI bands; the reveal is in the text, so the caption must not be cropped into a claim of difference

Asset: Patterson et al. Fig. 4 (p. 9): kernel density of DQN's final return on Mountain Car from 1000 agents, with the mean marked
Shows: a bimodal run distribution whose mean sits between the modes, the case where mean, median and IQM disagree
Crop:  keep the density curve, the vertical mean line and the return axis

Asset: Patterson et al. Fig. 7 (p. 13): Bernstein, percentile bootstrap, Student-t and standard-error intervals for DQN's mean on PuddleWorld at 10 and at 50 runs, with the true mean as a dotted line
Shows: at 10 runs the percentile bootstrap interval misses the true mean; at 50 runs it covers it
Crop:  keep both panels (a) and (b), the "Mean" dotted line and the interval labels

Asset: Patterson et al. Fig. 3a (p. 8): 30 individual E-Sarsa learning curves with their mean
Shows: plotting every run next to the mean
Crop:  keep panel (a) only; panel (b) is rat data

Asset: Efron 1979
Shows: None found. The paper has tables and no figure of the resampling procedure.

Asset: Efron and Gong 1983, Fig. 2 (law-school correlation bootstrap histogram against the normal-theory density)
Shows: an asymmetric bootstrap histogram, the motivation for the percentile interval
Crop:  not recommended; the example is about a correlation coefficient and needs its own setup to read

Asset: Hesterberg 2015, Table 5 (Sec. 5.2): narrowness factor, z/t ratio and resulting one-sided non-coverage for n = 5, 10, 20, 40, 80
Shows: how far below nominal a percentile-like interval falls at small n
Crop:  keep columns 1, 2 and 4 with the caption; column 5 (expanded-percentile adjustment) is outside the lesson

Asset: rliable and SciPy documentation pages
Shows: None found. They are API references with no visual evidence.
```

## Discarded

```text
https://projecteuclid.org/journals/annals-of-statistics/volume-7/issue-1/Bootstrap-Methods-Another-Look-at-the-Jackknife/10.1214/aos/1176344552.full: returned a bot challenge to curl and WebFetch. This is a fetch failure, not a rejection; the record cites the DOI that resolves to this page, and the text was read from a JSTOR scan.
https://sites.stat.washington.edu/courses/stat527/s13/readings/ann_stat1979.pdf and .../EfronGong_am_stat1983.pdf: used only to read the text; course-hosted copies, so they are not recorded as the documents' addresses.
```
