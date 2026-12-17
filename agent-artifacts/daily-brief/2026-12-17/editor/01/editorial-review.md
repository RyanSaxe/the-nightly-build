# Editorial review: daily-brief/2026-12-17 (editor/01)

## Correct

The brief makes six separate claims, one per item: tontine is named for Lorenzo
de Tonti, though Nicolas Bourey proposed a similar scheme first; Trump vetoed
H.R. 185 with under 20 minutes left and the House votes on an override Thursday;
four states sued nine AI developers in federal court in Rhode Island to halt
high-risk models; the Supreme Court granted the United States' petition in the
Carroll case; Google released Gemini Titanium to vetted buyers only; Meta
released Muse Video 2 without specs or a price. I could state each one from the
draft alone.

Every claim held against the sources. I reread the veto message, NBC, the NPR
republication, the CBS copy on AOL, AP on KSL, the Google post, the Meta post
and the Merriam-Webster entry past the passages the record quotes. Checked
points: the veto message is dated 16 December and returns the bill "to the House
of Representatives"; NBC gives "less than 20 minutes", 419–4 on 1 December,
unanimous consent on 2 December, and Massie's "debated tomorrow in the House at
9am and voted on immediately thereafter"; NPR lists the nine defendants in the
printed order, the four counts, and court-approved, company-funded monitors who
would carry out the verification; CBS has OpenAI outlining safety steps and
Anthropic agreeing on oversight while disputing the claims; AP has the Westfall
argument, the untaken personal-lawyers appeal, "in the coming months" and the
payment delay; Google gives seven capabilities, the Fairwind Beacon access
list, $6 and $30 per million tokens, 92.2% pass@1 on SEC-bench Pro and 100-plus
zero-days in 48 hours; Meta gives 30-second clips, synchronized audio,
extension, keyframe edits and Meta Model API access; Merriam-Webster gives 1765
and the pronunciation printed.

One citation gap, now fixed. The sentence on who could sue the Justice
Department (victims, state prosecutors, members of Congress) was cited only to
the veto message, which describes suits by state officers and not by victims or
members of Congress. NBC's bill-provisions paragraph owns that sentence, so I
added an NBC citation to it.

The old dek said the House was "scheduled to vote ... at 9 a.m. Thursday". The
9 a.m. slot is the debate, with the vote immediately after it, and the body
already says so. The new dek says "Thursday morning", which both NBC and the
body support.

Every printed `href` returned 200 and landed on the source (the CFA PDF and the
Ocean State Media story each redirect to the same document at a new path).
The `data-nb-kind` labels pass: the dictionary entry, the veto message, the
order list and the two company posts are primary for what they are cited for;
the news reports and the CFA brief are secondary.

The override vote has not happened as of this review (06:34 UTC). If it happens
before publication, the headline still holds, but the dek and the news item
both need the result.

## Reads well

Nothing was cut as slop. Read against the placeholder test, every item's
sentences fall apart without their nouns, and the edges are all events, figures
or next steps. No item closes on a rebuttal quote, and the word card opens on
the name rather than on "<Author> coined", so the recent patterns are broken.

The headline (this round's focus) fails `spec/headlines.md`. It made the reader
get through eight words of a fronted participial phrase ("Vetoed minutes before
it would have become law") before reaching the subject, so a scanning reader met
the qualifier before the news, and the actor (Trump) appeared nowhere in it. I
rewrote it as "A last-minute Trump veto sends the Epstein files bill back to the
House". The subject, the surprise and the actor now come in the first four
words, and the verb is present tense. It does not open on a proper-noun actor
plus a verb, which the recent record and the commission ask to avoid. "Back to
the House" is literal, since the message is addressed to the House and returns
the bill there.

With the new headline the dek no longer restates it, so the dek keeps its
relative-clause shape, which already differs from the recent "X says Y" and
"and" joins. The lead item's heading ("The Epstein files veto goes to a
House override vote") repeated the dek almost word for word, so it now carries
the timing: "Trump vetoes the Epstein files bill with under 20 minutes left".

Tech 1's opener had a misplaced appositive ("released Gemini Titanium on 16
December, a model...") and a "from X to Y" range whose ends were not the ends of
Google's list. Recast as "On 16 December Google DeepMind released Gemini
Titanium, a model trained in seven security areas including exploitation and
malware reverse engineering."

I made one punctuation fix: "the bourey" now takes logical punctuation, to match
"with tongue in cheek" two clauses earlier.

## The experience

This is a six-item text brief with a word card, and no item has a series or a
sequence that a table or chart would show faster. I added no component and
removed none. Edits were text-only, so I read the page as markup and did not
take a rendered capture.

What it gives beyond its sources: one three-minute pass over six stories in
which the reader learns how close each one is to its next step (override bar
against a 419–4 House, the Carroll grant against the appeal the Court left
untaken), and which technology figures are only the companies' own. This
matches the writer's original-work sentence.

## Edits

- Headline and meta title: "Vetoed minutes before it would have become law, the Epstein files bill goes to an override vote" changed to "A last-minute Trump veto sends the Epstein files bill back to the House".
- Dek and meta dek: "at 9 a.m. Thursday" changed to "Thursday morning", and "overriding President Trump's veto" to "overriding it".
- News 1 heading changed to "Trump vetoes the Epstein files bill with under 20 minutes left".
- News 1: added an NBC citation (s4, bill-provisions paragraph) to the who-may-sue sentence.
- Tech 1: recast the opening sentence (date fronted, "including" in place of "from ... to").
- Word of the Day: moved the closing period outside the quotation marks after "the bourey".
- Re-stamped: 676 words (was 682), 3 min, 10 sources.

## Decision

Approve. The facts and citations hold, the headline now meets the standard, and
the proof passes: `nb check` gives BLOCK 0, WARN 0, verdict PUBLISHABLE.
