# Editorial review: feature/ai-selected-breast-mri-trial (editor/01)

## Correct

Thesis, from the draft alone: ScreenTrustMRI randomised MRI against no MRI only among women its AI had already flagged, so it shows what MRI does for those women and not whether the AI picks better than a breast-density rule. That comparison exists only as first-MRI cancer yield across two different trials.

Claims under it, and how each held:

1. Among 1,315 consenting flagged women, early detection failure was 4.8 per 1,000 with MRI against 26.1 without, difference -21.3 (-34.9 to -7.7). Held. Rechecked word for word against the Lancet abstract through the NCBI E-utilities record for PMID 43112877.
2. The funnel, 59,810 to 4,555 to 4,103 to 1,315 to 663/652 to 559. Held. 7.6%, 92.4%, 6.9%, 32%, 2,788 and 84% all recompute from the abstract's counts. Fig. 2 bar widths recompute to scale (376 units for 59,810).
3. The primary outcome excludes women diagnosed at baseline, so the arms are counted differently. Held against the abstract's modified intention-to-treat sentence and the registration's outcome text.
4. AI against density is a cross-trial comparison. Held. The 2024 Nature Medicine Discussion says so in the quoted words, and DENSE's abstract figures (2.5 against 5.0, 16.5 with 13.3 to 20.5, 59% accepted, 8,061 and 32,312) match.

Breaks, and the fix for each:

- The 25.7 per 1,000 was printed as "the authors' own pooled benchmark across three MRI studies". The 2024 paper attributes it to a meta-analysis it cites (ref. 8), pooling three MRI studies of women with dense breasts. The evidence record carried the same mislabel. I rewrote the sentence to name it as a pooled rate from a meta-analysis the report cites. The figure and the 2.5 are unchanged. This is a correction of attribution and not a new fact, but the record should be amended to match.
- "The MRI arm's interval is wide" was wrong in absolute terms: 1.0 to 13.9 is narrower than the no-MRI arm's 15.3 to 41.4. I dropped "wide" and tied the interval to the small event count instead.
- The derived figures did not show their arithmetic. They now do in the sentence: 21.3 of 26.1 is 82%. 4.8 per 1,000 of 663 is about 3, and 26.1 per 1,000 of 652 is about 17. 64.4 ÷ 25.7 = 2.5. 59% accepted, so 41% declined. Each is still labelled this article's arithmetic. The 3 holds whether the MRI denominator is 663 or the record's reconstructed 627, so "about 3" is safe. 627 is not printed.
- Table 1 said the AI selected "the highest 6.9% of 59,810". On the Lancet's own counts 7.6% scored high and 6.9% remained after recalls, so "highest 6.9%" mixed the 2024 framing into the 2026 funnel. The cell now gives 4,103 of 59,810.
- Table 1 printed both trials' primary outcomes as "per 1,000". ScreenTrustMRI counts per 1,000 women and DENSE per 1,000 screenings. Both units are now in the cells.
- The volunteer-effect quote was cut mid-phrase ("may have a higher incidence"). It now carries its comparator, "of cancer compared with the average population".
- The bare "The 2024 interim report counted 3,821 invited" gave a reader a second number with no reason. Per the commission, it is now one clause saying the 2024 report counted these steps differently.
- Fig. 1's randomisation box said "Sequence generated in Excel", from the Lancet abstract while the caption cited only the protocol. It now gives the arm sizes, and the caption cites both.

Nothing in the piece relies on the Lancet full text. Per-protocol results, stage and biopsy counts are absent. "About 3.8 times" is the 2024 paper's own wording for 64 against 16.5, which recomputes to 3.9. It stays as a quotation.

Links: every printed href was opened. The protocol PDF, the PMC article and the ClinicalTrials.gov record return the source. Both PubMed addresses answer automated clients with a cookie challenge or a 403. The same PMIDs resolve through E-utilities to the cited titles, so the addresses are the canonical records and land for a browser. `data-nb-kind`: all five are primary for the figures they carry. Four come from the trial team and one (DENSE) from an independent group. The page claims no independent secondary, so nothing is mislabelled.

Disclosures: the ClearScanAI holdings stay out. No open page says what ClearScanAI sells or whether it holds AISmartDensity, and the article makes no adoption claim of its own.

## Reads well

Went:
- "The abstract gives no outcome for the 55,255 women scored low" in section 2. It repeated the closing paragraph, which makes the same point where it lands.
- "Figure 2 draws the abstract's counts to scale." The caption says the same thing.
- "The randomised evidence supports one claim." An announcement of the next sentence.
- "The authors read the result as support for targeting:" compressed to "The authors write that". The quotes carry the reading.
- "In Figure 1, only the last two steps are compared" was inaccurate, since steps are not compared. It now says the arms differ only from randomisation down.
- "the same 10 stay in" in the worked case implied the same women were in both arms. It now says "its 10".

Nothing came from the briefing or the voice guide's quoted passages. The worked case uses the round-number form the guide describes without borrowing its wording. The closing sentence ("a yield comparison across two first-round cohorts") used "yield", which the page never defined. It now points at the table's last row and says what that row counts.

The draft was not running flat. Its denominators sit in the sentences the way the guide asks.

## The experience

Headline: the draft named the trial plus a procedural fact. The finding a reader needs is that the randomised test was of the scan and not of the model, so the headline now says that. It is an antithesis, and it stays because the misconception it corrects is the authors' own stated reading, quoted in section 4. The dek now carries the result and its group, with no "In X's" or "By X" opener. The section 4 heading moved off the "<Thing> <verb>s across two trials" form to "The only density-selected group is in another trial".

Table 1 gained one fact from the record: 682 of the 4,103 AI-selected women had extremely dense breasts. That shows in the table itself that the two trials' selected groups barely overlap.

All three figures and the table were rendered with nb preview and Playwright at 390 and 1280 px in light and dark. No labels overlap and no arrows stop short. The page does not overflow. The table scrolls sideways inside the engine's wrapper on a phone, as before.

What the piece gives beyond its sources: it lays the funnel and the outcome on named denominators, recovers the event counts behind the rates, and shows that the only evidence on AI against density is one cross-trial row whose multiple moves from 3.8 to 2.5 with the comparator. That matches the writer's original-work sentence.

## Edits

- Headline (title, meta, h1): "Sweden's AI-guided MRI trial randomised the scan, not the AI".
- Dek rewritten to the result among 1,315 consenting flagged women.
- Section 1: last sentence of paragraph 2 corrected.
- Fig. 1: randomisation box subtitle changed to arm sizes. Caption now cites the abstract as well.
- Section 2: removed the opening figure-pointer sentence. The 3,821 sentence became "counted these steps differently". The volunteer quote was completed. The duplicate 55,255 sentence was cut.
- Section 3: worked case "the same 10" changed to "its 10". The arithmetic paragraph was rewritten to show 82%, about 3 and about 17, and the claim that the MRI interval is wide was dropped.
- Section 4: heading and section label changed (density-group-in-another-trial). The authors' quote lead-in was shortened.
- Table 1: the selection cell gives 4,103 of 59,810 and 682 with extremely dense breasts. Outcome units are per 1,000 women against per 1,000 screenings.
- Section 4: the 25.7 was re-attributed to the cited meta-analysis, with 64.4 ÷ 25.7 = 2.5 shown. "41% who declined (59% accepted)".
- Closing sentence: "yield comparison across two first-round cohorts" changed to the table's last row.
- Ran nb stamp: 1,194 words, 5 sources.

## Decision

approve. The argument holds, and every break above was fixable from the sources and the record. Proof: BLOCK 0, WARN 0, PUBLISHABLE.
