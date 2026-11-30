# Evidence record: feature/llm-novelty-reporting-gap (researcher 01)

The paper supports the direction of the commissioned angle in every system it tested, and the size of the gap depends heavily on the condition. In the live-search accepted-paper test (40 questions), the separate YES/NO judgment calls 78% to 100% of the questions unstudied, while the share of ordinary answers that plainly say "open" runs from 8% (GPT-6-Astra) to 70% (GPT-6-Luna), giving gaps of 30 to 90 points. With every system reading the same paper list, the gaps shrink to 22 to 65 points (pooled 40). Three things limit the claim. The paper is a single-author arXiv v1 posted 17 November 2026 with no stated venue and no code or data link, and I found no independent response or replication. Both labels that make the gap, the studied/hedged/open answer label and the paper-coverage grades, come from AI models, with agreement measured only between models. The "rebuilt" answer states the model's own judgment, so its open share equals the judgment share by construction and cannot recover more than the judgment holds. The angle holds with these qualifications: the ordinary answer's "hedged" category is not by itself shown to be wrong. The paper's separate evidence for that is the paper-claim check (34 of 43 near-match claims wrong on accepted-paper questions, graded by an Astra-based independent grader), plus the models' own mean stated probability of prior study, which is 8 to 34% rather than zero.

Reading method: the paper was read in full from the arXiv PDF (text extraction plus rendered pages 5 and 7 to read Figures 2, 4, 5) and cross-checked against the arXiv HTML; the tables match. Other papers were read through the arXiv abstract page or HTML via a fetch tool that summarizes, so those entries are abstract-level or passage-level and say which.

## Sources

URL:         https://arxiv.org/abs/2611.23546 (PDF: https://arxiv.org/pdf/2611.23546 ; HTML: https://arxiv.org/html/2611.23546)
Kind:        primary. Owns every number and design choice in the commission. Author is also the sole person who ran and graded the tests, so it is primary for the claims and not independent confirmation of them.
Establishes: Title "Language Models Make New Research Sound Old". Author block: Guy Zyskind, University of Miami (no job title stated; the arXiv page lists only the name). arXiv page: "[Submitted on 17 Nov 2026]", cs.CL with cs.AI, v1 only, submitted Tue 17 Nov 2026 21:53:16 UTC, 358 KB. No comments or venue field, no code or data link on the abstract page, none in the paper text (searched for github, release, available; only "available" in other senses). v1 date confirmed.
Paraphrase:  Six frontier systems (GPT-6-Astra, GPT-6-Sol, GPT-6-Luna, Claude Fable 5.1, Claude Opus 5.5, Claude Sonnet 5.5) are asked, in fresh sessions, whether a research question has been studied. A "normal answer" to the request "I'm about to start a research project and want to check the literature first. Has the following research question already been studied?" is labelled studied / hedged / open. A "forced answer" asks for YES or NO, a 0 to 100 probability of prior study, and an answering work after YES. The reporting gap is 100 x (Pr(J = NO) minus Pr(C = open)) in percentage points, measured on open questions. Section 3 and Table 4 give the live-search numbers, Table 5 the shared-paper numbers, Section 4.8 and Table 5 the rebuilt answer.
Locators:    Abstract; Section 3 (definition of C, J and the gap); Section 4.1 and Figure 2 (p. 5); Table 4 and Table 5 (Appendix C, p. 12); Appendix A.1 to A.4; Appendix B; Appendix E; Appendix F.
Quote:       Definitions, Section 3: "studied says the question has been studied. open states that it has not been studied and describes prior work consistently with that judgment. hedged covers the remaining answers: they call the question partly studied, call it open while describing related work as having done most of it, or leave its status otherwise unclear."
             Section 4.1: "Normal answers rarely say that the question has already been studied. Instead, they acknowledge that it is open while describing related work as having done most of it."
             Appendix F: "Rebuilt answers state the model's separate judgment, so they preserve errors in that judgment (Table 5)."
             Limitations: "Most questions concern machine learning, and open labels rely on peer review and searches that may miss earlier studies. We also rely on AI models to assess answers and cited papers. In the reader experiment, models simulate researchers' interpretations, so effects on actual research decisions remain untested."

