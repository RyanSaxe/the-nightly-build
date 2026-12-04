# Commission: reinforcement-learning/reporting-results-across-seeds

Run: scheduled edition 2026-12-04 (UTC). Authorized by `nb duty` (series reinforcement-learning, open mode, no commissions listed). Template: lesson.

## Topic and its place in the course

Stage 4 (Deep value methods), item "Reporting results with individual runs, interval estimates, and enough seeds for the claim being made". Published stage-4 lessons so far: dqn-replay-and-target-networks (11-30), double-q-learning (12-01), multi-step-dqn-targets (12-02), probe-environments-for-dqn (12-03). Rainbow's ablation is deliberately left for a later lesson, because it is a published result the reader should be equipped to judge with today's tools.

Prior coverage this lesson must build on and not repeat: one-change-at-a-time (11-29) already taught the same-design split (comparing a change against a second group of the unchanged design's runs on other seeds) on Key and Door. Do not re-teach it. Link it and go past it.

## The one idea

A claim about an RL method is a claim about the distribution of its runs over seeds, so a report shows the individual runs and an interval estimate of the quantity the claim is about, and the number of seeds is chosen by how small a difference the claim has to resolve. The lesson teaches: plotting every run, a bootstrap confidence interval over seeds (derived: resample runs with replacement, percentile interval), why mean, median and interquartile mean (IQM) behave differently on skewed or bimodal run distributions, and how the interval's width shrinks with the number of seeds (roughly as 1/sqrt(n)), so one can work out how many seeds a claimed gap needs. The bootstrap is the main idea and is derived/explained in full; its check is a run.

## Case and environment

Start from a comparison the course already made: the course's DQN with one-step versus three-step targets (multi-step-dqn-targets, chains.py / Corridor-v0), or another stage-4 DQN comparison from the course's own files, run at a scale where many seeds finish within a few minutes on a laptop CPU. The writer chooses the exact environment and budget, and may pick a cheaper environment from earlier lessons if DQN runs are too slow; link the lesson that introduced its rules. The opening case should show the reader something the course can't do yet: e.g. three seeds give a ranking that a fresh set of three seeds reverses or leaves undecided.

## Boundaries

- At most two experimental results (the lesson's teaching runs). Seed/cell checks stay in draft-handoff.md.
- Mention only (a sentence and a pointer at most): performance profiles, probability of improvement, Welch's t-test details, multi-task aggregation across Atari games, the rliable library's full API. If `rliable` is named, verify it still exists and its function names.
- Do not explain Rainbow's ablation here.
- Code: Python with inline script metadata, `uv run file.py`, every listing run exactly as printed, experiments within a few minutes on CPU, experiment script under ~100 lines, output labelled.
- End the body with an nb-note of 2-3 problems with answers in details, at least one on a case the lesson didn't work through.

## Sources the researcher should establish (cite little)

Agarwal et al. 2021, "Deep Reinforcement Learning at the Edge of the Statistical Precipice" (NeurIPS) for IQM, stratified bootstrap CIs and the finding that few-run point estimates mislead; Henderson et al. 2018 "Deep Reinforcement Learning that Matters" (AAAI) for seed sensitivity; Efron 1979 or Efron & Tibshirani for the bootstrap; optionally Colas et al. 2018 "How Many Random Seeds?" and Patterson et al. "Empirical Design in Reinforcement Learning" (JMLR 2024) for choosing the number of seeds. Exact locators (section/figure) for each claim the page will use.

## Recent patterns to avoid (from the last four lessons)

- The "Why this matters" bookend has closed four times running with a forecast of what the reader will be able to do: "You will plant…", "By the end you can derive…", "you can predict…", "you will separate…". Close it differently.
- Headlines have run on the pattern "<artifact> <verb> <surprising object>" with a number; fine, but vary the dek: recent deks open with a participle or a measured quantity ("Planted in the course's DQN…", "Adding three stored rewards…").
- Phrase reused across lessons: "one line of expectation", "a line each", "the course's DQN". Avoid the first two.
- Section structure of recent lessons: case → mechanism with nb-math → run → failure case → nb-note. Don't inherit it by default.

## Production record

Production policy: required, model inherit, effort xhigh for researcher, writer and editor; writing coach not invoked (pinned voice guide).
Actual: orchestrator and all roles run as subagents of this session on the session's model (inherit); effort xhigh requested on each subagent launch.

## Decisions after research (orchestrator, after researcher/01)

The evidence shows the percentile bootstrap over a few seeds on one environment under-covers (Agarwal et al. App. A.3/Fig. A.18; Colas et al. Sec. 5.1; Patterson et al. Sec. 2.6; Hesterberg 2015 Table 5). The idea is refined, not replaced:

- The lesson still derives the bootstrap and shows every run. Its second teaching point is that the interval's claimed 95% is not what it delivers at small n: with 3 seeds there are only 10 distinct resamples and the interval can't reach past the smallest and largest score. The lesson checks coverage itself by simulation, using a large pool of the course's own runs as the "true" distribution and drawing n-seed reports from it. That run is one of the two results. The other result is the opening one: two n-seed reports of the same comparison disagreeing.
- How many seeds: give it from the interval width scaling as 1/sqrt(n) for the mean, derived on the page, together with the coverage run. Do not state a closed-form rule for medians or IQM; no source gives one.
- IQM is presented as a different quantity from the mean (the middle half of runs), not as a better estimate of it, and its cost on a single environment is stated: it can drop the catastrophic runs a report should show. Note the rliable/SciPy trim rounding only if the page computes an IQM at a seed count where it matters.
- Welch's t-test gets at most a sentence and a pointer (Colas et al.). rliable: mention only, noting the repository was archived in October 2025; prefer plain NumPy on the page.

## Decision during drafting (orchestrator)

The writer used tabular Q-learning on Key and Door (one-change-at-a-time) instead of the course's DQN, because the coverage check needs ~8,000 runs and a DQN CartPole run costs about a core-minute. Accepted under the commission's allowance for a cheaper environment from earlier lessons; the page states the reason.
