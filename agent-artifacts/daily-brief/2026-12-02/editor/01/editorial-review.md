# Editorial review: daily-brief/2026-12-02 (editor/01)

## Correct

Thesis, from the draft alone: Congress has sent Trump the permitting overhaul, and the brief's own work is on the 13 November ground stop, where the FAA administrator's oral cause, L3Harris's written cause and Bedford's written testimony (which names none) sit side by side. Under it: Schumer keeps the Senate Democratic leadership on an anonymously sourced 38-12 count; ty reaches 1.0 on vendor figures; AT Protocol Spaces opens a public beta; podsnappery is Dickens's coinage.

I reopened every cited page with curl on 2 December and read past the quoted passages. All printed quotations match their pages. What broke:

- Ground stop. ABC reports Bedford called the bad installation the "preliminary root cause", and the draft said flatly that it "caused" the stop. Restored "preliminary". The draft's lead sentence also never said which ground stop. It now names 13 November. The halt on router installations comes from ABC but was cited to the written testimony (source 7), with a locator note admitting it. It now cites ABC (source 5). L3Harris's statement says "the investigation revealed", reached with its suppliers and the FAA, not that L3Harris alone found it. Changed "it found" to "the investigation found".
- Spaces. The draft set the August alpha post's caveat ("access control not confidentiality") against the beta post's silence, which suggested the beta had dropped the caveat. The beta post says the beta "looks much different" from the alpha, so the alpha post is the wrong owner, and the current Spaces specification (atproto.com/specs/space, introduction, second paragraph) still says space data is "not end-to-end encrypted (E2EE), and does not provide cryptographic guarantees of confidentiality." That gap was invented. I replaced the sentence and source 11 with the specification. The claim cited is the same, and the owner is now current.
- August 1864. Confirmed against a primary: the University of Victoria facsimile of the original part on the Internet Archive (mutualfriend_04) has the wrapper "No. 4. AUGUST, 1864" and chapter XI "Podsnappery" at p. 97. That facsimile replaces Wikipedia (secondary) as the source for the date. Sources are renumbered so the facsimile is source 2.
- Pronunciation. The draft printed /ˈpäd·snap(ə)rē/: it dropped Merriam-Webster's optional-stress parentheses, replaced its ¦ with a middle dot and wrapped the result in IPA slashes, which this notation is not. It now prints Merriam-Webster's respelling exactly, between Merriam-Webster's own backslashes: \(ˈ)päd¦snap(ə)rē\.
- Schumer. The draft gave the tally's anonymous origin but did not tie it to AP in the sentence. It now reads "AP's 38-12 count comes from three people familiar with the outcome", which is AP's wording. "Not all 56 Democrats voted" read as though 56 sit now. AP's 56 is next year's caucus. I cut the sentence for length rather than fix it. AP's "majority leader for the next Congress" is added as the consequence the item lacked.
- Permitting. Vote, date, the Goldfuss quarter figure and the Trump quote all check against NPR. Source 4 now points at NPR's own page instead of the KPBS republication of the same article.
- ty. "Cold" was the researcher's word. Astral says "without caching", and the item now uses Astral's phrase.

Data-nb-kind audit: L3Harris, the testimony, Astral, both AT Protocol pages, the Dickens text and the facsimile are primary for what they are cited for. NPR, ABC, AP and Merriam-Webster are secondary. The FAA item's ABC report and the earlier CNBC report share one origin, Bedford's testimony, and only ABC is cited.

Currency at read time (2 December): searches turned up no report that Trump has signed the bill and no later development on the Schumer vote. Duffy's Senate Commerce hearing on the ground stop is set for 10 a.m. ET today. I found no coverage of what he said, so the FAA item stands as of 1 December.

## Reads well

No sentence failed the placeholder test, and nothing traced to the commission or to the voice guide's passages. The draft's items are plain and attributed, and that is the register the guide asks for. I cut for length: the 700-word ceiling had to absorb the added qualifiers. Cuts were the Schumer non-voter line, ty's two geometric-mean ratios, "while it investigates" and "to speed energy and infrastructure projects". The ty closer is shorter.

The headline was NPR's own headline reworded ("a permitting bill that has split environmentalists"), and the item never showed environmentalists on both sides. It now states what NPR reports in its own voice and the item attributes: the overhaul scales back environmental protections. It avoids the court-halts, threshold-count and ", X reports" shapes the commission lists. The dek does not name an official's reasoning, so it differs from the recent deks.

## The experience

The page is six short items and needs no component. It shows something the sources do not: the FAA's preliminary oral cause, the contractor's written cause and the written testimony's silence, each pinned to its owner, and the vendor and anonymous figures labelled as such. The writer's original-work sentence says the same and holds up.

## Edits

- Headline and nb-meta title: "House sends Trump a permitting overhaul that scales back environmental protections".
- Pronunciation: Merriam-Webster's respelling printed exactly, \(ˈ)päd¦snap(ə)rē\.
- Word note: date sentence recast and cited to the August 1864 facsimile; "by his name" to "after him".
- Source 3 (Wikipedia, secondary) replaced by the Internet Archive facsimile of No. 4, August 1864 (primary); sources 2 and 3 swapped to keep citation order.
- Permitting: NPR's characterization added with attribution; "told NPR" to "said"; source 4 moved from KPBS to npr.org with a new locator.
- FAA: "caused" to "was the preliminary root cause of the 13 November nationwide ground stop"; L3Harris "it found" to "the investigation found"; installation halt cited to ABC (5); "while it investigates" cut; source 7 locator trimmed.
- Schumer: majority-leader consequence added; tally attributed to AP's sources in the sentence; non-voter sentence cut.
- ty: "cold" to "without caching"; geometric-mean ratios cut; closer tightened.
- Spaces: alpha-post comparison replaced by the specification's statement; source 11 now atproto.com/specs/space.
- Ran nb stamp: 697 words, 11 sources. Proof: BLOCK 0, WARN 0, PUBLISHABLE.

## Decision

approve: every break was fixable from the opened sources, and the argument stands.