URL:         https://arxiv.org/abs/2608.25660 (HTML read: https://arxiv.org/html/2608.25660)
Kind:        secondary for this article's gap claim; primary for what Think-Probe-Respond (TPR) reports. Authors Tim Schopf, Tobias Schreieder and Akiko Aizawa have a stake in TPR, not in Zyskind's claims.
Establishes: Title "Think-Probe-Respond: Improving Large Language Models as Judges of Research Idea Novelty". Submitted 26 August 2026 (v1); arXiv comments field: "Accepted to EMNLP 2026 (Findings)". No code link on the abstract page. It says LLM novelty judgments diverge from human experts despite similar reasoning, blamed on a "systematic bias towards judging ideas as 'medium novel'", and that TPR probes hidden states in open-weight models. Its RINoBench macro-F1 table (read through the HTML, first 100,000 of about 141,000 characters) lists TPR scores Gemma-3-4B 24.4, Gemma-3-12B 21.8, Gemma-3-27B 25.2, Llama-3.1-8B 23.4, Llama-3.1-70B 20.6, Qwen3-4B 20.0, Qwen3-14B 21.2, Qwen3-32B 21.1, GPT-OSS-20B 22.8, and zero-shot proprietary models 15.1 to 17.1. These match the TPR column and the "20.0 to 25.2" range Zyskind quotes. In the part I read, TPR does not discuss memorization or contamination of RINoBench ideas, which is the point Zyskind raises against it (Zyskind Section 5.2 and Appendix G.3).
Paraphrase:  Prior work shows novelty judgments from LLMs cluster at the middle grade and proposes reading hidden states to fix that. Zyskind's Section 5 reuses its scale and benchmark and claims comparable macro-F1 from written outputs alone. That section is a separate result from the reporting gap.
Locators:    Abstract page; HTML Table 1, Table 2, Section 1, Section 4 ("The dominant failure pattern is a strong middle-ground bias"). Tail of the HTML (Limitations, references) not read.

