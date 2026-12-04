# Evidence: feature/trainium3sr-decode-split (researcher 01)

The record supports the split itself. AWS, Nvidia, Cerebras and three peer-reviewed papers all put compute-bound prefill on one pool of hardware and memory-bound decode on another. AWS states that decode speed "depends on how fast you can move data" (Trainium3SR announcement). It also supports the arithmetic better than the commission expected. Ergo's `config.json` and Hugging Face's per-dtype parameter counts are public. From them the active parameters (55B), the serving-relevant precision split (routed experts in MXFP4, everything else BF16) and the KV-cache bytes per context token can be derived. The derivation reproduces the published 1.1T total and the 626 GB checkpoint size to within 0.1%. The evidence is thin in four places. AWS published no Trainium3SR datasheet, so every SRAM, bandwidth and rack figure for it is a SemiAnalysis analyst estimate. AWS gave no context length, batch size, serving precision or speculative-decoding setting for 2,200 tok/s. Nobody has published how many chips either Ergo figure runs on. And the arithmetic partly undercuts the angle. On SemiAnalysis's ~400 TB/s per chip, streaming Ergo's active weights at 2,200 tok/s needs 64–132 TB/s, which is a fraction of one chip's bandwidth. The binding constraint on Trainium3SR is capacity: at 4 GB per chip, the 626 GB of weights need about 157 chips, so two 128-chip racks. Per-chip bandwidth sets how widely each layer must be sharded, and the claim needs that framing. "Bandwidth sets the speed" alone does not explain it. MegaScale-Infer also assigns attention and FFN to hardware with the opposite reasoning from the vendors' AFD designs (see Contradictions).

## Sources

### 1. AWS: Trainium3SR announcement

```text
URL:         https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip
Kind:        primary. Amazon's own announcement of its own product and its own performance claim.
Establishes: firsthand: Trainium3SR exists, pairs Trainium3 (prefill) with a new SRAM-based chip (decode), and is in limited preview; Amazon's claim of >400 tok/s for Ergo on Trainium3 alone and up to 2,200 tok/s on Trainium3 + Trainium3SR. AWS's own statement of the memory-bound decode rationale. Repeats nothing; it is the origin of the 2,200 figure.
Paraphrase:  Inference runs in two phases. Prefill reads the whole prompt and builds working memory; it is compute intensive and runs on Trainium3. Decode generates one token at a time and must read all model weights from memory per token, so data movement is the bottleneck; even fast HBM limits token rate and on-chip SRAM "largely removes that bottleneck". Trainium3SR is "a new system" in which Trainium3 handles prefill and the new chip takes over decode, on one scale-out network and one SDK. Ergo runs >400 tok/s on Trainium3 alone ("models with similar capabilities generally run at less than half that speed") and up to 2,200 output tok/s on both, "nearly 5x" its standard speed. No SRAM capacity, bandwidth, chip count, precision, context length or batch size given. No named spokesperson. CPTC KV-cache compression (3.5x) is a Trainium4 feature, not Trainium3SR.
Locators:    Published 1 Dec 2026, byline "Amazon Staff". Section "Trainium3SR: built for faster, more power-efficient AI inference", paragraphs 1-5. CPTC: section "Trainium4: ahead of early performance goals", paragraph 2.
Quote:       "for every new token that's generated, the chip has to read all of the model's weights from memory, so its speed depends on how fast you can move data. That data movement is the bottleneck."
             "Trainium3 handles prefill, and the new chip takes over the decode step"
             "On Trainium3 and Trainium3SR together, Ergo reaches up to 2,200 output tokens per second, nearly 5x Ergo's already industry-leading standard speed and a record for a model in its class."
```

Note for the writer: AWS's sentence that decode reads "all of the model's weights" per token is loose for an MoE model. Ergo reads its 55B active parameters, not all 1.1T. The commission's wording ("every active weight") is the correct one.

### 2. Amazon: Ergo announcement

```text
URL:         https://www.aboutamazon.com/amazon-ergo
Kind:        primary. Amazon describing its own model and its serving speed.
Establishes: firsthand: Ergo is served on Trainium3 on Bedrock at >400 tok/s; on Trainium3SR it reaches 2,200 tok/s, sold as "Turbo mode" in limited preview with pricing TBA; 1.1T total / 55B active.
Paraphrase:  Ergo runs at over 400 output tokens per second on Bedrock, served on Trainium3, "more than twice as fast as comparable models", which Amazon credits to co-design of model, hardware and software. It can also run on Trainium3SR, "a specialized SRAM-based chip designed to take on work from the token generation phase", reaching 2,200 tok/s. No measurement conditions given.
Locators:    Published 1 Dec 2026 (page datePublished 2026-12-01T17:45Z). Speed paragraphs follow the "Ergo at work" demos section; MoE paragraph in the architecture/training section near the end.
Quote:       "Running on both chips, Ergo reaches 2,200 output tokens per second, nearly 5x its already industry-leading standard speed. Turbo mode is available in limited preview, and its pricing will be announced later."
```

### 3. Hugging Face: Ergo model card, config.json and parameter counts

```text
URL:         https://huggingface.co/Amazon-FMR/Ergo  (config: https://huggingface.co/Amazon-FMR/Ergo/blob/main/config.json)
Kind:        primary. Published by the model's developer, Amazon Frontier Model Research (FMR), org "Amazon-FMR". Per-dtype parameter counts come from Hugging Face's own safetensors metadata for that repo.
Establishes: firsthand: 1.1T total / 55B active; 256 routed experts, top-8, plus 1 shared; 1M context; released precision MXFP4 (626 GB), MXFP8 (1.17 TB), BF16 (2.22 TB). The architecture hyperparameters needed for bytes-per-token and KV-cache arithmetic.
Paraphrase:  Model card table: developer Amazon FMR; release 1 Dec 2026; "Precision: MXFP4"; context 1,048,576 tokens; max output 131,072. Card lists "Over 400 output tokens per second on Amazon Bedrock. Turbo mode reaches 2,200". config.json: num_hidden_layers 64; hidden_size 8192; num_attention_heads 64; num_key_value_heads 8; head_dim 128; global_attention_every_n_layers 4; local_attention_window 512; num_experts 256; num_experts_per_tok 8; moe_intermediate_size 4096; shared_intermediate_size 8192; num_dense_blocks 1 (first_dense_intermediate_size 32768); vocab_size 262144; tie_word_embeddings false; quantization_config quant_method "mxfp4"; torch_dtype bfloat16. No multi-token-prediction or draft head is declared in config.json. Hugging Face safetensors metadata: U8 1,082,331,758,592; BF16 20,935,868,416; F32 2,283,306,752; total 1,105,550,933,760.
Locators:    README "Model details" table and checkpoint table (MXFP4/MXFP8/BF16 rows); README line on speed under the overview bullets; config.json whole file; https://huggingface.co/api/models/Amazon-FMR/Ergo field "safetensors".
Quote:       config.json "global_attention_every_n_layers": 4, "local_attention_window": 512, "num_key_value_heads": 8, "head_dim": 128, "quant_method": "mxfp4"
```

