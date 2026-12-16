# Evidence: reinforcement-learning/tuning-and-evaluation-seeds (researcher 01)

The sources hold up the commission's mechanism and procedure. Smith and Winkler
(2006) prove that the alternative with the highest estimate is overestimated on
average even when every estimate is unbiased. They tabulate the overestimate for
k equal alternatives, and it matches Harter's (1961) expected maximum of k
standard normals: 0.56σ at k = 2, 0.85σ at 3, 1.16σ at 5, 1.54σ at 10. Patterson,
Neumann, White and White (2024) name the same effect "maximization bias" when
tuning RL hyperparameters, link it to Q-learning, and describe the two-stage fix:
choose on one set of seeds, then report the winner's score on new seeds. Agarwal et
al. (2021) show it inflating a published Atari 100k result: a maximum taken over
eight configurations with three runs each. Bergstra and Bengio (2012) give the
validation/test separation and the case for random search. Three findings qualify
the angle, and the writer needs all three. (1) Patterson et al. say fresh-seed
scoring is unbiased for the *chosen* configuration but tends to *underestimate*
the best configuration's score, and the narrow interval it gives is
overconfident. The page must say "the chosen configuration's score", never "the
best configuration's score". (2) The formula σ·E[max of k] assumes independent
estimates whose true means are equal. The course's runner gives every
configuration the same seeds, and the reset stream fixes the start cells, so the
configurations' means are probably positively correlated. Smith and Winkler show
that correlation, like a gap between true means, shrinks the bias. (3) The course's
Q-learner has no constant step size α. It uses count[s, a]^−0.7, so "search α"
means either changing the learner or searching the exponent. The evidence is
thin in one place: none of the RL sources reports a measured tuning-seed versus
fresh-seed gap on a small tabular task, so the lesson's run is the only
evidence of its size here.

## Sources

### Order statistics: expected maximum of k normals

```text
URL:         https://doi.org/10.1093/biomet/48.1-2.151 (Biometrika; publisher page returns 403 = gated; also at https://www.jstor.org/stable/2333139). Read from an OCR scan of the journal pages hosted at https://www.gwern.net/doc/statistics/order/1961-harter.pdf; cite the DOI, not the scan.
Kind:        primary. Harter computed the table himself (ERA 1103A numerical integration) and owns the values.
Establishes: E[kth largest of n iid N(0,1)] to five decimals, n = 2(1)100(25)250(50)400. Firsthand.
Paraphrase:  The tabled values are the expected values of the kth largest normal deviate in a sample of size n from N(0, 1). Values computed by integration at step h = 0.05 are accurate to within a unit in the fifth decimal place.
Locators:    H. Leon Harter, "Expected values of normal order statistics", Biometrika 48(1/2), 1961, pp. 151-165. Section 2 (computation, p. 157); Table 1, row k = 1 (pp. 158-164).
Quote:       "Tabular values are the expected values of the kth largest normal deviate for a sample of size n from N(0, 1)" (Table 1 note, p. 157).
```

The OCR scan has misread digits (for example "2-:06967"). I checked 14 of the k = 1
values below by numerical integration of k·x·Φ(x)^(k−1)·φ(x) (numpy, trapezoid,
x from −9 to 9). All 14 match to five decimals. The writer can print the same
check in a few lines and cite Harter as the reference value.

### Smith and Winkler, "The Optimizer's Curse"