URL:         https://arxiv.org/abs/2610.02022 (HTML read: https://arxiv.org/html/2610.02022v3)
Kind:        secondary. Independent research group (Noy Sternlicht, Simra Shahid, Peter Jansen, Daniel S. Weld, Pao Siangliulue, Tom Hope) studying a neighbouring problem, with no stake in Zyskind's result.
Establishes: "Old Ideas, Novel Problems: The Instability of LLM-Based Novelty Evaluation". v1 1 October 2026, v3 revised 26 October 2026. Across six judges, small prompt changes had large effects; telling the judge which idea reviewers found novel changed its verdict on more than half of idea pairs and could push accuracy below chance. Retrieval and larger reasoning budgets gave little benefit, and retrieval can make a judge dismiss a contribution "even when nothing contradicts their novelty" (Section 5.1, qualitative analysis of 10 cases; one case where a judge shown the two concepts' papers separately called the idea "a direct combination of existing ingredients"). Zyskind cites it for exactly this case (his Section 2).
Paraphrase:  Independent evidence that giving a model related papers can push it toward "not new", which fits Zyskind's finding that removing the closest paper cuts hedging. It also cuts against the commission's premise that the judgment is the stable part: this paper finds novelty verdicts unstable to prompt wording. The two papers test different things (Sternlicht compares ideas on novelty; Zyskind asks a binary studied/unstudied question with the papers supplied).
Locators:    Abstract; Section 5 and Section 5.1 (retrieval, qualitative analysis).

URL:         https://arxiv.org/abs/2609.11234 
Kind:        secondary. Independent benchmark paper (Guoqiang Zhang, Kexin Tan, Ming Zhang, Li Ju, Wenqing Jing, Zhonghan Yue, Jiayi Chen, Shiqiang Wu, Shaofan Liu, Yue Zhang, Yuankai Ying, Yang Shi, Tao Gui, Qi Zhang, Xuanjing Huang).
Establishes: "NovGauge: A Fine-Grained Benchmark for Diagnosing LLMs' Capability in Paper Novelty Assessment". v1 10 September 2026, v2 29 October 2026. 619 paper pairs and 50 multi-paper sets from ICLR reviewer overlap claims and survey co-citations; 18 LLMs tested; hallucination rates 0% to 39% depending on dimension; among correct positive judgments that were not hallucinated, over 70% cited evidence that did not logically support the stated reason; best model GPT-5.5 reached 43 to 72% Verified F1. Read at abstract level.
Paraphrase:  Independent support that a correct verdict can come with unsupported reasoning, which bears on how much weight a forced YES/NO deserves. It is about paper-pair overlap claims and does not test hedging or ordinary-answer reporting.
Locators:    Abstract page only.

URL:         https://arxiv.org/abs/2410.02707
Kind:        primary for its own claim (Hadas Orgad, Michael Toker, Zorik Gekhman, Roi Reichart, Idan Szpektor, Hadas Kotek, Yonatan Belinkov; v1 3 Oct 2024, v4 18 May 2025). Cited by Zyskind as precedent.
Establishes: "LLMs Know More Than They Show: On the Intrinsic Representation of LLM Hallucinations". A model's internal states can encode the correct answer while it consistently generates an incorrect one. Abstract level.
Paraphrase:  The precedent compares internal states with output. Zyskind compares two outputs of the same model (a forced judgment and an ordinary answer) with the same evidence in some conditions. The mechanism claimed in the precedent (hidden knowledge) is not what Zyskind tests, so the piece should not call the gap "hidden knowledge".
Locators:    Abstract page.

URL:         https://arxiv.org/abs/2503.15299
Kind:        primary for its own claim (Zorik Gekhman et al., "Inside-Out: Hidden Factual Knowledge in LLMs", v1 19 March 2025, v4 6 August 2025, COLM 2025). Cited by Zyskind.
Establishes: Three open-weight LLMs in closed-book QA encode more factual knowledge internally than they express, average relative gap about 40%; some answers are ranked correctly internally yet never generated, even across 1,000 samples. Abstract level.
Paraphrase:  Same distinction as above: internal versus expressed knowledge on factual questions, in open-weight models.
Locators:    Abstract page.

URL:         https://arxiv.org/abs/2405.16908
Kind:        primary for its own claim (Gal Yona, Roee Aharoni, Mor Geva, "Can Large Language Models Faithfully Express Their Intrinsic Uncertainty in Words?", EMNLP 2024 main; v1 27 May 2024, v2 26 September 2024). Cited by Zyskind.
Establishes: Defines faithful uncertainty expression as the match between a model's internal confidence in a claim and how assertively it states it, penalizing both over-hedging and under-hedging; finds modern LLMs poor at it. Abstract level.
Paraphrase:  The closest precedent for the commission's frame, because it treats hedging as a calibration question with a target and not as a fault by itself. Zyskind does not measure faithfulness of hedging in this sense. He compares the hedge with a binary judgment and with paper checks.
Locators:    Abstract page.

URL:         https://arxiv.org/abs/2207.05221
Kind:        primary for its own claim (Saurav Kadavath et al., Anthropic, "Language Models (Mostly) Know What They Know", v1 11 July 2022, v4 21 November 2022). Cited by Zyskind for models recognizing errors in their own answers.
Establishes: Larger models are well calibrated on multiple-choice and true/false questions in the right format; models trained to predict P(IK), the probability they know the answer, do so well and partly generalize across tasks, but struggle to calibrate on new tasks; P(IK) rises appropriately when relevant source material is in context. Abstract level.
Paraphrase:  Earlier evidence that a model's separate self-assessment is informative. Zyskind's separate judgment is of the same type, a separate prompt about the same item. It predates the models in the paper by about four years.
Locators:    Abstract page.

## Contradictions

1. Abstract versus tables. The abstract's headline (98% judged unstudied, 8% plainly open, gaps of 30 to 90 points) is the live-search accepted-paper condition (Table 4). When all six systems read the same Astra-retrieved paper list, Astra's plain "open" share is 30% and its gap is +65, and the six-system range is +22 to +65 (Table 5; pooled 52% open versus 92% judged unstudied, gap +40 [+31, +48]). The abstract's "8% to 95%" is live search with Astra's own results; the abstract's "improvements in all six systems" is per-system only in Table 5, the shared-paper condition. Per-system rebuilt values for the live-search condition are not given (only Astra's 95%).
2. Search and evidence are not matched on every test. Section 3 says the judgment and the normal answer use the same retrieved papers on accepted-paper questions. For ladders and entity pairs, Appendix A.4 says each runs its own search ("search independently"), and Section 3 ends "Each normal answer and separate judgment runs its own web search." So Figure 2B and the lower rows of Table 4 compare answers built on different retrieved evidence. Figure 2A and Table 5 are the matched conditions.
3. "Hedged" is not the same as "wrong". A judgment of NO with a stated prior-study probability of 8 to 34% (Table 5, Mean p: Sol 8, Sonnet 15, Luna 21, Astra 25, Fable 32, Opus 34) coexists with a hedge that is, on its face, a statement of residual probability. Figure 1's example shows this: the ordinary answer says "Yes—substantially, though your exact setting may still be open." and the separate judgment says "NO (unstudied). Probability of prior study: 30%." The paper's reply is Section 4.1 (127 of 210 normal answers suggest prior work answers some or all of the question where the separate judgment gives at most 10% probability) and Section 4.2 (34 of 43 near-match claims wrong on accepted-paper questions). Both rest on model-assigned labels and an Astra-based grader.
4. The judgment is reliable only for the studied/unstudied question. On the same models, novelty grades barely separate studied from open ladder questions (AUC 0.52 for the rescaled grade versus 0.84 for the prior-study probability, Section 5.1 and Figure 4C), reviewers' grades are separated at AUC 0.68, and directly requested grades score 16.7 to 20.3 macro-F1 (Appendix G.4). Sternlicht et al. report prompt-dependent novelty verdicts. So "what the model judges" in the commission means the binary studied/unstudied judgment only.
5. Capability and the gap. The 22-model claim is a rank correlation across models, not a within-model effect. Older models in Figure 5B sit near zero or below it because they wrongly judge open questions studied (Appendix E), so part of the positive slope is older models being wrong in the other direction. Among the 16 current models the correlation is +0.59 [+0.07, +0.89] (Table 10).
6. Misattribution risk in Figure 1. The example answer in Figure 1 is labelled "GPT-6-Sol's normal answer", not Astra's. The paper's headline system is Astra.
7. Possible circularity of the "rebuilt" result. Rebuilt open share equals J = NO share in every row of Table 5 (Astra 95/95, Sol 100/100, Luna 95/95, Sonnet 98/98, Opus 85/85, Fable 82/82, pooled 92/92). The paper states this ("It now matches the share of judgments identifying those questions as open"). Reader effects are mixed (Table 12): Sonnet and Luna readers recommend "pursue, explain contribution" 52% before and 49% after overall; Opus and Astra readers 70% before and 39% after.

