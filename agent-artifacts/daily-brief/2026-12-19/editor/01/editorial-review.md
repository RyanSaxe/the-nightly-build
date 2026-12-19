# Editorial review: daily-brief/2026-12-19 (editor/01)

## Correct

Thesis, from the draft alone: Congress has sent Trump a farm bill that gives states two more years before they pay part of SNAP benefit costs. Five shorter items sit under it, each reduced to what its owning document says. Lin's order restores grants for 18 named researchers and gives no total. The tanker count is Reuters' sources' count. Zhang's L[1/2] claim is mostly unchecked and slower than Pollard's rho at 256 bits. Anthropic's four results are Anthropic's own.

I reopened every cited source at its printed href, plus the bioRxiv API record and the paper.pdf in Zhang's folder.

- **Headline, farm bill.** "delays states' SNAP costs" claimed more than the bill does. The CRS summary (s4) and AP (s5) delay only the state share of *benefit* costs. The record's Al Jazeera entry says the increase in states' share of administrative costs, from 50% to 75%, stays in effect. The headline now reads "delays states' share of SNAP benefit costs by two years", in the h1 and in nb-meta. Roll call 317 (s3) confirms 88–9–3, Friday 18 December, and nine Republican nays.
- **Lin order (s6).** "states no dollar figure" was false. The order prints dollar figures: the plaintiffs' "over $7 billion" on p. 1, CALDAC's $2,644,806 on p. 4 and ARCHES's "up to $1.2 billion" on p. 6. What it lacks is a total for what it restores. It now "gives no dollar total". "Reinstates the grants only for a certified class" became "reinstates only grants naming a certified class of 18…", which follows orders 6–7 on p. 31 (the class is defined by being named on the grant applications) and pp. 25–26 (18 members). NBC (s7) confirms the department is "assessing its options for appeal".
- **Iran (s8).** The draft said "The strikes ran from Basra through Hormuz to the tanker Lilac off Djibouti", which counts the Lilac among the eight. The record says one of the eight was in the Gulf of Aden. The Reuters text at the printed URL introduces the Lilac with "In a separate incident". The record and the source disagree, so this goes to the orchestrator (below). Until then the sentence names only what Reuters lists as the latest attacks (Basra, Fujairah, the strait) and reports the Lilac fire and the Houthi suspicion next to them, without counting it in the eight. That edit stands whichever way the question is answered. Al Jazeera (s9) calls the blockade Rezaei means to break a "naval blockade", and the sentence now uses that word.
- **Zhang (s10, s11).** The README has no "Abstract" or "Verification status" section, so the locators now name its real sections. "Classical" is not in the README. It is in the abstract of paper.pdf in the same cited folder, and the first sentence now cites that. "Largely by OpenAI Codex" hung off the quotation ungrammatically. It is now "the work, done with OpenAI Codex", from the README's line that Codex "contributed substantially". The essay confirms 2^151 against 2^128. The commission's two required limits (only one of two theorems is Lean-checked, and no gain over rho at 256 bits) are both in the text.
- **Anthropic (s12, s13).** The page says the four tests are reported "in a preprint that we're also posting today", so the page's four and the preprint's four are the same set. The bioRxiv API returns the abstract ("verified four experimentally"), dated 18 December, version 1. Its first author is P. H. Yoon and Perry is the corresponding author, so the source label "Perry et al." is now "Yoon et al.".
- **wowser (s1, s2).** The ANDC entry matches the definition, Norton's claim, the Waterhouse line and the 1906 citation. "Claimed to have coined it, first aiming it…" stated the Council story as fact. It is now "saying he first applied it…", which keeps it inside Norton's account in his own verb. Merriam-Webster's "Did you know" note puts its 1899 first use in *Truth*, so both dictionaries point to Norton's paper. One sentence now says that.
- **Kinds.** All thirteen are classed correctly. s10 and s11 are both Zhang's, and s12 and s13 are both Anthropic's. Each is primary for its author's own claims, and the text never presents either pair as independent confirmation.
- **Hrefs.** All thirteen land on their sources. GitHub refused this session's proxy (403), so I read the folder from a clone of the public repository at the same path. bioRxiv rate-limited the fetch (Cloudflare 1015), and the API confirms the DOI and version. s4 is a raw BILLSTATUS XML file served as text/xml. It is the owning record and it holds the CRS summary, but a reader who clicks gets an XML tree. congress.gov returned 403 to me and to the researcher, so I left s4 as printed. A congress.gov bill page would serve a reader better if someone can confirm one.

