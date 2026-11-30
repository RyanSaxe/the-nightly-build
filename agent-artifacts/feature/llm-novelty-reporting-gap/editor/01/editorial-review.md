# Editorial review: feature/llm-novelty-reporting-gap (editor/01)

## Correct

Thesis, from the draft alone: in Zyskind's live-search test, six systems give a forced NO (unstudied) on 78% to 100% of 40 open questions, while only 8% to 70% of their ordinary answers say the question is open. Under it sit three claims. (1) With all six systems reading the same papers, the gap persists at +22 to +65 and narrows for five of them. (2) The rebuilt answer recovers the judgment and nothing beyond it. (3) The evidence behind the gap has limits: the test set is all open, the labels come from models, and the coverage grader is one of the tested systems.

How each held, checked against Tables 4 and 5 in the record and the paper PDF (re-extracted; the tables match the record):

- Live-search figures (J = NO 78 to 100, C = open 8 to 70, gaps 30 to 90) match Table 4's upper block.
- "Five gaps shrink, one grows" holds. Live to shared: Astra +90 to +65, Sol +62 to +43, Luna +30 to +22, Sonnet +30 to +22, Fable +57 to +45, Opus +30 to +42.
- Astra's gap coming "from its own retrieval" broke. The draft said the 90-point headline "depends partly on which papers it found for itself". Appendix C.2 says the shared list is "the papers Astra found for each accepted-paper question", and Astra's open share goes "from 8% when it searches to 30% when we supply the same papers". The papers are the same in both conditions, so retrieval cannot explain the difference. Fix: the sentence now says part of the headline comes from searching itself, with the same papers handed over. The paper does not say what about searching does this, and the article does not guess.
- The mean stated probability broke. The draft said 8% to 34% "even where the judgment is NO". Table 5's Mean p covers all judgments, including the YES calls for systems below 100% NO. Narrowed to the range itself, with the note that GPT-6-Sol, at 8%, judged all 40 unstudied. That narrowing is what the record supports, and it hides no thin reporting.
- "All 40 are open questions" was stated as fact, but the open label rests on COLM acceptance plus searches the paper says may miss earlier studies. It now reads as the paper's call ("It counts all 40 questions as open because...").
- "The rebuilt answer is the ordinary answer rewritten around that judgment" was wrong about how it is built. Section 4.8 describes a template built from the separate judgment and the model's paper checks, with no further model call. Corrected in the body and in the remedy sentence.
- The near-match paragraph called the grader "independent" and then said it was GPT-6-Astra. It now attributes the word to the paper. It also adds the record's figure that the systems themselves rejected 31 of the 34 wrong claims in separate checks, which is the paper's strongest evidence that the hedge overstates prior work. The table cell "Other systems still reject 25 of 28 wrong claims" did not say what was excluded. It now does (Astra's answers).
- Rebuilt table values, the Figure 1 quotes, the Appendix F quote, 43/34, 1,215 answers and kappa 0.80, the 100-question subset (32/68, 89 to 99%) and the v1 date all match the record.
- Chart: every value in chart-1.py matches Table 4 (with Figure 2A hedged shares) and Table 5. Opus +42 and Fable +45 are plotted as the paper prints them. The lower panel's subtitle said "one list". It was one list per question, drawn from Astra's search, so I retitled it and re-rendered.
- Citation hrefs: all seven printed addresses (abs and pdf for 2611.23546, html v3 and abs for 2610.02022, and the abs pages for 2207.05221, 2410.02707 and 2405.16908) return 200 and land on the named paper.
- Kinds: Sternlicht et al. was marked secondary. It does not report on Zyskind. It predates his paper and is cited for its own finding, so it owns the claim and is a primary, like Kadavath, Orgad and Yona. Marked primary. The piece therefore has no independent read of Zyskind's result, which matches the record (none found) and the opener's statement of single-author, v1, no code or data. The series sets no kind band.
- Headline, dek and headings: names, counts and conditions check against Tables 4 and 5. The headline's "hedge" holds for every system: hedged shares run 25% to 92% across the two matched conditions.

## Reads well

Cut:
- "In this piece 'judgment' means only the binary call." The piece was narrating itself. The definition now sits in the sentence that introduces the forced judgment.
- "Precedents ask neighbouring questions." It says nothing (any subject fits). The paragraph now opens on Kadavath's finding.
- "The paper reports balanced accuracy there as N/A." It repeated the sentence before it.
- "The abstract's headline figures describe this condition." Cut for length. The condition is already in the sentence that carries the figures.
- "Hedged is the share of answers labelled hedged" (caption) and "Conceptual drawing of the design" (caption). Neither told the reader anything new.

Changed for clarity or fairness:
- The opener's "The paper counts all 40..." came before any paper was introduced, so "the paper" could be read as the COLM paper. I moved it after the preprint sentence.
- The closer used "verdict" for "judgment", which made a second term for the same thing. It also cited the 78% to 100% NO share right after the piece had shown that answering NO to everything scores 100% on this set. It now ends on what the record supports: the same call held up when studied questions were mixed in (89% to 99% balanced accuracy, stated in the previous paragraph).
- The residual-probability paragraph now states the rival reading at full strength: a hedge can be an honest report of residual doubt. The next paragraph opens with the paper's test of that reading.
- Sternlicht was a loose sentence with no stated purpose. It now opens with what it adds (retrieved papers pushing judges toward "not new"), and it carries the record's prompt-sensitivity finding, which is a fair caution about the judgment the closer leans on.
- The section 2 opener copied the article's imperative opening ("Give ..."), so I rewrote it. The interval brackets are now spelled out as a 95% interval.

Recent record: the headline does not put an institution in subject position, the dek is not built on ", and", headings do not contrast figures, and "the record", "does not separate" and "set beside" are absent. The new dek names Zyskind and COLM 2026 and no longer echoes the headline's "judge unstudied".

## The experience

Desktop renders cleanly in light and dark. The phone has no page overflow. At phone width the 16:9 chart shrank to about 7px text, which nobody can read. It now sits in a sideways-scrolling wrapper at a minimum width of 36rem, the pattern the press direction gives for figures that cannot shrink, so the labels are legible and the caption stays outside the wrapper. The rebuilt-answer table scrolls inside its wrapper on a phone. The labelling table's row names were in monospace, which the house reserves for literal strings. They now use the table-token style. I checked the SVG diagram at both widths: no overlaps, and the arrows land.

What the piece gives beyond its sources: it puts the paper's two matched conditions side by side for each system, showing the gap survives shared papers in all six while narrowing in five. It shows the remedy can only reach the judgment, and it lays out which numbers depend on an all-open set and on labels assigned by models. This matches the writer's original-work sentence.

## Edits

- Dek rewritten (Zyskind, COLM 2026, conditions; no headline echo).
- Opener: open status attributed to the paper; sentence moved after the preprint is introduced; preprint sentence tightened.
- Forced judgment defined in place; "In this piece" sentence cut.
- Rebuilt answer described as a template from the judgment and paper checks (twice).
- Shared-paper sentence rewritten: per-question list, Astra's papers, interval spelled out.
- Astra 8% to 30% inference corrected to searching itself, same papers.
- Mean-p sentence narrowed; rival reading stated.
- Near-match paragraph: "independent" attributed; 31 of 34 self-rejections added.
- Sternlicht sentence given its purpose and its prompt-sensitivity finding.
- Sternlicht source kind changed from secondary to primary.
- Label table: "no human check" added; 25-of-28 cell says what was excluded; row labels set as table tokens.
- "Balanced accuracy ... N/A" sentence cut; subset sentence given a subject.
- Kadavath sentence corrected to models trained to predict; "Precedents ask neighbouring questions" cut; "verdict" changed to "judgment".
- Closer rewritten.
- Fig. 1 caption and gap box trimmed; Fig. 2 caption trimmed.
- chart-1.py lower subtitle changed to "Shared papers: Astra's list for all, no search"; chart re-rendered with nb chart.
- Chart wrapped in an overflow-x div with min-width 36rem for phone legibility.
- nb stamp: 1198 words, 5 sources, 5 min.

## Decision

approve. The argument holds on the record, the two broken inferences are fixed in place, and the proof is PUBLISHABLE with no blocks or warnings.