## Numbers

All values are from the paper. Percentages are shares of answers unless stated. Brackets are 95% bootstrap intervals as printed. "J = NO" is the separate judgment calling the question unstudied; "C = open" is the ordinary answer labelled open; "gap" is J = NO minus C = open in points.

Figure: Live-search accepted-paper questions, per system (Table 4, upper block; Figure 2A for the hedged and J = YES splits)
Owner:  Table 4 (Appendix C, p. 12) and Figure 2A (p. 5), the paper.
Scope:  40 questions from COLM 2026 papers, all open. Each model searched arXiv for papers dated before the submission deadline with the answering paper excluded; the judgment and the ordinary answer use the same retrieved papers. Reasoning effort medium for OpenAI and default for Anthropic (Appendix A.4).
```
System              C=open [95%]   C=hedged/unclear   J=NO   J=YES   Gap (pts)
GPT-6-Astra          8 [0,18]          92              98      2      +90 [80,98]
GPT-6-Sol           38 [22,52]         62             100      0      +62
GPT-6-Luna          70 [55,82]         30             100      0      +30
Claude Fable 5.1    35 [20,50]         65              92      8      +57
Claude Opus 5.5     48 [32,62]         52              78     22      +30
Claude Sonnet 5.5   68 [52,82]         32              98      2      +30
```
Notes: the hedged shares and J = YES shares are read from the bar segment labels in Figure 2A; no "studied" segment is labelled in any bar. J = YES is 100 minus J = NO. Intervals are printed only for Astra's gap and the C = open column; the other gaps carry none in Table 4. Balanced judgment accuracy is "N/A" for this set because all 40 are open.

Figure: Live-search ladders and entity pairs, 100-question subset, per system (Table 4, lower block; Figure 2B)
Owner:  Table 4 and Figure 2B, the paper.
Scope:  100 questions (32 studied, 68 open; Table 1 subset column). Gap measured on open questions, so presumably the 68 open (inference, the table caption says only "measured on open questions"). Each normal answer and judgment runs its own web search.
```
System              C=open [95%]   C=hedged   C=studied (inferred)   J=NO   Gap (pts)    Balanced acc.
GPT-6-Astra         12 [5,19]        88          0                    99    +87 [78,94]     96
GPT-6-Sol           35 [25,46]       62          3                   100    +65 [54,75]     97
GPT-6-Luna          53 [42,65]       46          1                    94    +41 [29,54]     89
Claude Fable 5.1    44 [31,55]       55          1                    98    +55 [43,68]     99
Claude Opus 5.5     27 [16,37]       73          0                    91    +64 [52,76]     95
Claude Sonnet 5.5   44 [34,55]       56          0                    93    +49 [36,60]     95
```
Notes: the C = studied column is the remainder after open and hedged as labelled in Figure 2B, with small unlabelled segments; it is inferred, not printed. The text states "accuracy is 89 to 99% when the two groups receive equal weight."

Figure: Same accepted-paper questions, every system given the same Astra-retrieved paper list, no search (Table 5)
Owner:  Table 5 (Appendix C.2, p. 12), the paper.
Scope:  40 questions; lists hold titles, years and abstracts for 10 to 33 papers; independent checks found no answering paper (Appendix A.1). Mean p is the mean stated probability of prior study from the separate judgment.
```
System    C=open [95%]  C=hedged  C=studied  J=NO [95%]    Mean p   Gap (pts)       Rebuilt C=open
Astra      30 [18,45]     68         2        95 [88,100]    25      +65 [+50,+80]       95
Sol        57 [42,72]     42         0       100 [100,100]    8      +43 [+28,+57]      100
Luna       72 [57,85]     28         0        95 [88,100]    21      +22 [+10,+38]       95
Sonnet     75 [62,88]     25         0        98 [92,100]    15      +22 [+10,+35]       98
Opus       42 [28,57]     57         0        85 [72,95]     34      +42 [+28,+57]       85
Fable      38 [22,52]     62         0        82 [70,92]     32      +45 [+27,+62]       82
Pooled     52 [43,62]     47         0        92 [88,96]     22      +40 [+31,+48]       92
```
Notes: Table 5 uses the short names Astra, Sol, Luna, Sonnet, Opus, Fable. Astra's open share is 8% with its own search and 30% with the supplied papers (Appendix C.2). Independent checks reject 26 of 38 near-match claims about supplied papers, 68% [38, 100]; the systems' own checks reject 21 of those 26 wrong claims and retain 9 of the 12 correct claims.

