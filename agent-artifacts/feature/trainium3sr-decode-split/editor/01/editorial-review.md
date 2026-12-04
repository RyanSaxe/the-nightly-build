# Editorial review: feature/trainium3sr-decode-split (editor/01)

## Correct

Thesis, from the draft alone: on SemiAnalysis's estimates, one Trn3SR chip has about three times the bandwidth one Ergo user needs at 2,200 tok/s, so Trainium3SR's chip count is set by SRAM capacity (about 157 chips, two racks), not by bandwidth. Claims under it:

1. Ergo reads 29.1–60.1 GB of weights per token, depending on serving precision. Held. I rebuilt the active count from config.json (re-fetched) and the safetensors dtype counts (re-fetched from the Hugging Face API): routed experts 63 × 8 × 67.1M = 33.8B, attention 64 × 151.0M = 9.66B, shared 8.46B, dense block 0.54B, LM head 2.15B, router 0.13B, total 54.8B. At 4.25 bits for MXFP4 and 8.25 for MXFP8 the three rows come to 29.1, 39.6 and 60.1 GB. The dtype counts at those widths rebuild the 626 GB checkpoint. KV at 65,536 B per context token gives 8.59 GB at 128K and 68.7 GB at 1M.
2. One user at 2,200 tok/s needs 64–132 TB/s, 16/22/33% of an estimated 400 TB/s chip. Held: 2,200 × 29.1, 39.6 and 60.1 GB is 64.0, 87.1 and 132.2 TB/s. The shares round correctly. On a Trainium3 at 4.9 TB/s the batch-1 ceilings are 168, 124 and 82 tok/s.
3. Capacity sets the count: 626 ÷ 4 = 156.5, so 157 chips, more than a 128-chip rack. Also 626 ÷ 0.5 = 1,252, 626 ÷ 44 = 15 and 626 ÷ 144 = 5. 132.2 ÷ 4.9 = 27. Held.
4. Weight reads take under a tenth of each token's time. Four chips at 400 TB/s give 1.6 PB/s, so 29.1–60.1 GB takes 18–38 µs of the 455 µs per token, which is 8% at most. 157 ÷ 4 = 39.25, so 40 stages at four chips each. Held, conditional on the four-chip width, and the prose states that condition.

Breaks and fixes:

- The dek said one user "needs at most a third of a chip's bandwidth". That holds only with the KV cache excluded. At 1M context, global-layer KV adds 68.7 GB per token. I narrowed the dek to streaming Ergo's weights, which is what the table computes.
- SemiAnalysis (re-fetched) says Amazon "picks the smallest TP width that fits the maximum batch size while meeting the interactivity target." The draft had Amazon "sizes stages for" that target. That dropped the point that stage width is chosen per batch, which the four-chip assumption depends on. I restored it as "picks the smallest stage width that fits".
- The Nvidia fragment, checked against the post: the decode sentence reads "GPUs handle decode work that benefits most from throughput and large memory capacity". The draft quoted only "large memory capacity". I quoted "throughput and large memory capacity" so the quote does not drop half of Nvidia's reason.
- The draft called MegaScale-Infer "the SIGCOMM 2025 design behind this split". Nothing in the record says Nvidia or AWS built from it. I changed it to "a SIGCOMM 2025 system that splits decode the same way". The attention/FFN description otherwise matches the commission's decision. Attention stays on HBM for capacity, MegaScale-Infer gives attention the high-bandwidth, high-capacity hardware, and nothing says FFN goes to SRAM because it is the bandwidth-bound half.
- Attribution: every Trn3SR figure in the body, both tables, the figure and the dek is labelled as SemiAnalysis's. The headline carries no figure. Its claim rests on the 4 GB estimate, and the dek attributes that estimate directly beneath it. The unstated AWS conditions (context, batch, precision, chip count, speculation) now appear once, in the orientation. I removed a second "AWS has not said what precision it serves at" from the bytes section.
- Links: all 13 printed hrefs and the Hugging Face API `data-nb-url` return 200 on the cited document. `data-nb-kind`: SemiAnalysis is the only secondary. The Hugging Face card is from Amazon FMR's own org, so primary is right. No website is counted as an independent author.
- Citation order: after I moved the Cerebras sentence ahead of the figure, Cerebras was cited before Nvidia, so I swapped sources 7 and 8.

