# Commission: feature/trainium3sr-decode-split

Run: scheduled edition 2026-12-04 (UTC). `nb duty`: series feature, open mode, no commissions. Template: article. Strict: 600-1200 words, 2-4 flex sections, at least 5 sources.

## Topic

On 1 December 2026 at re:Invent, AWS announced Trainium3SR, an SRAM-only inference chip that runs the decode phase of LLM inference while HBM-based Trainium3 runs prefill, and claimed its Ergo model goes from about 400 to 2,200 output tokens per second. Nvidia (Groq-derived LP30/LPX, with attention-FFN disaggregation) and Cerebras have already built for the same split.

## The finding the piece must establish (or the researcher must break)

Decode generates one token per pass and has to read every active weight and the KV cache for each one, so at small batch its speed is set by memory bandwidth, not FLOPs. A chip that holds the weights in SRAM trades capacity for bandwidth, which is why the three vendors split the work where they do: prefill (compute-bound) on HBM chips, decode (or its FFN/MoE half) on SRAM chips, with the KV cache handed between them. The piece's original work: do the bytes-per-token arithmetic for a stated model size and set it against each design's published bandwidth and SRAM capacity, to show what the 2,200 tok/s claim requires and where the capacity limit forces a rack of chips or a split of layers.

## Visuals (each section built around one)

- Mechanism diagram (inline SVG): one request's path, prefill on Trainium3 → KV cache handoff → decode on Trainium3SR; and the attention/FFN variant.
- The bytes-per-token arithmetic as an annotated equation or small table: tokens/s ≤ bandwidth / bytes read per token.
- Comparison table: Trn3SR vs Nvidia LP30/LPX vs Cerebras CS-3 on SRAM per chip/rack, bandwidth, and which part of decode each runs, every cell sourced and vendor/analyst attribution explicit.

## Boundaries and sourcing

- All performance numbers are vendor or analyst claims; attribute each. AWS published no Trn3SR datasheet; SRAM and bandwidth figures for it come from SemiAnalysis, which is an analyst estimate: label it so or leave it out.
- AWS gave no context length or batch size for 2,200 tok/s; say so plainly where the arithmetic depends on it.
- Ground the prefill/decode split in its research literature (DistServe, OSDI 2024; Splitwise, ISCA 2024) and the attention/FFN split (MegaScale-Infer, 2025) with locators.
- Do not compare against Epoch's GB300 index (feature 2026-11-21) beyond a link if needed. Do not stray into AWS business strategy.
- Edition neighbours: daily brief (general news; told not to cover this), RL lesson on reporting results across seeds. No overlap.

## Recent patterns to avoid

- Recent feature headlines put an organisation as subject plus a precise number ("Epoch averages GB300 leads of 8× to 217× over the H100 into 25×", "Gaia DR4 publishes…"); the device is fine but don't stack two figures in the headline.
- Recent deks open with a named actor and a clause chain; keep this one to one lean sentence.
- Section headings in recent features are short declaratives with a number; vary at least one.

## Production record

Policy: balanced; writer effort high (series override), researcher high, writing coach low, editor high and required (inherit). Actual: subagents of this session on the session's model with those efforts.

## Decisions after research (orchestrator, after researcher/01)

The evidence refutes the commission's framing that bandwidth explains the 2,200 tok/s claim. The finding is re-set:

- New finding to establish: for one user at 2,200 tok/s, reading Ergo's 55B active parameters per token needs roughly 64-132 TB/s (by serving precision), well under one Trn3SR's estimated ~400 TB/s. The binding constraint is capacity: at ~4 GB SRAM per chip, Ergo's ~626 GB of weights need about 157 chips, two 128-chip racks. Per-chip bandwidth sets how many chips each token's weights are spread over, and each extra chip adds per-layer communication; this last step is the article's own inference and must be written as reasoning, not attributed.
- The original work: the bytes-per-token and chips-to-hold-the-weights arithmetic from Ergo's published config set against each design's SRAM and bandwidth.
- Attention/FFN split: describe it correctly. MegaScale-Infer (SIGCOMM 2025) puts attention on high-bandwidth, high-capacity memory because each request reads its own KV cache, and FFN experts on cheaper compute; Nvidia LPX and AWS's UltraEfficient mode put FFN on SRAM and leave attention, with its KV cache, on HBM because the cache must live somewhere large. Never say FFN goes to SRAM because it is the bandwidth-bound half.
- Contradictions to carry: batched decode moves toward compute- or capacity-bound (DistServe §3.2, Splitwise Insight V); speculative decoding (AWS has not said if used); 2,200/400 = 5.5x vs AWS's "nearly 5x"; Cerebras's two bandwidth figures.
- Every Trn3SR figure is a SemiAnalysis estimate, labelled so. AWS's unstated operating conditions (context, batch, precision, speculative decoding, chip count, mode) are said once, plainly.
- Visuals stay as commissioned, plus the arithmetic table now carries the capacity column; the comparison table carries chips needed to hold Ergo's weights where computable.
