# researcher brief: reinforcement-learning/reporting-results-across-seeds (01)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/reporting-results-across-seeds/agent-artifacts/reinforcement-learning/reporting-results-across-seeds/editorial-direction.md — the standing directions
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/reporting-results-across-seeds/agent-artifacts/reinforcement-learning/reporting-results-across-seeds/commission.md — topic, idea, boundaries and the sources to establish
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/reporting-results-across-seeds/agent-artifacts/reinforcement-learning/reporting-results-across-seeds/researcher/01/evidence.md

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

A lesson on a classic method cites little: record only what the page will use. Priorities: (1) Agarwal et al. 2021 — exact definition of IQM, the stratified bootstrap CI they recommend, and the specific finding (section/figure) that point estimates from few runs mislead, with the numbers they report; (2) Henderson et al. 2018 — the seed experiment (which figure, how many seeds, which algorithm/env); (3) the bootstrap's origin (Efron 1979) and the percentile interval; (4) any guidance on choosing the number of runs (Colas et al. 2018; Patterson et al. 2024) with locators. Also check whether the Python package rliable still exists on PyPI/GitHub and its current function names for IQM and interval estimates, and whether scipy.stats.bootstrap exists with a percentile method (current SciPy docs). Use arXiv/proceedings pages as the recorded URLs.
