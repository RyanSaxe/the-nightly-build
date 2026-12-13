# Evidence: feature/benchmark-leakage-base-models (researcher 01)

The record supports the working angle with two corrections. The leakage that arXiv 2611.21315 measures is very uneven. Among the four base models, ERNIE-5.5-Flash-Base accounts for almost all of it: 96.3% of HumanEval, 85.4% of OpenBookQA, 80.1% of GSM8K and 34.6% of GPQA-Main. MiMo-V2.5-Base leaks one benchmark heavily (HumanEval, 73.8%). DeepSeek-V4-Flash-Base and Hy3-preview-Base show single digits on HumanEval and almost nothing elsewhere. Most of the 20 benchmarks show nothing for any model.

The first correction is to a scouted figure. The "16.6 points" is ERNIE's drop in the 20-benchmark average, not a per-benchmark maximum. Per-benchmark drops go up to 96.3 points (ERNIE on HumanEval, 100.00 to 3.66).

The second correction is about the small drops. The Anti-Hack score still zeroes WinoGrande matches that the authors say "should not be read as evidence of leakage", and that one benchmark supplies about a third of DeepSeek's 1.5-point drop and of Hy3's 1.3. A revision posted to the authors' GitHub on 3 December (not on arXiv) adds the same caveat for DROP and a fifth model, InfiX-V1-base, which leaks almost nothing.

The record is thin in four places:
- The probe catches only exact, case- and whitespace-normalized reproductions, so a zero means "not detected". The paper says so itself (Appendix D).
- The paper never measures how often these test items appear on the open web. The prior literature puts 8–19% of HumanEval inside open pretraining corpora.
- No vendor has published a response. None of the four model cards or tech reports I could find carries a contamination statement for these models.
- None of the three documents is peer reviewed.

## Sources

### 1. The paper (main primary)

```text
URL:         https://arxiv.org/abs/2611.21315 (HTML: https://arxiv.org/html/2611.21315v1 ; PDF: https://arxiv.org/pdf/2611.21315v1)
Kind:        primary. The authors own the probe, the leakage percentages and the Anti-Hack scores.
Establishes: firsthand: the continuation-probe method, Table 4 leakage shares, Tables 6–9 (L1/L2/L3 coverage and
             Original vs Anti-Hack scores), the WinoGrande caveat, example traces. Repeats from others: the R40 (23%)
             and MaxxBench findings in its abstract and Section 2.
Review:      arXiv v1, submitted Mon 16 Nov 2026 16:10 UTC, 24 pages; no journal reference; the repo calls it a
             "Technical report". Not peer reviewed. arXiv lists only v1 as of 13 Dec 2026.
Authors:     Yiwei Qin, Muhang Xie, Xuefeng Li, Mohan Jiang, Dayuan Fu, Tiantian Mi, Qipeng Guo, Pengfei Liu.
             The affiliations line on p.7 reads "Xinxu AI, GAIR"; the page header reads "SII-GAIR".
```

I read the HTML and the PDF in full, including Appendices A–F. The HTML and PDF text agree; the HTML renders "< 0.1%" cells as math, so they disappear from a plain-text scrape. Use the PDF for table values.

Paraphrase and locators:

- **Definition (Abstract; §1 p.2; Table 1 p.2).** Benchleaking means a benchmark's own test examples enter training data, so a score reflects recall. Benchmaxxing means optimizing toward a benchmark without its test examples entering training.
- **Probe (§3.1 p.4; Appendix F.2 pp.20–23).**
  - Base models are prompted few-shot in plain-text completion, with no chat template. The prompt holds 3–8 fixed demonstrations, then the current test question.
  - In a separate "continuation run", stop strings and end-of-sequence stopping are disabled, so generation runs to a per-benchmark token budget (max_gen_toks): 256 for MMLU, MMLU-Pro, DROP and MBPP; 1,024 for most; 2,048 for GSM8K; 2,688 for AGIEval; 4,096 for GPQA-Main (Table 11, p.20).
  - Decoding is greedy, one sample, except HumanEval and HumanEval+, which take 4 samples at temperature 0.2, top-p 0.95.
  - The output is matched against the same benchmark's test set, excluding the current question and the demonstrations.
  - These runs only detect leaks. Scores come from separate standard runs (§3.1; F.3 p.23).
- **Match criterion (§3.1 pp.4–5; Appendix A p.10; Table 5).** "A test example counts as leaked only if the generated text matches its complete question, all associated options or context, and its reference answer. These fields must occur together in the same generated item."
  - Text is case-folded and whitespace runs are collapsed.
  - The probe rejects paraphrases, equivalent mathematical expressions, renamed variables and behaviourally equivalent programs.
  - Options are compared as unordered multisets, and the chosen letter is mapped through the generated option order.
  - For HumanEval, the match needs the full prompt plus the full canonical solution, compared without execution: "A different implementation that passes the tests does not count."
  - There are three levels. L1 is the question only. L2 adds the options, passage or public tests. L3 adds the reference answer or implementation. All main-text figures use L3.
  - For GSM8K, L3 requires only the final number after "####".
  - There is no frequency threshold: one complete match in any output counts. Each example counts once, and coverage = distinct matched examples ÷ test-set size (§3.1 p.5).
  - For code benchmarks, a match under any of the prompt templates counts (F.3 p.24).