Researcher's derivation from this source (see Numbers): the U8 count equals exactly 63 MoE layers × 256 experts × (2 × 8192 × 4096) = 1,082,331,758,592. So the MXFP4-packed tensors are precisely the routed experts, and attention, shared experts, the dense first block and the LM head are BF16. The router and one embedding table are F32. Rebuilding the checkpoint from these counts gives 625.7 GB against the stated 626 GB. This is the released checkpoint. AWS has not said what precision it serves at on Trainium3 or Trainium3SR.

### 4. AWS: Bedrock model card for Ergo-1.0

```text
URL:         https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
Kind:        primary. AWS documentation of its own service.
Establishes: firsthand: 1.1T / 55B active; >400 output tok/s on Bedrock; 1M context; 128K max output. Does not mention Trainium3SR, Turbo mode or 2,200 tok/s.
Paraphrase:  Ergo-1.0 is an MoE transformer with 1.1T total and 55B active parameters per token; on Bedrock it runs at over 400 output tokens per second; $1/$3 per million input/output tokens. No serving precision, chip type or measurement conditions given.
Locators:    Opening paragraph; "Model Details" list.
Quote:       None needed.
```

### 5. AWS: Trainium3 (Trn3 UltraServer) general-availability notice

```text
URL:         https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-ec2-trn3-ultraservers
Kind:        primary. AWS specification of its own chip.
Establishes: firsthand: Trainium3 per-chip HBM capacity and bandwidth, needed to set the 400 tok/s baseline against the same arithmetic.
Paraphrase:  Each Trainium3 chip: 2.52 PFLOPs FP8, 144 GB HBM3e, 4.9 TB/s memory bandwidth, MXFP8 and MXFP4 support. A Trn3 UltraServer scales to 144 chips, 362 FP8 PFLOPs, up to 20.7 TB HBM3e and 706 TB/s aggregate bandwidth.
Locators:    Posted 2 Dec 2025; body paragraph 2.
Quote:       None needed.
```

### 6. SemiAnalysis: "The Everything Store Now Sells Annapurna Silicon"

```text
URL:         https://newsletter.semianalysis.com/p/the-everything-store-now-sells-annapurna
Kind:        secondary. An independent analyst firm reporting on Amazon's hardware from outside Amazon. Some figures are labelled "Source: Amazon" (slides it says Amazon showed), the rest are SemiAnalysis estimates. It is the only source for any Trainium3SR SRAM, bandwidth or rack figure.
Establishes: firsthand as analyst estimate: Trn3SR 4 GB SRAM per package, ~400 TB/s SRAM bandwidth per chip, ~1 PF FP4, 4 TSMC N5 dies per MCM package, 8 packages/sled, up to 16 sleds/rack = 128 chips = 512 GB SRAM per rack; DDR5 KV-cache pool (2-4 TB per sled, estimate); two modes (UltraSpeed: whole decode; UltraEfficient: AFD with global-attention layers on Trainium3); KV push over EFA; tensor + pipeline parallelism, not expert parallelism; hop latencies. Repeats: Amazon's 2,200 tok/s claim; Ergo's 1.1T/55B, and a "sliding-window attention to global attention = 3:1" ratio that matches config.json.
Paraphrase:  Trn3SR is "an SRAM-based low latency decode chip". Each package has 4 GB SRAM, "almost an order of magnitude more" than LP30's 500 MB; more capacity per chip reduces pipeline stages and so latency. ~1 PF FP4 because "low latency decode is very rarely compute limited". ~400 TB/s SRAM bandwidth per chip. The 2,200 tok/s/user figure lacks context length and single/multi-turn detail; an agentic workload "would probably be a fair bit lower". Prefill on HBM Trainium shards KV by layer and pushes it over EFA into a DDR5 pool on the decode sleds; Trn3SR pulls it into SRAM when free; user swaps take ~1 ms or less; short-turn agentic loops risk stalls. A rack holds 128 chips = 512 GB SRAM, "just below" the ~530 GB a 1T model needs at FP4, so even a 1T model needs 2 racks; cross-rack hops go over EFA (3.6-10 µs), intra-rack under 1 µs. UltraEfficient mode: MoE layers on Trn3SR, global-attention layers with long-context KV on Trainium3; windowed-attention layers stay on Trn3SR, so "only about one in four layers goes back to Trainium3". Per stage, TP width is "sized to hold the weights for its layers plus the KVCache for every in-flight user". Expert parallelism is unneeded on SRAM chips because they "hit the roofline at low batch sizes due to very high memory bandwidth". Cerebras measured 981 tok/s/user on Kimi K2.6 (attributed to Artificial Analysis; 10,000:500 input:output, single turn) on CS-3, using about 20 wafers. LPX keeps KV on the GPU side; Cerebras keeps KV on the wafer.
Locators:    Published 4 Dec 2026 (datePublished 2026-12-04T04:01Z), authors "Myron Xie, Afzal Ahmad, Wega Chu, and 4 others"; marked Paid but all Trainium3SR sections sit above the paywall, which starts at "The Graviton Merchant Silicon Opportunity". Sections: "Amazon Ergo" (quick facts); "Trainium3SR" paragraphs 1-3 (SRAM, bandwidth, 2,200 caveat, Cerebras Kimi); "Trainium3SR Decode" (modes, KV push); "Trainium3SR System" (rack, sled, EFA, 512 GB vs 530 GB, DRAM pool); "Trn3SR's Decode Pipeline" (TP/PP, Amazon's example mapping); "Trainium3SR vs Groq 3 LPX and Cerebras".
Quote:       "Each Trn3SR package packs a whopping 4GB of SRAM"
             "With around 400TB/s of SRAM bandwidth per chip"
             "Of course these numbers don't mean much without knowing the context length and things like if it's single turn or multi-turn."
             "As a full rack holds 128 Trainium3SR chips which is 512GB of SRAM, this is just below the capacity needed to fit the weights of a 1T parameter model, which would need roughly 530GB at FP4."
```

