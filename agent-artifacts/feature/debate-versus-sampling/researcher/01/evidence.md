# Evidence record: feature/debate-versus-sampling (researcher 01)

Read on 2026-12-06. Every source below was opened in full or at the cited passage; fetched through arxiv.org HTML renderings, the ACL Anthology page and PDF, and the Hugging Face model page.

**What the evidence supports, and where it is thin.** The preprint (Lian, arXiv:2612.04570v1) supports its abstract: every headline number in the abstract is in the full text and matches the tables, with two wording caveats in Contradictions. The paper is a single-author, non-peer-reviewed preprint submitted 2 Dec 2026 whose code and data are promised, not released. The mechanism the commission wants drawn (revision lifts individual accuracy, interaction makes answers dependent, a vote over dependent answers is worth less) is directly supported by Table 3 (nine settings) and by the debate-minus-private-revision contrasts in Table 4. Three of the four re-run pipelines (Debate-or-Vote, DMAD, Wynn et al.) were themselves published as critiques of vanilla debate, so only Du et al. (2023) is a pro-debate original. The "apparent DMAD gain" was never a published claim: DMAD's own paper printed a 6.1-point decline for vanilla debate. Independent prior evidence at matched calls exists (Huang et al., Wang et al., PACE) and supports the preprint's direction, but two independent matched-budget studies (Zhao et al., Wunderlich et al.) found debate ahead of self-consistency, which the preprint cites only in part. The sole positive result (Qwen3.8 on MATH at 4,096 tokens) is explained by the preprint itself as self-revision plus likely token-limit truncation of the independent samples, not by peer interaction. Thin: no independent replication or commentary on the preprint exists yet (it is four days old); the human audit of answer reading covers Qwen2.5 only.

## Sources

### The preprint

```text
URL:         https://arxiv.org/html/2612.04570v1   (abstract page https://arxiv.org/abs/2612.04570)
Kind:        primary for its own experiments, tables and decomposition; secondary for what it says other papers claimed (checked separately below). Author owns the claims and has a stake in the framing.
Establishes: Firsthand: all numbers in Numbers below. Not independently reproduced.
Paraphrase:  "Does Multi-Agent Debate Beat Sampling? Correction, Dependence and Measurement Error", Yongsheng Lian, University of Louisville, Louisville, KY (email domain louisville.edu). arXiv:2612.04570 [cs.LG], v1 submitted Wed 2 Dec 2026 19:50 UTC; no v2; no withdrawal notice on the abs page. License CC BY 4.0. arXiv comments: "22 pages, 2 figures, 15 tables. Code and data will be released upon publication". DOI "arXiv-issued DOI via DataCite (pending registration)". No journal reference. Single author. AI-use disclosure (footnote 1): "AI tools (Claude, Anthropic; Codex, OpenAI) assisted with coding and manuscript revision. The author checked all claims and numbers and takes responsibility for the content." Appendix A: the broad reference label set "was intended for human labelling, but the returned labels were AI-generated."
Locators:    Abstract; §1 (contributions list); §3 Setup (models, tasks, harness, Eq. 1); §4 and Table 2 (re-runs); §5 and Tables 3, 4; §6 and Figure 1, Tables 5, 10-13; §7 Limitations; Appendices A-G, Tables 6-15.
Quote:       "Code, prompts, frozen protocols and raw outputs will be released." (§1, end of contributions). No repository URL appears anywhere in the HTML.
```

The six models, exactly as §3 prints them: Qwen2.5-7B-Instruct (BF16), Llama-3.1-8B-Instruct (BF16), Mistral-7B-Instruct-v0.2 (BF16), Mistral-Small-3.1-24B (W4A16), Gemma-3-27B-it (W4A16) and Qwen3.8-27B (community AWQ INT4 checkpoint, thinking off). All run on vLLM 0.29. The paper's reference for Qwen3.8 is a blog post titled "Qwen3.8-Max: A new bar for coding and cowork, August 2026" (qwen.ai/blog?id=qwen3.8), which is about the Max model. The 27B weights exist at https://huggingface.co/Qwen/Qwen3.8-27B (Apache-2.0, dense, "Thinking mode is on by default and can be disabled per request"), so the paper's thinking-off setting departs from the model's default.

The four benchmarks, exactly as §3 prints them: GSM8K (test set); MATH restricted to Levels 4 and 5 and to integer answers; MMLU-Pro with the math subject dropped and options numbered 1, 2, ... instead of lettered; SuperGPQA (used only for Qwen3.8 debate versus equal-call sampling and private revision). Per Table 1, the re-runs are GSM8K only (300 problems, Qwen2.5 and Llama). Controlled experiments: Qwen2.5 on MATH and MMLU-Pro with 300 problems per task; Qwen3.8 on MATH, MMLU-Pro and SuperGPQA with 600 per task. Six models appear in the one-step "six-model screen" (§3, Model strength); debate decomposition uses three (Qwen2.5-7B, Qwen3.8-27B, Llama-3.1-8B). Gemma-3-27B is the blind answer reader and a label/order experiment subject, not a debate-versus-sampling model. Mistral-7B and Mistral-Small appear only in the screen and in the Wynn re-run (Mistral-7B-v0.2).

The four re-run pipelines (§4, Table 8; commits pinned): Debate-or-Vote (Choi et al., 2025; deeplearning-wisc/debate-or-vote @82c929e; Qwen2.5-7B; 5 agents, 5 rounds), DMAD (Zhu et al., 2026; SpaceHunterInf/DMAD @b64418a; Qwen2.5-7B and Llama-3.1-8B; vanilla debate; 5 agents, 5 rounds), Wynn et al. (2025; TheNormativityLab/talk-aint-cheap @47ffdb5; Llama-3.1-8B and Mistral-7B-v0.2; 3 agents, 2 rounds), and Du et al. (2024; composable-models/llm_multiagent_debate @9846749; Qwen2.5-7B and Llama-3.1-8B; 3 agents, 2 rounds). Du is reported only in a paragraph of Appendix C, with no table.

How the paper states what was claimed originally (Table 2 "paper" rows, and Appendix C for Du): Debate-or-Vote 94.0 to 83.3; DMAD Qwen2.5 90.8 to 84.7 and Llama 87.0 to 85.0; Wynn 61.0 to 64.8 and 82.6 to 75.8; Du "reports gains from one agent to voting and then debate." I checked each against the original (below). All the "paper" rows match the originals' tables.

### Originals of the four re-run pipelines

