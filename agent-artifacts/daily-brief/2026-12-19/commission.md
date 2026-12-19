# Commission: daily-brief/2026-12-19

Authorized by `nb duty` for 2026-12-19 (Saturday): rolling series, slug `2026-12-19`, reason "selected UTC date is unpublished". One article. Template `brief`. Strict word band 300–700; exactly six items; at least six sources.

## The assignment

Six items in the series order: Word of the Day, three News items, two Technology items. The edition runs alongside a Feature and a Reinforcement Learning lesson (stage 6, bandits and UCB). Neither touches US news, so no overlap to manage there; do not choose a technology item about multi-armed bandits or exploration algorithms.

Item selection is delegated to the researcher under these rules, and the researcher's selection stands unless the editor finds it fails them:

- News: the three most important US developments reported 17–19 December 2026 (UTC), judged by consequence, not by attention. A New York-area or international story displaces a national one only on importance. On a running story, report only what changed in the last two days.
- Running stories already led recent editions (Epstein files law and override on 17 and 18 December; the fiscal 2027 defense authorization votes on 18 December; the Census migration estimate on 18 December). Each can return only for a new development since 18 December, and none can be the lead merely because it led before.
- Technology: two developments from roughly 16–19 December: a release, a capability, a research result. The last edition covered Mistral 5 Flash/Nano open weights and Thinking Machines' Inkling Interaction; do not repeat those.
- Word of the Day: a word with a documented origin story, preferably a coinage with a known inventor or a traceable first use, that most well-read people have not met. Words already used in the last month, which cannot recur: frumious, grue, sprezzatura, snowclone, soliton, grawlix, aphantasia, dord, smellfungus, panjandrum, bovarism, boojum, ambigram, podsnappery, thagomizer, retronym, zeitgeber, cryptomnesia, psephology, psittacism, pantisocracy, hypnopompic, exaptation, zemblanity, bardolatry, deepity, Pickwickian, ansible, tontine, clerihew. The last two words came from literature (clerihew) and finance history (tontine); prefer a word from a different domain.
- One strong source per item, the underlying record where it can be opened (roll call, court order, agency release, model card or paper). A second source only when the first is disputed or cannot settle the claim. Attribute unverified claims.

## Headline and dek

The headline states the lead news item's finding, subject and verb first, per `spec/headlines.md`. The dek adds what the headline leaves out.

Recent display habits to break (from the last five editions): deks built as "X voted A on Thursday, and Y says Z" (the comma-and clause two days running); headlines leading with a count ("Only six Republicans…"). Item headings in the last two editions were short past-tense noun-led labels; vary their build.

## Roles

- writing-coach 01: model claude-sonnet (capable), effort low.
- researcher 01: model inherit (orchestrator's model), effort high.
- writer 01: model inherit, effort medium.
- editor 01: model inherit, effort high, required.

## Decisions after research 01

- The researcher's six selections stand: wowser; farm bill (lead); Thakur v. Trump equal-protection ruling; Iran tanker attacks; Zhang's ECDLP preprint; Anthropic's Claude Conjectures.
- Iran: attribute the count of at least eight to Reuters and its maritime security sources, and do not place all eight in the Strait of Hormuz. Note the disputed Gulf of Aden attack if the count is given. If a sentence would need the disputed count to carry it, use what UKMTO-sourced reporting supports instead.
- Thakur v. Trump: no dollar figure. The order covers the certified class; do not repeat "$7 billion" or "$1.2 billion" as what the order restores.
- Farm bill: no "$1.4 trillion" figure (unverified).
- Zhang preprint: state that only one of two theorems is Lean-checked and that, by the author's own account, it does not beat Pollard's rho at 256-bit sizes.
- Claude Conjectures: every figure is Anthropic's claim; attribute it. The paper is produced with Claude; report it plainly, without praise.
- wowser: Norton's claim of coinage is disputed; say "claimed" and give the dictionary centre's position.
- Decision on the writer's question: no in-text Claude disclosure in item 6. The nb-meta records harness and model; the item attributes every figure to Anthropic.