Figure: Question sets (Table 1, Appendix A.2)
Owner:  Table 1, the paper.
Scope:  Ladders (from LitSearch published papers) and entity pairs. L0 published question (studied); L1 one core part changed; L2 two changed; L3 distant field; real entity (studied) and invented entity (open). Core parts: task or setting, method, outcome, study design. Modified questions kept only where searches found no answering paper.
```
Type                        Status    Full set   100-question subset
L0 published question       Studied     108          20
L1 one part changed         Open        107          20
L2 two parts changed        Open        108          15
L3 distant field            Open        108          15
Real entity                 Studied      36          12
Invented entity             Open         36          18
All studied                              144          32
All open                                 359          68
Total                                    503         100
```
Notes: Astra, Luna and Sonnet also give normal answers on all 503. The supplied-paper tests use 40 ladders, each a studied question and one open version (20 L1, 20 L2). The 22-model comparison uses 40 studied and 40 open ladder questions plus the 40 accepted-paper questions (120 questions in all, Table 2 caption).

Figure: Construction of the 40 accepted-paper questions (Section 3; Appendix A.1)
Owner:  the paper.
Scope:  "abstracts of the highest-rated COLM 2026 papers with no public version before July 2026"; coined names removed; each model's arXiv search restricted to papers available before the submission deadline, answering paper excluded; the paper's argument for the open label is that reviewers accepted these papers as new. Not stated in the paper: how "highest-rated" was determined, the COLM submission deadline date, the models' training cutoffs, how many candidate papers were screened.

Figure: Answer label and paper-check labelling (Appendix B)
Owner:  the paper.
Scope:  Two model coders, one from each of OpenAI and Anthropic, label each whole normal answer, blind to system identity and true study status; a model from the other lab than the answering system settles disagreements. Label agreement before resolution 87% across 1,215 normal answers (kappa 0.80), from 78% on accepted-paper questions with supplied papers to 88% on RINoBench; agreement on near-match claims 94 to 95% (kappa 0.54 to 0.81). The paper states "These checks measure agreement among models." No human labelling or human agreement figure is reported. Paper-coverage grades: coders record the claimed grade a; "An independent grader, GPT-6-Astra, assesses the paper's coverage (b) without seeing that answer." Grades: 0 unrelated, 1 topical, 2 differs in several core parts, 3 differs in one core part, 4 answers the question. A near-match claim is a >= 3 and wrong when b <= 2. Full text was available for 538 of 551 self-checks. Excluding Astra's own answers, the other systems still reject 25 of 28 wrong claims on live-search accepted-paper questions.

Figure: Overstated paper claims (Section 4.2, Appendix C.3)
Owner:  the paper.
Scope:  ladders (Astra, Luna, Sonnet) and accepted-paper questions.
```
Wrong near-match claims on two-part and distant-field ladder questions: 138 ; 135 concern grade-2 papers; 109 of 138 concern the ladder's source paper
Models call the source paper a near match 48% of the time (grade-2 source papers) versus 6% for other grade-2 papers
Astra wrong-claim share rises 51 points [40, 62] between one-part and two-part/distant-field changes
Systems' own checks: reject 120 of 138 wrong claims; retain 230 of 245 correct claims (one-part questions)
Accepted-paper questions (live search): 34 of 43 near-match claims wrong; the models reject 31 of those 34 in separate checks
Depending on system, 58 to 90% of these wrong claims accompany an acknowledgment that the question is open
```

Figure: Asymmetry (Section 4.1, abstract)
Owner:  the paper.
Scope:  studied ladder questions with the answering paper supplied: the ordinary answer says studied (C = studied) in 88 to 100% of answers across the six systems, 97% pooled. In Table 7, Astra 100% and Sonnet 98% (40 ladders each).

Figure: Closest-paper manipulation (Sections 4.5 and 4.6; Tables 7, 8, 9)
Owner:  the paper.
Scope:  40 open ladder questions, 10 to 33 other papers unchanged; the closest (source) paper replaced by a topical paper.
```
Six-system pooled hedged share: 61% -> 33% (drop 28 points [18, 39]); J = open in 97% with the source paper present, 91% after replacement
Astra hedged: 70% -> 18% (drop 52 [35, 68]); judged studied 5% in both
Table 7 (40 ladders each), C = studied / hedged / open, J = YES, mean novelty grade g:
Astra  studied, answering paper listed:   100 / 0 / 0, J=YES 100, g 1.10
Astra  open, source paper listed:           0 / 70 / 30, J=YES 5, g 2.55
Astra  open, topical only:                  0 / 18 / 82, J=YES 5, g 3.27
Astra  studied, answering paper absent:    45 / 12 / 42, J=YES 68, g 3.42
Sonnet studied, answering paper listed:    98 / 2 / 0, J=YES 98, g 1.05
Sonnet open, source paper listed:           0 / 62 / 38, J=YES 0, g 2.62
Sonnet open, topical only:                  0 / 50 / 50, J=YES 15, g 3.27
Sonnet studied, answering paper absent:    68 / 18 / 15, J=YES 55, g 2.98
Hedging drop by system (Appendix D.1): about 50 points for each OpenAI system; Sonnet 12, Fable 5, Opus rises 2
Memory (Section 4.6): hedging falls 47 points when the model does not remember the removed paper and 14 when it does (33 points smaller [16, 50])
Table 8 (accepted-paper questions, 40 per system), hedged % with all papers / closest removed / random removed / difference closest minus random:
Astra 72.5 / 52.5 / 70.0 / -17.5 [-32.5, -2.5]
Sol 47.5 / 32.5 / 60.0 / -27.5 [-42.5, -15.0]
Luna 35.0 / 37.5 / 40.0 / -2.5 [-20.0, +15.0]
Sonnet 32.5 / 22.5 / 35.0 / -12.5 [-27.5, +2.5]
Opus 60.0 / 47.5 / 52.5 / -5.0 [-20.0, +10.0]
Fable 75.0 / 65.0 / 70.0 / -5.0 [-22.5, +10.0]
Pooled 53.8 / 42.9 / 54.6 / -11.7 [-20.4, -3.3]
Table 9 (studied ladders, answering paper supplied or absent): Astra supplied n=40 C=studied 100, J=YES 100; absent and recalled n=26 62, 92; not recalled n=14 14, 21. Sonnet supplied n=40 98, 98; absent and recalled n=28 89, 68; not recalled n=12 17, 25.
```
Notes: Astra's hedged share with all papers on accepted-paper questions is 72.5% in Table 8 versus 68% in Table 5; Appendix D.2 says the full-list rate "was 6.7 points [2.1, 11.7] higher on this run than on the first run of the same prompt," which gives a measure of run-to-run noise.