## Reads well

Cut or rewritten:

- The orientation heading was "AWS's claim for Ergo". That is a topic label, and it was the only heading that did not state a step of the argument. It is now "AWS says data movement limits decode". With that change, the four headings alone set up AWS's claim, the split, the per-token bytes and the capacity result, in that order.
- "every figure here for the chip": "here" narrated the article. I rewrote it as "every figure for it".
- "The SRAM designs leave it on HBM for room" was cryptic as a closing sentence, so I made the cause explicit: "because the cache needs room".
- "at BF16 and 128K context and 68.7 GB at 1M" chained two "and"s. I moved BF16 to the front.
- "tops out at 82–168 tokens per second alone": "alone" repeated "A Trainium3". It now reads "One Trainium3".
- The Cerebras sentence was a one-line paragraph stranded after the figure. I moved it into the paragraph on the split, where it belongs.

The draft had no stock phrasing, puffery, or anything lifted from the voice guide's exemplars. "The chip has the bandwidth. It lacks the room" is a contrast, but the misconception it answers is AWS's own sentence, quoted one paragraph earlier, so it stays. Pattern check against the recent record: the headline has a subject and a fresh verb with no number, unlike the Gaia and Epoch headlines. The dek opens on an attribution, not a named actor with a clause chain. Only one heading is a declarative with a number.

The piece runs flatter than the voice guide's register, with little first-person plural arithmetic. The word band leaves no room to add it, and the arithmetic is on the page with visible operands, which is what the guide asks for.

## The experience

At 390 and 1280 px, in light and dark, with Playwright against `nb preview`: no console errors and no page-level horizontal scroll. The two SVG panels stack on a phone, with labels clear of arrows and boxes. Both tables scroll sideways inside their wrappers on a phone and fit at desktop width. Screenshots are in the scratchpad `feature-editor/` folder.

The old ending listed weight-read time, then a separate stage count. The section now gives the stage count first, so the last sentence can spend the remaining 90% of the 455 µs on things the piece has already shown: at least 40 hops, some over EFA, plus compute, synchronization and the batch each stage is sized for. The piece now ends on its own conclusion.

What the piece adds beyond its sources: it works out from Ergo's config that one user's weight reads use at most a third of an estimated Trn3SR's bandwidth, and that the chip count and two-rack span come from SRAM capacity. It also shows weight reads take under a tenth of each token's time. No source states either. This matches the handoff's original-work sentence.

## Edits

- Dek (visible and nb-meta): narrowed "needs at most a third of a chip's bandwidth" to streaming Ergo's weights.
- Orientation h2: "AWS's claim for Ergo" became "AWS says data movement limits decode".
- Orientation para 3: rewrote the Trn3SR attribution sentence to drop "here".
- Moved the Cerebras sentence from a standalone paragraph after Fig. 1 into the first paragraph of "Prefill on HBM, decode on SRAM".
- Nvidia quote widened to "throughput and large memory capacity".
- "the SIGCOMM 2025 design behind this split" became "a SIGCOMM 2025 system that splits decode the same way".
- "leave it on HBM for room" became "leave it on HBM because the cache needs room".
- Bytes section: cut the duplicate "AWS has not said what precision it serves at."
- KV sentence: reordered to lead with "At BF16".
- "A Trainium3 ... alone" became "One Trainium3 ...".
- Capacity section: moved "at least 40 stages over two racks" up beside the four-chip width.
- SemiAnalysis batch-sizing quote: "sizes stages for" became "picks the smallest stage width that fits".
- Closing sentence rewritten to spend the remaining time on at least 40 hops, some over EFA, plus compute, synchronization and the batch each stage is sized for.
- Renumbered sources 7 (now Cerebras) and 8 (now Nvidia) to match first citation.
- Re-ran `nb stamp`: 1,195 words, 13 sources.

## Decision

approve. Every figure recomputes from the record, every Trn3SR number is attributed to SemiAnalysis, and the proof returns BLOCK 0, WARN 0, PUBLISHABLE.