```text
URL:         https://arxiv.org/abs/2305.14325   (HTML https://arxiv.org/html/2305.14325, v1 of 23 May 2023; published at ICML 2024)
Kind:        primary: Du et al. own the claim that debate beats single-agent, reflection and majority-vote baselines. Authors (Yilun Du, Shuang Li, Antonio Torralba, Joshua B. Tenenbaum of MIT CSAIL; Igor Mordatch of Google Brain per the v1 header) proposed the method, so they have a stake.
Establishes: The pro-debate claim, with a majority baseline of 3 agents, not matched to debate's calls.
Paraphrase:  Abstract: multiple language-model instances "propose and debate their individual responses and reasoning processes over multiple rounds to arrive at a common final answer"; the approach "significantly enhances mathematical and strategic reasoning across a number of tasks" and "improves the factual validity of generated content." Table 1 (3 agents, 2 rounds, chatGPT / gpt-3.5-turbo-0301, 100 problems per task): GSM8K accuracy single agent 77.0 ±4.2, single agent with reflection 75.0 ±4.3, Multi-Agent (Majority) 81.0 ±3.9, Multi-Agent (Debate) 85.0 ±3.5. Arithmetic: 67.0, 72.1, 69.0, 81.8. The majority baseline uses the three agents' answers (3 calls); debate over 3 agents and 2 rounds makes 9 calls. The paper says of debate "While the debate process is more costly, requiring multiple model instances and rounds, it arrives at significantly improved answers" (§1) and, in Limitations, that debates "typically converged into single final answers" that "were not necessarily correct." §2.2: prompts that made agents "more stubborn" led "to longer debates and better final solutions"; agents were "relatively 'agreeable'." More agents and rounds helped on arithmetic (Figure 10); rounds above four gave similar performance.
Locators:    Abstract; §1 Introduction; §2.2 Consensus in Debates; §3.1 and Table 1; §3.4 and Figure 10; §5 Limitations; Appendix A.2 Evaluation Details ("one hundred grade school math problems").
Quote:       "Multiagent debate, which may be seen as a combination of both reflection and multiagent generation, gives a substantial boost in reasoning across each of the tasks." (§3.1, Quantitative Results)
```

```text
URL:         https://arxiv.org/abs/2508.17536   (HTML https://arxiv.org/html/2508.17536, v2 of 23 Oct 2025; NeurIPS 2025 Spotlight per the arXiv comments)
Kind:        primary for the Debate-or-Vote claims. Hyeong Kyu Choi, Xiaojin Zhu, Sharon Li, Department of Computer Sciences, University of Wisconsin-Madison. The authors argue against vanilla debate and propose their own fixes, so they have a stake in a debate-is-not-enough result.
Establishes: A published critique, not a pro-debate claim. Majority voting is the baseline "with T=0": the vote over the five agents' initial answers (not call-matched).
Paraphrase:  Abstract: "Majority Voting alone accounts for most of the performance gains typically attributed to MAD"; they model debate as a stochastic process and "prove that it induces a martingale over agents' belief trajectories, implying that debate alone does not improve expected correctness"; targeted interventions that bias updates toward correction "can meaningfully enhance debate effectiveness"; "simple ensembling methods remain strong and more reliable alternatives in many practical settings." Table 1 (Qwen2.5-7B-Instruct, N=5 agents): GSM8K single-agent baseline 0.8713; Decentralized MAD T=2 0.8867, T=3 0.8533, T=5 0.8333; Sparse MAD T=5 0.8700; Centralized MAD T=5 0.7200; Majority Voting 0.9400. The preprint's "paper" row (94.0 to 83.3) is majority voting versus Decentralized MAD T=5. Code: https://github.com/deeplearning-wisc/debate-or-vote.
Locators:    Abstract; §3 Table 1 and §3.2 Key Observations; §4 Theoretical Analysis (martingale); §5 interventions.
Quote:       "while MAD consistently outperforms the single-agent baseline, it does not reliably surpass the much simpler majority voting strategy" (§3.2)
```

```text
URL:         https://arxiv.org/abs/2601.19921   (HTML https://arxiv.org/html/2601.19921; v1 9 Jan 2026, v3 3 Jun 2026; Findings of ACL 2026 per the preprint's reference list)
Kind:        primary for DMAD. Xiaochen Zhu, Caiqi Zhang, Yizhou Chi, Tom Stafford, Nigel Collier, Andreas Vlachos. The authors propose interventions (diversity-aware initialisation, confidence-modulated debate), so they have a stake in vanilla MAD being weak.
Establishes: The "vanilla debate" the preprint re-ran is the paper's baseline. Its own printed result is a decline from majority vote.
Paraphrase:  Abstract: "recent work shows that vanilla MAD often underperforms simple majority vote despite higher computational cost"; the authors identify "diversity of initial viewpoints" and "explicit, calibrated confidence communication" as missing mechanisms and claim their methods "consistently outperform vanilla MAD and majority vote" across six reasoning-oriented QA benchmarks. Table 1, GSM8K: Qwen-2.5-7B-Instruct Single Model 0.908, Debate 5x5 0.847, Majority Vote 0.908, High Diversity 0.920, Confidence 0.910; Llama-3.1-8B-Instruct Single Model 0.797, Debate 5x5 0.850, Majority Vote 0.870. These give the preprint's "paper" rows 90.8 to 84.7 (Qwen) and 87.0 to 85.0 (Llama); 0.847 versus 0.908 is a 6.1-point decline, 0.850 versus 0.870 a 2.0-point decline. The preprint re-ran only vanilla debate (Table 8: "vanilla debate"), not the DMAD interventions.
Locators:    Abstract; §1; §6 Experiment Setup; Table 1 (benchmark performance).
Quote:       none needed.
```

```text
URL:         https://arxiv.org/abs/2509.05396   (HTML https://arxiv.org/html/2509.05396; v2 13 Oct 2025; ICML 2025 Multi-Agent Systems workshop paper)
Kind:        primary for Wynn et al. Andrea Wynn, Harsh Satija, Gillian Hadfield. A workshop paper arguing debate can harm.
Establishes: Mixed-capability debate often lowers accuracy; GSM8K rows the preprint re-ran.
Paraphrase:  Abstract: "we find that debate can sometimes be harmful rather than helpful"; "debate can lead to a decrease in accuracy over time - even in settings where stronger (i.e., more capable) models outnumber their weaker counterparts"; models "frequently shift from correct to incorrect answers in response to peer reasoning, favoring agreement over challenging flawed reasoning." Table 1 GSM8K, majority vote of initial responses (w/o Debate) then majority vote after debate (100 random samples, 5 seeds, mean): 1 Llama-3.1-8B + 2 Mistral-7B 61.0 ±2.4 to 64.8 ±1.5 (+3.8); 2 Llama + 1 Mistral 82.6 ±1.9 to 75.8 ±2.1 (-6.8). These are the preprint's two Wynn "paper" rows. Wynn's setup uses GPT-4o-mini, Llama-3.1-8B and Mistral-7B. Code: https://github.com/TheNormativityLab/talk-aint-cheap/.
Locators:    Abstract; §5.1 Effectiveness of Debate and Table 1; §5.2 Figure 1.
Quote:       none needed.
```