Attribution: every Trn3SR hardware number here is "SemiAnalysis estimates" or "SemiAnalysis reports". The names "UltraSpeed" and "UltraEfficient" appear only in SemiAnalysis. No AWS page I opened uses them. The Amazon example pipeline mapping it reproduces (stage 0 embeddings, stages 1-8 two layers each, stage 9 LM head) covers 16 layers and is illustrative. Ergo has 64.

### 7. Nvidia: "Inside NVIDIA Groq 3 LPX"

```text
URL:         https://developer.nvidia.com/blog/inside-nvidia-groq-3-lpx-the-low-latency-inference-accelerator-for-the-nvidia-vera-rubin-platform/
             (scout's https://developer.nvidia.com/blog/?p=114202 resolves to this; the page's <link rel="canonical"> names it)
Kind:        primary. Nvidia describing its own product.
Establishes: firsthand vendor specs for LP30 / LPX and Nvidia's description of attention-FFN disaggregation (AFD), with attention on Rubin GPUs and FFN/MoE on LPX.
Paraphrase:  Each Groq 3 LPU (LP30) has 500 MB of compiler-managed on-chip SRAM and 150 TB/s SRAM bandwidth. A tray holds 16 LP30 chips: 8 GB SRAM, 2.4 PB/s, up to 512 GB DRAM via fabric expansion logic (256 GB via host CPU), 19.2 PFLOPS FP8. A rack holds 16 trays = 256 chips: 128 GB SRAM, 40 PB/s, 315 PFLOPS FP8, 640 TB/s scale-up. Because SRAM is finite, larger models are spread across many LPUs by layer-wise partitioning. Prefill builds the KV cache on Vera Rubin NVL72. Decode is "a two-engine loop": GPUs run "full-context attention over the accumulated KV cache"; LPX runs "sparse MoE expert feed-forward networks (FFNs) and other pointwise operations"; intermediate activations are exchanged each token (Dynamo orchestrates). The post also offers LPX as the draft-model engine for speculative decoding, with GPUs verifying. Claims: generation speeds "approach 1,000 tokens per second per user"; up to 35x TPS/MW at 400 TPS/user vs GB200 NVL72 for a 2T-parameter MoE with 400K input context. Nvidia keeps "batch serving, long-context throughput runs" on Rubin GPUs.
Locators:    16 Mar 2026; authors Kyle Aubrey and Farshad Ghodsian. Table 1 (rack specs); Table 2 (tray specs); section "MEM enables extreme on-chip memory bandwidth" (500 MB, 150 TB/s, layer-wise partitioning); section "Decode phase: A repeated multi-engine loop" and Figure 6 "AFD decode explained"; section "NVIDIA Dynamo makes heterogeneous decode operational"; speculative-decoding section with Figure 8; Figure 10 and following paragraph (400 TPS/user, 35x).
Quote:       "This split, often described as decode phase disaggregation or attention–FFN disaggregation (AFD), separates attention from FFN within decode and exchanges intermediate activations for each token"
             "the compiler and runtime place the active working set, including weights, activations, and KV state, into on-chip memory"
```

Note: the MEM section says KV state can sit in LPU SRAM, while the AFD sections put attention over the KV cache on the GPU. SemiAnalysis reconciles the two: KV sits on LPX only if the whole decode runs there. Nvidia's own text does not resolve it.

### 8. Cerebras: "Cerebras is coming to AWS"

```text
URL:         https://www.cerebras.ai/blog/cerebras-is-coming-to-aws
Kind:        primary. Cerebras announcing its own deal; contains an attributed quote from an AWS executive.
Establishes: firsthand: AWS and Cerebras planned the same prefill/decode split (Trainium prefill, Cerebras WSE decode, KV cache over EFA) nine months before Trainium3SR; CS-3 systems via Bedrock.
Paraphrase:  AWS will deploy Cerebras CS-3 systems in its data centres, offered through Bedrock. In a disaggregated mode Trainium does prefill only, computes the KV cache, and sends it over Amazon's EFA interconnect to the Cerebras WSE, which does decode only. Cerebras claims "thousands of output tokens per second versus hundreds on GPUs", up to 3,000 tok/s, and "5x more high-speed token capacity in the same hardware footprint" (baseline not stated). Quote from David Brown, AWS VP of Compute & ML Services. Availability "in the coming months". Footer: speedups from third-party or internal testing and "may vary".
Locators:    13 Mar 2026; author James Wang. Body paragraphs describing "disaggregated mode"; David Brown quote; footer disclaimer.
Quote:       "In disaggregated mode, Trainium focuses exclusively on prefill work."
```

### 9. Cerebras: CS-3 system page

```text
URL:         https://www.cerebras.ai/cs3
Kind:        primary. Vendor specification of its own system.
Establishes: firsthand vendor figures for CS-3: 44 GB on-chip SRAM, 21 PB/s memory bandwidth, 900,000 cores, 214 Pb/s interconnect, 16 RU.
Paraphrase:  The CS-3 page lists "On-Chip SRAM 44GB" ("250x more on-chip memory") and "21PB/s" memory bandwidth ("2,625 more memory bandwidth"), 900,000 AI-optimized cores, 214 Petabits/s interconnect, 1.2 Tb/s system I/O, 16RU. No date beyond © 2026.
Locators:    Spec tiles on the page (rendered from the page's embedded content; WebFetch's text view omits them, raw HTML contains "44GB" and "21PB/s").
Quote:       None needed.
```

