# Commission: feature/kdd-2024-recommender-baselines

Authorized by `nb duty` for 2026-12-26: open section, no commissions. Template `article`, strict, 600 to 1,200 words, 2 to 4 flex sections, at least five sources. Writer runs at high effort because the visuals carry the piece.

## Topic and angle

Subject: arXiv:2612.20728 (submitted 13 December 2026), "Keep Defeating Defaults? An Update to a Worrying Analysis of Reproducibility and Progress in Recommender Systems", by Benigni, Pisani, D'Agostino, Cremonesi, Ferrari Dacrema and Jannach. The group tried to reproduce seven KDD 2024 recommender papers and compared each against properly tuned simple baselines, five years after the same lab's 2019 RecSys audit ("Are we really making much progress?") and its 2021 TOIS follow-up.

Working angle, for the researcher to confirm or break: most of the seven methods do not beat tuned baselines, and the gap between a paper's own reported numbers, a rerun of its own code, and a comparison against tuned baselines can be shown method by method. The piece's original work is to place those stages side by side per method so a reader sees where each claimed improvement disappears (did not reproduce, reproduced but lost to tuned baselines, or survived), and to compare with what the 2019 audit found.

Why now: the preprint is two weeks old and updates a result practitioners cite.

## What the piece owes

- The audit's method stated plainly enough to judge: which baselines, how they were tuned, which datasets and metrics, what counts as "reproduced" and "significantly best".
- A visual built from the paper's own table (method by stage), and one that shows the mechanism of a baseline win where the paper supports one: for example how untuned or weak baselines in an original paper inflate the claimed improvement.
- Fairness to the seven papers' authors: state what each paper claimed in its own terms, and record any author response, any reason a method could only be run on part of its data (data not shared, compute), and the preprint's own limits. It is unrefereed and covers one venue.
- Independent context: the 2019 and 2021 audits and at least one outside work on baseline tuning in recommendation (for example Rendle et al. 2019/2020). The researcher decides which outside sources change the interpretation.

## Boundaries

- The 2026-12-13 feature `benchmark-leakage-base-models` covered LLM benchmark contamination. Do not frame this as a contamination story or reuse that piece's frame; the issue here is baselines and reproducibility.
- The 2026-12-14 feature `rng-seeded-paper-data` covered fabricated-looking data. Do not imply misconduct; nothing in the commission suggests it, and the piece must say only what the audit found.

## Recent patterns to break

- Recent feature headlines lead with a number-dense clause built "X had A where B calls for C" or "Brittle… and… turn…"; headlines run long. Write a shorter headline.
- Recent deks open with an attribution frame ("By the forensic team's calculation", "The safety board ties…", "Their Nature summary argues…"). Build this dek another way.
- Recent section headings are mostly numeric findings ("Only 4,107 of the 25,000 span the brain", "NFPA 68 asks for 40 to 84 m² of vent"). Vary the heading construction.
- Recent openers start on a date and an agency ("On 13 February 2026 the…"). Open on the finding.

## Neighbouring articles in this edition

Daily Brief 2026-12-26 (news) and the Reinforcement Learning course's Snake project lesson. The lesson is about environment design with a known-good algorithm and multiple seeds; the feature must not drift into RL evaluation practice.

## Production

Policy profile balanced: researcher high, writer high (series override), writing coach low, editor high (required, model inherit). All roles run on the orchestrator's model.

## Decisions after research (orchestrator)

- The angle changes. The evidence does not support a funnel in which each claim disappears at a later stage. For POGCN, DCF, RGCL and SCCF, the papers' own published numbers already lose to the audit's tuned baselines, so reproduction and baseline strength are separate findings. The piece's original work: separate those two failures per method, and show the mechanisms that let a published comparison claim a win the tuned baselines take back (a weak reported baseline, baselines trained on less data, a missing popularity baseline).
- The 2019 comparison is made on like-for-like terms only: the baseline result (1 of 7 in 2019, 1 of 12 in 2021, 1 of 7 now). The reproducibility criteria differ across the audits, and the piece says so wherever it compares them.
- Fairness constraints: DCF's claim was to improve backbone models, not to be state of the art, and the audit did not test that claim. Say so or leave DCF out of any "lost" count. RGCL's result rests on a default-hyperparameter run, so use its published ML-1M numbers against EASE-R as its defensible point. "Properly tuned" means a fixed modest budget; record that the audit's re-tuning of SGFCF weakened it.
- No author responses were found; state that once, plainly.
- The SGFCF off-by-one is a verified detail. Use it only if it serves the argument; it is not misconduct and must not be framed that way.
- Counterweight Anelli et al. 2023 belongs in the piece if space allows.