### Independent evidence on debate versus self-consistency at matched compute

```text
URL:         https://arxiv.org/abs/2310.01798   (HTML https://arxiv.org/html/2310.01798, v2 14 Mar 2024; ICLR 2024)
Kind:        primary for its own replication. Jie Huang (UIUC), Xinyun Chen, Swaroop Mishra, Huaixiu Steven Zheng, Adams Wei Yu, Xinying Song, Denny Zhou (Google DeepMind). Independent of Lian and of Du. Denny Zhou is a co-author of the self-consistency paper (Wang et al.), so the comparison is not neutral on self-consistency.
Establishes: The closest earlier matched-call test of Du et al.'s own debate, using Du's prompt and model. The preprint cites this paper (for self-correction) but not this section.
Paraphrase:  §4 "Multi-Agent Debate does not Outperform Self-Consistency": with Du's exact prompt, gpt-3.5-turbo-0301, 3 agents and 2 rounds, on the full GSM8K test set (Du used 100 examples). Table 7, GSM8K accuracy: standard prompting (1 response) 76.7; self-consistency 3 responses 82.5; multi-agent debate round 1 (6 responses) 83.2; self-consistency 6 responses 85.3; multi-agent debate round 2 (9 responses) 83.0; self-consistency 9 responses 88.2. Debate is "only slightly better" than self-consistency at 3 responses (Du's baseline) and "significantly underperforms" it at equal response counts. The authors write that the gain "is evidently not attributed to 'self-correction', but rather to 'self-consistency'."
Locators:    §4 and Table 7.
Quote:       "multi-agent debate significantly underperforms simple self-consistency using majority voting" (§4, for equal numbers of responses)
```

```text
URL:         https://arxiv.org/abs/2406.06461   (HTML https://arxiv.org/html/2406.06461v3, 15 Jun 2024)
Kind:        primary for its own budget-matched reproductions. Junlin Wang (Duke), Siddhartha Jain (Nvidia), Dejiao Zhang, Baishakhi Ray, Varun Kumar (AWS AI Labs), Ben Athiwaratkun (Together AI). "Reasoning in Token Economies: Budget-Aware Evaluation of LLM Reasoning Strategies". Independent of Lian.
Establishes: Self-consistency scaled to the same budget often beats debate, and debate can fall as budget rises, with a measured answer-entropy decline. This is prior evidence for the dependence mechanism. The preprint does not cite it.
Paraphrase:  Abstract: when "a simple baseline like chain-of-thought self-consistency" gets comparable compute "it frequently outperforms reasoning strategies proposed in the literature"; "unlike self-consistency, certain strategies such as multi-agent debate or Reflexion can become worse if more compute budget is utilized." §5.1: for debate with 6 agents, the debate and self-consistency curves coincide up to 6 queries and then "the performance gain noticeably lessens compared to self-consistency"; §5.1.1 "Dependent sampling can hurt response diversity": answer entropy "consistently declines for multi-agent debate as we move to the next round" while self-consistency's diversity does not fall (Figure 6, GPT-3.5, 6 agents, 3 rounds). Results on GPT-3.5, GSM8K and MATH (Figure 1).
Locators:    Abstract; Figure 1; §5.1; §5.1.1; Figure 6.
Quote:       none needed.
```

```text
URL:         https://arxiv.org/abs/2311.17371   (HTML https://arxiv.org/html/2311.17371, v3 18 Jul 2024; ICML 2024)
Kind:        primary for its benchmark. Andries Smit, Paul Duckworth, Nathan Grinsztajn, Thomas D. Barrett, Arnu Pretorius (InstaDeep, per the open-source repo https://github.com/instadeepai/DebateLLM). Independent.
Establishes: Debate does not reliably beat self-consistency or Medprompt at default settings, but a tuned debate protocol can win. Not call-matched in the strict sense: it plots accuracy against cost and call counts.
Paraphrase:  Abstract: "multi-agent debating systems, in their current form, do not reliably outperform other proposed prompting strategies, such as self-consistency and ensembling using multiple reasoning paths"; but "when performing hyperparameter tuning, several MAD systems, such as Multi-Persona, perform better." Conclusions: tuning Multi-Persona's agreement intensity moved it "from being the worst-performing protocol to the best-performing, beating out methods such as Medprompt and Self-Consistency." Seven datasets, GPT-3.5 (GPT-4 and Mixtral 8x7B in appendices). This is the debate-side counterpoint to the preprint's reading.
Locators:    Abstract; §3 Results (Table 2, Figures 1-3); §4 Conclusions.
Quote:       none needed.
```

```text
URL:         https://arxiv.org/abs/2611.17610   (HTML https://arxiv.org/html/2611.17610; v1 13 Nov 2026, v2 22 Nov 2026)
Kind:        primary for its audit and its controlled experiment. Seyed Mahmoud Sajjadi Mohammadabadi, single author, preprint, not peer reviewed (no venue on the arXiv page). "PACE: More Agents, More Samples, or More Thinking?" Independent of Lian; the preprint builds its accounting identity on this paper.
Establishes: A secondary audit of nine published studies (reporting on others' numbers) and a primary controlled run on one 8B model.
Paraphrase:  Abstract: across 72 deduplicated baseline cells the sampling gap averages -0.036; "53 of the 123 paired contrasts that beat a greedy pass become nonpositive against the sampled baseline"; against sampled or budget-matched baselines the mean difference is -0.042 and "all eight Category B/C study means are negative and the one Category D study is positive" (the positive one is Wunderlich et al., below). Controlled experiment (llama3.1:8b, local; 250 MMLU-Pro items): vanilla debate among five copies for three rounds scored 0.567 at 19,571 tokens against a matched self-consistency frontier of 0.581; frontier gap -0.015, 95% interval [-0.065, +0.035], which "excludes advantages larger than 3.5 percentage points." On the same logs debate "ends unanimous and wrong on 16.4% of items against 2.4% for five independent draws." Code: https://github.com/mahmoudsajjadi/pace.
Locators:    Abstract; §5.1-5.2 (Table 3, H1); Figure 3c; audit Figure 2.
Quote:       none needed.
```

