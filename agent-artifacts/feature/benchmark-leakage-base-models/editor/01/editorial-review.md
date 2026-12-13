# Editorial review: feature/benchmark-leakage-base-models (editor/01)

## Correct

Thesis, from the draft alone: in GAIR's continuation-probe audit of four base models, the verbatim reproductions sit in one model and a handful of benchmarks, and zeroing them takes ERNIE-5.5-Flash-Base from first to last while the other three barely move.

Claims under it, and how each held:

1. Five of 80 model–benchmark cells exceed 20%, four of them ERNIE's. Held against Table 4 (ERNIE 96.3, 85.4, 80.1, 34.6; MiMo 73.8; next highest is 14.4 on WinoGrande).
2. The L3 match is strict but unaudited: no false-positive rate, no clean control, raw outputs unreleased, WinoGrande and DROP matches discounted by the authors, and a web baseline for HumanEval only from older corpora. Held. I reread the arXiv PDF at §3, §3.1, §3.2 and Appendix A, and every quotation matches the text.
3. Anti-Hack takes 16.6 points off ERNIE's average, 14.1 of them from four benchmarks, and leaving WinoGrande and DROP unzeroed shrinks DeepSeek's and Hy3's drops to 0.9 and 0.8 without changing the order. I recomputed every figure from Table 9 over the 20-entry mean: 281.08 / 20 = 14.05; unzeroed drops 0.885, 0.760, 4.339, 15.921; WinoGrande is 0.35 of DeepSeek's drop and 0.37 of Hy3's ("about a third"). All held.

The headline's denominator: ERNIE holds 61% of all matched items (Table 4 shares × Table 10 counts), 67% of summed shares, 68% of the points the four models lose under Anti-Hack, and 4 of the 5 cells over 20%. Leaving out WinoGrande and DROP raises the item share to 76%. "Most" is true by every one of these measures. The draft's first sentence said ERNIE "accounts for almost all" of what the audit found, and that is not true on any of them. It now says "most of the matches it found".

Breaks and fixes:

- The draft's last sentence said ERNIE's first place "depends on four scores that mostly measure what the probe saw it reproduce". GPQA-Main is 34.6% reproduced, so "mostly" fails for one of the four, and the rank does not depend on GPQA anyway. Zeroing only HumanEval, OpenBookQA and GSM8K puts ERNIE at 72.43, below every other model's original average (lowest 77.95). I rewrote the sentence to name those three test sets, each reproduced at 80% or more, and added a computed-figure note to the citation.
- "It sets a floor" followed straight away by "a leak the probe missed keeps it" contradicted itself, because an undetected leak lifts the score. It now reads "a floor only for what the probe detects", which is what the HumanEval+ paragraph relies on later.
- "Web-scale pretraining alone would explain some of that" stated a guess as fact. The record supports "could". The Riddell figures were merged into a 12.2–18.9% range across two corpora. They are now given per corpus, as the source gives them.
- The paper's quote "suggesting that it was trained on the test set directly" left "it" with no antecedent on the page. In the paper, "it" means a generic base model. The sentence now reads "continuations like ERNIE's suggest the model 'was trained on the test set directly'", and that quoted fragment is verbatim from §3, p.4.
- "The other three cards carry no contamination statement" was wrong for DeepSeek, which has no model card (the README returns 404, per the record). It now says "Hugging Face pages".
- "HumanEval+ checks against its own reference implementation" made the benchmark the actor. The matcher does the comparing (Appendix F.1). The sentence now says so and keeps the cause marked as the likely one, since the paper does not explain the gap.
- "Against a reported 98.78" could be read as a vendor-reported figure. It is the paper's standard-run score, and the sentence now says so.
- The probe diagram's pill read "L3 match: item leaked". It now reads "counted as leaked", the paper's own wording for its rule.

Vendor statements: every one is attributed to a document, and none claims intent. The ERNIE 5.0 quote is tied to its generation. The absence of a vendor response is stated once.

Inline SVG grid against Table 4: I checked all 80 cells. They match, and so do the grouping counts (eight benchmarks at 5% or more somewhere, ten under 5% everywhere, two discounted).