```text
URL:         https://doi.org/10.1287/mnsc.1050.0451 (INFORMS page returns 403 = gated). Read from a scan of the journal pages at https://www.gwern.net/doc/statistics/decision/2006-smith.pdf; cite the DOI.
Kind:        primary. The authors' own proposition, proof and simulations.
Establishes: (a) Choosing the largest of several conditionally unbiased estimates gives an estimate whose expectation is at least the chosen alternative's true value, and strictly more when the wrong alternative can be chosen. (b) For k equal true values and iid N(0,1) errors the expected overestimate is E[max of k standard normals]. (c) Separation between true values and positive correlation among the estimates both reduce it. (d) The effect is the same family as the winner's curse.
Paraphrase:  James E. Smith and Robert L. Winkler, Fuqua School of Business, Duke University. With three alternatives of true value 0 and estimates N(0,1), choosing the highest estimate is choosing the maximum of three standard normal draws, whose mean is 0.85. The expected disappointment is therefore 85% of the estimates' standard deviation, and the result is scale and location invariant. It grows "at a diminishing rate" with the number of alternatives: 103% at four, 154% at ten. Proposition 1: if E[Vi | μ] = μi for all i and i* is the alternative with the largest estimate, then E[μi* − Vi*] ≤ 0, with strict inequality if there is some chance of choosing the "wrong" alternative. Positive correlation among the estimates decreases the expected disappointment. With two equal alternatives and perfectly correlated estimates the chosen estimate is unbiased.
Locators:    Management Science 52(3), March 2006, pp. 311-322. Abstract p. 311; §2.1 "Some Prototypical Examples" and Figure 1, p. 312; Figure 2 table (n = 1 to 10), p. 313; Figure 3 (separation Δ), p. 313; correlation discussion, Table 1 and Table 2, pp. 313-314; §2.3 Proposition 1 and proof, p. 315; §4 "Related Biases and 'Curses'" (winner's curse), p. 320.
Quote:       "we should expect the value of the chosen alternative to be less than its estimate, even if the value estimates are unbiased" (abstract, p. 311).
Quote:       "This curse is analogous to the winner's curse (Capen et al. 1971, Thaler 1992), but potentially affects all kinds of intelligent decision making—attempts to optimize based on imperfect estimates—not just competitive bidding problems." (§1, p. 311)
```

```text
URL:         https://jimsmith.host.dartmouth.edu/wp-content/uploads/2022/04/pds_correction.pdf
Kind:        primary. The authors' own correction, hosted on Smith's current faculty site.
Establishes: The "expected disappointment" column of Figure 3 (three alternatives at −Δ, 0, +Δ) in the 2006 paper is wrong because of a simulation error. Gives corrected values.
Paraphrase:  Dated February 9, 2007. The qualitative point stands: the expected disappointment decreases with separation Δ. But the corrected values are "substantially larger" and decrease more slowly than the paper shows. Δ = 0 is unchanged at 0.85, and the probability-of-correct-choice column was right.
Locators:    single page, table.
```

Writer: if Figure 3's numbers are used, use the corrected column (Numbers below).
The Figure 2 values for equal true values are not affected.

### Patterson, Neumann, White and White, "Empirical Design in Reinforcement Learning"

```text
URL:         https://jmlr.org/papers/v25/23-0183.html (PDF https://www.jmlr.org/papers/volume25/23-0183/23-0183.pdf, 200)
Kind:        primary for the RL methodology claims. The authors make the recommendations and propose the bootstrapped procedure. Secondary for the Q-learning analogy, which they state but do not derive.
Establishes: (a) Tuning hyperparameters for best performance and reporting the best sample mean is biased upward ("maximization bias"), and the bias grows with the number of configurations tried. (b) The two-stage procedure, which selects on one set of seeds and reports the winner's mean on a new, larger set, gives an unbiased estimate for the chosen configuration. (c) Caveat: it underestimates the best configuration's performance and is overconfident. (d) Their recommendation is to avoid reporting best-hyperparameter performance in general. (e) The seed is not a tunable hyperparameter. (f) HARKing, re-running until your algorithm wins, is a common error.
Paraphrase:  Andrew Patterson, Samuel Neumann, Martha White, Adam White, Department of Computing Science and Amii, University of Alberta (Martha White and Adam White hold Canada CIFAR AI Chairs). JMLR 25 (2024), pp. 1-63. h is a configuration and G is performance. max_h Ḡ_h estimates max_h E[G | h] and is biased because E[max_h Ḡ_h] ≥ max_h E[Ḡ_h]. With two equal configurations, if one sample mean comes out high, maximizing reports an overestimate. With 100 or 1000 identical configurations, the chance of overestimating at least one rises, so an author can "report increasingly higher performance by increasing the number of hyperparameter configurations" without changing the algorithm. In the two-stage approach the researcher sweeps, picks the best, re-evaluates it "with a new set of random seeds—typically far more random seeds than originally used", and reports only the second stage. Their remedy for the caveat is to repeat sweep-then-maximize on fresh seeds, or to bootstrap it: resample N of N runs per configuration, take the maximizing mean, and repeat.
Locators:    Figure 1 (two-stage workflow flowchart), p. 3. §3.2 "Reporting Idealized Performance", paragraph "Maximization bias", pp. 21-22. Paragraph "Issues with the typical two-stage approach", p. 22. Paragraph "A new approach: bootstrapped two-stage tuning", pp. 22-23. "Key insights: dealing with hyperparameters", item 6, p. 25. "Key insights: comparing the performance of multiple algorithms", item 1, p. 33. §7 "Common errors", "HARK'ing", p. 43. Appendix D.3 "Why can't we just use cross-validation?", pp. 55-56.
Quote:       "This estimate if prone to maximization bias, because E[max_h Ḡ_h] ≥ max_h E[Ḡ_h] = max_h E[G | h]." (p. 21; "if" is the paper's typo for "is")
Quote:       "This is similar to maximization bias we see in Q-learning!" (p. 21)
Quote:       "This approach provides an unbiased, confident estimate of performance for that chosen hyperparameter configuration" (p. 22)
Quote:       "this two-stage approach is likely to underestimate the maximum performance and is overconfident in its estimate." (p. 22)
Quote:       "Regardless, the two-stage approach is a reasonable place to start and is much better than one-stage tuning or “tuning by hand"—both common in the literature." (p. 22)
Quote:       "Remember, the seed is NOT a tuneable hyperparameter." (p. 33)
Quote:       "continually re-running the experiment (possibly on different environments each time) until your algorithm wins." (HARK'ing, p. 43)
```