### 10. Cerebras: WSE-3 Turbo chip page

```text
URL:         https://www.cerebras.ai/chip
Kind:        primary. Vendor specification of its own chip.
Establishes: firsthand: the current-generation WSE-3 Turbo (WSE-3T) keeps 44 GB SRAM but is rated at 43.2 PB/s; CS-4 uses three WSE-3T. The figure differs from the CS-3 page, and the table must say which generation it uses.
Paraphrase:  "With 44 GB of on-chip SRAM and 43.2 petabytes per second of memory bandwidth, the WSE-3 eliminates traditional memory bottlenecks." WSE-3T: 46,225 mm², 4 trillion transistors, 250 PFLOPS, 900,000 cores. CS-4 "is powered by three WSE-3T processors". Cerebras Inference claims >4,400 tok/s/user on GPT-OSS-120B.
Locators:    Page body, "Unmatched On-Chip Memory and Bandwidth" block (text present in raw HTML only); CS-4 paragraph; Cerebras Inference paragraph.
Quote:       "With 44 GB of on-chip SRAM and 43.2 petabytes per second of memory bandwidth"
```

### 11. DistServe (OSDI 2024)

```text
URL:         https://arxiv.org/abs/2401.09670 (read v3 PDF); venue page https://www.usenix.org/conference/osdi24/presentation/zhong-yinmin
Kind:        primary. Peer-reviewed systems paper; owns its measurements and analysis. Authors: Yinmin Zhong et al. (Peking University, StepFun, UC San Diego).
Establishes: firsthand: prefill is compute-bound and decode is memory-bandwidth-bound per step; disaggregating them onto different GPUs removes interference; KV-cache transfer cost is small. Also firsthand: batched decode can be pushed to nearly compute-bound (a limit on the bandwidth framing).
Paraphrase:  Prefill of a not-brief prompt tends to be compute-bound (a 512-token prefill on a 13B model nearly saturates an A100). Decode processes one new token per step but incurs a similar I/O to prefill, so it is constrained by GPU memory bandwidth. "A single decoding job is heavily bandwidth-bound", so batching is key to utilisation. With PagedAttention and GQA the decode batch can be scaled "to nearly compute-bound", at which point decode "begins to resemble the prefill phase". KV-cache transmission accounts for under 0.1% of total latency for OPT-175B; >95% of transfers under 30 ms. Decode instances pull KV from prefill instances. For long contexts KV transfer grows linearly with prompt length while prefill compute grows quadratically. The appendix latency model treats decode attention as memory-bound.
Locators:    §2.1 "LLM Inference" (p.3: compute-bound prefill, bandwidth-constrained decode); §3.2 "Analysis for Decoding Instance", "Batching strategy" paragraph and Figure 3(b) (p.5-6: "heavily bandwidth-bound"; "nearly compute-bound"); §4.3 "Practical Problems" ("pull" KV transmission, p.8); §6.3 "Latency Breakdown" and Figure 10 (p.11: <0.1%, <30 ms); §8 "Discussion", "Long-context scenarios" (p.13); Appendix A "Latency Model for LLM Inference" (p.17).
Quote:       "the decoding phase incurs a similar level of I/O to the prefill phase, making it constrained by the GPU's memory bandwidth."
             "Since a single decoding job is heavily bandwidth-bound, batching is key to avoiding low GPU utilization"
```

### 12. Splitwise (ISCA 2024)

```text
URL:         https://arxiv.org/abs/2311.18677 (read v2 PDF); venue confirmed at https://www.microsoft.com/en-us/research/publication/splitwise-efficient-generative-llm-inference-using-phase-splitting/ ("ISCA | June 2024")
Kind:        primary. Peer-reviewed architecture paper; owns its characterisation of production Azure traces. Authors: Pratyush Patel (University of Washington), Esha Choukse, Chaojie Zhang, Aashaka Shah, Íñigo Goiri, Saeed Maleki, Ricardo Bianchini (Microsoft).
Establishes: firsthand: prompt (prefill) and token (decode) phases stress hardware differently; the token phase can run on less compute-capable hardware; splitting them onto separate machine pools with layer-wise KV-cache transfer costs ~0.8% of end-to-end latency. Firsthand nuance: under batching, the token phase is limited by memory capacity.
Paraphrase:  The token phase "tends to be more memory bandwidth and capacity bound, despite state-of-the-art batching". Most end-to-end time is spent in the token phase (Insight III). Batching the prompt phase is compute-bound, "whereas the token phase is limited by memory capacity" (Insight V). The token phase underuses the power budget (Insight VI). "Token generation can be run on less compute-capable hardware for better Perf/W and Perf/$ efficiencies" (Insight VII), e.g. A100s for tokens, H100s for prompts (Splitwise-HA). The H100 has 3.43x the compute of the A100 but only 1.6x the memory bandwidth. Layer-wise KV-cache transfer overlapped with prompt compute; serialized transfer costs up to 3% of E2E, Splitwise's 0.8%; second-token latency +16.5%.
Locators:    Abstract; §I Introduction (A100 vs H100 compute/bandwidth ratio); §III-B Insight III; §III-E "Memory utilization", Insight V; §III-G "GPU hardware variations", Insight VII; §IV-C and Fig. 11 (per-layer KV-cache transfer); §VI-A and Fig. 15 (0.8% E2E, 16.5% second token).
Quote:       "Batching during the prompt phase is compute-bound, whereas the token phase is limited by memory capacity."
```

### 13. MegaScale-Infer (SIGCOMM 2025)

