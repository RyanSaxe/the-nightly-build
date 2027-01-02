# Editorial review: daily-brief/2027-01-02 (editor/01)

## Correct

A brief has no single thesis. Each item makes one or two claims, and the writer's handoff says the piece's common thread is putting every self-reported claim next to the record that checks it. I checked each item against the primary, reopened this morning. Truth Social was read through its status API, whose `url` field matches the printed href.

- **Word of the Day.** Merriam-Webster's entry matches the card: "runcible spoon", noun, "a sharp-edged fork with three broad curved prongs", "coined with an obscure meaning by Edward Lear", first known use "1926, in the meaning defined above". Lear's uses in Gutenberg #13650 are where the record puts them: spoon (1871), raven (1872), cat (1877), and the hat in "How pleasant to know Mr. Lear!" in the 1894 front matter. The Spectator's question 3 lists "Runcible" first among eight words. The sentence that sets the question undated holds. **Pronunciation:** the brief said the writer filled in a truncated dictionary field. The field is not truncated. MW prints `ˈrən(t)-sə-bəl-`. The trailing hyphen is MW's usual way of saying that the rest of the compound ("spoon") is pronounced as its own headword, and the entry's rhyme list (tablespoon, afternoon) agrees. "RUN-suh-bul spoon" is a fair respelling. It drops MW's optional (t), which is allowed. No change.
- **Iran.** Trump's post (23:17:08 UTC, 1 January, a Friday) lists the fentanyl-aerosol plan among his grounds, and the article says it is his claim ("citing"). VOA's text carries the IDF's statement that it joined. Air & Space Forces Magazine carries both the "resumption" of Epic Fury (which it calls "last year's air campaign", so "air war" in the headline holds) and the MOAB. The MOAB passage reads "U.S. officials told Air & Space Forces Magazine", and the article and dek both attribute it to US officials. Jalili is attributed to Tasnim, as the commission requires. **Break:** "No Iranian casualty figure has been independently verified" was cited to the Times of Israel entry, which does not say it. The line comes from VOA's last paragraph ("The extent of the damage and any casualties could not immediately be independently verified"). I reattributed it to VOA and cited s4. The article gives no Iranian casualty figure, so there is nothing else to attribute.
- **Vehicle law.** I checked Sec. 4(a)(1)–(3), 4(f) and 12 against the enrolled text. The $1.5 million floor, the model-year 2027 software date, the 2030 hardware date and 30 December 2041 (15 years from 30 December 2026) all hold. **Break:** "took effect on 1 January" was cited only to the White House list, which gives the signing date and not the effective date. I added a Sec. 4(a)(1) cite. **Break:** the heading and the body said these cars lose the US market, with no phase-in. Sec. 11(e) exempts vehicles before model year 2030 for entities that have sold, built or run a passenger-vehicle fleet in the US for five years. The record carries this. I added one sentence and a note that also records the Sec. 11(f) heavy-vehicle delay. With the phase-in stated, the heading holds.
- **Habeas.** The figures 80,415, 2,305, just under 1% and 21% appear on p. 14 of 17, and the ratio works out to 34.9. **Break:** "names neither the administration nor its critics" was ambiguous, and the essay does discuss court critics, in Taft's era. I narrowed it to what I checked in the PDF and what the record relays from Reuters: the essay never mentions Trump. This is a narrowing to the record, not a cover for thin reporting.
- **Grok 5.** The table figures hold (columns are Grok 5, Grok 4.7, Opus 5.6, Opus 5.5, GPT-6.3 Astra, Gemini 4 Neon). Artificial Analysis shows #8 / 77 and 60. **Break:** "opened a beta ... at $2 and $6" gave the standard price as the beta price. The post says "During the beta, API pricing is 50% off". The sentence now reads "at half its standard $2 and $6". The numbers are unchanged.
- **River-1-Base.** 2.66T/52.8B, 15.42T tokens, a team of four, about $7.5M at $5.45/hr, and the license terms all match the post. The HF API shows the repository ungated with 5.32 TB stored. **Break:** the 59.91% vs 44.40% comparison is on River's "SWE-bench Verified Func (execution, n=232)", not on SWE-bench Verified. An engineer would read the printed label as the standard 500-task score. It now reads "on 232 SWE-bench Verified tasks", and the note names River's set.
- **Kinds.** Artificial Analysis was marked secondary. Under the authorship-and-stake test it owns its own index score and rank, which is what it is cited for, so I changed it to primary. It is still independent of SpaceX, which is the point of the item. The other twelve labels hold.
- **Printed hrefs.** Twelve of thirteen resolve to the source. The Times of Israel liveblog URL (s6) returns a Cloudflare challenge to scripted clients, and I could not open it from here. The researcher recorded reading it. A browser most likely passes the challenge, but I have not confirmed that the printed address lands. I am assuming it does. The orchestrator should confirm or tell me otherwise.

## Reads well

Nothing failed the placeholder test. The items open on the event and stop on a checkable fact. The one dry line, "The spoon acquired its prongs in 1926", comes from the word's own record. What went:

- "the bomb's first combat use since Afghanistan in 2017" in the Iran item restated the dek almost word for word, a screen above it. It repeated the page rather than the briefing. I trimmed it to "its first combat use since 2017" and left Afghanistan in the dek.
- "names neither the administration nor its critics" went for the ambiguity given above.

Against the recent record: the lead headline is still "actor verbs object", but it has no deadline clause, and the dek avoids "which must" and "a day after". The headings differ in construction from each other. The word story follows Lear's own chronology and does not repeat the gloss–coiner–famous-user arc. I found no phrasing lifted from the voice guide's exemplars.

## The experience

The rendered page reads cleanly at desktop width. It is a six-item text brief, and no table or chart would show any item faster than its two or three sentences. The handoff's original-work sentence survives: the piece's value is that each claim sits beside whatever checks or fails to check it (SpaceX's losses in its own table, AA's independent 60, River's self-evaluation beside the only outside confirmation, the statute's own sunset date). The corrected benchmark label and beta price make that comparison honest where it had slipped.

## Edits

- Iran: "the bomb's first combat use since Afghanistan in 2017" → "its first combat use since 2017" (the dek keeps it in full).
- Iran: casualty sentence recast as "VOA could not independently verify casualties", cited to s4 (final paragraph), with VOA's sentence as the note. The ToI cite now closes the Jalili sentence.
- Vehicles: moved the s7 cite to "signed 30 December" and added s8 Sec. 4(a)(1) for "took effect on 1 January".
- Vehicles: added "Established US sellers get until model year 2030", cited to Sec. 11(e), with a note on the five-year test and the Sec. 11(f) heavy-vehicle delay.
- Habeas: "names neither the administration nor its critics" → "never mentions Trump".
- Grok 5: "at $2 and $6" → "at half its standard $2 and $6".
- River: "on SWE-bench Verified" → "on 232 SWE-bench Verified tasks", and the note names River's execution-based "SWE-bench Verified Func" set (n=232).
- Sources: Artificial Analysis `data-nb-kind` secondary → primary.
- nb-meta `words` 691 → 698.

Proof after edits: `nb check ... --series daily-brief --check-links`: BLOCK 0, WARN 0, PUBLISHABLE, 698 words.

## Decision

approve. Every break was an attribution or label error that could be fixed from the record and the primaries. None of them touches the argument, and the article passes its proof at 698 words.