Earlier lessons already cite this paper: Section 4.4 and Section 7 in
`one-change-at-a-time`, Sections 2.5, 2.6 and 4.4 in
`reporting-results-across-seeds`. Section 3.2 is new to the course.

### Agarwal et al., "Deep Reinforcement Learning at the Edge of the Statistical Precipice"

```text
URL:         https://arxiv.org/abs/2108.13264 (v4 PDF read)
Kind:        primary. The authors ran the DER re-evaluation under SUNRISE's protocol themselves.
Establishes: A maximum over hyperparameter configurations inside an evaluation biases scores upward. On Atari 100k, much of SUNRISE's reported gain over DER comes from taking the best of eight configurations (three runs each) per game. Applying the same protocol to DER with a dummy hyperparameter reproduces most of it.
Paraphrase:  Rishabh Agarwal, Max Schwarzer, Pablo Samuel Castro, Aaron Courville, Marc G. Bellemare (NeurIPS 2021). Protocols that insert a maximum across or within runs produce a positive bias against end-performance reporting, and their results cannot be compared with results that report final performance. In SUNRISE "the maximum was taken over eight hyperparameter configurations separately for each game, with three runs each". The authors simulated this for DER "using a dummy hyperparameter" and found that a lot of SUNRISE's improvement over DER is explained by the scheme. They state that their own paper concerns evaluating performance obtained after the tuning phase.
Locators:    §3 "Case Study: The Atari 100k benchmark", paragraph "Changes in evaluation protocols invalidates comparisons to prior work", p. 5. Figure 5, p. 6. Appendix A.3 (on Jordan et al. and the post-tuning scope), p. 20. Appendix A.4 "Non-standard Evaluation Protocols Involving Maximum", pp. 20-21.
Quote:       "such protocols introduces an additional source of positive statistical bias, since the maximum of a set of random variables is a biased estimate of their true maximum." (A.4, p. 21)
Quote:       "We simulate this procedure for DER (also SUNRISE's baseline), using a dummy hyperparameter. We find that a lot of SUNRISE's improvement over DER can be explained by this evaluation scheme" (A.4, p. 21)
```

The dummy-hyperparameter case is the commission's "configurations whose true
means are equal" case, in a published deep-RL result. It could take one
sentence.

### Bergstra and Bengio, "Random Search for Hyper-Parameter Optimization"