```text
URL:         https://arxiv.org/abs/2610.04686   (HTML https://arxiv.org/html/2610.04686; v1 3 Oct 2026; the preprint's reference list gives NeurIPS 2026, which the arXiv page does not state)
Kind:        primary for its own experiments. Zihao Zhao, Tunyu Zhang, Haizhou Shi, Yusong Zhao, Xinxi Zhang, Hao Wang. "When Debate Helps: Proposal Supply and Verification-Aware Readout in Multi-Agent Reasoning." The authors propose methods that make debate work, so they have a stake. Code: https://github.com/Wang-ML-Lab/when-debate-helps.
Establishes: Debate beat a 20-sample self-consistency vote on average at a matched budget for two small models. This is the evidence against the commission's headline reading. The preprint cites it and says it "establishes that their protocol can beat sampling, but without matched private revision does not isolate communication as the cause."
Paraphrase:  Table 1 (unified budget; SC rows use 20 samples; debate rows use round-3 majority from four-agent traces, K=4 agents, T=5 rounds). Qwen3-4B-Instruct, label-free: SC@20 average 71.58 over eight columns, Vanilla Debate 74.79. By column, SC@20 versus Vanilla Debate: AMC12 91.20 vs 92.69; MATH500 92.33 vs 91.67; GPQA 49.13 vs 52.31; Moral 30.00 vs 50.00; Chemistry 70.00 vs 71.67; CS 81.67 vs 80.00; Accounting 75.00 vs 76.67; Medicine 83.33 vs 83.33. The MMLU-Redux columns are 60-example subsets. OLMo-3-7B-Instruct: SC@20 average 58.24, Vanilla Debate 60.12. Fig. 2(a): Qwen2.5-3B-Instruct "shows no positive drift after interaction", consistent with null-like mixing; Qwen3-4B-Instruct "shows persistent gain over vote."
Locators:    Abstract; §3 Observation 1 and Figure 2; §5 Table 1.
Quote:       none needed.
```

```text
URL:         https://aclanthology.org/2026.acl-srw.1/   (PDF https://aclanthology.org/2026.acl-srw.1.pdf)
Kind:        primary for its own compute-matched sweep. Florian Valentin Wunderlich, Lars Benedikt Kaesberg, Jan Philip Wahle, Terry Ruas, Bela Gipp; ACL 2026 Student Research Workshop, pages 1-14. Peer-reviewed at the workshop level. Independent of Lian; the preprint does not cite it.
Establishes: At comparable FLOP-estimated compute on MMLU-Pro with Llama 3.1 70B, debate led self-consistency by 1.3 points, with a stated interval of about ±3 points per configuration.
Paraphrase:  Abstract: "With an equal computing budget, debate and mixture-of-agents outperform self-consistency by 1.3% and 2.7% points, respectively. While self-consistency saturates earlier, multi-agent gains persist, particularly on more complicated tasks." §4.1: highest accuracies up to about 20x chain-of-thought compute were 68.7% for self-consistency (10 iterations), 70.0% for debate (4 agents, 2 layers) and 71.4% for mixture-of-agents; CoT baseline 64.3%. Debate is "more efficient than self-consistency when using more agents than rounds." Main experiments use Llama 3.1 70B on a 1,000-question sample of MMLU-Pro. Limitations: "For measured accuracies between 0.63 and 0.72, the uncertainty ranges from 0.028 to 0.03", so individual configurations "may have overlapping 95% confidence intervals."
Locators:    Abstract; §4.1 Figure 2; Conclusion; Limitations.
Quote:       none needed.
```

### Other sources read

```text
URL:         https://huggingface.co/Qwen/Qwen3.8-27B
Kind:        primary for what the model is; Qwen (Alibaba) owns it.
Establishes: Qwen3.8-27B is a real open-weight dense model under Apache-2.0; thinking mode is on by default and "can be disabled per request." The preprint ran it with thinking off.
Paraphrase:  Model card text on thinking control and license.
Locators:    Model card header and "Flexible Thinking Control" section.
Quote:       none needed.
```

## Contradictions

1. **Abstract wording versus Table 2 on DMAD.** The abstract says "fixing seed and chat-template errors turns an apparent DMAD gain into a 3.9-point loss." Table 2 (Qwen2.5-7B, GSM8K, round 0 to final): released code +10.0 [+5.3, +15.0]; plus per-agent seed +0.3 [-2.7, +3.3]; plus chat reply marker -5.3 [-8.7, -2.3]; plus the preprint's answer reader -3.9 [-7.0, -1.0]. The seed and chat fixes alone give -5.3. The -3.9 includes the answer reader, which is a parser change, not a seed or template fix.
2. **The DMAD "apparent gain" is not a published claim.** The +10.0 is the preprint's run of the released code. DMAD's own paper printed 90.8 to 84.7 (-6.1) for vanilla debate against majority vote (Table 1 of Zhu et al.), and the preprint's Table 2 shows that "paper" row. Corrected -3.9 or -5.3 points the same direction as the original paper. The preprint says so: "differences between our endpoints and the papers' endpoints are not evidence that the papers are wrong." Do not write that DMAD claimed a gain. DMAD claimed gains for its confidence and diversity interventions, which the preprint did not test.
3. **Debate-or-Vote's published decline shrinks, not reverses.** Choi et al. printed 94.0 to 83.3 (-10.7). The preprint's released-code re-run gives -5.0; with the tie rule -5.4 [-9.2, -1.7]; with its reader +0.4 [-2.1, +3.0]. Choi's theory says debate alone does not change expected correctness; +0.4 with an interval spanning zero fits that theory. The corrected number moves toward Choi's thesis. The preprint also says: "unavailable original outputs, models and services prevent attributing those gaps to errors in the papers." For Llama, the preprint reports no conclusion on Debate-or-Vote (Appendix A: two readers agreed on 223 of 260 outputs and "disagreed mainly over whether a response committed to any answer").
4. **Wynn's one gain disappears; the thesis stands.** Published +3.8 (1 Llama + 2 Mistral); re-run released code -13.0 [-17.2, -8.8] with baseline 81.0 against the paper's 61.0; with reader and an explicit tie rule +0.6 [-2.7, +4.0]. The 2 Llama + 1 Mistral configuration was published at -6.8; re-run released code -8.4 [-11.8, -5.2] (no corrected row printed). Baselines differ by 20 points in the first configuration, so the re-run is not the same experiment.
5. **Du's claim versus both re-runs.** Du: debate 85.0 against majority 81.0 (3 agents, 100 problems, gpt-3.5-turbo-0301, overlapping error bars). Huang et al. (same model, same prompt, full test set): debate 83.0 at 9 responses against self-consistency 88.2. Lian's Appendix C re-run (different models, Qwen2.5 and Llama, because gpt-3.5-turbo-0301 is retired): round 0 to round 2 change +0.7 (Qwen) and -0.3 (Llama) under the released scorer, +1.1 and -1.0 under the reader, none detectable. Du's majority baseline was never call-matched, and the preprint's matched comparison is a stricter test than Du ran.
6. **Independent studies disagree on the direction at matched budget.** Against debate: Huang et al., Wang et al., PACE (-0.015 at equal tokens on Llama 3.1 8B), Smit et al. (default settings). For debate: Zhao et al. (Qwen3-4B average +3.2, OLMo-3-7B +1.9 over SC@20, driven partly by 60-question subsets, e.g. Moral 30.00 to 50.00), Wunderlich et al. (+1.3 with Llama 3.1 70B, within about ±3 points), Smit et al. after tuning agreement intensity. The preprint reconciles Zhao's result by noting it lacks matched private revision; it does not mention Wunderlich.
7. **The commission's mechanism and the preprint's own positive case do not match.** The only significant debate gain over equal-call sampling (Qwen3.8, MATH, 4,096 tokens, +3.1) is matched by private revision (+3.2 over sampling; debate minus matched private revision -0.1 [-0.8, +0.7]). §6.4: 54% of initially wrong Qwen3.8 agents corrected themselves in round 1 "even when no peer was right"; "Qwen3.8's MATH gain therefore came mostly from revising its own work." The dependence cost is real (Table 3: -2.5 for this row), but the gain is revision, not peer reading. Appendix F, Table 15 and §D: 9.6% of round-0 outputs and 9.7% of independent samples reached the 4,096-token limit in study D, against 1.3%, 0.4% and 0.1% in debate rounds 1 to 3; all 21 problems debate won had at least one long missing-close independent response; dropping the 29 problems with more than two unread independent answers cuts the gain from +3.1 to +1.8 [+0.7, +3.0]; the paper calls truncation "a contributor" but says it does "not establish causation." At 8,192 tokens the gain is +0.5 [-0.2, +1.3].
8. **"Does not beat matched private revision" holds after multiple-comparison correction, not in every unadjusted interval.** Table 4: Qwen3.8 at 8,192 tokens, debate minus private revision (vote, comparison Z5) +0.6 [+0.1, +1.2]; SuperGPQA debate minus matched private revision (Y2) +2.0 [+0.1, +4.0]. The text says neither is significant after Holm correction ("the private-revision contrast is the closest evidence of a peer-reading advantage, but remains inconclusive"). The adjusted p-values are not printed for Table 4. Write "no reliable gain", not "never".
9. **Three terms versus one.** The Eq. 1 decomposition compares debate with independent sampling, so its "correction" term (positive in seven of nine settings) includes private revision. The effect of peer reading alone appears only in Table 4's "debate minus private revision" columns (one answer +1.5, what voting adds -1.6 for Qwen3.8 at 4,096). The paper does not print Eq. 1 terms for the private-revision arm against sampling, so how much of the "dependence" cost revision alone causes is not tabulated.
10. **Model-strength figure.** §3 says Qwen3.8-27B scored 88.6% on 600 MATH Level 4-5 problems (peer-harness screen); Table 3 gives AI = 93.0 and Appendix E gives 93.3% initial accuracy at 4,096 tokens. Different token limits and harnesses; use the Table 3 figures for the decomposition.

