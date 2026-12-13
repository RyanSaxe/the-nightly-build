# Editorial review: daily-brief/2026-12-13 (editor/01)

## Correct

From the draft alone: six items, each reporting one change from the past two days. The lead is that the D.C. Circuit, 2-1, kept in place the injunction stopping Hegseth's censure of Sen. Mark Kelly and the Navy's review of his retired rank and pay. The government conceded the retaliation, and the majority held the punishment incompatible with the First Amendment. Under it: the House passed the farm bill 376-43; Trump signed H.R. 1520; HashiCorp confirmed that customers were reached through HCP Terraform, which remains suspended; Zyphra released an open model that drafts and verifies its own tokens in a single pass; and Shaw coined bardolatry in 1901.

I reopened every source the article cites and read past the quoted passages. All twelve printed hrefs resolve to the source. The HashiCorp thread redirects from the "december-8" slug to the "december-11" slug of the same topic ID and serves the bulletin.

- **Bardolatry.** Broken on one detail. The draft said Shaw "ends the paragraph two sentences later" after "idolaters of the Bard". In the 1901 Stone edition (archive.org OCR, pp. xxxi–xxxii) "So much for Bardolatry!" is the fifth sentence after that one, and it closes the paragraph. The evidence record makes the same mistake ("Two sentences before"). I took the count out and did not substitute another number. The sentence now reads "closes the same paragraph with". The 1901 date, the heading "Better than Shakespear?", the names Daly and Irving, and Wikipedia's OED-backed coinage all held. "Actor-managers" did not fit Daly, who was a manager and not an actor. The replacement describes what Shaw holds against both men: they cut the plays for their stages ("arranging Shakespear's plays for the stage", "a version of King Lear so mutilated").
- **Kelly v. Hegseth.** The quotations held against the opinion PDF: "does not deny that it retaliated…" on p. 4, "incompatible with the First Amendment" on p. 4, and the dissent's opening. Two fixes. The draft said the court "ruled… that Hegseth may not censure" Kelly. The appeal was from a preliminary injunction, and the court affirmed that order, so the item now says it "upheld a preliminary injunction barring" both actions. The dissent was paraphrased as Henderson "would let the political branches punish". She states it as settled constitutional power, so the item now quotes her sentence in full. Hegseth's "See you at the Supreme Court" matches AP via OPB.
- **Farm bill.** The Clerk's XML for roll 355 gives R 168–43 and D 207–0, which holds. Roll Call supports fiscal 2031, the two-year SNAP penalty delay, the committee-staff figure of nearly $11 billion over the first decade, "last comprehensive farm bill… 2018", and Thune's pledge to "take it up next week". The draft said "it runs through fiscal 2031" without naming what runs. The item now names Roll Call's programs.
- **H.R. 1520.** The signing date, the full-year accounts and the 19 March 2027 date match the White House notice. "So that deadline falls to them" made the PBS/AP line about Democrats controlling both chambers into a claim about who owns the deadline. Now it says only that the deadline arrives after Democrats take control in January.
- **HCP Terraform.** Checked every clause against the 7, 8, 9 and 11 December blocks of HCSEC-2026-64: "small subset", customers notified, suspended since 9 December, no restoration date, self-managed products out of scope, CI activity found on 5 December, lock files, and avoiding automated upgrades. The record's Limits section owns "has not said whether the two are connected". No change.
- **Zyphra.** The point you flagged. Zyphra does use the term. The blog has a section titled "Single-forward self-speculative decoding", the model card's Decoding row says "Single-forward self-speculative", and the card is tagged speculative-decoding. The writer's label was correct, but it was the writer's paraphrase. The item now names the mechanism in Zyphra's own words and cites the card for "no separate draft model", which is the card's own phrase. The figures held: 8.8B total and 1.3B active, Apache 2.0, 10 December, up to 2.1x for one request on a B200 with the output distribution unchanged, and 1.4x at 128 concurrent requests. I added the section and table to the two locators.

