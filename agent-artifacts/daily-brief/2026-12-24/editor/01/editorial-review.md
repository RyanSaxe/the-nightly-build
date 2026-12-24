# Editorial review: daily-brief/2026-12-24 (editor/01)

## Correct

Thesis, from the draft alone: each item reports what its own document does,
separated from what is claimed around it. The claims under it are that the
Massachusetts stay pauses the Somali policy without deciding the case; that the
truce extension moves a date and no terms; that the SNAP order directs recovery
from states and says nothing about the bill's cost-share delay; and that the
octothorpe has competing firsthand coinage accounts and no settled coiner. Each
of these held against the documents.

I reopened every cited href as printed. All thirteen land on their source.
CNBC returns 403 to curl but opens in a fetch tool, as the researcher recorded.
Xinhua needed a retry over HTTP/1.1.

Breaks and fixes:

- **"Boston" in the headline and lead item.** The order (s4) gives only "United
  States District Court, District of Massachusetts" and "JOUN, D.J."; the
  complaint (s5) mentions Boston only as the International Institute of New
  England's headquarters. CourtListener's docket API needs authentication, so I
  could not check the docket. Following the commission, the headline now reads
  "A federal judge in Massachusetts", and the body uses the order's own title,
  "District Judge Myong J. Joun in Massachusetts".
- **GPT-6.2 Cyber's hardened-configuration figures.** The draft gave the 78.3% to
  75.4% figures as if they came from ExploitBench Plus. On OpenAI's page (s13),
  they come from a different evaluation, the ExploitGym tasks at maximum
  reasoning effort. That is also why the 78.3% baseline does not match the 82.7%
  ExploitBench Plus figure. The item now names ExploitGym, and the record's
  locator for T2 is wrong on this point. The numbers and the headline's 2.9
  points are unchanged.
- **The CB-2 quotation.** The draft stopped the quotation at "would need", so
  nobody could tell what the threshold concerns. Anthropic's sentence (s12)
  continues "to build a novel chemical or biological weapon". I restored the
  full clause without altering a word.
- **The SNAP order.** §2(a) reads "State negligence and fraud". The draft's "or"
  is now "and". The draft headline said Trump "orders states to repay". That is
  CNBC's framing, but the order itself directs the Agriculture Secretary to
  recover from states, so the headline now says "orders USDA to recover".
- **Asplund's message.** Houston's dagger footnote (s2) says Kerr "quotes" the
  message in his correspondence, not that he forwarded it. The wording now
  follows that.
- **Bessent's first name.** The handoff left it out as unsourced. NBC (s6) and
  AP (s7) both print "Scott Bessent", so it is back in, to match Greer's full
  name.

Headline and dek dates and figures checked against their owners: 8 January
(s4 ¶1, "through and including January 8, 2027"), 31 December (s4 ¶5), 10 July
2027 (s6, s8), 23 December (s4, s6, s7, s9, s11), 21 December (s12 availability
section; s13 dateline), 2.9 points (s13). Opus 5.6 and Sonnet 5.6 cost the same
as their predecessors (s12, pricing section). "More than 4,440" is the
administration's count, as the complaint attributes it (s5, ECF p. 21 and
¶125).

`data-nb-kind` audit: no changes. Xinhua stays primary because it is the state
agency carrying the Ministry of Commerce announcement, so it is inside the
authoring party. Carlsen is primary for his own testimony in Emmerson's
reproduction. Houston, NBC, AP and CNBC are secondary. The complaint is primary
for the plaintiffs' claims, and the item attributes those claims to the
plaintiffs. I also changed the CNBC locator from "Paragraphs 1–4" to the opening
paragraphs that hold the CRS projection and the cost-share delay, because the
delay sits beyond paragraph 4.

Narrowing: none. No claim was narrowed to avoid recording thin reporting.

## Reads well

