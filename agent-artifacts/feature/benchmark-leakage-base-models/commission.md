# Commission: feature/benchmark-leakage-base-models

Authorized by `nb duty` for 2026-12-13, open mode. Template `article`. Strict: 600 to 1,200 words, two to four flex sections, at least five sources. Writer at high effort.

## Topic and angle

Benchmark test items reproduced verbatim by public base models, measured by continuation, and what scoring changes when leaked items are marked wrong. The primary is arXiv 2611.21315, "Benchleaking Is Accelerating" (Qin, Liu et al., GAIR; v1 16 November 2026), https://arxiv.org/abs/2611.21315. Topic scouting reported, unverified until the researcher opens it: one base model continuing 96% of HumanEval and 85% of OpenBookQA items word for word; Table 4 giving leakage share for 20 benchmarks across four base models (ERNIE-5.5-Flash, DeepSeek-V4-Flash, Hy3-preview, MiMo-V2.5); an "Anti-Hack" score that drops by up to 16.6 points; the authors' own caveat that WinoGrande matches are an artefact of that dataset's construction.

Working angle, to be confirmed or broken by the evidence: the leakage the paper measures is uneven enough across benchmarks and models that a single headline score hides which numbers still measure ability. The article's original work is to show readers which benchmarks and models the measurement actually indicts, and how much of a reported score survives, by putting the paper's per-benchmark data into a form the paper does not (for example, a heatmap with the artefact cases marked, or a before/after of original against leak-corrected scores), and by drawing the continuation probe itself so a reader can judge what a "verbatim reproduction" match is and is not evidence of.

Why now: the paper is four weeks old, and two later audits extend it: Schaeffer and Räuker (R40, 3 November 2026), "Kimi K3.1 Pro Recalls and Enforces Hidden Test Rules", https://r40.org/papers/kimi_k31_benchmark_audit.pdf, and Lo and Lo's MaxxBench (20 October 2026, updated 6 November), https://unlap.ai/maxxbench/research/why-maxxbench/, which edits 89 DeepSWE tasks lightly and reports rank reshuffles. Use these only where they change the interpretation; neither is peer reviewed, nor is the main paper.

## Boundaries and decisions

- Correctness first on the accusation. Leakage of test items into training data is a measurement of model output, not proof of intent. Attribute every claim about a named model or vendor to the document that measured it, state the method, and do not write that any vendor trained on test sets on purpose unless a primary says so. Seek each named vendor's response or published contamination statement; record its absence.
- The researcher should look hard for what breaks the angle: false-positive rates of the continuation probe, benchmarks whose items are widely reproduced on the web (so verbatim recall is expected without test-set training), prior contamination studies with different conclusions, and any rebuttal or reply.
- Visuals: two to four, each section built around one. Inline SVG for the probe mechanism; `nb chart` or inline SVG for data drawn from the paper's tables. Only figures the researcher verifies.
- Five-minute budget. Open with the finding in two or three sentences.

## Neighbouring articles tonight

Daily brief (news) and an RL lesson on PPO implementation details. No overlap; do not mention RL training details here beyond what the leakage papers say.

## Recent patterns to break

- The last two LLM-evaluation features (debate vs sampling, 6 Dec; LLM novelty hedging, 30 Nov) built a section around "remove X and the effect remains" and closed their deks on a peer-review caveat ("in a single-author preprint that has not been peer reviewed"). Do not reuse either; state review status once in the body.
- Recent feature headlines are long, number-stacked sentences, and deks stack two or three figures joined by commas and "and". Write a shorter headline whose surprise is one finding, and a dek with one detail.
- Section headings recently open with a count ("Three survey totals...", "Fourteen sites...") or a model name; vary.

## Roles

Writing coach and researcher together now; writer after both; editor after a clean proof. Editor at the orchestrator's model, high effort (required).