## Numbers

Figures the argument depends on. Unit is percentage points (pp) unless a percentage is stated. Intervals are 95% paired bootstrap intervals over problems.

```text
Figure: Debate minus equal-call vote, Qwen3.8-27B, MATH Levels 4-5, 5 agents, 4,096 tokens: +3.1 pp [+1.7, +4.7]
Owner:  Lian, Table 3 row D and Table 4; Appendix F Table 14
Scope:  600 previously unused problems; 5 agents x 4 rounds (round 0 plus 3) = 20 calls against a 20-sample independent vote (95.8%); Qwen3.8 thinking off; 21 problems won, 2 lost; Level 5 +5.0 [+2.7, +7.6] on 291 problems, Level 4 +1.3 [-0.3, +3.2] on 309.

Figure: Same comparison at 8,192 tokens: +0.5 pp [-0.2, +1.3]; equal-call vote 98.5%
Owner:  Lian, Table 4 (comparison Z4)
Scope:  Qwen3.8-27B, MATH, 600 problems.

Figure: Debate minus matched private revision (Qwen3.8, MATH, 4,096): vote -0.1 pp [-0.8, +0.7]; one answer +1.5 [+0.7, +2.3]; what voting adds -1.6 [-2.2, -0.9]
Owner:  Lian, Table 4 (comparison Zm1)
Scope:  private revision reuses debate's exact stored round-0 texts, same seeds, 3 later rounds with peer text removed.

Figure: Qwen2.5-7B on MATH loses to equal-call sampling: -6.9 pp [-9.9, -3.9] at 4,096 tokens (Table 4); -6.5 [-10.3, -2.9] at 2,048 (Table 3 row H)
Owner:  Lian
Scope:  Qwen2.5-7B-Instruct, 5 agents; 600 problems for Table 4, 300 for Table 3 row H.

Figure: Re-run changes (GSM8K, 300 problems, Qwen2.5-7B unless stated): Debate-or-Vote -5.4 [-9.2, -1.7] to +0.4 [-2.1, +3.0]; DMAD +10.0 [+5.3, +15.0] to -3.9 [-7.0, -1.0]; DMAD Llama-3.1-8B +25.0 [+18.0, +31.7] to -11.8 [-16.3, -7.3] (or +0.8 [-4.6, +6.1] if unclosed answer tags are not accepted); Wynn -13.0 to +0.6 [-2.7, +4.0]
Owner:  Lian, Table 2 and Appendix A
Scope:  change is final-round team vote minus round-0 vote, in pp.
```

### Full decomposition series (Table 3; Eq. 1)

Eq. 1: VD - VI,4n (debate effect) = (AD - AI) correction + [(VD - AD) - (VI,n - AI)] dependence + (VI,n - VI,4n) vote size. AI is mean accuracy of one independent answer; VI is the equal-call vote; VI(n) the expected vote over n independent answers (400 random subsets per problem); AD and VD are mean individual and team-vote accuracy in the final debate round. All accuracies in percent. Token limits: rows H and M 2,048; row Y 40,960; all others 4,096. Pre-sorted as printed; "n" column is agents. Rounding: terms may not sum to the total by 0.1.