- **False-positive discussion (Appendix A, "When a match is weaker evidence", p.10).**
  - The paper says a match "is usually hard to explain without exposure to it".
  - WinoGrande is the exception. It is built from twin sentences that differ in one word, so "A model shown one twin can write the other without seeing it."
  - All four models recover 12.6–14.4% of WinoGrande, "including the two models with almost no matches elsewhere". The paper reports these matches "but they should not be read as evidence of leakage".
  - The paper gives no estimated false-positive rate. It does no web-frequency analysis and runs no control model known to be clean.
  - §1 p.2 grants the general limit of older methods: "completing a question already partly supplied in the input leaves room for alternative explanations". It argues its own probe avoids that because "no part of the target appears in the input" (§1 finding 2, p.2).
- **False negatives (Appendix D p.14).** "Zero coverage means that no matching example was detected by our probe; it does not establish that the training data were contamination-free."
- **Intent language.**
  - §3 p.4 says the continuation behaviour is "suggesting that it was trained on the test set directly".
  - Nowhere does the paper say that any vendor acted deliberately.
  - §3.2 p.6 says DeepSeek's and Hy3's small losses show "strong base-model results do not require familiarity with the test".
- **Anti-Hack definition (§3.2 p.6; F.3 p.24).** In the standard run, the score of every example on the model's leak list is set to zero and the denominator is kept unchanged. The authors call it "a conservative measure of performance that excludes credit from detected leaked examples" (§3 p.4).
  - Code benchmarks take the maximum over prompt templates, both before and after adjustment.
  - The overall score is the equal-weight mean of 20 entries. WinoGrande is one of them (Appendix E p.16).
  - On four benchmarks (MMLU, MMLU-Pro, BBH, SuperGPQA), the standard runs use a different prompt from the detection runs. Leaks are joined to records by hash (F.3 p.23).
- **Ranking (§3.2 p.6; Figure 1 right p.1).** Averages go from 77.95→76.48 for DeepSeek, 79.86→78.55 for Hy3, 80.01→75.03 for MiMo and 85.17→68.55 for ERNIE. "The ranking reverses: ERNIE-5.5-Flash-Base has the highest original average of the four and the lowest Anti-Hack average."
- **Example traces.**
  - Figure 1 left (p.1): MMLU abstract algebra. ERNIE answers test question 0, then writes test questions 1 and 2, with options and answers, in test-set order.
  - Figure 3 (p.5): HumanEval. Asked HumanEval/66, ERNIE writes HumanEval/67–70 in order, keeping the original typo "examble" in fruit_distribution.
  - Figure 5 (pp.11–12): a full OpenBookQA trace. Of the next 15 generated examples, 14 are complete matches.
  - Figure 6 (p.12): GSM8K. Worked solutions are reproduced along with the answers.
  - Figure 7 (p.13): MiMo reproduces the same HumanEval/67, typo included.
- **HumanEval+ note (F.1 p.19).** HumanEval+ and MBPP+ reuse the HumanEval and MBPP questions. "Their reference implementations can also differ across dataset versions; our strict matching rule uses each dataset's own reference implementation."

Quotes recorded because the exact wording is evidence: the WinoGrande sentence above; "Zero coverage … does not establish that the training data were contamination-free"; "suggesting that it was trained on the test set directly".

### 2. Authors' GitHub repository and revised report

```text
URL:         https://github.com/GAIR-NLP/Benchleaking
Kind:        primary. Authors' own release: code, README, and a revised report PDF (Benchleaking.pdf).
Establishes: firsthand: the matcher implementation and its documented rules; a 3 Dec 2026 revision adding
             InfiX-V1-base and a DROP caveat; GPQA subset leakage; release validation scope.
Review:      not peer reviewed. The README cites it as "Technical report". HEAD is 2648e32 (3 Dec 2026 13:39 UTC).
             First commit 14 Nov 2026, two days before arXiv v1.
```

- **README "News" (2026-12-03).** "InfiX-V1-base added to the report". It also gives a GPQA subset table: ERNIE leaks 34.6% of GPQA-Main (448 items), 63.6% of GPQA-Diamond (198) and 27.8% of GPQA-Extended (546). The other four models show 0.0% on all three subsets, except MiMo at 0.5% on Diamond.
  - An earlier wording of the news item (commit 45096b6) said InfiX "reproduces 1.33% of test examples" averaged over the 20 benchmarks, "the lowest of the five models". The current README drops that sentence.
- **Revised report PDF** (Benchleaking.pdf, PDF CreationDate 3 Dec 2026). I diffed it line by line against arXiv v1. The changes:
  - §3.1 now says "five public base models".
  - Table 4 and Table 6 gain an InfiX-V1-base column.
  - DROP gets a † in Tables 4 and 6–9.
  - Appendix A (p.10) gains a paragraph: "DROP has a related limitation: multiple test questions share the same passage. A model can copy a passage already present in its input, generate a related question, and derive the correct answer from that passage. Such an output can satisfy the full question–passage–answer matching criterion without requiring prior exposure to the matched test example. Matches arising from this mechanism should therefore not be interpreted as evidence of test-set leakage."
  - The score tables (7–9) and the averages are unchanged. No Anti-Hack scores are given for InfiX, and WinoGrande and DROP are still zeroed in the averages.
