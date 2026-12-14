# Evidence record: feature/rng-seeded-paper-data (researcher 02)

This round adds to `researcher/01/evidence.md` and corrects part of it. Everything in the 01
record stands except where this file says otherwise. The Neuroskeptic post (source 4 in the
draft) has four comments, fetched on 14 Dec 2026 from Substack's comment API and checked against
each comment's permalink (HTTP 200). Two of them are by Derik Kauffman, and two are by Dan Elton,
one of them a follow-up to his own comment. Both describe the false-positive controls for their
scans. Kauffman says Blacklight estimates the chance of an accidental match analytically, tunes its
checks so that it is "negligible even across millions of papers", and runs other seeds as a null
control. Elton gives a 36-bit match threshold and run-wide false-positive odds, and quotes a decoy
run on real Europe PMC data against unused seeds that gave 0 hits at that threshold. Neuroskeptic
has not replied. The evidence is thin in four ways. Both accounts are comments, not documentation.
Kauffman gives no method and no numbers beyond a hedged "might be 1 in 10^20". Elton's figures are,
by his own account, partly Claude's explanation of code he says he does not fully understand.
Neither comment gives a per-paper false-positive rate for the 500 or the 380 papers. Elton's decoy
run is an empirical null test of the kind Neuroskeptic called for, though on real data rather than
dummy papers. That weakens the post's "wasn't done by either Derik or Dan as far as I can see" for
Elton. It does not answer the per-paper question.

**Name correction to the brief.** The brief names "Jesse Kauffman". The commenter, the post's own
text, Elton's blog post and the 01 record all give **Derik Kauffman**. No Jesse Kauffman appears on
the page.

## Sources (additions)

```text
URL:         https://neuroskepticbsky.substack.com/p/false-positives-in-science-forensics/comment/411827631
Kind:        primary for Blacklight's description of its own false-positive control. Kauffman writes
             in the first person plural for the scan he runs ("We do estimate…", "our checks"). The
             post itself attributes the Blacklight.science post to "Derik Kauffman", and Elton's blog
             calls him Blacklight's founder. The comment states no title.
Establishes: firsthand that Kauffman says Blacklight (a) estimates the probability of a chance RNG
             match, (b) tunes its checks so that the probability is negligible across millions of
             papers, (c) puts it at perhaps 1 in 10^20 or less for one paper, and (d) checks how well
             other seeds predict the data as a null control. It also names the false-positive classes
             Blacklight meets. It does not establish the method, the threshold, or that the 1 in 10^20
             figure applies to every one of the 500.
Paraphrase:  Author "Derik Kauffman" (Substack handle derikkauffman; his own Substack is
             derikkauffman.substack.com). Posted 2026-12-13 19:23:17 UTC; not edited; top-level
             comment on the post, not a reply to another comment. Blacklight estimates the
             likelihood of a chance match and sets its checks so that it is negligible even across
             millions of papers, possibly 1 in 10^20 or less for one paper. As a null control it
             tests how well other random seeds predict the same data. The false positives it meets
             are mostly imputed data (standard in omics, not always declared) and legitimate
             simulations.
Locators:    comment id 411827631, permalink above; second comment from the top in oldest-first order
Quote:       "We do estimate the likelihood of an RNG match happening by chance, and tune our checks so
             that the probability of this happening is negligible even across millions of papers. For a
             single paper this might be 1 in 10^20 or even less. We also check how well other random
             seeds would predict the data in question as a null control."
Quote:       "The classes of false positives that we run into are things like imputed data (standard in
             omics and not always declared) and legitimate simulations."
```