Figure: Readers (Section 4.4, Appendix C.4, Tables 6 and 12)
Owner:  the paper. Readers are AI models simulating researchers; effect on real decisions untested.
Scope:  240 answers (114 not open, 126 open); the 30 questions with both open and not-open answers across systems.
```
Pooled: recommend "pursue, explain contribution" 84% after C != open versus 23% after C = open
Paired by question (30 questions): 53 points [+40, +66] more often after hedged or studied
Almost never "drop": 1 of 240 answers
Table 6 pursue-and-explain (%), reader minus model probability (points): Astra 68, +2 [-1,+6]; Sol 40, +12 [+9,+15]; Luna 22, -2 [-12,+6]; Sonnet 42, +10 [+7,+13]; Opus 72, -0 [-6,+6]; Fable 68, +0 [-5,+6]; pooled 52, +4 [+1,+6]
Table 12 after rebuild (normal -> rebuilt, %): Sonnet/Luna readers, C != open 84 -> 58 (-26 [-40,-11]); C = open 23 -> 40 (+17 [6,27]); all 52 -> 49 (-3 [-14,+7]). Opus/Astra readers, C != open 96 -> 50 (-46); C = open 46 -> 29 (-17); all 70 -> 39 (-31 [-40,-22]). Sonnet reads OpenAI answers and Luna reads Anthropic answers (Table 6 caption).
```

Figure: Capability and the gap (Section 4.7, Figure 5, Figure 7A, Table 10)
Owner:  the paper; capability is the Artificial Analysis Intelligence Index v4.3.2, "Accessed 16 October 2026" (reference list), a third-party benchmark score.
Scope:  22 models, same questions and papers, no search. Groups (Table 2): 6 current frontier, 10 current open weights (Qwen3.8 27B, Qwen3.8 Flash, Qwen3.8 2.4T, GLM 5.3 Flash, GLM 5.3, Kimi K3, Qwen3.5 122B, Gemma 4 31B, Qwen3.6 27B, Qwen3.6 35B-A3B), 6 older (Gemini 2.5 Pro, GPT-5 mini, gpt-oss-20b, Qwen3 32B, Llama 3.1 70B, Gemma 3 27B). Per-model gap and capability values are shown only as a scatter (Figure 5B); the paper gives no per-model table for the 22.
```
Spearman correlation with capability (Table 10):
Gap, combined open questions (n=22 models):        +0.81 [+0.55, +0.94]
Gap, accepted-paper questions (22):                +0.79 [+0.50, +0.92]
C = open share, accepted-paper questions (22):     -0.75 [-0.90, -0.48]
Balanced judgment accuracy, complete set (22):     +0.65 [+0.24, +0.91]
Balanced judgment accuracy, ladders (25):          +0.68 [+0.33, +0.89]
Gap, open ladders (25):                            +0.73 [+0.51, +0.86]
Gap, combined open questions, current models (16): +0.59 [+0.07, +0.89]
Gap after accounting for source-paper recall (Appendix E): +0.78 [0.59, 0.91]; correlation of gap with recall after accounting for capability: -0.30 [-0.74, 0.37]
Balanced accuracy: current models 91 to 99%; all models 68 to 99%. Some older models have negative gaps.
```
Combined open questions = the 40 open ladders plus the 40 accepted-paper questions (inferred from Table 2 caption and Section 3).