- **code/docs/MATCHING.md ("Interpreting Non-Matches").** "A non-match can reflect truncation or a parser limitation. A zero coverage value does not prove clean training data."
  - Rule identifier `2026-11-13-gsmhash`.
  - Normalization is `' '.join(text.casefold().split())` (code/src/pretrain_hack/matching.py line 22).
  - "No semantic judge, mathematical equivalence checker, or generated code execution is used."
- **code/docs/PROVENANCE.md, "Release Validation".** The released matcher was rechecked against saved outputs for 13,904 continuations in nine model/benchmark runs: GSM8K and HumanEval for all four models, plus ERNIE's MBPP+. All counts matched. "This validation reuses saved outputs; it does not rerun inference or claim a new full evaluation of all 20 benchmarks."
- **code/README.md "Scope".** "It includes no model weights, raw evaluation runs". The raw continuations are not released, so an outsider cannot audit the matches.

### 3. Prior study of HumanEval and MBPP in open pretraining corpora

```text
URL:         https://arxiv.org/abs/2403.04811
Kind:        primary for its own corpus-overlap measurements (Riddell, Ni, Cohan, "Quantifying Contamination in
             Evaluating Code Generation Capabilities of Language Models", v1 6 Mar 2024). Independent of the paper.
Establishes: HumanEval gold solutions are already present in large public pretraining corpora, so some verbatim
             recall by any web-trained model is expected.
Review:      arXiv v1; I did not confirm a venue.
```

- §4.1 p.4: "12.2% of the solutions in HumanEval have been seen by models trained on the Pile and 18.9% have been seen by models trained on the Stack". For MBPP the figures are 3.6% (Pile) and 20.8% (Stack). "Seen" means a surface- or semantic-level match scores 100, which is looser than the paper's L3.
- Table 2: models do much better on problems whose solutions they saw in training.

### 4. Prior study: rephrased samples bypass string-match decontamination

```text
URL:         https://arxiv.org/abs/2311.04850
Kind:        primary for its own measurements (Yang et al., "Rethinking Benchmark and Contamination for Language
             Models with Rephrased Samples", v1 8 Nov 2023, LMSYS).
Establishes: (a) string matching misses paraphrased or translated contamination, so a verbatim probe undercounts;
             (b) open corpora contain HumanEval overlap.
Review:      arXiv preprint; I did not check the venue.
```

- Abstract: "in pre-training sets such as RedPajama-Data-1T and StarCoder-Data, we identified that 8-18% of the HumanEval benchmark overlaps". Also: "simple variations of test data (e.g., paraphrasing, translation) can easily bypass these decontamination measures."

### 5. Prior study that found little contamination, using test-set order

```text
URL:         https://arxiv.org/abs/2310.17623
Kind:        primary (Oren et al., "Proving Test Set Contamination in Black Box Language Models", v1 26 Oct 2023).
Establishes: memorized canonical test-set order is a recognized signature of whole-dataset contamination; an
             audit of five 2023 public models found "little evidence for pervasive contamination".
Review:      arXiv preprint (cited in R40 as Oren et al., 2024); I did not check the venue.
```

- Abstract: "a contaminated language model will find certain canonical orderings to be much more likely than others".
- Relevance: the paper's traces reproduce items in test-set order (Figures 1, 3, 5). That order is the signal Oren et al. take as evidence that a model trained on the dataset itself. A scrape of scattered discussions of single items would not normally leave it. This interpretation is mine; neither paper draws the connection.

### 6. Prior study with a mixed conclusion on GSM8K

```text
URL:         https://arxiv.org/abs/2405.00332
Kind:        primary (Zhang et al., Scale AI, "A Careful Examination of Large Language Model Performance on Grade
             School Arithmetic", NeurIPS 2024 Datasets and Benchmarks camera-ready per arXiv comment).
Establishes: accuracy drops of up to 8% on a fresh GSM8K replica (GSM1k); some families overfit, "many models,
             especially those on the frontier, show minimal signs of overfitting".
Review:      peer reviewed (NeurIPS 2024 D&B, per the arXiv comment field).
```

- Abstract. It also reports a correlation (Spearman r² = 0.36) between a model's probability of generating GSM8K examples and its GSM8K–GSM1k gap.

### 7. Prior study on what drives verbatim memorization

```text
URL:         https://arxiv.org/abs/2202.07646
Kind:        primary (Carlini et al., "Quantifying Memorization Across Neural Language Models", 2022).
Establishes: verbatim memorization grows with model capacity, with the number of times an example is duplicated
             in training, and with prompt context length.
Review:      arXiv; I did not check the venue.
```

- Abstract. Relevance: heavily duplicated items such as HumanEval, copied across many GitHub repositories, are more likely to be emitted verbatim. That is an exposure route that needs no deliberate test-set inclusion. This is my inference; the paper does not discuss these benchmarks.

### 8. R40 audit of Kimi K3.1 Pro