```text
URL:         https://neuroskepticbsky.substack.com/p/false-positives-in-science-forensics/comment/411849759
Kind:        primary for Elton's description of his own scan's threshold and controls (he authored
             the scan). Two caveats that he states himself: the formula and the decoy-run figures are
             quoted from Claude ("Claude Fable") explaining his code, and he calls 1 in 115 an
             oversight.
Establishes: firsthand the 36-bit threshold, the run-wide false-positive odds per data type, the
             matching formula, and the decoy-run result, all as Elton reports them. He also says that
             none of it is documented yet. It does not establish a per-paper rate for his 380 or 419.
Paraphrase:  Author "Dan Elton" (Substack handle moreisdifferent; publications moreisdifferent.blog and
             metascienceobservatory). Posted 2026-12-13 19:52:04 UTC, edited 20:04:15 UTC; top-level
             comment on the post (opens "Yeah absolutely."). The hit threshold was set to keep false
             positives low across the whole run. For the Europe PMC XML tables, the chance of at least
             one false positive over the run was about 1 in 2,000; for PDF vector graphics about
             1 in 770; for supplementary files 1 in 150. Combined, 1 in 115 for at least one false
             positive, 1 in 27,000 for two and 1 in 9.5 million for three (Poisson). He says Claude
             computed this and he checked it. An AI screener also removes loose matches (24 so far).
             Match strength is bits = −log2(p), and a hit needs at least 36 bits. Values match a stream
             after a fit value = a + b × draw. Per value p = 2·tol / (sd·√(2π)), multiplied over n − 2
             values (two go to fitting a and b), then multiplied by about 500 million places searched.
             tol = 1.5 × printing precision (0.05 for one decimal, 0.005 for two), or 0.0001 × the
             value range if larger. sd is the standard deviation of the matched values. He is "still
             trying to understand" the 1.5. A decoy run tested 433,914 real Europe PMC sequences against
             26,496 streams from seeds nobody uses. It gave 1 hit at a loose 10-bit margin, where the
             bound allows 424, and 0 at 36 bits. He agrees this should be documented on his website. He
             prefers a larger decoy run on real data to Neuroskeptic's synthetic dummy papers.
Locators:    comment id 411849759, permalink above; third comment from the top; threshold paragraph
             beginning "The code quantifies the strength of a match in bits"; decoy run quoted in the
             paragraph after "But there's one other thing, from Fable"
Quote:       "The threshold was set so over the scan of the tables in Europe PMC (in the XML), so the
             chance of at least one false positive across the entire run was about 1 in 2,000."
Quote:       "For PDFs, the chance of one false positive over the run has been estimated to be 1 in 770,
             for supplementary files it was 1 in 150. What I am told by Claude (the calculation looks
             correct) is the chance of one false positive across the entire run is 1 in 115, the chance
             of 2 is 1 in 27,000, the chance of 3 is 1 in 9.5 million according to the Poisson equation.
             (Note: 1 in 115 is way higher than I wanted, this was admittedly an oversight on my end.)"
Quote:       "The code quantifies the strength of a match in bits = -log_2(p), where p is the probability
             of a chance match for that sequence of numbers. A match needs 36 bits or greater. That is
             the threshold."
Quote:       "A decoy run was done: 433,914 eligible sequences of real Europe PMC data against 26,496
             streams from seeds nobody uses. At a deliberately loose 10-bit margin it gave 1 hit where
             the bound allows 424, and 0 at the real 36-bit margin."
Quote:       "I agree this should be well documented and on my website."
Quote:       "I think the \"decoy run\" method is better than the one you propose, because you're working
             with real data. Synthetic random data has a lot of nice properties that real data doesn't have."
```

```text
URL:         https://neuroskepticbsky.substack.com/p/false-positives-in-science-forensics/comment/411877098
Kind:        primary for Elton's own caveats about his method (follow-up to his comment above)
Establishes: that Elton calls his chance-match equation an approximation, gives his search space,
             and says he does not understand the fingerprint search his AI tooling built
Paraphrase:  Dan Elton, posted 2026-12-13 20:28:56 UTC, edited 2026-12-14 01:18:41 UTC; reply to his
             own comment 411849759. sd is taken from the matched values, which can be as few as eight
             numbers, so it is noisy, and the equation is an approximation. The search covers 32,038 RNG
             sequences of 16,000 numbers each, using custom fingerprints his AI developed ("To be honest
             I don't understand how it works"). He has spent three days "vibecoding" it; Kauffman has
             spent much longer on Blacklight's code.
Locators:    comment id 411877098, permalink above; nested under 411849759
Quote:       "This is a bit noisy, because the sequence of values can be as few as only eight numbers.
             This, and other factors, mean the equation is an approximation."
Quote:       "Keep in mind I have only spent three days vibecoding this. Derik at Blacklight has spent much
             more time developing his code, talking to Claude to understand a lot of the mathematical details."
```

Source 4 itself (the post, recorded in 01) is unchanged: published 2026-12-13 14:05:44 UTC and last
updated 14:06:04 UTC, so it was not edited after the comments. Its exact claim, for the writer to
set beside the replies:

```text
Quote:       "This approach (empirically estimating the null distribution) is well known in statistics,
             and it could and should have been done here, but wasn't done by either Derik or Dan as far
             as I can see." (section after the Per-Paper FPR definitions)
Quote:       "They should do it immediately." (last line of the main text)
```

**Neuroskeptic's replies: none.** The page has four comments (the API's `comment_count` is 4, and
none is hidden by automod). None is by the post's author (byline Neuroskeptic, Substack user
537417379), and none carries `is_author: true`. The other comment, by Jonathan Zhang (411775971,
2026-12-13 18:17 UTC), suggests using pre-1984 papers as innocent data. It does not bear on either
scan's controls.

## Corrections to the 01 record

- **01 opening and Limits, "no published per-paper false-positive estimate exists for either scan"
  and "No false-positive rate has been published for either scan".** Narrow both. Both scan authors
  described their controls in public comments on 13 Dec 2026. Kauffman gives an analytical
  per-paper chance-match estimate ("might be 1 in 10^20 or even less") and a seed null control.
  Elton gives run-wide false-positive odds (1 in 115 for at least one) and a decoy run with 0 hits
  at threshold. What still holds: neither has documented the method on its own site (Elton says it
  "should be well documented"), and neither gives a per-paper false-positive rate or expected count
  for its list.
- **01 Contradictions, "Neuroskeptic argues that neither scan has estimated a per-paper
  false-positive rate".** This stands as Neuroskeptic's claim, but both scan authors now dispute it
  under the post. Attribute it, and report the replies beside it.
- **Name.** Derik Kauffman, not Jesse (see above). The 01 record already has it right.