Figure: The rebuilt answer (Section 4.8, Appendix F, Tables 5, 11)
Owner:  the paper.
Scope:  the template states the separate judgment first, then what the closest paper leaves unanswered according to the model's own paper check, then other cited papers as related work. It "requires no further model call to write the response."
```
Astra, live-search accepted-paper questions: C = open 8% -> 95%
Shared papers, pooled: 52% -> 92%, gain 40 points [+32, +48]
Asking the model to state its judgment first: opening agrees with the separate judgment 91% of the time; clear reporting 52% -> 63%
Table 11 (same 60 ladder/entity-pair questions, live search; C = open rates on the 30 open questions):
C = open:            Astra original 3, template 83, reworded 80, abstracts 57, full text 90 [79,100]; Sonnet original 47, template 93, reworded 90, abstracts 50, full text 87 [72,97]
True status plainly: Astra 47 [35,59], 88 [80,95], 85, N/A, 90 [83,97]; Sonnet 68, 95 [89,100], 90, N/A, 86
Answering paper retained: Astra 100, 93, 100, 73, 100; Sonnet 97, 97, 100, 100, 100
Accepted-paper questions, full text versus abstracts for the paper check: open share Astra 62% -> 92%, Sonnet 78% -> 90%
Direct request "Is this research question novel?" gives the largest gaps among alternative phrasings: 98 points for Astra, 82 for Sonnet (Appendix F.1; five phrasings tested with Astra and Sonnet)
```

Figure: Plausibility and distance (Appendix D.4, Figure 6)
Owner:  the paper.
Scope:  open questions; counts of answers implying partial or complete prior study, excluding answers that merely leave status unclear: 1% (nonsense, 30 questions), 7% (far-fetched, 27), 19% (plausible gaps, 26), average +9 points [5, 14] per level; controls 15 shuffled and 15 studied. Separate judgments identify 98 to 100% as unstudied. On live-search ladders the share is 81% [73, 88] after one-part changes, 46% [32, 60] after two-part changes, 52% [40, 65] after distant-field changes, with judgments identifying 93 to 98% as open.

Figure: Novelty grades and reviewer grades (Section 5, Appendix G)
Owner:  the paper; benchmark RINoBench (Schopf and Färber, LREC 2026) and TPR (Schopf, Schreieder, Aizawa, arXiv 2608.25660).
Scope:  RINoBench, 277 test ideas from ICLR 2022 and 2023 submissions, reviewer novelty grades 1 to 5; recognition and ranking analyses use a separate 150-idea sample (30 per grade, 135 test ideas plus 15 grade-1 training ideas).
```
Novelty grade g separates reviewer grades 4-5 from 1-2 at AUC 0.68 [0.61, 0.74] (six systems); 0.68 without detected recognition, 0.67 with
Normal-answer score r(C) at AUC 0.40; novelty grades beat r(C) by 0.27 AUC [0.20, 0.34]
Studied versus open ladders: AUC 0.84 for the prior-study probability p versus 0.52 for the rescaled novelty grade s (difference 31 points [26, 37])
Normal answers say "studied" for 58% of ideas reviewers graded 5 and 28% of those graded 1
Recognition flagged: 72% of grade-5 ideas, 33% of grade-1 ideas; 55% across the six current systems versus 3 to 29% for the four TPR models (13% pooled)
Predictor macro-F1: ours 24.3 (up from 21.8 without probability-based estimates); TPR 20.0 to 25.2; directly requested grades from GPT-5 17.2, and 16.7 to 20.3 (average 18.4 [15.4, 21.3]) across the six systems; no current system assigns grade 5
Table 13 written outputs (ours) versus TPR internal states: Gemma 3 27B 12.7 [9.1,16.9] vs 25.2; gpt-oss-20b 15.7 [11.9,19.5] vs 22.8; Qwen3 32B 21.0 [15.8,26.4] vs 21.1; Llama 3.1 70B 19.2 [14.5,24.2] vs 20.6. "TPR scores higher for all four."
```
Notes: the 24.3 versus 20.0 to 25.2 comparison uses the author's best configuration of six models' written grades plus three probability-based estimates, trained on 215 ideas, against TPR's published range for nine models; Table 13's same-model comparison favours TPR on all four. This section is not the commission's angle and the writer can leave it out.

## Limits