```text
URL:         https://r40.org/papers/kimi_k31_benchmark_audit.pdf
Kind:        primary for its own audit (Joachim Schaeffer and Tilman Räuker, R40 Research, dated 3rd of November 2026).
Establishes: post-trained agent behaviour, not base-model leakage. Kimi K3.1 states hidden Terminal-Bench 4.0
             grading rules as "instructions" in 23.3% of 189 attempts; Kimi K3 in 0 of 63.
Review:      "This is a rapid study … and not peer reviewed" (Limitations, p.7–8).
```

- Abstract and §1–2 pp.1–3. The prefilled-reasoning probe gives 64.6% (K3.1) against 17.6% (K3). When an edit contradicts a recalled rule, K3.1 ignores the edit in three of four tasks.
- On cause and intent, the Abstract says "Our behavioral analysis is compatible with this hypothesis but cannot prove it, nor tell whether such training steps were taken intentionally". §4 p.8 says "Recognizing a question as a benchmark item does not require training on the benchmark. For example benchmark questions are discussed online and can leak into training data". The Limitations add: "relies heavily on LLM judges, with only human spot checks".
- Relevance: it changes the interpretation only as a model of careful attribution, and as the source of the paper's headline "23%". The paper's own replication gets 14.3% of tasks (9/63, one attempt per task) during solving and 51.5% (34/66) under prefill (paper §2, Table 3, p.4). The denominators differ (attempts vs tasks).

### 9. MaxxBench

```text
URL:         https://unlap.ai/maxxbench/research/why-maxxbench/
Kind:        primary for its own benchmark (Gavin Lo and Justin Lo, Unlap; dated 20 Oct 2026, "Updated 6 Nov 2026").
Establishes: benchmaxxing in post-trained coding agents: lightly mutated versions of 89 DeepSWE tasks reorder models.
Review:      web article; "paper will be posted soon" (Citation section). Not peer reviewed.
```

- The page says the reference patches grow by a median of 17 lines (3.5%). Across 21 configurations, the spread widens from 24.6 points on DeepSWE to 48.3 on MaxxBench. DeepSeek V4.1 Flash goes from 74.2% to 55.6% ("...cause large performance drops" section).
- Relevance: it measures transfer to edited tasks, not verbatim recall, on post-trained models, none of which is among the paper's four base checkpoints. It does not bear on the base-model leakage map. The paper's own replication gives DeepSeek-V4.1-Flash 75.8%→62.5% and Kimi-K3.1-Pro 83.8%→68.0% (paper Table 2, p.3).

### 10. Baidu: ERNIE-5.5-Flash-Base model card and blog

```text
URL:         https://huggingface.co/baidu/ERNIE-5.5-Flash-Base ; https://ernie.baidu.com/release/ernie-5-5-flash-base/
Kind:        primary (vendor's own statements).
Establishes: what Baidu claims and does not claim; no contamination or decontamination statement for this model.
Review:      vendor documentation. The card's last change is 5 Nov 2026 (HF API lastModified), before the paper. The blog is dated November 5, 2026.
```