```text
Task      Model          n  Study  AI    VI    VI(n)  AD    VD    Correction          Dependence          Vote size             VD-VI
MATH      Qwen2.5-7B     5  H      59.1  73.4  67.8   65.3  66.8  +6.3 [+3.2, +9.4]   -7.3 [-8.8, -5.8]   -5.5 [-7.6, -3.6]     -6.5 [-10.3, -2.9]
MATH      Qwen3.8-27B    5  D      93.0  95.8  95.5   98.8  98.8  +5.8 [+4.4, +7.3]   -2.5 [-3.2, -1.9]   -0.2 [-0.7, +0.2]     +3.1 [+1.7, +4.7]
MATH      Qwen3.8-27B    3  W      93.2  96.3  95.3   98.3  98.3  +5.1 [+3.4, +7.1]   -2.1 [-2.7, -1.5]   -1.0 [-1.8, -0.2]     +2.1 [+0.3, +4.0]
MATH      Llama-3.1-8B   3  W      32.7  51.7  39.1   31.9  34.4  -0.8 [-4.3, +2.8]   -3.9 [-5.5, -2.4]   -12.5 [-15.1, -10.0]  -17.3 [-22.2, -12.4]
MMLU-Pro  Qwen2.5-7B     5  M      51.3  59.6  56.2   55.0  54.7  +3.7 [-0.2, +7.5]   -5.2 [-6.9, -3.6]   -3.4 [-5.3, -1.6]     -4.9 [-10.0, +0.0]
MMLU-Pro  Qwen3.8-27B    5  X      80.0  82.7  82.1   83.4  83.3  +3.4 [+1.9, +5.1]   -2.2 [-2.9, -1.5]   -0.6 [-1.3, +0.1]     +0.7 [-1.2, +2.5]
MMLU-Pro  Qwen3.8-27B    3  W      81.0  83.5  82.4   83.6  83.7  +2.5 [+0.6, +4.6]   -1.2 [-2.0, -0.4]   -1.2 [-2.3, -0.2]     +0.1 [-2.2, +2.4]
MMLU-Pro  Llama-3.1-8B   3  W      45.8  58.5  51.6   42.9  45.6  -2.9 [-6.9, +1.1]   -3.1 [-5.1, -1.2]   -6.8 [-9.1, -4.6]     -12.9 [-18.7, -7.1]
SuperGPQA Qwen3.8-27B    5  Y      57.2  61.3  60.3   62.1  62.7  +4.9 [+2.9, +6.9]   -2.4 [-3.2, -1.6]   -1.0 [-2.0, -0.1]     +1.4 [-0.9, +3.8]
```

Owner for every row: Lian, Table 3. Scope: study H and M 300 problems (Qwen2.5); D, X, Y 600 problems; W rows are the three-agent strong-weak study (MATH and MMLU-Pro, 600 problems for the one-step reviews, 300 per task for mixed-team debates per Table 1; the paper does not state the problem count for the Qwen3.8 and Llama three-agent debate rows in Table 3). Dependence is negative and vote size non-positive in all nine settings; correction is positive in seven of nine and non-positive for Llama (both tasks). The paper warns the Llama split "is sensitive to answer reading" because votes omit unread outputs while individual accuracy counts them as wrong. GSM8K is excluded from the main comparisons because the independent-sampling vote was already 93-95% accurate and a preliminary run found no debate gain.

### Debate against matched controls (Table 4)