```text
URL:         https://arxiv.org/abs/2504.02263 (read v4 PDF). Published at ACM SIGCOMM 2025 (Coimbra, 8-11 Sept 2025) as "MegaScale-Infer: Efficient Mixture-of-Experts Model Serving with Disaggregated Expert Parallelism", DOI 10.1145/3718958.3750506 (DOI resolver returned 403, gated; venue confirmed from the authors' camera-ready PDF at https://chaojin0310.github.io/files/papers/SIGCOMM25-MegaScale-Infer.pdf, page 1 ACM reference block).
Kind:        primary. Peer-reviewed systems paper from ByteDance Seed and Peking University; owns its design and measurements, and reports production deployment at ByteDance.
Establishes: firsthand: the research basis for attention-FFN disaggregation within decode of MoE models; the reason (MoE sparsity shrinks per-expert batch, making FFN memory-intensive; attention is memory-intensive because each request reads its own KV cache); heterogeneous hardware per module. Its hardware assignment runs opposite to the SRAM vendors' (see Contradictions).
Paraphrase:  MoE sparsity "shifts feed-forward networks (FFNs) from being compute-intensive to memory-intensive during inference". In decode, attention stays memory-intensive even with batching because each request must read its own KV cache, while FFN weight loads are shared across requests. Under MoE each expert sees only part of the batch. MegaScale-Infer separates attention and FFN onto attention nodes and expert nodes, replicates attention to raise the batch each expert sees, and shuttles micro-batches between them (ping-pong pipeline parallelism). It uses a custom M2N communication library. Heterogeneous deployment: attention nodes get GPUs with higher memory bandwidth and capacity per cost (H20), expert nodes get GPUs with more compute per cost (L40S), because in this system expert nodes "are compute-intensive". Results: up to 1.90x per-GPU decoding throughput vs vLLM/TensorRT-LLM (homogeneous), 1.86x per-cost (heterogeneous); serving cost cut 1.5-2.0x in production. Prefill is "predominantly compute-bound". Decoupling prefill and decode follows DistServe/Splitwise ([60, 82]).
Locators:    Abstract; §1 Introduction (Figure 1: GPU utilisation of attention vs FFN vs batch size); §2.1 "LLM Inference Characteristics"; §2.3 "Problems in Large-scale MoE Serving" (Mixtral 8x22B A100 example); §3 "MegaScale-Infer Overview" and Figure 3; §4.1 "Ping-Pong Pipeline Parallelism"; §4.3 "Heterogeneous Deployment" and Table 3 (H20: 96 GB, 4,096 GB/s, 148 TFLOPS; L40S: 48 GB, 864 GB/s, 362 TFLOPS); §7 evaluation (Figure 8). Section numbers from arXiv v4; the SIGCOMM version may number differently.
Quote:       "we use GPUs with higher per-cost memory bandwidth and larger per-cost memory capacity for attention nodes, as these nodes are memory-intensive, spending most of their time on memory access and requiring significant storage for the KV cache. Similarly, for expert nodes, which are compute-intensive, we use GPUs with higher cost-effectiveness in compute capability."
```

### 14. AWS: speculative decoding on Trainium2

```text
URL:         https://aws.amazon.com/blogs/machine-learning/accelerating-decode-heavy-llm-inference-with-speculative-decoding-on-aws-trainium-and-vllm/
Kind:        primary. AWS engineers measuring their own hardware; owns its benchmark. Not about Trainium3SR.
Establishes: firsthand: on Trainium, speculative decoding raises tokens per target-model forward pass and cuts inter-token latency on predictable output, with no consistent benefit on open-ended prompts. Relevant because AWS did not say whether 2,200 tok/s uses speculation.
Paraphrase:  Autoregressive decode leaves accelerators "memory-bandwidth-bound and underutilized". A draft model proposes n tokens and the target verifies them in one forward pass, cutting serial decode steps and KV-cache round trips. Qwen3-32B target with Qwen3-1.7B draft, num_speculative_tokens=7, on trn2.48xlarge: structured prompts dropped to ~15 ms/token vs ~45 ms for open-ended; open-ended prompts saw "no consistent benefit". AWS headline: "up to 3x" for decode-heavy workloads; it recommends speculation for code generation among other predictable outputs.
Locators:    15 Apr 2026, Yahav Biran and Truong Pham. Intro paragraph; "How speculative decoding works…" section; "Results" (structured vs open-ended paragraphs); "Conclusion".
Quote:       "Speculative decoding provides no consistent benefit."  (open-ended prompts, Results)
```

## Contradictions

1. **Bandwidth does not bind Trainium3SR at single-user scale. Capacity does.** This is the researcher's arithmetic on SemiAnalysis's estimates and Ergo's published architecture (Numbers below). One user's decode at 2,200 tok/s needs 64 TB/s if every active weight is MXFP4, or 132 TB/s at the released checkpoint's precision. SemiAnalysis estimates ~400 TB/s for one Trn3SR chip, so a single chip's bandwidth would cover it if the weights fit. They do not: 626 GB of weights over 4 GB chips needs about 157 chips, which is more than one 128-chip rack (SemiAnalysis: "even a 1T model needs 2 racks"). At TP-4 per pipeline stage (SemiAnalysis's description of Amazon's mapping), streaming all of one token's active weights takes 18–38 µs of the 455 µs per-token budget that 2,200 tok/s allows. The rest goes to pipeline hops (<1 µs intra-rack, 3.6–10 µs cross-rack, per SemiAnalysis), synchronisation, compute and the microbatches Amazon interleaves to serve many users. SemiAnalysis says Amazon sizes each stage's TP width to hold weights plus KV "for every in-flight user" at "the maximum batch size while meeting the interactivity target". So 2,200 tok/s is an operating point Amazon chose. It is not a bandwidth ceiling. The commission's inequality (tokens/s ≤ bandwidth / bytes per token) holds, but on these figures the slack is large. A version of the angle that survives: the per-chip bandwidth sets how many chips each token's weights must be spread over, and every extra chip adds communication per layer. An HBM chip at 4.9 TB/s needs ≥27 chips' bandwidth to stream 132 TB/s, and a Trn3SR TP-4 group has ~1.6 PB/s. No source states this framing directly. It is the researcher's inference. SemiAnalysis comes closest: more SRAM per chip "reduces the number of pipeline stages required … thereby lowering latency". Nvidia makes a related claim: performance is "governed less by peak arithmetic throughput and more by how consistently the system can keep compute fed".