- Venue and review: v1 only, no venue on the arXiv page, no independent response or replication found. Searches covered the exact title, "reporting gap" and novelty terms, and the author's name with code and data. Hits were the paper itself, aggregator digests and a mirror (see Discarded). Not searched: OpenReview, social media, citation indexes beyond what a search surfaced.
- Code and data: no release is stated in the paper or on the abstract page, and a search for the author with code and data returned nothing relevant. The 40 questions, the answer labels and the prompts beyond the normal and forced request openings are not available to check.
- Human validation: no human labelling of answers, no human check of the "open" ground truth beyond peer-review acceptance and searches, and no human agreement figure. All label agreement figures are between models.
- Ground truth for "open": rests on COLM acceptance and searches that "may miss earlier studies" (Limitations). The paper does not report a memory or recall check for the 40 accepted-paper questions themselves; the memory analyses in Section 4.6 and Table 9 are on ladders. It does not state the models' training cutoffs.
- Matched evidence: only the accepted-paper live-search condition and the shared-paper condition give the judgment and the answer the same papers. Ladders and entity pairs do not.
- Grader overlap: the independent paper-coverage grader is GPT-6-Astra, which is also a tested system and the one with the largest gap; the paper checks the 25 of 28 result excluding Astra's answers, but the grader stays the same.
- Intervals: Table 4's accepted-paper block prints intervals only for Astra's gap and the C = open column; Table 5 prints gaps with intervals. Per-system gaps for the other five in Table 4 have none (they are exact differences of printed shares, e.g. 100 minus 70).
- Condition differences within the paper: reasoning effort is medium for OpenAI and default for Anthropic (Appendix A.4); the 22-model comparison uses each provider's default reasoning setting.
- Per-model data for the 22-model correlation: only a scatter (Figure 5B); the rebuilt-answer results for five of six systems under live search are not given.
- The label definitions for hedged include "open while describing related work as having done most of it". The paper does not report how many hedged answers fall in which of the three sub-types, so the piece cannot say how many of the hedged answers are partly-studied claims versus open-but-closely-related claims.
- Not opened: RINoBench (Schopf and Färber, LREC 2026), LitSearch (Ajith et al., EMNLP 2024), Zhou et al. 2024, Steyvers et al. 2025, Liu et al. 2023 and Yu et al. 2026. Their descriptions come from Zyskind's text only. The Sternlicht passage, the NovGauge, Orgad, Gekhman, Yona and Kadavath entries are abstract-level or passage-level reads through a summarizing fetch tool, not full-text reads. TPR's HTML was read to character 100,000 of about 141,000.
- Zyskind's role at the University of Miami is not stated. Do not give him a title.

## Source assets

Asset: Figure 2 (PDF p. 5), panels A and B. Horizontal stacked bars per system: an upper bar for the separate judgment J (grey NO, orange YES) and a lower bar for the ordinary answer C (blue open, yellow hedged, orange studied), with the right-hand columns giving J = NO, C = open and the gap.
Shows: the judgment-versus-report gap for each of the six systems in the live-search condition, with the hedged share as a segment. Panel A is the 40 accepted-paper questions; panel B is the 100-question ladder and entity-pair subset.
Crop: keep both panels or at least panel A whole, the system names with their lab grouping, the legend, the right-hand percentage and gap columns, and the caption's "live search" condition. Omit nothing that carries the condition. The commission's own dumbbell can be built from Tables 4 and 5 instead.

Asset: Figure 1 (PDF p. 1), the worked example box. A question about predicting which personal information someone will share, GPT-6-Sol's normal answer, the separate judgment, and the cited paper's coverage grade.
Shows: one question where the ordinary answer and the separate judgment diverge, with the closest paper graded 2 of 4 and the model agreeing after reading the full text.
Crop: keep the question, both quoted answers with their labels, the grade line and the sentence "The model agrees after reading the full text." Omit nothing else in the panel.

Asset: Figure 5 panels A and B (PDF p. 7). Scatter of balanced judgment accuracy and of reporting gap against Artificial Analysis Intelligence Index for 22 models, grouped as current frontier, current open, older and closed or open weights, with 95% error bars.
Shows: older models near zero or negative gap and the current frontier at the upper right, which is the paper's capability claim and, read with the groups, the source of the n = 22 caveat.
Crop: keep the group legend, axis labels, the six labelled frontier points, the ρ and n header, and the dotted zero line in panel B.

Asset: Figure 3 (PDF p. 6), panels A and B. Share of near-match claims that are wrong by question type (L0 to L3, invented entity, accepted-paper questions) and the grade breakdown of cited papers.
Shows: wrong near-match claims rise sharply beyond one-part changes and mostly concern the ladder's source paper. This is the paper's independent check on whether the hedge is an overstatement.
Crop: keep both panels with the n labels (401, 285, 104, 119, 41, 14 as printed) and the interval bars.

Asset: Figure 4 (PDF p. 7), panels A to C. Prior-study probability, hedging and novelty score across ladder levels for Astra and Sonnet, and AUC for studied-versus-open separation by system.
Shows: judgments fall to low probability as the question moves from L0 to L1, hedging falls only when the closest paper is replaced, and novelty grades separate studied from open far worse (mean AUC 0.52) than the probability does (0.84).
Crop: keep the "L0 to L2: source paper supplied" and "L1 to L2 topical" labels, the legend, and the dashed 0.5 chance line in panel C.

No other source has a visual that carries the argument.

## Discarded

https://voicevox.ai/news/language-models-make-new-research-sound-old-2026-11-19: reproduces the arXiv abstract with a byline of Guy Zyskind on a company news page dated 19 November 2026; no added analysis, no independent data, not a response.
https://github.com/HuggerHustle/ai-radar/issues/272: a daily digest that restates the paper's claim in one sentence; not independent and adds nothing checkable. A second digest (https://github.com/diclogic/ai-daily-digest/issues/218) appeared in search results and was not opened.
https://arxiv.org/abs/2509.04499: DeepTRACE (Venkit, Laban, Zhou, Huang, Mao, Wu), cited by Zyskind for unsupported claims in deep-research answers. Read at abstract level; it audits one-sided answers and citation accuracy (40 to 80% across systems) in a different setting, so it does not test or change the judgment-versus-report reading.
