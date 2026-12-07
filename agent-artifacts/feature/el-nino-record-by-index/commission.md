# Commission (pre-slug): feature, 2026-12-07

Authorized by `nb duty` for 2026-12-07 (open section, no commission queued). Template `article`, strict, 600-1,200 words, 2-4 flex sections, at least 5 sources. Writer effort high.

## Topic selection (delegated to researcher 01, decided by orchestrator)

The orchestrator has not fixed a topic. Researcher 01 scouts, selects the single strongest topic under the criteria below, records two runners-up, and researches the selection in full. The orchestrator accepts or overrides the pick when evidence returns and then fixes the slug.

Criteria, from the series prompt and the press:
- A reason to read it now: a primary document, dataset, paper, report, filing or release dated roughly 30 November to 7 December 2026.
- Enough firsthand material that the main point can be shown: published data that can be charted, a mechanism that can be drawn, events that can be put in order, or rival positions that line up.
- An original contribution: something the piece can do with the sources that the sources did not do (a recomputation, a comparison across documents, a reconciliation of figures).
- The reader holds CS and mathematics degrees and builds ML systems in production, and is widely read; the topic need not be AI.

## Balance against recent features

The last fifteen features skew toward AI evaluation, AI hardware and AI finance (debate vs sampling, Trainium3SR, Epoch inference index, MLPerf GRPO, LLM novelty hedging, Anthropic lattice attack, AI buildout debt, Microsoft 365 outage, TOP500). Prefer a subject outside AI and computing hardware today: science, medicine and public health, economics, energy, infrastructure, law, space, mathematics. An AI topic is acceptable only if it is clearly the strongest story of the week by these criteria.

Do not repeat: Qwen debate vs self-consistency; Cohen-Lenstra 5-torsion; Trainium3SR; Gaia DR4 epoch data; Swedish AI-guided breast MRI trial; Anthropic quantum lattice algorithms; LLM novelty reporting; UNAIDS HIV data gaps; MLPerf GRPO; Microsoft 365 outage; FeMoco classical vs quantum; Open Doors enrollment; Epoch inference index; TOP500 ageing; AI buildout debt; US measles elimination; Thomson Reuters v. Ross; Sunday Ticket damages; prediction markets state line; redistricting ballot measures.

## Neighbours in this edition

- Daily brief 2026-12-07 picks three US news items and two technology items from 5-7 December. If the feature topic is also a brief-sized news item, the orchestrator will drop it from the brief.
- Reinforcement learning lesson: baselines for REINFORCE (no overlap expected).

## Orchestrator decision (after researcher 01)

Topic accepted: the 2026 El Niño is a record on the ONI, which NOAA retired from official monitoring on 1 February 2026, and ranks fourth on the RONI that NOAA uses now; the WMO's 3 December "strongest El Niño since 1950" release names no index. Slug: `el-nino-record-by-index`. The evidence record is `researcher/01/evidence.md` (copied unchanged from the pre-slug scout directory).

The original work: rank every El Niño since 1950 on the CPC tables (ONI and RONI, old and new ERSST versions), show where the rank flips and why, and compute what December must reach for CPC's own RONI record line, against the record month.

Decisions:
- Publish tonight. Do not wait for CPC's 10 December discussion. State CPC's 12 November odds as dated, against the 3 December data, and say October and November values are provisional and the October-December outcome is unknown until early January.
- The SOI comparison is the paper's own check, not NOAA's; present it as such, or cut it if space requires. It is optional.
- The fair statement of the "absolute index" side rests on the WMO and UN wording; state it in their words. Do not invent a named proponent.
- Four visuals are supported by the record; the writer picks two to four. A drawing of the mechanism (the Niño-3.4 box and the RONI's subtraction of the tropical mean) is preferred to plain bars where it carries the point, per `press/editorial.md`.
- The daily brief in this edition will not cover the WMO release or ENSO.

## Production

Roles: writing-coach (low), researcher (high, done), writer (high), editor (high). All on the orchestrator's model (inherit).

## Recent patterns to break (for writer and editor)

- Recent feature deks frequently open with an attribution frame ("In Guy Zyskind's preprint, ...", "On SemiAnalysis's estimates, ...", "By Anthropic's own count, ...", "Among the 1,315 women ..."). Open this dek another way.
- Several recent headlines are "Organization + says/averages/offers + finding" ("Microsoft says...", "Epoch averages...", "A DeepMind preprint offers..."). Prefer a headline whose subject is the event or the number itself.
- Recent deks often stack a second clause with "and" plus a contrasting figure ("..., and UNAIDS's figures ... run from 13% to 38%"). Do not build the dek as figure-and-contrasting-figure.
- (after editor 01) The editor found the live ERSSTv5 ONI table ends at April-June 2026, not May-July as researcher/01 recorded. The article now says 'ends in mid-2026', true either way; no further research ordered.