2. **MegaScale-Infer reverses the vendors' hardware assignment for attention and FFN.** The commission says SRAM chips take decode "or its FFN/MoE half". MegaScale-Infer (§4.3) splits the same way but puts attention on the bandwidth- and capacity-rich hardware, because attention is the memory-intensive part (per-request KV reads that batching cannot amortise). It puts the FFN experts on compute-cheap hardware, because aggregating tokens from many attention replicas makes FFN compute-intensive. Nvidia (LPX) and Amazon (UltraEfficient mode, per SemiAnalysis) put FFN/MoE on the high-bandwidth SRAM chips and leave attention on HBM. Their stated reasons are capacity and statefulness: "GPUs handle decode work that benefits most from throughput and large memory capacity, such as full-context attention over the accumulated KV cache" (Nvidia), and the KV cache is "stateful" while FFN layers are "stateless" (SemiAnalysis). So the AFD split on SRAM systems is driven by where the KV cache fits. Attention being less bandwidth-hungry has nothing to do with it. Decode attention at long context is the more bandwidth-bound half (DistServe Appendix A; MegaScale-Infer §2.1). A piece that says FFN goes to SRAM "because it is bandwidth-bound" while attention stays on HBM would be wrong on the research literature.

3. **Large-batch decode is not purely bandwidth-bound.** DistServe §3.2: with PagedAttention and GQA the decode batch can be scaled "to nearly compute-bound". Splitwise Insight V (§III-E): under batching the token phase "is limited by memory capacity", not bandwidth. MegaScale-Infer's whole design pushes FFN to compute-bound. Nvidia keeps "batch serving" and "high concurrency" on Rubin GPUs and reserves LPX for the latency tier. The bandwidth-bound claim is a small-batch, per-user-latency claim, which is the regime 2,200 tok/s/user sits in. The piece has to state that condition.

4. **Speculative decoding can exceed the one-token-per-pass bound, and AWS has not said whether it is used.** AWS's own Trainium2 post (§Results) shows speculation cutting inter-token latency to ~15 ms from ~45 ms on structured output by verifying several tokens per forward pass. Nvidia offers LPX as a draft engine. Ergo's config.json declares no MTP or draft head, but a separate draft model would not appear there. If the 2,200 figure used speculation, tokens/s ≤ bandwidth / bytes per token per pass understates the achievable rate by the mean accepted tokens per pass. Ergo is a coding model, the workload where AWS reports speculation helps most.

5. **The ratio: "nearly 5x" against ">400".** 2,200 / 400 = 5.5. AWS calls it "nearly 5x" and the Trn3 figure "more than 400", which implies a baseline of roughly 440–460 tok/s. SemiAnalysis writes "5x the speedup". Neither AWS page gives the exact baseline.

6. **Cerebras bandwidth has two current vendor figures.** The CS-3 page gives 21 PB/s. The chip page, now describing the WSE-3 Turbo used in the CS-4, gives 43.2 PB/s for the same 44 GB. The March 2026 AWS deal names CS-3. SemiAnalysis says CS-4 "offers double the bandwidth per wafer".

7. **AWS and SemiAnalysis disagree on whether Trainium3SR is a chip or a system.** AWS uses "Trainium3SR" for the system ("a new system that pairs Trainium3 with a new SRAM-based chip") and does not name the SRAM chip separately. SemiAnalysis uses "Trn3SR" for the chip/package. The commission's "SRAM-only inference chip" follows SemiAnalysis usage. Under AWS's own naming, Trainium3SR includes the HBM Trainium3.

8. **SemiAnalysis's own caveats cut against the headline.** It expects agentic workloads to run "a fair bit lower" than 2,200, and short-turn agentic loops to stall the SRAM chips while they wait on DRAM swaps. The 981 tok/s Cerebras comparison it cites used a 10,000:500 single-turn request.

## Numbers