```text
URL:         https://www.jmlr.org/papers/v13/bergstra12a.html (PDF https://www.jmlr.org/papers/volume13/bergstra12a/bergstra12a.pdf, 200)
Kind:        primary. The authors' own experiments and argument.
Establishes: (a) Random search is more efficient than grid search because the response function usually has low effective dimensionality: few hyperparameters matter. (b) The tuning objective is estimated on a validation set, and that estimate is unbiased only if the validation set is independent of the data the learner used. The reported score is the test score of the configuration chosen on validation. (c) When several trials have near-best validation scores, which test score to report is itself uncertain.
Paraphrase:  James Bergstra and Yoshua Bengio, Département d'Informatique et de recherche opérationnelle, Université de Montréal. JMLR 13 (2012), pp. 281-305. The dominant strategy chooses S trial points, evaluates each, and returns the best (Eq. 4). Grid search's trial count is the product of per-variable value counts, which is exponential in the number of hyperparameters. In Figure 1, nine grid trials test the one important dimension at only three distinct values, while nine random trials test it at nine. §2.1: test error is not monotone in validation error, so the test error of the best-validation configuration varies with which configurations were tried. They report a weighted average of test scores, each weighted by the probability that its configuration is truly the best.
Locators:    Abstract p. 281. §1 Eq. 1-4 and the cross-validation sentence, p. 282. Figure 1 and the low-effective-dimensionality argument, pp. 283-284. §2.1 "Estimating Generalization", Eqs. 5-6, p. 285.
Quote:       "This paper shows empirically and theoretically that randomly chosen trials are more efficient for hyper-parameter optimization than trials on a grid." (abstract, p. 281)
Quote:       "Cross-validation is unbiased as long as X(valid) is independent of any data used by Aλ" (§1, p. 282)
Quote:       "With grid search, nine trials only test g(x) in three distinct places. With random search, all nine trials explore distinct values of g." (Figure 1 caption, p. 284)
```

For the Go-deeper line: Figure 1 and §1 (pp. 283-284) on why random trials cover
the hyperparameters that matter. §2.1 (p. 285) is the closest passage in it to
this lesson's idea.

### Henderson et al., "Deep Reinforcement Learning that Matters"

```text
URL:         https://ojs.aaai.org/index.php/AAAI/article/view/11694 (AAAI-18 PDF read; arXiv 1709.06560v3 also read)
Kind:        primary for its own seed-split experiment. It does NOT prescribe separate tuning and evaluation seeds.
Establishes: (a) Ten seeds of one TRPO configuration, split five and five, give statistically different curves. (b) Published results sometimes report the top-N trials selected from among several, which the authors call potentially misleading. (c) Hyperparameter choices matter, and they suggest hyperparameter-agnostic algorithms for fair comparison.
Paraphrase:  Peter Henderson, Riashat Islam, Philip Bachman, Joelle Pineau, Doina Precup, David Meger (AAAI 2018). The top-N sentence cites Wu et al. 2017 and Mnih et al. 2016. Choosing the best seeds is selection over seeds, the extreme case of treating evaluation seeds as tuning seeds.
Locators:    "Random Seeds and Trials", Figure 5 and following paragraph, AAAI p. 3211. "Hyperparameters" opening paragraph, p. 3208. Hyperparameter-agnostic algorithms, "Network Architecture" close (p. 3209) and Discussion (p. 3213).
Quote:       "it is not uncommon for the top-N trials to be selected from among several trials (Wu et al. 2017; Mnih et al. 2016) or averaged over only small number of trials (N < 5)" (p. 3211)
```

Use only for the top-N-seeds point, if at all. `one-change-at-a-time` already
used its five-and-five split, and the commission bars repeating the
ranking-noise finding.

### Earlier lessons (course record; primary for what the course printed)

**`one-change-at-a-time`**, "New seeds move the baseline's score further than
removing its useless move", 2026-11-29. Introduces Key and Door and prints
`keydoor.py` and `project.py` in full.

- Rules: 25 cells (`MAP` of 5 rows × 7 columns, `#` walls), 22 start cells, 12
  in the upper room and 10 in the lower. The key is in cell 12, the only passage
  between the rooms, and stepping onto it picks it up. The door, cell 18, opens
  only for an agent holding the key. Entering the exit pays 1 and ends the
  episode; every other move pays 0. γ = 0.9. A 200-move TimeLimit (LIMIT) cuts
  episodes, and the target bootstraps at the cut. Five moves: up, right, down,
  left, wait. Starts are drawn from the stream that `reset(seed=...)` seeds.