Question for the orchestrator, with my working assumption: is the Lilac one of Reuters' eight? I am assuming the count is unsettled. The edited sentence holds either way. If the answer is yes, nothing changes in the text. If the commission wants the Lilac counted explicitly, that takes a confirmation the Reuters text does not give.

## Reads well

- Two items broke the series' two-to-three-sentence rule. The Lin item had four sentences and the Zhang item five. The Lin admission is now a relative clause on the first sentence. The Zhang README facts are regrouped: provenance in one sentence, then the Lean limit and the Pollard comparison together as the item's two limits.
- The 1906 *Truth* line had been cut at "without being shocked", with a period inside the quotation mark. That turned a sentence with a punchline into a flat statement. The voice guide asks the word item to print a source sentence in full, and the goddess is the one dry remark the material offers. The full sentence is back. "Reported" became "wrote", since the line is satire and not reporting. Shortening the dating sentence paid for the words.
- Nothing in the draft failed the placeholder test, and I cut nothing as filler. I found no commission or voice-guide wording carried into the text.
- Against the recent record: the headline does not lead with a count, and the dek is not the "X voted A, and Y says Z" build. The item headings were five present-tense clauses with the subject first, the same build as the last two editions. The Lin heading is now "Cutting grants over states' politics alone violated equal protection, a judge rules". It has a gerund subject and an attribution tag, and "alone" carries the holding on p. 17. The old heading, "A judge finds…", credited the judge with a fact the department had admitted.

## The experience

The page is text and word-card furniture only. A brief at 698 of 700 words has no room for a component, and none of the six items has a series or sequence that a table or timeline would show faster. I built the preview with `nb preview`. I could not capture screenshots because the Playwright browser is not installed in this checkout. No visual or furniture changed.

What the piece gives beyond its sources: six items, each held to the document that owns its figures. A reader learns that the Lin order restores grants for 18 named researchers rather than the $7 billion in the headlines, that the tanker tally is Reuters' sources' count, and that both technology claims come with their authors' own limits. This matches the original-work sentence in the handoff, and that sentence survives.

The headline still holds as the largest claim once it is narrowed to benefit costs.

## Edits

- h1 and nb-meta title: "delays states' SNAP costs" → "delays states' share of SNAP benefit costs".
- nb-meta words 691 → 698.
- wowser: "first aiming it in the City Council at" → "saying he first applied it in the City Council to".
- wowser: dating sentence → "Both dictionaries find it first in *Truth*, Merriam-Webster in 1899 and the Centre in 1900." The s2 locator now includes "Did You Know?".
- wowser: 1906 quotation restored in full, and "By 1906 … reported" → "In 1906 … wrote".
- Lin heading rewritten as above.
- Lin: admission sentence merged into the first sentence as a relative clause.
- Lin: "reinstates the grants only for … and states no dollar figure" → "reinstates only grants naming … and gives no dollar total".
- Iran: Lilac sentence rewritten so it no longer counts the Lilac among the eight. The s8 locator was updated.
- Iran: "US oil blockade" → "US naval blockade", as s9 says.
- Zhang: regrouped from five sentences to three. Codex credit reworded. "Not the √12 bound" names the unchecked theorem. s10 locators now name the README's real sections and paper.pdf's abstract.
- Anthropic: "calls all four experimentally verified" → "calls them experimentally verified".
- Source 13 label: "Perry et al." → "Yoon et al.".

Proof after edits: BLOCK 0, WARN 0, PUBLISHABLE, 698 words.

## Decision

approve. The argument stands, and every break was fixable from the sources. One question is open for the orchestrator: whether the Lilac belongs in Reuters' count. The text no longer depends on the answer.