Links: all ten `href`s land on their source. The GitHub repository returns 403 to curl through this proxy but loads in a browser fetch as GAIR-NLP/Benchleaking with Benchleaking.pdf listed, and the proof's link check passes. Every `data-nb-kind="primary"` is correct: each source owns what it is cited for. Sources 1 and 3 share authors, and the piece does not present them as independent.

## Reads well

What went:

- "After case-folding and collapsing whitespace" in the L3 paragraph went because Fig. 1 already says it, and the word ceiling needed the space.
- "Baidu's card calls the checkpoint the end of pre-training" went because no later sentence uses the point, and the clause was garbled.
- "The authors call it 'a conservative measure'" went because the floor sentence carries the qualification with its limit stated, and the authors' adjective added nothing a reader could check. This was a cut for length as well.
- The two-sentence Oren aside became one clause. It stays because it is the prior audit with the opposite finding.

Nothing in the draft came from the briefing files or the voice guide's quoted passages. I read the commission's angle and boundaries clause by clause against the opener and dek and found no lifted sentences. The draft does not borrow the Miller or Fourrier phrasing.

The opener does not lead with a named document and a figure. The dek is a single sentence with one detail and no peer-review caveat, and it does not stack figures. No heading opens with a count or a model name, and no section repeats the "remove X and the effect remains" shape. One robustness sentence about the unzeroed averages survives inside section four, as a finding, not as a section.

The orientation heading, "Leakage concentrated in a few cells", said the same thing as the third section's "Where the reproductions cluster". It now names the conclusion the piece builds to: "A first place that depends on reproduced items".

Lifted: the final sentence now states the piece's own computed conclusion where it had restated the grid loosely. I added "The team's paper" in the second paragraph so the paper is introduced before it is referred to.

## The experience

I looked at all three figures at 390 px and 1280 px, light and dark, in the `nb preview` build. There is no horizontal scroll, labels do not collide, and arrows reach their boxes. The widened pill fits its new label. Fig. 3 renders as a white PNG panel in dark mode. It is legible and is how `nb chart` output renders, so I did not change it.

Each section is built around one visual and its prose says how to read it. The piece runs on its strongest material: the drawn probe, the redrawn grid with the authors' discounted matches set apart, and the before/after averages with a series the paper does not report.

What it gives beyond the sources: it shows that the paper's ranking reversal comes from three reproduced test sets in one model, that a third of the small models' losses is a benchmark the authors themselves discount, and where the probe cannot see (HumanEval+, any web baseline). The writer's original-work sentence names the same grid and recomputation, and the revised close states the conclusion that work supports. The headline, reread last as the largest claim, holds on every denominator above.

## Edits

- Orientation heading: "Leakage concentrated in a few cells" → "A first place that depends on reproduced items".
- Opener: "accounts for almost all of what it found" → "accounts for most of the matches it found".
- Para 2: "The paper also rescores" → "The team's paper also rescores".
- Fig. 1 pill: "L3 match: item leaked" → "L3 match: counted as leaked"; pill rect widened from 180 to 220 units and recentred.
- L3 paragraph: cut "after case-folding and collapsing whitespace".
- Oren: two sentences merged into one clause, same quote and locator.
- Web baseline: "would explain" → "could explain"; "12.2–18.9% … in the Pile and the Stack" → "12.2% … in the Pile, 18.9% in the Stack".
- Vendor paragraph: quote recast as "continuations like ERNIE's suggest the model 'was trained on the test set directly'"; cut the end-of-pre-training clause; "other three cards" → "other three vendors' Hugging Face pages".
- Anti-Hack paragraph: cut the "conservative measure" sentence; "It sets a floor." → "It is a floor only for what the probe detects."
- HumanEval+ paragraph: the cause sentence now has the matcher as subject and notes that the two reference implementations can differ.
- MiMo sentence: "against a reported 98.78" → "against 98.78 in the standard run".
- Last sentence rewritten to name HumanEval, OpenBookQA and GSM8K, with a Table 4 / Table 9 citation and a `data-nb-note` giving the 12.74-point and 72.43 computation.
- Ran `nb stamp`: 1,199 words (ceiling 1,200), 5 minutes, 10 sources.

## Decision

approve. The argument holds on the record, every figure recomputes, and the remaining faults were fixable in place.