Nothing in the draft failed the placeholder test. No sentence was lifted from
the briefing files or from the voice guide's quoted passages. The draft's main
fault for a reader arriving from a link was that the lead item named the
"Somali Refugee Removal Policy" without saying what it does. The second sentence
now gives the plaintiffs' account of it (refugees without green cards made
subject to removal), with the 4,440 count folded in. It stays attributed to the
plaintiffs.

In the GPT-6.2 Cyber item, "OpenAI released … OpenAI reports" now reads "It
reports". The draft headline "Removals under the Somali refugee policy wait for
briefing" is now "Somali refugee removals wait for briefing", the same claim in
fewer words.

The 700-word band counts the sources list and each citation marker. The
additions cost about 31 words, so I made matching cuts: "announced on 18
December" (the order's date, not needed for the item), "administrative" in the
stay's second mention (the dek already uses it), "at the 5.5 models' prices"
shortened to "at unchanged prices", "The terms stay as they were" shortened to
"The terms are unchanged", and small trims in the word item.

Against the recent record: no "X dies at N" or "Agency proposes" headline, and
the word card ends on Merriam-Webster's "of unknown origin", not a biography.
The dek does not use the 12-23 "own analysis estimates" mould. One near-echo
remains: the lead headline's "A federal judge in Massachusetts" sits close to
the 12-23 Buffalo item's "A federal jury in Buffalo". The commission supplied
that wording, and the body opens differently ("On 23 December District Judge"),
so I left it.

## The experience

This is a six-item brief with a word card and no visuals, and none of the items
has a comparison or a series that a table or chart would show faster than two
sentences. Nothing was added or cut. The weight is right: three sentences per
news item, and the two technology items each end on a figure. The article's
last sentence, the GPT-6 Cyber comparison, is a measurement, not a wind-down.

What the piece gives beyond its sources: it separates each document's own
effect from the reporting around it. A stay that decides no claims, a truce
extension with unchanged terms, and an order silent on the cost-share delay sit
beside a word whose coiners the record cannot settle. This matches the
handoff's original-work sentence. The headline, as the largest claim, now
states only what the order states.

## Edits

- Headline and nb-meta title: "A Boston judge" changed to "A federal judge in Massachusetts".
- Word item: "touch-tone keypad's # key"; "that colleagues John C. Schaak"; "credited supervisor Don MacPherson".
- Word item: "Kerr forwarded Keith Houston a message … that credits" changed to "Kerr quoted to Keith Houston a message … crediting".
- Somali heading: "Somali refugee removals wait for briefing".
- Somali item, first sentence: "On 23 December District Judge Myong J. Joun in Massachusetts barred …"; "in Boston" removed.
- Somali item, second sentence: rewritten to state the plaintiffs' account of what the policy does, with the 4,440 count and the three claims.
- Somali item, third sentence: "The stay decides none of those claims".
- Trade item: "Scott Bessent"; "due to expire 10 January"; "The terms are unchanged:".
- Farm heading: "Trump orders USDA to recover improper SNAP benefits from states".
- Farm item: "benefits improperly issued through their negligence and fraud" (order §2(a) wording).
- Opus item: "at unchanged prices"; CB-2 quotation completed with "to build a novel chemical or biological weapon".
- GPT-6.2 Cyber item: "It reports … ExploitBench Plus cases"; hardened figures attributed to "its ExploitGym tasks"; "cut its success rate".
- Sources: s5 locator now gives the 4,440 figure at ECF p. 21 and ¶125 (was "near p. 20"). s10 locator now names the CRS projection and cost-share delay; s13 locator now names ExploitBench Plus results and the ExploitGym standard and Hardened configurations.
- `nb stamp`: 698 words, 13 sources, 3 min. nb-meta model stays "Claude".

## Decision

Approve. Every break was fixed in place from the sources and the record, and
the argument holds. Proof: BLOCK 0, WARN 0, PUBLISHABLE at 698 words.