Columns: Equal-call vote VI; Debate minus VI; Private revision (Z, from its own round-0) minus VI; Matched private revision (from debate's stored round-0 texts) minus VI; Debate minus Z (vote); Debate minus Matched (vote); Debate minus Matched on one answer; Debate minus Matched on what voting adds. Parenthesised labels are the comparisons chosen before the full runs.

```text
Qwen3.8-27B  MATH       4,096   VI 95.8  Debate +3.1 [+1.7, +4.7]          Z +2.6 [+1.4, +3.9]   Matched +3.2 [+1.9, +4.6]    vs Z +0.5 [-0.3, +1.4] (Z1)  vs Matched -0.1 [-0.8, +0.7] (Zm1)  one answer +1.5 [+0.7, +2.3]  voting -1.6 [-2.2, -0.9]
Qwen2.5-7B   MATH       4,096   VI 76.0  Debate -6.9 [-9.9, -3.9] (Z2)    Z -2.9 [-5.3, -0.6]   Matched -5.3 [-7.7, -2.9]    vs Z -3.9 [-6.7, -1.2]       vs Matched -1.6 [-4.2, +0.9] (Zm3)  one answer +4.4 [+2.3, +6.6]  voting -6.0 [-7.6, -4.5]
Qwen3.8-27B  MATH       8,192   VI 98.5  Debate +0.5 [-0.2, +1.3] (Z4)    Z -0.1 [-0.8, +0.8]   Matched +0.2 [-0.5, +0.8]    vs Z +0.6 [+0.1, +1.2] (Z5)  vs Matched +0.3 [-0.3, +1.0] (Zm2)  one answer +1.2 [+0.5, +1.9]  voting -0.8 [-1.4, -0.3]
Qwen3.8-27B  SuperGPQA  40,960  VI 61.3  Debate +1.4 [-0.9, +3.8] (Y1)    Z not run             Matched -0.6 [-2.6, +1.3] (Y3) vs Z not run               vs Matched +2.0 [+0.1, +4.0] (Y2)   one answer +3.3 [+1.6, +5.1]  voting -1.2 [-2.6, +0.1]
```

Owner: Lian, Table 4. Scope: Qwen3.8 and Qwen2.5 rows on 600 MATH problems; SuperGPQA 600 problems.

### Study D by round (Table 14; Qwen3.8-27B, MATH, 5 agents, 4,096 tokens, 600 problems, two-stage reading)

```text
Round  Vote  Individual  Unanimous  No answer
0      95.4  92.9        86.5       2.4
1      98.5  98.1        97.2       0.6
2      98.8  98.5        98.0       0.5
3      98.8  98.8        99.0       0.6
20-sample independent vote 95.8; vote over the first five samples 95.7.
```

Owner: Lian, Appendix F Table 14. The five-sample baseline in Table 3 averages 400 random subsets and so differs slightly from the first-five value.

### Other series preserved for charts

Table 2 (re-runs; GSM8K; round 0 to final team accuracy, %): see Contradictions 1-4 for the rows that matter. Full table:

```text
Debate-or-Vote (Qwen2.5-7B; 5 agents, 5 rounds)
  paper (majority vote -> debate)          94.0 -> 83.3   -10.7
  released code (random tie-break)         91.7 -> 86.7   -5.0 [-9.0, -1.0]
  released + Tie                           92.0 -> 86.7   -5.4 [-9.2, -1.7]
  released + Tie + Reader                  92.6 -> 93.0   +0.4 [-2.1, +3.0]
DMAD (Qwen2.5-7B; 5, 5)
  paper                                    90.8 -> 84.7   -6.1
  released code                            72.3 -> 82.3   +10.0 [+5.3, +15.0]
  released + Seed (random seed per agent)  85.7 -> 86.0   +0.3 [-2.7, +3.3]
  released + Seed + Chat (reply marker)    88.3 -> 83.0   -5.3 [-8.7, -2.3]
  released + Seed + Chat + Reader          93.6 -> 89.7   -3.9 [-7.0, -1.0]
DMAD (Llama-3.1-8B; 5, 5)
  paper                                    87.0 -> 85.0   -2.0
  released code                            42.0 -> 67.0   +25.0 [+18.0, +31.7]
  released + Seed + Chat                   75.0 -> 73.0   -2.0 [-7.3, +3.3]
  released + Seed + Chat + Reader          88.3 -> 76.5   -11.8 [-16.3, -7.3]  (accepting unclosed tags; closed tags only: +0.8 [-4.6, +6.1])
Wynn (1 Llama + 2 Mistral; 3, 2)
  paper                                    61.0 -> 64.8   +3.8
  released code, models served locally     81.0 -> 68.0   -13.0 [-17.2, -8.8]
  released + Reader                        82.4 -> 69.4   -13.0 [-17.0, -9.0]
  released + Reader + Tie                  67.8 -> 68.5   +0.6 [-2.7, +4.0]
Wynn (2 Llama + 1 Mistral; 3, 2)
  paper                                    82.6 -> 75.8   -6.8
  released code, models served locally     86.2 -> 77.8   -8.4 [-11.8, -5.2]
Du (Qwen2.5-7B, Llama-3.1-8B; 3, 2), Appendix C: round 0 to 2 change under released scorer +0.7 and -0.3; under the reader +1.1 and -1.0; none detectable.
```

Owner: Lian, Table 2 and Appendix C; "paper" rows owned by the originals (verified above). Scope: GSM8K, 300 problems per re-run (Du: first 100 are the authors'); round 0 is the vote over agents' first answers (not call-matched).

Format-copy and parser results (§4, Appendix B): backslash-escaped answer delimiters rose from 4.6% to 19.5% of Debate-or-Vote outputs across rounds, repetition loops with the answer field at least five times from 1.1% to 33.3%; the released parser's unreadable rate "doubled" while the preprint's reader stayed at 2-3% (Figure 2a). Stress test, 300 Qwen2.5 GSM8K outputs, same answer in 12 forms: forms read in all 300 responses: When Debate Helps parser 11 of 12, DMAD 9, Du 7, Wynn 7, ReConcile 5 of 10, Debate-or-Vote 4 (Table 7). Copying experiment (130 GSM8K problems): one escaped peer raised unreadable reviewer outputs by 5.3 pp, four escaped peers by 37.2 pp, four peers with repetition loops by 91.6 pp, while reviewer accuracy under the two-stage reader stayed 93.0% in both the clean and four-loop conditions. Debate-or-Vote decomposition of the released-parser change into stated-answer change plus format-recognition change: GSM8K dense -5.4 = +0.4 - 5.8; GSM8K sparse -5.2 = +1.5 - 6.7; arithmetic dense -16.3 = -2.0 - 14.3; arithmetic sparse -9.0 = -2.0 - 7.0 (Appendix B; decomposition developed after inspecting results).

One-step peer review (Table 10; peer review minus private revision, pp; study W, 600 problems per task):

```text
Reviewer  Peer      MATH                  MMLU-Pro              wrong-adoption MATH   wrong-adoption MMLU-Pro
Qwen3.8   Qwen2.5   +1.5 [+0.3, +2.7]     +0.3 [-1.0, +1.7]     0.0% (169 cases)      2.9% (175)
Qwen3.8   Llama     +0.3 [-1.0, +1.7]     +0.2 [-0.8, +1.2]     0.3% (329)           1.5% (198)
Qwen2.5   Qwen3.8   +18.3 [+15.2, +21.7]  +21.3 [+17.5, +25.2]  11.1% (9)             72.0% (25)
Qwen2.5   Llama     -0.3 [-2.2, +1.5]     -1.5 [-4.2, +1.3]     4.3% (188)           28.3% (106)
Llama     Qwen3.8   +44.8 [+40.8, +49.0]  +27.5 [+23.5, +31.5]  40.0% (5)             93.8% (16)
Llama     Qwen2.5   +19.8 [+16.2, +23.7]  +5.8 [+2.2, +9.5]     54.2% (24)           62.2% (74)
```

Answer changes across real debate rounds (Table 12; percent of previously wrong agents that become right / previously right agents that become wrong):

```text
Task      Model    Round 0-1     Round 1-2     Round 2-3
MATH      Qwen2.5  28.4 / 9.1    8.5 / 3.6     3.7 / 3.0
MATH      Qwen3.8  76.1 / 0.3    36.2 / 0.2    22.7 / 0.1
MATH      Llama    16.9 / 36.7   10.1 / 23.1   7.9 / 15.6
MMLU-Pro  Qwen2.5  24.6 / 15.8   12.2 / 10.0   8.2 / 6.9
MMLU-Pro  Qwen3.8  29.8 / 3.0    11.2 / 2.0    4.5 / 1.1
MMLU-Pro  Llama    23.7 / 24.6   19.4 / 25.4   17.0 / 25.8
```

Bridge simulations (Table 5; correction, dependence and total effect in pp; actual / detailed one-step simulation / one-parameter plurality-adoption null):

```text
Setting                    Correction              Dependence              VD-VI
MATH Qwen2.5 (5, H)        +6.3 / +15.6 / +7.0     -7.3 / -8.1 / -7.0      -6.5 / +2.0 / -5.6
MATH Qwen3.8 (5, D)        +5.8 / +6.0 / +1.9      -2.5 / -2.2 / -2.1      +3.1 / +3.6 / -0.4
MATH Qwen3.8 (3, W)        +5.1 / +5.4 / +0.4      -2.1 / -1.7 / -1.9      +2.1 / +2.7 / -2.5
MATH Llama (3, W)          -0.8 / +7.4 / +0.9      -3.9 / -5.0 / -5.9      -17.3 / -10.2 / -17.6
MMLU-Pro Qwen2.5 (5, M)    +3.7 / +6.3 / +3.6      -5.2 / -5.0 / -4.7      -4.9 / -2.1 / -4.5
MMLU-Pro Qwen3.8 (5, X)    +3.4 / +6.2 / +2.0      -2.2 / -2.7 / -1.9      +0.7 / +2.9 / -0.4
MMLU-Pro Qwen3.8 (3, W)    +2.5 / +4.7 / -0.5      -1.2 / -1.3 / -1.3      +0.1 / +2.2 / -2.9
MMLU-Pro Llama (3, W)      -2.9 / +5.7 / +1.9      -3.1 / -5.5 / -5.5      -12.9 / -6.6 / -10.4
```

Owner: Lian, Table 5 (bracketed intervals in the paper for the detailed simulation). The paper states that both simulations reproduce dependence within 2.4 pp in all eight settings; the null reproduces the total effect better in five. The simulations were "designed after inspecting the debate outputs", and seven of eight use problems also in the one-step reviews.

## Limits

- **Peer review and replication.** The preprint is a single-author preprint, v1, not peer reviewed. No independent replication, commentary or response exists as of 2026-12-06 (web searches by title returned nothing; the paper is four days old). Say "preprint" and "by one author."
- **Code and data are not available.** Both statements in the paper are future-tense ("will be released upon publication"; "will be released"). No repository link exists. The re-run claims rest on pinned commits of other people's public code, which a reader could check, but the preprint's prompts, outputs and analysis code cannot be reopened.
- **Appendix claims about released code not checked.** I did not open the four third-party repositories. Statements such as Du's code "scores a vote with no readable answer as correct" and DMAD's "missing chat reply marker" are the author's, unverified.
- **Answer-reading audit scope.** Human labels cover 100 Qwen2.5 outputs (hard set, two people, kappa 0.957); the 370-output broad set was labelled by AI after the intended human labelling did not happen. No human audit for Qwen3.8 or Llama; "many Llama outputs remain unreadable." The two-stage reader matched 40 of 50 MATH hard-set labels (80%, interval [68, 90]). The preprint's own bound: 978 unlabelled MATH outputs in the Qwen2.5 comparison could move it from -10.0 to -2.9 pp at random resolution, or to -15.8 or +0.8 at worst case.
- **The Qwen3.8 positive result is fragile.** One model, one task, one token limit; thinking off; a 4-bit community quantisation; collapses at 8,192 tokens; truncation of independent samples is a plausible contributor (Contradictions 7). The paper's analyses of truncation, the bridge and the dependence/vote-size split were "developed after inspecting the outputs."
- **Scale and model coverage.** Open-weight models of 7 to 27 billion parameters, small samples (300 or 600 problems), no frontier models, no thinking-mode runs. The re-runs are GSM8K only. Table 3's nine-row series is the complete set of decomposition rows; there is no GSM8K decomposition (excluded for ceiling) and no Mistral or Gemma decomposition.
- **Equal in calls, not in compute.** The preprint says so: debate read 7 to 27 times as many input tokens (Appendix D, Table 9 "in tok") and used about 2 times the GPU time for Qwen3.8 (Table 9: 1.5 to 4 times for Qwen2.5). A reader asking about equal tokens or latency is not answered by Table 3. PACE and Wunderlich et al. use token or FLOP matching instead.
- **Not established.** The cause of the post-round-1 fall in correction ("the cause is unresolved"); whether peer support, model identity or reasoning quality drives switching (needs a factorial intervention); whether the DMAD interventions or Zhao et al.'s methods survive the preprint's controls (not tested).
- **Not checked: what Du's published ICML version printed.** I read arXiv v1 (23 May 2023), the only arXiv version. The ICML 2024 camera-ready may differ; the preprint cites ICML 2024.
- **Zhao et al. and Wunderlich et al. setups.** I read their tables and stated protocols, not their appendices in full. The preprint's description of Zhao's debate ("four agents proposing answers and completing three verification-and-revision rounds", "16 generations") is the preprint's; I verified only K=4, T=5 and the SC@20 comparison in Table 1.

## Source assets

```text
Asset: Lian Figure 1, "Effect of reading one peer solution on the reviewer's accuracy (pp; study W, 600 problems per task)", a reviewer-by-peer heatmap of peer-review minus private-revision accuracy for Qwen3.8, Qwen2.5 and Llama on MATH and MMLU-Pro, with stars for Holm-significant cells. Image file: https://arxiv.org/html/2612.04570v1/peer_strength.png (200 OK, image/png, 454 x 167 px aspect). In §6.1.
Shows:  Influence runs from the stronger model to the weaker one: Llama gains 44.8 pp on MATH from reading Qwen3.8; a weaker peer does not significantly help a stronger reviewer.
Crop:   Keep the row labels (first-solution accuracy), the column labels, both task panels, the star marks and the caption's definition of each cell. Omit nothing that carries the sign convention.

Asset: Lian Figure 2, "Outputs from which the evaluated reader extracts no answer, by debate round", panels (a) Debate-or-Vote under the released parser versus the preprint's reader, (b) DMAD generation. Inline vector figure in the HTML, Appendix B.
Shows:  The released parser's unreadable rate doubling across rounds while the reader stays at 2-3%; format drift is the measurement mechanism.
Crop:   Keep both curves in panel (a) with the round axis; panel (b) optional.

Asset: Lian Table 2 (re-runs) and Table 3 (decomposition), Tables 4 and 14. Tables, not images; use the verified series in Numbers for an nb-table or nb chart rather than cropping.
Shows:  Table 3: a per-setting accounting of the debate effect into correction, dependence and vote size. Table 2: each published claim beside each corrected re-run row.
Crop:   Keep the study labels, token limits and intervals; do not drop the "paper" rows, since they are the published claims.

Asset: Du et al. Figure 1 (bar chart, "Multiagent Debate Improves Reasoning and Factual Accuracy") and Table 1 (GSM8K 77.0, 75.0, 81.0, 85.0), https://arxiv.org/html/2305.14325, §1 and §3.1.
Shows:  The original claim and its baselines, including the 3-agent majority vote.
Crop:   Table 1 rows for GSM8K with the error bars, and the caption stating "3 agents and two rounds."

Asset: Huang et al. Table 7, https://arxiv.org/html/2310.01798 §4.
Shows:  Debate at 6 and 9 responses against self-consistency at 6 and 9 responses on GSM8K with Du's prompt and gpt-3.5-turbo-0301.
Crop:   The full table including the 3-response, 6-response and 9-response pairs.

Asset: Wang et al. Figure 6 (answer entropy by round, MAD versus SC) and Figure 1, https://arxiv.org/html/2406.06461v3.
Shows:  Debate answer diversity falling by round while self-consistency's rises.
Crop:   The entropy-by-round curves with their legend.
```

## Discarded

```text
https://arxiv.org/html/2605.09618: "Statistical Scouting Finds Debate-Safe but Not Debate-Useful Cases" (Hu, Shen, Lakshmipathi, Amazon Web Services, v1 10 May 2026). Matches a token ceiling, not realised tokens or calls, uses two-agent critique-revise with 3-sample voting, and asks a routing question; no matched-call debate versus 20-sample comparison. Preprint, not peer reviewed.
https://qwen.ai/blog?id=qwen3.8: JavaScript-rendered blog about Qwen3.8-Max (title seen in the page), no readable model-size or thinking-mode content; replaced by the Hugging Face model card.
Web search for the preprint's title and author: returned no hit for the preprint or any response to it, only the originals and unrelated papers.
Third-party Hugging Face mirrors of Qwen3.8-27B (search results): re-uploads under other usernames whose model cards conflict with one another; not used.
```