- Switches in `make(see_key=False, shaped=False, wait=True, starts=STARTS)`:
  `see_key` adds the key bit (observation = cell + 25 × key held), `shaped` adds
  potential-based shaping, and `wait=False` removes the fifth move through
  `TransformAction` with `Discrete(4)`.
- Score: "the number of start cells from which its greedy route reaches the
  exit", of 22, computed by `solved(env, Q, starts)`.
- Baseline (cell-only observation, wait present, no shaping) can't solve more
  than 12: a table keyed on the cell alone can't serve the lower-room starts,
  because cell 13 needs up without the key and right with it.
- Learner, `q_learning(env, seed)` in `project.py`: ε-greedy with **EPS = 0.1**,
  **EPISODES = 60**. Ties among the best moves are broken at random. The agent's
  stream is `np.random.default_rng((seed, 1))`, and the env is seeded on the first
  reset only. Target `reward + GAMMA * (not terminated) * Q[s_next].max()`.
  **Step size `count[s, a] ** -0.7`**, a per-pair count-based step, not a
  constant α. Pins: `gymnasium==1.4.0`, `numpy==2.4.6`, Python ≥ 3.10.
- Seeds: baseline on 80 seeds as eight groups of ten. Group means run from 6.6
  (seeds 60-69) to 10.8 (seeds 50-59), so the largest gap between two groups of
  ten is 4.2 starts. SD of one run is 3.1 starts, and the SE of a mean of ten is
  about 1.0. Designs on seeds 0-9: baseline 9.7, key bit 20.3, shaping 0.3, no
  wait 10.8, key bit + shaping 21.5.