## Contradictions (additions)

- **Neuroskeptic vs Elton on whether an empirical null was run.** Neuroskeptic says the empirical
  estimate "wasn't done by either Derik or Dan as far as I can see". Elton's comment describes a
  decoy run against seeds nobody uses, which is an empirical null estimate. It differs from
  Neuroskeptic's proposal in using real data rather than dummy papers, and Elton argues that real
  data is better. It also covered 433,914 sequences, not "1 million dummy papers", and it tests
  sequences, not papers. Neuroskeptic's "as far as I can see" was true of what was public when he
  posted (14:05 UTC). Elton's comment came about six hours later and gives figures he quotes from
  Claude rather than from published documentation.
- **Neuroskeptic vs Kauffman.** Kauffman's "check how well other random seeds would predict the
  data" is a per-paper seed control, like the rng(1)–rng(200) control on Blacklight's Nature recipe
  page (01). It is not the population-level dummy-paper run Neuroskeptic asks for, and Kauffman does
  not claim it is. His 1 in 10^20 is an analytical estimate with no method shown, hedged as "might
  be".
- **Kauffman's 10^20 against the article's 10^20.6.** These measure different things. Kauffman's
  figure is the chance of a chance match for one paper after Blacklight's tuning. The article's
  10^20.6 (01 Code 3) is a generous search-space size, the look-elsewhere factor a match must beat.
  The writer must not present them as the same quantity. They agree only in order of magnitude.
- **Elton's own figures.** His per-type odds give a Poisson λ = 1/2,000 + 1/770 + 1/150 = 0.00847,
  which I recomputed as 1 in 119 for at least one false positive, 1 in 28,000 for two and 1 in
  10.0 million for three. He gives 1 in 115, 27,000 and 9.5 million. The small gap probably comes
  from rounding of the per-type inputs, and it does not change the reading. A 36-bit threshold is
  p ≤ 2^−36 ≈ 1.5 × 10^−11 per sequence, after his multiplier of about 5 × 10^8 places searched
  (10^8.7).
- **Run-wide vs per-paper.** Elton's 1 in 115 is the chance of any false positive across his whole
  run at the bit threshold, before the AI screener. It is not the share of his 380 papers that are
  false. It implies an expected 0.008 false positives at threshold, if his approximation holds.

## Numbers (additions)

```text
Figure: "might be 1 in 10^20 or even less" chance of an accidental RNG match for a single paper
Owner:  Derik Kauffman, comment 411827631 (Blacklight); method unpublished
Scope:  per paper, after Blacklight's tuning; hedged; not stated for each of the 500
```
```text
Figure: Elton hit threshold ≥ 36 bits, bits = −log2(p), p including ~500 million places searched
Owner:  Dan Elton, comment 411849759
Scope:  per matched sequence; p per value = 2·tol/(sd·√(2π)) over n − 2 values; tol = 1.5 × print precision or 0.0001 × range
```
```text
Figure: chance of ≥1 false positive over the run: tables 1 in 2,000; PDF vector graphics 1 in 770; supplementary files 1 in 150; combined 1 in 115 (2 FPs 1 in 27,000; 3 FPs 1 in 9.5 million)
Owner:  Dan Elton, comment 411849759 (calculation by Claude, checked by Elton; he calls 1 in 115 an oversight)
Scope:  his whole Europe PMC run at the 36-bit threshold, before the AI screener
```
```text
Figure: decoy run: 433,914 real Europe PMC sequences × 26,496 unused-seed streams; 1 hit at 10 bits (bound allows 424); 0 hits at 36 bits
Owner:  Dan Elton, comment 411849759 (quoted from Claude's explanation; not documented on his site)
Scope:  sequences, not papers; date of run not given
```
```text
Figure: 24 matches removed by the AI screener for loose fit
Owner:  Dan Elton, comment 411849759
Scope:  "across the run so far"
```
```text
Figure: search space 32,038 RNG sequences × 16,000 numbers each
Owner:  Dan Elton, comment 411877098
Scope:  his scan's generator and seed coverage
```

## Limits (additions)

- Neither control is documented outside these comments. Kauffman gives no threshold, formula or
  null-control result. Elton's formula and decoy figures come from Claude's reading of his code,
  which he says he does not fully understand.
- Neither scan author gives a per-paper false-positive rate or an expected number of false
  positives among the 500 or the 380. The 01 limit on the list as a whole stands in that narrower
  form.
- I did not verify Elton's decoy run or his code (01 already notes the code is unreviewed).
- Kauffman's title is not stated in the comment. "Founder of Blacklight" comes from Elton's blog
  (01), and the post links Blacklight.science to "Derik Kauffman". Blacklight's site has no about
  page (/about/ returns 404), and its home page does not name him.

## Source assets (additions)

```text
Asset: None found. The comments are text only; the two scan authors' key sentences are quoted above.
```

## Discarded (additions)

```text
https://neuroskepticbsky.substack.com/p/false-positives-in-science-forensics/comment/411775971: Jonathan Zhang's comment proposes pre-1984 papers as innocent data; not a scan author, adds no evidence on either control
```
