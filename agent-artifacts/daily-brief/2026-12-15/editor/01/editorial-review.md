# Editorial review: daily-brief/2026-12-15 (editor/01)

## Correct

The headline is the claim: Texas and Louisiana keep their Ten Commandments
classroom laws because the Supreme Court denied three petitions on 14 December
without a noted dissent. Under it sit five independent items. Each one says what
its owning document establishes and puts any claim beyond that in the mouth of
whoever makes it.

I fetched every printed `href` as the article gives it. All nine return 200 and
land on the source. I reread the three that carry display text in full, plus
the other six.

- **Order list (s3).** The "Certiorari Denied" block on pp. 1–2 lists 25-1360
  Brumley v. Roake, 26-256 Dier v. Landry and 26-257 Nathan v. Alamo Heights.
  No dissent or statement is noted against any of them. The only "took no part"
  note on the list is Justice Kavanaugh's, on 26-6143, an unrelated case. The
  dek's "three petitions" and "without a noted dissent" hold. The docket for
  25-1360 shows Louisiana's officials petitioning from a Fifth Circuit decision
  of 20 February 2026 (24-30706). Nothing gathered says what that decision held.
  CBS reports that the denials leave both laws in place, so the headline stands
  on CBS for Louisiana. That is a known thin point, not a break.
- **CBS (s4): one break.** The draft said the denial left standing the Fifth
  Circuit's "dismissal of a Louisiana teacher's suit". CBS para 12 says a
  federal district court dismissed Dier's suit as brought too soon and the Fifth
  Circuit upheld that decision. Fixed to "its ruling upholding the dismissal".
  The 9–8 holding (para 9) and the Kentucky precedent (para 14) hold. The
  locator pointed at the wrong paragraphs, and I corrected it.
- **White House fact sheet (s5).** "Today during the G20", "General Secretary
  To Lam", "a substantial conclusion", "once finalized", "substantially all U.S.
  industrial and agricultural exports", "over $19 billion" and Boeing's $13.2
  billion sale of up to 20 777-9s all match. The sheet gives no US tariff rate
  and no effective date. The draft's heading said Vietnam "pledges". The only
  document cited is the US one, and its terms are conditional, so the heading
  now says what the White House says Vietnam would do. "US goods" became "US
  exports", which is the sheet's word.
- **Sutherland's page (s8) and Scientific American (s7).** "Page last updated
  2026-12-14 16:28 UTC. All checks have finished." The page gives 14,577,554
  lines on top of Mathlib, says none of the 41 fails a check, and says each
  proof depends only on Lean's three standard axioms. SciAm says Sutherland
  "completed the verification today" (14 December). SciAm also supports
  Alpöge's employment at Anthropic, the internal Claude model and the anonymous
  collaborator. **Break:** the draft said the statements "carry names such as
  the abc conjecture". The published names are AbcInequalityFields,
  AbcInequalityRationals and AbcInequalityRelative, and the page calls them
  "the published abc and ERH statements". Narrowed to "statements named for the
  abc inequality and the Extended Riemann Hypothesis". This is an edit to what
  the record supports, not a cover for thin reporting. The SciAm page contains a
  line addressed to AI agents. I ignored it, and it touches nothing in the
  article.
- **Merriam-Webster (s1): one break.** "First Known Use: 1836, in the meaning
  defined at sense 1", which is "marked by simplicity and generosity". The
  draft's "Merriam-Webster dates the adjective to 1836" came right after the
  sense-2 story, so it implied the dictionary dates that sense. It now names the
  sense that carries the date. The definition, pronunciation and part of speech
  match.
- **Dickens (s2).** Every quotation matches Chapter I of pg580.txt.
- **ODH (s6).** It matches on Sunday 13 December, the 17-year-old in Wayne
  County, "in decades", 495 cases and 50 hospitalizations as of 10 December,
  most since 1990, and 97% for two doses. The locator pointed at the wrong
  paragraphs, and I corrected it.
- **OpenAI (s9).** It matches on the screenshot loop versus live video, 17× on
  the Default tier against GPT-6.1 Terra, OSWorld 2.1 at about 2 minutes
  against 11 at similar accuracy, and availability. Every figure is attributed
  to OpenAI.

Kinds hold. Every primary is the document that owns its claim. CBS and SciAm
are secondaries by authors outside the parties, and each sits beside a primary
by a different author.

## Reads well

Nothing failed the placeholder test, and nothing came across from the briefing
files or the voice guide's quoted passages. The draft is plain throughout.

The Lean and Skydive items each ran to four sentences against the series' two
or three. I merged Sutherland's check and its result into one sentence with a
colon payoff. Skydive's old-mechanism sentence ("Earlier computer use took a
screenshot, acted, and took another") became a clause on the opening sentence.
That contrast stays because the item depends on it.

The News 1 heading opened on "The Court" and "the Ten Commandments cases", which
point back to the headline. It now names the Supreme Court and the count. The
dek's "all three petitions" presupposed a count the reader had not met, so it
now says "three petitions".

Against the recent record, the headline carries no number, the dek runs one
causal line instead of chaining two facts with "and" or "while", and the word
card is an adjective. None repeats a recent mold.

## The experience

At desktop width, the word card broke the headword mid-word ("Pickwickia / n").
The press stylesheet sets `overflow-wrap: anywhere` in a 0.8fr column with a
2.85rem cap, so any headword of about eleven letters or more will break the same
way. I fixed this page with an inline font size on the term, and a sweep from
360 to 1600px shows it on one line throughout. Everything else renders cleanly
at phone and desktop width and in light and dark. No item needs a component. Six
two-to-four-sentence items are faster read than shown.

What the brief gives beyond its sources is each owning document's claim set
beside the framing around it. Lean accepts the proofs, but the verifier says the
statements' meaning is unsettled. Vietnam's commitments wait on a final text
with no US rate. Skydive's speed is OpenAI's own figure. The handoff's
original-work sentence says the same thing, so the piece is not a restatement of
its sources. The headline is supported, with Louisiana resting on CBS.

## Edits

- Dek (meta and dekline): "all three petitions" became "three petitions".
- Word card: inline `font-size: clamp(1.75rem, 4.4vw, 2.3rem)` on `rs-word-term` so "Pickwickian" no longer breaks at desktop width.
- Word story: "Merriam-Webster dates the adjective to 1836" now names the dated sense, "marked by simplicity and generosity".
- News 1 heading: "The Court declines the Ten Commandments cases" became "Supreme Court declines three Ten Commandments cases".
- News 1: "its dismissal of a Louisiana teacher's suit" became "its ruling upholding the dismissal of a Louisiana teacher's suit" (CBS para 12).
- News 2 heading: "Vietnam pledges to drop tariffs on US goods once a deal is final" became "Vietnam would drop tariffs on US exports, the White House says".
- Lean: merged the check and its result into one sentence, and "names such as the abc conjecture" became "statements named for the abc inequality".
- Skydive: folded the screenshot-loop sentence into the opening sentence.
- s4 locator became "paras 1–2, 9, 12, 14". s6 locator became "paras 1, 5–6".
- Restamped at 695 words, 9 sources, 3 min. Proof: BLOCK 0, WARN 0, PUBLISHABLE.

## Decision

Approve. Every break could be fixed from the sources and the record, and the
argument needed no change.

For the orchestrator, not blocking: the `rs-word-card` styles in
`press/furniture/styles.css` will break any long headword mid-word at desktop
width, so the fix belongs in the press stylesheet rather than in each article.
