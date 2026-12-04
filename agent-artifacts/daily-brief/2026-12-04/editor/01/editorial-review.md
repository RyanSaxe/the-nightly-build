# Editorial review: daily-brief/2026-12-04 (editor/01)

## Correct

A brief has no single thesis. Each item's claim, read from the draft alone: the
word "retronym" was first printed by Safire in 1980, and the sources disagree on
whether Mankiewicz coined it or only collected the names; Huang told senators he
believes chips are smuggled while maintaining Nvidia never knowingly sold to a
diverter; the AR-15 argument left the Court's position open; the Hasan stay was
undecided at press time; DeepSeek's policy gates open-weight release instead of
ending it; Qwen's 35B figure excludes 22B parameters that the Hub counts.

I reopened every source at the printed href. All landed, and the proof with
`--check-links` agrees. The transcript, question-presented sheet, both Hasan
filings and the DeepSeek PDF were read as text, not from the record.

Breaks and fixes:

- Huang's opening statement was quoted as ending at "diverting." CNBC's live
  blog has "It is my belief that Nvidia has not sold restricted chips to any
  customer it believed was diverting or would divert chips to China." The
  truncation dropped his hedge and half the clause and put a period inside the
  quotation. I restored the full clause and the belief.
- AR-15: "Barrett the likely deciding vote" was stronger than Howe, who wrote
  that the outcome "could hinge on" Barrett and that she doubted both sides. The
  transcript (p. 47) supports this directly: Barrett tells Patterson he has a
  "line-drawing problem" and says Prelogar has one too. I replaced the
  secondary reading with that line and Roberts's p. 10 words ("based on common
  use at all"), dropped SCOTUSblog, and renumbered the sources. The old subhead
  ("Two justices doubt the common-use test") read the hearing as leaning toward
  the bans, which the record does not establish. It now says Barrett questioned
  both sides.
- Sauer's quotation was printed as "said government 'may not ban'". The
  transcript (p. 60) reads "the government". Fixed.
- DeepSeek: "best open-weight model" is "strongest" in the policy, and "frontier
  reference set" went undefined. The policy (p. 6) defines it as the leading
  models available through controlled interfaces, and the item now says so. The
  L3 quotation is about open-weight release only, which the old "release" lost.
  Bloomberg's "may stop" was in quotation marks, but Startup Fortune paraphrases
  Bloomberg and does not quote it. The marks came off.
- Retronym: "Safire answered" had nothing to answer. Zimmer introduces the line
  as a dig at NPR in a column thanking Mankiewicz. It now reads "Safire thanked
  him". The s2 locator pointed inside the block quote, but the line comes after
  it. The locator now covers both.
- Hasan: I rechecked docket 26A785 at 06:26 and 06:30 UTC and found no order,
  then once more at 06:33. The item and locator now say 06:30. The opposition
  confirms the rescheduled 1 p.m. CST, 5 December time and the 13 deaths. The
  reply (p. 1) says Hasan "could not have brought his habeas claims prior to
  the President's authorization", and the sentence now says that directly.
- Kinds hold: the two CNBC pieces are both secondary and the piece does not
  present them as independent of each other. Hugging Face's blog is secondary
  for a partner's release.

## Reads well

Nothing in the draft was filler, and it had no borrowed exemplar phrasing. The
cuts were for accuracy and for length. Restoring Huang's full sentence put the
piece over the 700 cap, so length forced the cuts below.

- The retronym item's dangling appositive ("…27 July 1980, the oldest print use
  Merriam-Webster knows") now stands as its own sentence.
- The Huang item's last sentence matched the dek word for word. The dek is now
  shorter, and the body adds why Lutnick matters: CNBC says his department is
  "in charge of U.S. export controls".
- Removed for length, all supported by the record: Qwen's routing detail (8 of
  256 experts plus one shared), the solicitor general's name, and "with a dig at
  public radio". The Hasan clause became "for killing 13 people at Fort Hood in
  2009".
- Subheads: the Qwen heading only decoded the model's name, so it now carries
  the item's finding ("The 35B in Qwen4-35B-A3B leaves out 22 billion
  parameters"). The DeepSeek heading said "withholding" when the item reports
  conditions for releasing. It now says "releasing".
- The headline and dek are each one clause, with no "While X, Y" join, so they
  vary from the last four briefs. The word item opens on the guitar and avoids
  the "X coined it in YEAR" opener.

## The experience

No figures. A tier table for DeepSeek would read faster than the two sentences,
but table text counts toward a cap already at 696 words, so I left the prose.
Each item ends on a fact, and the page ends on the 57 billion reconciliation,
which is the brief's best original line. Beyond its sources the piece puts each
primary record next to the coverage of it. Merriam-Webster's "collected" sits
beside Zimmer's "coined". DeepSeek's gate sits beside Bloomberg's "may stop".
The Qwen accounting explains why the card and the Hub disagree. Barrett's own
words replace a reporter's guess at the vote. This matches the original-work
sentence in the handoff, with the AR-15 item now taken from the transcript as
well.

## Edits

- Retronym: split the Safire sentence; new sentence "Merriam-Webster knows no earlier print use."
- Retronym: "says only that he named the category" to "says only that he collected and named them".
- Retronym: "Safire answered:" to "Safire thanked him:".
- Huang: restored the full opening-statement quotation with "his belief".
- Huang: Lutnick sentence reworded, with "whose department runs export controls" added.
- Dek shortened: "Senators voted to let their chairman subpoena Commerce Secretary Howard Lutnick if he skips a 17 December hearing." (nb-meta matched.)
- AR-15 subhead: "Justice Barrett questions both sides in the AR-15 cases".
- AR-15: "said government" to "said the government"; Sauer's name dropped for "The Solicitor General".
- AR-15: Roberts/Barrett/Howe sentences replaced with Roberts's p. 10 and Barrett's p. 47 words; SCOTUSblog source removed and sources renumbered s9-s15.
- Hasan: recheck time 06:20 to 06:30 UTC in prose and docket locator; Fort Hood clause shortened; reply sentence reworded to "under military law he could not bring habeas claims until…".
- DeepSeek subhead: "withholding" to "releasing".
- DeepSeek: reference sets defined from the policy; "best" to "strongest"; L3 limited to open-weight release; quotation marks removed from Bloomberg's paraphrase.
- Qwen subhead: "The 35B in Qwen4-35B-A3B leaves out 22 billion parameters"; routing detail cut; "The 35 billion" to "Qwen's 35 billion".
- Source titles shortened (Language Log, DeepSeek); s2 and s8 locators extended.
- `nb stamp`: 696 words, 3 min, 15 sources. nb-meta model left as "Claude".

## Decision

approve. Every claim now matches its primary, the Hasan docket still had no
order at 06:33 UTC, and the proof with link checks reads BLOCK 0, WARN 0,
PUBLISHABLE. If the Court rules on 26A785 before publication, the Hasan item
has to be rewritten around the order.