```text
Figure: >400 output tokens/s, Ergo on Trainium3 alone
Owner:  Amazon (Trainium3SR announcement; Ergo announcement; Bedrock model card)
Scope:  per user (output stream), Bedrock serving; context, batch, precision, chip count not stated; Dec 2026
```
```text
Figure: up to 2,200 output tokens/s, Ergo on Trainium3 + Trainium3SR ("Turbo mode")
Owner:  Amazon (Trainium3SR announcement; Ergo announcement)
Scope:  per user; "up to"; context length, batch size, single/multi-turn, precision, speculative decoding: all unstated; limited preview, Dec 2026
```
```text
Figure: "nearly 5x" (Amazon) / "5x" (SemiAnalysis) speed-up; arithmetic 2,200/400 = 5.5x
Owner:  Amazon
Scope:  Trainium3+Trainium3SR vs Trainium3 alone, same model
```
```text
Figure: Ergo 1.1T total / 55B active parameters; 256 routed experts, top-8, +1 shared; 64 layers; 1M context
Owner:  Amazon FMR (Hugging Face card and config.json); Bedrock model card
Scope:  Ergo 1.0 as released 1 Dec 2026
```
```text
Figure: Released weights: MXFP4 626 GB; MXFP8 1.17 TB; BF16 2.22 TB
Owner:  Amazon FMR (Hugging Face card)
Scope:  download size of each checkpoint
```
```text
Figure: Parameters by stored dtype: U8 (MXFP4-packed routed experts) 1,082,331,758,592; BF16 20,935,868,416; F32 2,283,306,752
Owner:  Hugging Face safetensors metadata for Amazon-FMR/Ergo
Scope:  released MXFP4 checkpoint
```
```text
Figure: Active parameters by part (researcher's derivation from config.json): routed experts 33.8B (63 layers × 8 × 67.1M); attention 9.66B (64 × 151.0M); shared experts 8.46B; dense first-block FFN 0.54B; LM head 2.15B; router 0.13B; total 54.8B
Owner:  researcher's calculation from Amazon FMR config.json; total matches Amazon's "55B active"
Scope:  per decoded token, batch 1
```
```text
Figure: Weight bytes read per decoded token (researcher's calculation; MXFP4 = 4.25 bits/value incl. 8-bit scale per 32): ~29.1 GB if all active weights MXFP4; ~39.6 GB if experts MXFP4 and the rest MXFP8; ~60.1 GB at the released checkpoint's precision (experts MXFP4, rest BF16, router F32)
Owner:  researcher's calculation from config.json and the HF dtype counts; AWS's serving precision is unpublished
Scope:  batch 1, excludes KV cache and activations
```
```text
Figure: Bandwidth needed to stream active weights at batch 1: 400 tok/s → 11.6 / 15.8 / 24.0 TB/s; 2,200 tok/s → 64.0 / 87.0 / 132.2 TB/s (for 29.1 / 39.6 / 60.1 GB per token)
Owner:  researcher's calculation (tokens/s × bytes per token)
Scope:  single user, no speculation, KV reads excluded
```
```text
Figure: KV cache per context token (researcher's calculation): 64 KiB (65,536 B) across 16 global-attention layers at BF16 (2 × 8 KV heads × 128 dims × 2 B × 16); local layers fixed at ~101 MB per sequence (48 layers × 512-token window × 4,096 B)
Owner:  researcher's calculation from config.json (global_attention_every_n_layers 4, local_attention_window 512, num_key_value_heads 8, head_dim 128); serving KV dtype unpublished (FP8 would halve it)
Scope:  per request; global KV read per decoded token = 64 KiB × context length
```
```text
Figure: Global-layer KV per request at BF16 (researcher's calculation): 8K ctx 0.54 GB; 32K 2.15 GB; 128K 8.59 GB; 1M 68.7 GB
Owner:  researcher's calculation as above
Scope:  per request; at 1M context the KV read per token exceeds the weight read
```
```text
Figure: 455 µs per token at 2,200 tok/s; 2,500 µs at 400 tok/s
Owner:  arithmetic
Scope:  per user
```
```text
Figure: Trn3SR: ~4 GB SRAM per package; ~400 TB/s SRAM bandwidth per chip; ~1 PF FP4; 4 × TSMC N5 reticle-sized dies per MCM package
Owner:  SemiAnalysis (analyst estimate; AWS published no datasheet)
Scope:  per package/chip, Dec 2026
```
```text
Figure: Trn3SR: 8 packages per sled (32 GB SRAM); up to 16 sleds per rack; 128 chips = 512 GB SRAM per rack; 2-4 TB DDR5 per sled (estimate)
Owner:  SemiAnalysis
Scope:  per sled / per rack
```
```text
Figure: ~530 GB to hold a 1T-parameter model at FP4; "even a 1T model needs 2 racks"
Owner:  SemiAnalysis
Scope:  weights only, before KV cache
```
```text
Figure: Minimum chips to hold Ergo's 626 GB of weights (researcher's calculation): Trn3SR at 4 GB ≈ 157 (≥2 racks of 128); LP30 at 0.5 GB ≈ 1,252 (≈4.9 LPX racks, illustrative only, since in AFD only FFN/MoE (~592 GB) would sit on LPX); CS-3 at 44 GB ≈ 15 wafers; Trainium3 at 144 GB ≈ 5 chips
Owner:  researcher's calculation from vendor/analyst capacities and the HF checkpoint size
Scope:  weights only; excludes KV cache, activations, replication; nobody has published Ergo on LPX or Cerebras
```
```text
Figure: Hop latency: intra-rack stage-to-stage <1 µs (PCIe via NeuronLink switch trays); inter-rack 3.6-10 µs over EFA
Owner:  SemiAnalysis
Scope:  Trn3SR pipeline
```
```text
Figure: UltraEfficient mode: ~1 in 4 layers (global attention) returns to Trainium3
Owner:  SemiAnalysis; consistent with Ergo config.json global_attention_every_n_layers = 4 (16 of 64 layers)
Scope:  Ergo on Trainium3SR
```
```text
Figure: Trainium3: 144 GB HBM3e, 4.9 TB/s, 2.52 PFLOPs FP8 per chip; UltraServer 144 chips, 20.7 TB, 706 TB/s
Owner:  AWS (What's New, 2 Dec 2025)
Scope:  per chip / per UltraServer
```
```text
Figure: Trainium3 single-chip batch-1 ceiling for Ergo (researcher's calculation): 4.9 TB/s ÷ 29.1–60.1 GB ≈ 82–168 tok/s, so the >400 tok/s figure requires spreading each token's weight reads over several chips (capacity already requires ≥5)
Owner:  researcher's calculation
Scope:  single user, no speculation
```
```text
Figure: LP30: 500 MB SRAM, 150 TB/s per chip; tray 16 chips, 8 GB, 2.4 PB/s, up to 512 GB DRAM; rack 256 chips, 128 GB, 40 PB/s, 315 PFLOPS FP8, 640 TB/s scale-up
Owner:  Nvidia (Technical Blog, 16 Mar 2026, Tables 1-2)
Scope:  per chip / tray / rack
```
```text
Figure: LPX speed claims: generation "approach[ing] 1,000 tokens per second per user"; up to 35x TPS/MW at 400 TPS/user vs GB200 NVL72 (2T MoE, 400K input)
Owner:  Nvidia
Scope:  vendor projection, Figure 10
```
```text
Figure: CS-3: 44 GB on-chip SRAM, 21 PB/s, 900,000 cores, 16 RU
Owner:  Cerebras (cerebras.ai/cs3)
Scope:  per CS-3 system (one WSE-3)
```
```text
Figure: WSE-3 Turbo: 44 GB SRAM, 43.2 PB/s; CS-4 = three WSE-3T
Owner:  Cerebras (cerebras.ai/chip)
Scope:  per wafer, current generation
```
```text
Figure: Cerebras on AWS: up to 3,000 tok/s; "5x more high-speed token capacity in the same hardware footprint" (baseline unstated)
Owner:  Cerebras (blog, 13 Mar 2026)
Scope:  vendor claim
```
```text
Figure: Cerebras CS-3 measured 981 tok/s/user on Kimi K2.6, 10,000:500 input:output, single turn; ~20 wafers
Owner:  Artificial Analysis (measurement) as reported by SemiAnalysis; not opened at source
Scope:  one request shape
```
```text
Figure: KV-cache transfer cost: <0.1% of total latency, >95% under 30 ms (DistServe, OPT-175B); 0.8% of E2E and +16.5% second-token latency (Splitwise)
Owner:  DistServe §6.3; Splitwise §VI-A
Scope:  their testbeds (A100/H100 clusters), 2024
```
```text
Figure: MegaScale-Infer: up to 1.90x per-GPU decoding throughput (homogeneous), 1.86x per-cost (heterogeneous, H20 attention + L40S experts); 1.5-2.0x production serving-cost reduction
Owner:  MegaScale-Infer (ByteDance Seed / PKU)
Scope:  vs vLLM and TensorRT-LLM, decode phase
```
```text
Figure: Speculative decoding on Trn2: ~15 ms/token structured vs ~45 ms open-ended; open-ended no consistent benefit; "up to 3x" headline
Owner:  AWS ML Blog, 15 Apr 2026
Scope:  Qwen3-32B + Qwen3-1.7B draft, k=7, trn2.48xlarge
```