- `project.py` "runs its whole experiment when imported" (stated in
  `runs.py`'s docstring), so later lessons copy `q_learning` and `solved` rather
  than import them.

**`reporting-results-across-seeds`**, "Three-seed 95% bootstrap intervals on
Key and Door miss the true mean more than a third of the time", 2026-12-04.
Prints `runs.py`, `bootstrap.py`, `coverage.py` and `gap.py` in full. This is
the runner the commission refers to.

- `runs.py`: imports `GAMMA, STARTS, make` from `keydoor.py`, copies
  `q_learning` and `solved` from `project.py` unchanged (EPS 0.1, EPISODES 60,
  count^−0.7 step), and sets `SEEDS = 4_000` and
  `DESIGNS = {"baseline": {}, "no wait": {"wait": False}}`. `score((name, seed))`
  is one run. `scores(path=Path("runs.npz"))` trains every run once with
  `multiprocessing.Pool` and caches the scores in `runs.npz`. 8,000 runs take
  "about three minutes on four cores".
- `bootstrap.py`: `iqm`, `resampled(scores, rng, statistic=np.mean,
  resamples=10_000)`, `interval(values, level=0.95)`.
- Published spread: the baseline over 4,000 seeds has true mean 9.55 and SD of
  one run 3.17 (`population.std()`, ddof 0). 310 of 4,000 runs (7.75%) solve
  nothing. P(run above mean) 0.697, P(below) 0.303. Halves of 2,000 seeds: means
  9.51 and 9.60, SDs (ddof 1) 3.23 and 3.11. No-wait: means 9.80 and 9.76, SDs
  3.31 and 3.40. The gap over all 4,000 seeds is +0.22 [+0.08, +0.36]. SD of a
  one-seed gap is √(sa² + sb²) = 4.62. With failures dropped, the baseline has
  3,690 runs, mean 10.36, SD 1.61. Full score histogram under Numbers.
- What it taught, so this lesson links it and does not reteach it: the
  percentile bootstrap, its 1/√n width, the 3-standard-error rule n ≥ (3σ/d)²,
  three-seed coverage of 64%, the IQM, and the warning to report the failure
  share beside an IQM on one environment.

**`double-q-learning`**, "A second table removes Q-learning's upward bias only
if it learns from other samples", 2026-12-01.

- Derivation printed: E[max_a Q(B, a)] ≥ E[Q(B, j)] = q(B, j) for every j, hence
  ≥ max_j q(B, j). The inequality is strict whenever noise can reorder the
  estimates, and the bias grows with the number of actions. The double estimator
  E[Q2(B, a*)] = Σ_j P(a* = j) q(B, j) ≤ max_j q(B, j) is unbiased upward only
  when Q2 learned from samples Q1 never saw. The "same" variant (both tables fed
  every transition) behaved exactly like Q-learning.
- Problem 1 already worked the k = 2 case: two independent normal estimates
  with SD 0.2 give a larger one 0.113 above the mean on average, via
  max(x, y) = (x + y)/2 + |x − y|/2. That equals σ/√π, Harter's 0.56419σ. The
  new lesson can point to it and should not present k = 2 as new.
- The structural parallel for the writer: tuning seeds play Q1 (they pick) and
  evaluation seeds play Q2 (they value). Reusing tuning seeds for the report is
  the "same" variant.
- Example 6.7 settings (ε 0.1, step 0.1, 10 actions at B, 10,000 runs × 300
  episodes) belong to that lesson and are not needed here.

## Contradictions

- **Unbiased for which configuration.** The commission says fresh evaluation
  seeds give "an unbiased estimate of its score". Patterson et al. (p. 22) agree
  for the chosen configuration. They add that the procedure "is likely to
  underestimate the maximum performance and is overconfident", because the
  stage-one winner may be a worse configuration than the truly best one. The
  claim holds only as "unbiased for the configuration you picked". It does not
  hold as "the score of the best configuration". The two differ whenever true
  means differ and selection can err (Smith and Winkler's Proposition 1 strict
  case; corrected Figure 3 probability-of-correct-choice column).
- **Independence assumption versus the course's shared seeds.** The textbook
  case (Smith and Winkler §2.1, Harter) assumes independent estimates. The
  course's runner seeds every design's environment stream with the same seed, so
  seed s gives every configuration the same start-cell draws ("Seed 3's runs of
  every design start their episodes in the same cells",
  `one-change-at-a-time`). Configurations on a shared tuning seed set are
  therefore likely positively correlated. Smith and Winkler (pp. 313-314,
  Table 2) show positive correlation among estimates reduces the expected
  disappointment. With four alternatives (true values and estimates both
  standard normal) it falls from 0.73 at correlation 0 to 0.41 at 0.5 and 0.09
  at 0.9. Perfect correlation removes it. The writer should measure, or remove,
  the correlation in the run: either draw separate seeds per configuration, or
  report the correlation and expect less bias than σ/√n·E[max_k].
- **Equal true means is the worst case.** Smith and Winkler (p. 313) call equal
  true values "the worst possible case". With separation Δ the bias falls, but
  per the 2007 correction more slowly than the paper first printed (0.54σ at
  Δ = 1σ, not 0.22σ). A grid of α and ε on Key and Door will have unequal true
  means, so the derivation's k-equal formula is an upper bound for independent
  estimates, not a prediction.
- **Non-normal scores.** The derivation uses normal sample means. Key and Door's
  baseline scores are skewed, with a spike at 0 (7.75% of runs) and most mass at
  10-12, and they are bounded by a ceiling of 12 for the cell-only observation
  and 22 with the key bit. A configuration mean over n seeds is closer to normal
  than one run, but at n = 3 to 5 the failures dominate the spread
  (`reporting-results-across-seeds` showed three-seed reports mostly contain no
  failure). Expect the measured bias at small n to depart from σ/√n·E[max_k].
  The departure can be checked against the run, not assumed.
- **Patterson et al. on cross-validation.** Appendix D.3 (pp. 55-56) says
  internal cross-validation "does not directly extend" to online RL "because we
  evaluate a learning algorithm rather than a learned model". This does not break
  the lesson. Their own two-stage procedure (§3.2) is the tuning/evaluation-seed
  split, and Bergstra and Bengio's independence condition carries over with
  "seeds" in place of "validation examples". But the page should not claim that
  RL has a standard cross-validation equivalent.
- **Henderson et al.** do not recommend separate tuning and evaluation seeds.
  The commission lists them as a candidate for that practice. They support only
  the top-N-seeds point.

## Numbers

```text
Figure: E[max of k iid N(0,1)] = 0.56419 (k=2), 0.84628 (3), 1.02938 (4), 1.16296 (5), 1.26721 (6), 1.35218 (7), 1.42360 (8), 1.48501 (9), 1.53875 (10), 1.76599 (16), 1.86748 (20), 1.99827 (27), 2.04276 (30), 2.16078 (40), 2.24907 (50), 2.34373 (64), 2.50759 (100)
Owner:  Harter 1961, Table 1, row k = 1, pp. 158-164; each value re-checked by numerical integration here
Scope:  standard normal; multiply by the SD of each configuration's estimate (σ/√n for a mean of n seeds) for the expected overestimate when k configurations have equal true means and independent estimates
```

```text
Figure: expected disappointment for k equal alternatives, in SDs of the estimates: 0.00 (1), 0.56 (2), 0.85 (3), 1.03 (4), 1.16 (5), 1.27 (6), 1.35 (7), 1.43 (8), 1.48 (9), 1.54 (10)
Owner:  Smith and Winkler 2006, Figure 2 table, p. 313
Scope:  iid normal unbiased estimates, equal true values. Agrees with Harter to two decimals.
```

```text
Figure: corrected expected disappointment, three alternatives at −Δ, 0, +Δ (SD 1): Δ 0.0 → 0.85; 0.2 → 0.84; 0.4 → 0.78; 0.6 → 0.71; 0.8 → 0.63; 1.0 → 0.54; 1.2 → 0.46; 1.4 → 0.39; 1.6 → 0.32; 1.8 → 0.26; 2.0 → 0.21; 2.2 → 0.17; 2.4 → 0.13; 2.6 → 0.10; 2.8 → 0.08; 3.0 → 0.07. P(correct choice): 0.33, 0.42, 0.50, 0.59, 0.66, 0.73, 0.78, 0.83, 0.87, 0.90, 0.92, 0.94, 0.95, 0.97, 0.98, 0.98
Owner:  Smith and Winkler, 2007 correction (replaces the 2006 Figure 3 disappointment column)
Scope:  independent N(0,1) estimate errors
```

```text
Figure: expected disappointment with correlation (four alternatives, true values and errors standard normal): correlation of estimates 0.00 / 0.25 / 0.50 / 0.75 / 0.90 with true values uncorrelated → 0.73 / 0.59 / 0.41 / 0.22 / 0.09
Owner:  Smith and Winkler 2006, Table 2, p. 314
Scope:  row "correlation among true values 0.00"; other rows in the source
```

```text
Figure: Atari 100k SUNRISE protocol: maximum over 8 hyperparameter configurations, 3 runs each, per game
Owner:  Agarwal et al. 2021, Appendix A.4, p. 21
Scope:  26 Atari 100k games; the size of the inflation is shown in Figure 5 (p. 6), not stated as a number in the text
```

```text
Figure: Key and Door baseline, 4,000 seeds: mean 9.55 starts of 22; SD of one run 3.17 (ddof 0); 310 runs score 0
Owner:  reporting-results-across-seeds, output of coverage.py and gap.py
Scope:  cell-only observation, wait present, ε 0.1, 60 episodes, count^-0.7 step, seeds 0-3999
```

```text
Figure: baseline score histogram, runs scoring 0, 1, ..., 12 over 4,000 seeds: 310, 1, 7, 5, 16, 13, 43, 86, 287, 445, 926, 695, 1166
        no-wait: 369, 0, 0, 1, 1, 7, 13, 38, 157, 319, 877, 796, 1422
Owner:  reporting-results-across-seeds, output of gap.py
Scope:  seeds 0-3999
```

```text
Figure: baseline groups of ten: means 9.7, 9.4, 10.7, 9.6, 10.5, 10.8, 6.6, 10.5 (seeds 0-9 ... 70-79); range 6.6 to 10.8, gap 4.2; SD of one run 3.1
Owner:  one-change-at-a-time, output of project.py
Scope:  80 seeds
```

```text
Figure: key-bit design on seeds 0-9: scores 20 21 20 19 22 20 20 20 22 19, mean 20.3 of 22
Owner:  one-change-at-a-time, output of project.py
Scope:  10 seeds only. No published 4,000-seed spread exists for the key-bit design.
```

Illustrative arithmetic from the figures above, not a source's number, for the
writer to check against a run: with σ = 3.17 and k equal, independent
configurations, the expected overestimate σ/√n · E[max_k] is about 1.54 starts at
k = 10, n = 10; 2.82 at k = 10, n = 3; 2.83 at k = 27 (a 3 × 3 × 3 grid), n = 5.

## Limits

- No source gives the selection bias on a tabular RL task or on Key and Door.
  The lesson's own run is the only evidence of its size here.
- The course has no constant-α Q-learner on Key and Door. `q_learning` uses
  `count[s, a] ** -0.7`. Searching α needs a changed learner (constant α, or α
  as the exponent), and the commission leaves that to the writer. The published
  4,000-seed spread (σ = 3.17) belongs to the default settings. Other
  configurations' σ is unmeasured.
- No published Key and Door spread for the key-bit design beyond ten seeds.
  If the writer searches over the key-bit design (ceiling 22, fewer zeros), σ
  must come from the run.
- I could not find where Patterson et al. derive the Appendix A claim (p. 50)
  that "approximately 96%" of 1,000 DQN-on-Mountain-Car sweeps over-report the
  best configuration's performance. The §3.2 body text does not contain it.
  Don't cite that figure.
- A closed form for E[max of k normals] exists only for small k (1/√π at 2,
  3/(2√π) at 3). For larger k the page should use Harter's table or numerical
  integration. The bound σ√(2 ln k) is a standard derivation the writer can
  print. I found no source to cite for it and did not look further, since a
  printed derivation is its own evidence.
- Henderson et al. do not support separate tuning and evaluation seeds. The
  practice's RL sources are Patterson et al. §3.2 and, by implication, Agarwal
  et al. A.4.

## Source assets

```text
Asset: Smith and Winkler 2006, Figure 2 (p. 313): densities of the maximum of n = 2, 3, 4, 5, 7, 10 standard normals over a single N(0,1), with the expected-disappointment table for n = 1-10
Shows: the maximum's distribution moving right, at a diminishing rate, as alternatives are added. The k-equal bias in one picture.
Crop:  retain the curves and the table together; omit the running header. Gated publisher copy, so the series' own inline SVG of Harter's values is likely better.
```

```text
Asset: Patterson et al. 2024, Figure 1 (p. 3): flowchart of the two-stage approach (sweep hypers ≥3 runs each, then run chosen hypers ≥15 times)
Shows: selection runs and evaluation runs as separate boxes
Crop:  the flowchart and its caption's first sentence; the text in the PDF extraction is tiny, so check legibility. CC-BY 4.0.
```

```text
Asset: Agarwal et al. 2021, Figure 5 (p. 6): normalized DER scores under final, CURL's and SUNRISE's protocols, beside the reported CURL and SUNRISE scores
Shows: the protocol with a maximum over configurations lifts the baseline to the level of the method claimed to beat it
Crop:  keep all bars and labels "DER (SUNRISE's protocol)" and "SUNRISE Reported"; omit the neighboring Figure 6 text column.
```

```text
Asset: Bergstra and Bengio 2012, Figure 1 (p. 284): nine grid trials versus nine random trials on f(x, y) = g(x) + h(y) ≈ g(x)
Shows: why random search tests more distinct values of the hyperparameter that matters
Crop:  both panels with the marginal curves. Side point only; a Go-deeper pointer is enough.
```

Harter Table 1: numbers only. None found as a visual.

## Discarded

- https://mathworld.wolfram.com/OrderStatistic.html: gives the order-statistic density but no normal expected values. Harter owns the table.
- https://projecteuclid.org/euclid.aoms/1177728266 (Teichroew 1956, expected normal order statistics to n = 20): bot wall (Incapsula) blocked both curl and fetch, so I couldn't read it. Harter covers n up to 400.
- https://nvlpubs.nist.gov/nistpubs/Legacy/RPT/nbsreport1167.pdf: a table of ranked extremes for Kimball's extreme-value method, not normal order statistics.
- https://nvlpubs.nist.gov/nistpubs/Legacy/RPT/nbsreport1311.pdf (Rosser, computation of low moments of normal order statistics): methods report with poor OCR. Harter is cleaner and later.
- https://arxiv.org/abs/1709.06560 (Henderson et al., arXiv version): read for search; the AAAI version is the one to cite for page numbers.