Data-nb-kind audit. Twelve sources, and each label matches its author: the court, the Clerk, the White House, HashiCorp and Zyphra are primary for their own documents. AP appears twice, once through OPB and once through PBS, but on different items, so the article never counts it as two independent authors. The two Zyphra sources are one author. Both are correctly marked primary, and the speed figures are attributed to Zyphra in the prose.

## Reads well

No sentence failed the placeholder test, and none was lifted from the briefing files or the voice guide's quoted passages. Commission phrasing checks: the dek does not use the comma-joined or "While" pattern. The headline uses an event verb ("keeps"), not "X says Y". "No signature on record" and "as of early Saturday" do not appear. Neither technology item ends on an absence. HashiCorp's ends on its advice and Zyphra's on the concurrency figure.

Changes for reading:
- In the Zyphra item, three of the four sentences opened on "Zyphra" once the term was attributed. The last one now opens on the hardware ("On one Nvidia B200") and says what the speedup is measured against.
- The farm bill's comma-joined closing pair is now two sentences.
- The new Daly and Irving clause gives the word its irony on the page: the worshippers were the men who cut the plays. The draft left the reader to supply that.

Edge sentences, read alone: every item opens on actor, verb and date, and closes on a fact. The article's last sentence is Zyphra's 1.4x figure, which states a limit rather than drawing a moral.

## The experience

The page renders cleanly at 1280 px in the light theme and at 390 px in the dark theme, with no horizontal scroll. At phone width, "376-43" in the farm-bill heading broke across two lines at the hyphen. Both vote-count headings now use non-breaking hyphens. A brief has no room for a figure. The Zyphra throughput chart would show the falloff from 2.1x to 1.4x, but the sentence already gives both ends of it. The piece adds this to its sources: each change sits in one place and is pinned to the document that made it, with the government's concession from the opinion itself, a HashiCorp timeline drawn from four dated bulletin blocks, and Zyphra's speedup together with its own limit. The writer's original-work sentence says much the same, and both versions hold up. The headline's largest claim, that the court keeps Hegseth from cutting Kelly's rank, holds up against the injunction the court affirmed.

## Edits

- Word: "calls the actor-managers Augustin Daly and Sir Henry Irving … then ends the paragraph two sentences later" became "calls Augustin Daly and Sir Henry Irving, who cut Shakespeare's plays for their stages, … and closes the same paragraph with".
- Kelly: "ruled on Friday that … may not censure … or have the Navy revisit" became "on Friday upheld a preliminary injunction barring … from censuring … or having the Navy revisit".
- Kelly: Henderson's paraphrase "would let the political branches punish" became her full quoted sentence.
- Farm bill: "it runs through fiscal 2031" became "it extends Agriculture Department farm, nutrition and conservation programs through fiscal 2031".
- Farm bill: "at nearly $11 billion over a decade by committee staff's estimate" became "which committee staff estimate will cost nearly $11 billion over a decade".
- Farm bill: the comma-joined last sentence is now two sentences, with "pledged a vote" changed to "pledged to take it up".
- H.R. 1520: "so that deadline falls to them" became "The deadline arrives after Democrats take control of both chambers in January."
- Zyphra: "which is speculative decoding with no separate draft model" became "Zyphra calls this single-forward self-speculative decoding, and it needs no separate draft model", now cited to both s11 and s12.
- Zyphra: the speed sentence opens on the B200, names autoregressive decoding as the baseline, and keeps the attribution to Zyphra.
- Sources: s11 locator gained "Single-forward self-speculative decoding". s12 locator gained "Model information".
- Headings: non-breaking hyphens in "2‑1" and "376‑43".
- Restamped at 687 words and 12 sources.

## Decision

approve. Every claim now matches its primary, the one miscount is gone, and the proof with links returns BLOCK 0, WARN 0, PUBLISHABLE.