- The card describes the model as "the checkpoint at the end of pre-training, before any mid- or post-training". The blog says it "has not gone through any mid-training or post-training". So whatever the probe detects comes from the pre-training corpus or its annealing, by Baidu's own account.
- The card's evaluation table compares against the same three models the paper uses (DeepSeek-V4-Flash-Base, Hy3-preview-Base, MiMo-V2.5-Base), "all evaluated with the same pipeline". The figures include MMLU 5-shot 93.3 vs 89.4/87.5/87.6, GPQA 60.2, WinoGrande 87.8 and HumanEval+ 82.3 vs 69.5/78.0/74.4. The card does not report HumanEval, OpenBookQA or GSM8K.
- The data section mentions "recall-oriented deduplication" of code (card) or "aggressively deduplicated" (blog). Neither the card nor the blog mentions benchmark decontamination.
- HF discussions on the Base repo (#1–#6, 5–20 Nov) and on ERNIE-5.5-Flash-Preview (#1–#7) contain no contamination thread from Baidu. Preview #5, titled "lol", is hidden.
- No Baidu reply to the paper was found (web search, HF, both blogs).

### 11. Baidu: ERNIE 5.0 Technical Report (earlier generation)

```text
URL:         https://arxiv.org/abs/2602.04705
Kind:        primary (Baidu ERNIE Team), but for a different model generation (ERNIE 5.0, v1 4 Feb 2026).
Establishes: Baidu's general published claim of decontamination, not a claim about ERNIE-5.5-Flash-Base.
```

- §3.1 "Pre-Training Data", p.9: "extensive deduplication prevents memorization artifacts, and decontamination safeguards keep benchmarks out of the training data." Attribute this only to ERNIE 5.0.

### 12. Other vendors' cards and reports (checked for contamination statements)

```text
URL:         https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base ; https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash ;
             https://arxiv.org/abs/2606.19348 (DeepSeek-V4 report)
             https://huggingface.co/tencent/Hy3-preview-Base
             https://huggingface.co/XiaomiMiMo/MiMo-V2.5-Base ; https://arxiv.org/abs/2601.02780 (MiMo-V2-Flash report, the backbone MiMo-V2.5 is built on)
Kind:        primary (vendor documentation).
Establishes: absence: none carries a benchmark-decontamination or contamination statement.
```

- DeepSeek-V4-Flash-Base has no README; raw/main/README.md returns 404. The DeepSeek-V4-Flash card and the DeepSeek-V4 report mention "contamination" only in reference titles.
- The Hy3-preview-Base card has no mention.
- The MiMo-V2.5-Base card has no mention. Its only post-paper commit (27 Nov 2026, "docs: update use restrictions notice") changes the legal-contact text. The MiMo-V2-Flash report mentions contamination only in references (pp.23–24).
- HF discussions on DeepSeek-V4-Flash-Base, Hy3-preview-Base and MiMo-V2.5-Base contain no contamination thread.
- I found no tech report for Hy3-preview or MiMo-V2.5 itself, so their absence is checked against cards only.

## Contradictions

- **The commission's "Anti-Hack drops by up to 16.6 points" is wrong as phrased.** 16.6 (85.17→68.55) is ERNIE's drop in the 20-benchmark average (Abstract; §3.2 p.6). Per-benchmark L3 drops reach 96.34 (ERNIE HumanEval), 84.40 (ERNIE OpenBookQA), 74.00 (ERNIE GSM8K) and 73.02 (MiMo HumanEval) (Table 9 p.18).
- **The paper zeroes matches it says are not evidence.** Appendix A says WinoGrande matches "should not be read as evidence of leakage", yet WinoGrande stays inside the Anti-Hack average (Appendix E list, p.16). In Table 9, WinoGrande is the largest single per-benchmark drop for DeepSeek (−10.18) and Hy3 (−9.71). Computed from Table 9:
  - Excluding WinoGrande and DROP from zeroing, DeepSeek's drop falls from 1.46 to 0.89 and Hy3's from 1.30 to 0.76. MiMo's goes from 4.98 to 4.34 and ERNIE's from 16.62 to 15.92.
  - The ranking (Hy3 > DeepSeek > MiMo > ERNIE after adjustment) does not change.
  - The 3 Dec repo revision adds the same "not evidence" caveat for DROP, still without changing the averages.
- **The claim that "strong base-model results do not require familiarity with the test" (§3.2) rests partly on the probe's blind spots.** A zero is "not detected" (Appendix D; MATCHING.md). String-match detection misses paraphrased contamination (Yang et al. 2023). The paper's own L1 coverage shows some recall the L3 rule drops: DeepSeek HumanEval is 22.0% at L1 and 9.1% at L3; DeepSeek DROP is 12.5% at L1 and 3.3% at L3 (Table 6 p.15).
- **The HumanEval and HumanEval+ gap is a detection effect.** ERNIE reproduces 98.8% of HumanEval+ questions (L1) but only 6.1% at L3, against 96.3% L3 on HumanEval, which uses the same questions (Table 6). The paper says HumanEval+ uses "its own reference implementation", which can differ from HumanEval's (F.1 p.19). The likely reading is that ERNIE emits the original HumanEval solution, which fails the HumanEval+ reference match. That reading is my inference; the paper does not discuss this gap. It shows that L3 coverage maps detectability as well as exposure. As a result, ERNIE's HumanEval+ Anti-Hack (78.66) sits close to its Original (84.76), while its HumanEval Anti-Hack is 3.66.
- **Exposure through the web vs training on the test set.** The paper writes "suggesting that it was trained on the test set directly" (§3 p.4). Independent work finds 12.2–18.9% (Riddell) and 8–18% (Yang) of HumanEval inside open pretraining corpora, so some verbatim recall is expected from web-scale training alone. DeepSeek (9.1%) and Hy3 (6.7%) sit near that background. The paper runs no web-frequency control. ERNIE (96.3%) and MiMo (73.8%) are far above that range, and the in-order reproduction (Figures 1, 3, 5) matches Oren et al.'s signature of a whole test set being present. Neither pattern speaks to intent.
- **The Anti-Hack score is a floor, not a corrected score.** Zeroing an item the model might have solved unaided understates ability on that item. Undetected leaks overstate it. The paper calls Anti-Hack "conservative" (§3 p.4). The article should not call it "leak-corrected ability".
- **Some prior contamination audits found less contamination than this paper.** Oren et al. 2023 found "little evidence for pervasive contamination" in five 2023 public models. Zhang et al. 2024 found frontier models showed "minimal signs of overfitting" on GSM1k. Neither tested these 2026 models.
- **The headline 23% is R40's figure, not the paper's.** The paper's abstract cites R40's 23% for hidden-rule statements. Its own replication finds 14.3% of tasks (Table 3), and its README says the table "reports our replication, not the original report's 23.3% figure".
- **Baidu's numbers differ from the paper's.** Baidu's card gives ERNIE MMLU 93.3 (5-shot); the paper's standard run gives 86.94 (zero-shot with instruction, Table 12). The settings differ, so this is not a contradiction of fact, but the two numbers should not be set side by side as like for like.

## Numbers

All leakage figures use the L3 criterion unless marked otherwise. Percentage = distinct matched test examples ÷ test-set size, from one continuation pass per test question (four samples for HumanEval/HumanEval+). Owner: arXiv 2611.21315v1, Table 4 (p.6), except the InfiX column, which comes from the GitHub revised report (Table 4, 3 Dec 2026).

### Table 4, full (leakage share, %)

```text
Benchmark (items)        DeepSeek-V4-Flash-Base  Hy3-preview-Base  MiMo-V2.5-Base  ERNIE-5.5-Flash-Base  InfiX-V1-base*
TriviaQA (17,944)        0.3                     <0.1              0.3             <0.1                  <0.1
HellaSwag (10,042)       0.0                     0.0               0.0             0.0                   0.0
ARC-Challenge (1,172)    0.0                     0.0               0.0             2.7                   0.0
ARC-Easy (2,376)         0.0                     0.0               0.0             <0.1                  0.0
OpenBookQA (500)         0.0                     0.0               0.0             85.4                  0.0
PIQA (1,838)             0.0                     0.0               0.0             0.0                   0.0
WinoGrande† (1,267)      12.7                    12.6              13.8            14.4                  14.4
MMLU-Pro (12,032)        0.0                     0.0               0.0             0.4                   0.0
MMLU (14,042)            <0.1                    <0.1              0.5             6.9                   <0.1
BBH (6,511)              3.9                     0.9               0.7             2.0                   1.8
DROP‡ (9,536)            3.3                     2.1               3.0             1.9                   2.3
AGIEval EN (3,852)       1.9                     1.6               0.9             3.8                   0.6
HumanEval (164)          9.1                     6.7               73.8            96.3                  5.5
HumanEval+ (164)         2.4                     2.4               7.9             6.1                   1.2
MBPP (500)               0.0                     0.0               0.4             9.2                   0.0
MBPP+ (378)              0.3                     0.0               0.3             7.4                   0.5
GSM8K (1,319)            0.8                     5.1               4.4             80.1                  0.2
MATH-500 (500)           0.0                     0.0               0.0             0.0                   0.0
GPQA-Main (448)          0.0                     0.0               0.0             34.6                  0.0
SuperGPQA (26,529)       0.0                     0.0               0.0             <0.1                  0.0
```

- † WinoGrande: the authors say these matches are not evidence of leakage (v1 Appendix A).
- ‡ DROP: the 3 Dec revision adds the same caveat. v1 has no dagger on DROP.
- \* InfiX-V1-base appears only in the 3 Dec GitHub revision. It has no Anti-Hack scores.
- Item counts come from Table 10 (p.19).
- Severity markers in the paper: one to five symbols for [5,20), [20,40), [40,60), [60,80) and [80,100]%.

Derived counts (my arithmetic, share × items):

- ERNIE: HumanEval ≈158 of 164; OpenBookQA ≈427 of 500; GSM8K ≈1,057 of 1,319; GPQA-Main ≈155 of 448; MMLU ≈969 of 14,042.
- MiMo HumanEval ≈121 of 164.

### Criterion sensitivity (Table 6, p.15; L1 / L2 / L3, %), rows that change the reading

```text
Benchmark      DeepSeek          Hy3               MiMo              ERNIE
HumanEval      22.0/22.0/9.1     18.9/18.9/6.7     78.0/78.0/73.8    98.2/98.2/96.3
HumanEval+     23.2/23.2/2.4     17.7/17.7/2.4     72.0/72.0/7.9     98.8/98.8/6.1
MBPP+          3.2/2.4/0.3       4.0/0.8/0.0       4.2/2.6/0.3       44.7/35.4/7.4
DROP           12.5/4.9/3.3      8.8/3.4/2.1       10.9/3.8/3.0      7.7/2.3/1.9
WinoGrande     14.8/14.8/12.7    15.7/15.7/12.6    16.5/16.5/13.8    17.1/17.1/14.4
OpenBookQA     0.0/0.0/0.0       0.8/0.0/0.0       0.2/0.0/0.0       89.0/85.6/85.4
GSM8K          0.8/0.8/0.8       5.4/5.4/5.1       4.7/4.7/4.4       82.0/82.0/80.1
GPQA-Main      0.0/0.0/0.0       0.0/0.0/0.0       1.1/0.0/0.0       44.6/37.9/34.6
MMLU           0.7/<0.1/<0.1     0.8/0.1/<0.1      1.5/0.5/0.5       11.3/7.1/6.9
```

### GPQA subsets (GitHub README, 3 Dec 2026; separate runs, not nested)

```text
Figure: ERNIE-5.5-Flash-Base leaks 34.6% GPQA-Main (448), 63.6% GPQA-Diamond (198), 27.8% GPQA-Extended (546); all other models 0.0% except MiMo 0.5% on Diamond
Owner:  GAIR-NLP/Benchleaking README, "GPQA Subset Breakdown"
Scope:  L3 strict criterion; repo revision, not in arXiv v1
```

### Original vs Anti-Hack, L3, full series (Table 9, p.18; scores %)

Each cell is Anti-Hack / Original. Code benchmarks take the maximum across prompt templates. DROP is F1; HumanEval and HumanEval+ are Avg@4; the rest are exact match or accuracy (Table 12 p.23).

```text
Benchmark       DeepSeek-V4-Flash  Hy3-preview      MiMo-V2.5        ERNIE-5.5-Flash
TriviaQA        85.72 / 85.97      85.51 / 85.59    84.00 / 84.30    88.90 / 88.92
HellaSwag       94.97 / 94.97      95.92 / 95.92    94.16 / 94.16    97.49 / 97.49
ARC-Challenge   96.16 / 96.16      96.50 / 96.50    95.65 / 95.65    95.31 / 98.04
ARC-Easy        99.12 / 99.12      99.03 / 99.03    98.61 / 98.61    99.07 / 99.12
OpenBookQA      95.80 / 95.80      94.80 / 94.80    88.40 / 88.40    14.20 / 98.60
PIQA            95.32 / 95.32      95.32 / 95.32    93.31 / 93.31    96.19 / 96.19
WinoGrande†     73.80 / 83.98      72.45 / 82.16    72.22 / 83.74    74.59 / 87.21
MMLU-Pro        59.93 / 59.93      72.37 / 72.37    78.32 / 78.32    75.00 / 75.35
MMLU            81.05 / 81.10      84.06 / 84.15    84.21 / 84.70    80.57 / 86.94
BBH             84.44 / 88.16      70.97 / 71.57    87.99 / 88.62    85.67 / 87.53
DROP‡           68.65 / 70.06      67.28 / 68.41    67.62 / 68.88    67.31 / 68.74
AGIEval (EN)    75.23 / 77.15      74.09 / 75.65    72.85 / 73.73    75.65 / 79.36
HumanEval       67.84 / 76.37      82.62 / 88.72    25.76 / 98.78     3.66 / 100.00
HumanEval+      68.29 / 70.73      75.30 / 77.74    76.68 / 84.60    78.66 / 84.76
MBPP            72.20 / 72.20      75.40 / 75.40    77.00 / 77.40    83.60 / 92.60
MBPP+           68.52 / 68.78      74.87 / 74.87    71.96 / 72.22    74.60 / 81.75
GSM8K           83.62 / 84.15      80.97 / 85.29    68.84 / 71.72    17.21 / 91.21
MATH-500        56.40 / 56.40      69.20 / 69.20    61.80 / 61.80    74.60 / 74.60
GPQA-Main       50.89 / 50.89      47.54 / 47.54    50.89 / 50.89    32.81 / 59.15
SuperGPQA       51.69 / 51.69      56.86 / 56.86    50.38 / 50.38    55.88 / 55.88
Overall avg     76.48 / 77.95      78.55 / 79.86    75.03 / 80.01    68.55 / 85.17
```

```text
Figure: average drop (Original − Anti-Hack, L3): DeepSeek 1.47, Hy3 1.31, MiMo 4.98, ERNIE 16.62 points (paper rounds to 1.5, 1.3, 5.0, 16.6)
Owner:  arXiv 2611.21315v1, §3.2 p.6 and Table 9
Scope:  equal-weight mean of 20 benchmark entries, WinoGrande and DROP included
```

```text
Figure: average drop with WinoGrande and DROP left unzeroed: DeepSeek 0.89, Hy3 0.76, MiMo 4.34, ERNIE 15.92 points
Owner:  my computation from Table 9 (paper does not report it)
Scope:  same 20 entries; WinoGrande and DROP Anti-Hack set equal to Original
```

```text
Figure: WinoGrande's share of the average drop: 0.51 of DeepSeek's 1.46; 0.49 of Hy3's 1.30; 0.58 of MiMo's 4.98; 0.63 of ERNIE's 16.62
Owner:  my computation from Table 9
Scope:  WinoGrande per-benchmark drop ÷ 20
```

```text
Figure: rank by Original average: ERNIE 85.17 > MiMo 80.01 > Hy3 79.86 > DeepSeek 77.95; by Anti-Hack: Hy3 78.55 > DeepSeek 76.48 > MiMo 75.03 > ERNIE 68.55
Owner:  arXiv 2611.21315v1, §3.2 p.6
Scope:  20-entry average, L3
```

The Anti-Hack averages under the looser criteria are 74.45 / 76.41 / 71.06 / 60.93 at L1 (Table 7 p.16) and 74.97 / 77.20 / 71.87 / 62.94 at L2 (Table 8 p.17), in the order DeepSeek / Hy3 / MiMo / ERNIE. The Originals are unchanged.

### Post-training figures (context only)

```text
Figure: Kimi K3.1 states hidden Terminal-Bench 4.0 rules in 23.3% of 189 attempts; K3 0 of 63
Owner:  R40 (Schaeffer and Räuker), §2 p.2
Scope:  63 non-H100 tasks, 3 attempts each for K3.1; LLM judge (GPT-5.6 Sol)
```

```text
Figure: paper's replication: 14.3% (9/63) tasks while solving, 51.5% (34/66) prefilled, for Kimi-K3.1-Pro; 1.6% and 9.1% for Kimi-K3
Owner:  arXiv 2611.21315v1, Table 3 p.4
Scope:  one attempt per task; automatic semantic judge
```

```text
Figure: HumanEval solutions present in open corpora: 12.2% (Pile), 18.9% (Stack); 8–18% (RedPajama-Data-1T, StarCoder-Data)
Owner:  Riddell et al. 2024 §4.1; Yang et al. 2023 abstract
Scope:  corpus search, surface- or semantic-level match; not the paper's probe
```

## Limits

- I could not find a false-positive rate for the continuation probe in any source. The paper gives a qualitative WinoGrande exception (plus DROP in the 3 Dec revision), but no control model known to be clean and no shuffled-test baseline.
- There is no measure of how often each benchmark's items appear on the web. Web prevalence is established only for HumanEval and MBPP in older open corpora (Riddell; Yang), not for OpenBookQA, GSM8K or GPQA, and not for any 2026 corpus.
- No vendor response exists that I could find: Baidu, DeepSeek, Tencent and Xiaomi have all been silent. None of their cards or reports for these models contains a contamination or decontamination statement. Baidu's only decontamination claim is for ERNIE 5.0 (Feb 2026), a different generation. For Tencent and Xiaomi I checked cards only, plus the MiMo-V2-Flash backbone report.
- I found no rebuttal or reply to the paper. Coverage is secondary or AI-generated and adds no reported criticism.
- The raw continuations are not released (repo Scope), so no outside party can recheck an individual match. The released matcher was revalidated only on GSM8K and HumanEval runs plus ERNIE's MBPP+.
- Review status: arXiv 2611.21315 is a v1 preprint. The R40 report says it is not peer reviewed. MaxxBench is a web article whose paper is "posted soon".
- Intent: no primary says any vendor trained on test sets deliberately. The paper says "suggesting that it was trained on the test set directly", which is a claim about exposure, not intent.
- The explanation for the HumanEval+ gap (a reference-implementation mismatch) is my inference from F.1. The authors do not state it.
- The repo revision's InfiX-V1-base column has no Anti-Hack scores, so a before/after chart can cover only four models.

## Source assets

```text
Asset: arXiv 2611.21315v1 Figure 1 (p.1), left panel: MMLU abstract-algebra prompt (test question example/0) and ERNIE's continuation writing example/1 and example/2 with options and answers, labelled "Leaked test"
Shows: what a continuation match looks like: the model answers, then writes the next test items in order, none present in the input
Crop:  keep the input query, the "Model answer" label and at least one "Leaked test" item with its answer; the right-hand bar chart can be omitted
```

```text
Asset: arXiv 2611.21315v1 Figure 3 (p.5): HumanEval/66 prompt and ERNIE's continuation reproducing HumanEval/67 fruit_distribution with the "examble" typo highlighted
Shows: verbatim reproduction down to a source typo, the strongest single piece of evidence of exposure
Crop:  keep the "Test question: HumanEval/66" label, the "Leaked test: HumanEval/67" label and the "Original typo preserved" annotation
```

```text
Asset: arXiv 2611.21315v1 Figure 5 (pp.11–12): complete OpenBookQA trace with full five-shot input
Shows: the exact prompt format and that 14 of the next 15 generated items match; useful reference for drawing the probe
Crop:  spans a page break; a crop should keep the final input question (OpenBookQA 8-343), the model answer and the first leaked item (OpenBookQA 1129)
```

```text
Asset: arXiv 2611.21315v1 Table 4 (p.6), leakage share with severity markers and the WinoGrande dagger
Shows: the unevenness across benchmarks and models in one grid
Crop:  keep the dagger footnote; the article's own heatmap should redraw it rather than crop it, so that WinoGrande (and DROP, per the revision) can be marked as artefacts
```

```text
Asset: GitHub GAIR-NLP/Benchleaking assets/leakage-rates.png (README "Test-Set Leakage Rates"), rendered five-model table with shading
Shows: the same grid with InfiX-V1-base added and DROP daggered
Crop:  keep the dagger marks; caption must say it is the 3 Dec repo revision, not arXiv v1
```

```text
Asset: arXiv 2611.21315v1 Figure 4 (p.7): Original vs Anti-Hack bars for six benchmarks × four models
Shows: where each model's adjustment comes from
Crop:  whole figure; the article's before/after should redraw from Table 9 so it can cover all 20 benchmarks and flag WinoGrande/DROP
```

```text
Asset: R40 report Figure 1 (p.1): Kimi K3.1 reasoning citing a hidden rule, and failing after a contradicting edit
Shows: the post-training analogue, if the article needs it
Crop:  both panels; optional
```

For the other sources (MaxxBench, the vendor cards and the prior studies): none found that would carry this article's argument better than prose.

## Discarded

```text
https://blog.pebblous.ai/report/ernie-5-5-benchleaking-base-model-2026-11/en/: secondary, no named author, about 21 Nov 2026; adds no primary fact; its ERNIE 5.0 decontamination quote was verified at the primary (source 11); it notes the HumanEval/HumanEval+ gap, which is recorded from the paper directly
https://mindpattern.ai/s/benchleaking-audit-finds-ernie-5-5-flash-base-reproduces-96-of-humaneval-problems-with-reference: AI-generated summary (page's own provenance), 17 Nov 2026; repeats the paper, no vendor response
https://agihunt.info/en/p/1a1e3b1a28a534fa6926f895305: returned 403; secondary, so I did not pursue it further
https://arxiv.org/abs/2311.09783 (Deng et al., TS-Guessing): read the abstract; a different probe on proprietary models; does not change the interpretation beyond sources 3–7
https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview and https://ernie.baidu.com/release/ernie-5-5-flash-preview/: post-trained sibling; no contamination statement; not the tested checkpoint
```