## Limits

- AWS published no Trainium3SR SRAM capacity, bandwidth, compute, process or rack figure. Every such number is a SemiAnalysis estimate.
- AWS gave no context length, batch size, turn structure or concurrency for 2,200 tok/s or for >400 tok/s.
- AWS has not said what precision Ergo is served at on Trainium3 or Trainium3SR. The 29–60 GB/token range brackets the plausible choices. The released checkpoint (experts MXFP4, rest BF16) sits at the top.
- AWS has not said whether speculative decoding or multi-token prediction contributes to 2,200 tok/s. config.json declares no MTP head, which rules out only built-in MTP.
- No source gives the chip count behind either Ergo figure, so per-chip utilisation cannot be computed. Only lower bounds from capacity can be.
- Which mode (whole-decode vs AFD) produced 2,200 tok/s is unstated. The mode names exist only in SemiAnalysis.
- The KV-cache dtype in serving is unpublished. The KV figures assume BF16.
- No source has run Ergo on LPX or Cerebras, so any cross-vendor row in the comparison table can compare hardware specs and vendor-claimed speeds on different models, not the same workload.
- The Nvidia post does not settle where the KV cache lives when LPX runs the whole decode. Only SemiAnalysis says DRAM behind the tray FPGA holds it.
- The Cerebras 981 tok/s Kimi K2.6 measurement was not opened at Artificial Analysis. It is recorded only as SemiAnalysis reports it.
- The statement that per-chip bandwidth matters mainly through how many chips a token must be spread over is the researcher's inference from the arithmetic. No source states it in those words.

## Source assets

```text
Asset: Nvidia Figure 6 "AFD decode explained" (Technical Blog, section "Decode phase: A repeated multi-engine loop")
Shows: the per-token loop: attention on Rubin GPU over the KV cache, activations to LPX for FFN/MoE, outputs back
Crop:  keep the full loop with both engine labels and the activation arrows; omit marketing headers
```
```text
Asset: Nvidia Table 2 (LPX compute tray specifications) and Table 1 (rack specs)
Shows: per-tray and per-rack SRAM, bandwidth, DRAM, compute
Crop:  keep units and the "LP30 chips 16" row
```
```text
Asset: Nvidia Figure 7 "Dynamo orchestrates heterogeneous compute"
Shows: prefill to GPU workers, then AFD loop routing
Crop:  keep prefill/decode labels
```
```text
Asset: SemiAnalysis decode-pipeline figures marked "Source: Amazon" in "Trn3SR's Decode Pipeline" (Amazon's example mapping: stages of 4 chips with tensor parallelism, two stages per sled, rack 0 → rack 1 and back)
Shows: how a model is laid across Trn3SR chips and racks; the only public picture of the mapping
Crop:  keep stage numbering and rack boundary; caption must say the mapping is Amazon's example via SemiAnalysis and covers 16 layers, not Ergo's 64; subscriber newsletter, so capture rights need checking
```
```text
Asset: DistServe Figure 3 (throughput vs batch size, prefill (a) and decoding (b)), §3.1-3.2
Shows: prefill throughput flattens once compute-bound; decode throughput keeps rising with batch, the bandwidth-bound regime made visible
Crop:  keep both panels and axis labels
```
```text
Asset: MegaScale-Infer Figure 1 (GPU utilisation of attention and FFN vs batch size: dense, MoE, MegaScale-Infer), §1
Shows: why MoE sparsity drags FFN utilisation down and how AFD restores it
Crop:  keep all three panels; the panels carry the contrast with the SRAM vendors' assignment
```
```text
Asset: Splitwise Fig. 11 (serialized vs per-layer KV-cache transfer), §IV-C
Shows: KV handoff overlapped with prefill, layer by layer
Crop:  keep both (a) and (b)
```
```text
Asset: AWS Trainium3SR announcement
Shows: None found (photography and product imagery only; no architecture diagram)
Crop:  n/a
```
```text
Asset: Cerebras blog / CS-3 page / chip page
Shows: None found that shows the prefill/decode split; spec tiles only
Crop:  n/a
```
```text
Asset: Ergo config.json (Hugging Face)
Shows: the exact hyperparameters the arithmetic uses; a short excerpt as a code listing is better evidence than a screenshot
Crop:  keep num_hidden_layers, hidden_size, num_key_value_heads, head_dim, global_attention_every_n_layers, local_attention_window, num_experts, num_experts_per_tok, moe_intermediate_size, quantization_config
```

## Discarded

```text
https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates: roundup; repeats the Trainium3SR and Ergo pages and adds no figure or mechanism (it says Ergo is served on Trainium3, which the Ergo page states firsthand)
https://developer.nvidia.com/blog/?p=114202: same document as the canonical Nvidia URL recorded above; kept only as the resolved route
https://aws.amazon.com/blogs/machine-learning/... (WebFetch view): fetch returned navigation only; reread via raw HTML and recorded as source 14
https://doi.org/10.1145/3718958.3750506: returned 403 (gated); venue confirmed from the authors' camera-ready PDF instead
```
