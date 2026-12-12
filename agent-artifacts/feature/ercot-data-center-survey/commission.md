# Commission: feature/ercot-data-center-survey

Run date: Saturday 2026-12-12 (scheduled). Template: article. Strict word band
600–1200, 2–4 flex sections, at least 5 sources.

## The assignment

- Subject: ERCOT's *Data Center State and Community Impact Report 2026*, dated
  10 December 2026, prepared with the PUCT and the TWDB after Governor Abbott's
  letters of 3 August and 14 September 2026. It summarises a mandatory request
  for information sent to developers of proposed data centers in the ERCOT
  region.
- Angle to test: the survey is the first developer-by-developer count of what
  Texas data-center projects say they will draw, and the same filing shows how
  little of it is firm. The headline demand is about twice ERCOT's record peak;
  most of the on-site generation that would make sites "self-powered" is
  backup; most facilities have no contracted end user. The piece separates the
  report's measures (requested grid demand, gross peak, on-site nameplate) and
  shows what each one says. If the evidence does not support this angle, the
  researcher says so and the angle changes.
- Visuals, to be chosen by the writer from what the record supports: requested
  peak by year against the record peak; on-site capacity split by role and
  fuel; the count of sites from all respondents down to those claiming no net
  grid draw, or the contracted-customer split. Charts come from the report's
  own tables through `nb chart`; a captured figure from the report through
  `nb asset` where the original shows the point best.
- Boundary: this is a grid and load-forecasting story. The paper ran
  "Data-center studies agree on wholesale costs and split on household rates"
  (6 November) and "Supplier orders outweigh credit guarantees nearly four to
  one in four AI firms' filings" (19 November). Do not revisit household prices
  or AI financing. Water use gets at most a sentence unless the record makes it
  central.
- Context the piece may need, if sourced: ERCOT's record peak and its own
  long-term load forecast or large-load interconnection queue, for scale; what
  Texas SB 6 (2025) requires of large loads, if the report relies on it.

## Decisions

- Topic chosen by the orchestrator from four scouted candidates (scout notes
  at `researcher/01/scout-notes.md`); chosen because the primary document is
  146 pages of first-hand figures and supports several drawn visuals.
- Models and effort: writing coach at low effort, researcher at high effort and
  writer at high effort on the default capable model; editor at the
  orchestrator's model at high effort (`nb production-policy`).
- The Daily Brief for the same date is told to leave this report out.

## Recent patterns to break

Recent feature headlines lead with an institution and a measured result, often
with a number ("Offshore turbines counted from orbit have stayed within 4% ...",
"Epoch averages GB300 leads of 8× to 217× into 25×"). Recent deks often open
with a participial or prepositional phrase ("Summed at the ratings ...",
"Sorted by the price each one measures, ...", "Changed one at a time, ...").
Recent first sections have been one-line verdict headings with no furniture
("Both Commons claims check out", "Every fix is a gVisor patch", "The newest
paper reports a share of a price rise"); vary that. Avoid ending on what a
future filing or decision "will" show.

## Angle, revised after researcher/01

The researcher's record narrows three claims and adds context; these
decisions replace the earlier angle where they conflict.

- Not "most on-site generation is backup": about half (93.2 of 185.0 GW) is
  backup, and 86% of on-site generating capacity is still in planning. The
  site counts (256 with enough nameplate for their peak, 51 with enough
  primary generation, 14 expecting no grid draw) carry the self-supply point.
- Not "no contracted end user": the RFI asked whether end users are known
  (F-1d); 286 of 429 facilities, holding 61% of requested demand, answered no.
  Use the question's own wording.
- Not "the first developer-by-developer count": "the first public,
  developer-attested" count, if a framing is needed at all.
- The survey is smaller than the utility-reported 2032 data-center figure
  (235.9 GW) in ERCOT's April preliminary forecast, which ERCOT itself judged
  too high. The piece should place the survey among ERCOT's own measures and
  say what each check (Batch Zero's site-control and financial-security test,
  realization of approved loads at 44–54%) does and does not establish. The
  finding the piece builds toward: site control and money are firm for most
  projects; customers and on-site generation mostly are not. If the writer's
  reading of the record lands somewhere else, ask me.
- No independent analysis of the report exists yet; do not manufacture
  reaction. The PUCT takes it up on 17 December; mention only if it carries
  something, and do not end on it.

## Appendix: scout notes

The researcher/01 brief points at `researcher/01/scout-notes.md`. The artifact
layout allows only the brief and evidence in that folder, so the notes the
researcher received are kept here verbatim instead.

### Feature scout — Saturday 2026-12-12

Brief: five-minute Feature (600–1200 words, 2–4 visuals, 5+ sources) on a primary
document released ~3–12 Dec 2026. All four candidates below avoid the
recently-covered list. Primary documents were opened and read unless noted.

---

#### 1. `ercot-data-center-survey` — Texas asked every data-center developer what they want from the grid

**Angle:** A mandatory survey of 429 proposed Texas data centers (93% response
rate) asks for 177.4 GW of grid demand, twice ERCOT's all-time peak. The same
filing shows most of that demand is unverified and two-thirds of facilities have
no contracted customer, so it is the clearest public look yet at how much of the
AI power buildout is real.

**Primary document (opened, text extracted):**
- ERCOT (with PUCT and TWDB), *Data Center State and Community Impact Report
  2026*, dated 10 Dec 2026, 146 pp. —
  https://www.ercot.com/files/docs/2026/12/10/ERCOT-Data-Center-State-and-Community-Impact-Report-2026-.pdf
  - Commissioned by Governor Abbott's letters of 3 Aug and 14 Sep 2026. The RFI
    went out 14 Sep and responses were due within 28 days. The snapshot is
    October 2026.
  - Key figures from the executive summary:
    - Peak and energy: 2032 gross peak demand of 184.3 GW against a record peak
      of 91.1 GW (22 Jul 2026). About 131 GW is sought by the end of 2028, and
      demand would reach about 1,100 TWh in 2032 against 488 TWh for all ERCOT
      customers in 2025 (and 1.7× LBNL's 2030 projection for all US data
      centers).
    - On-site power: 185 GW of on-site nameplate capacity, of which about 93 GW
      is backup (71 GW diesel) and only about 60 GW is primary generation. 51
      sites could cover their own peak and 14 expect no net grid draw.
    - Location and efficiency: the West zone holds 41% of requested demand.
      Median design PUE is 1.38.
    - Water: 4.4 bn gal/yr withdrawn, about 0.1% of Texas use. Nine sites account
      for about two-thirds of withdrawals.
    - Customers and ownership: two-thirds of facilities have no end-use customer
      under contract (35% of Large Loads have one, against 11% of Medium Loads).
      54% have changed hands or expect to.
  - The Key Caveats section says the figures are self-reported, unverified, not
    an ERCOT forecast, and "overstates what will connect".

**Visuals supported:**
- (a) Bar or step chart: requested gross peak by year to 2032 against the 91.1 GW
  record peak line (Fig. B.1.1).
- (b) Stacked bar of the 185 GW on-site nameplate split into backup, primary and
  other, which shows that "self-powered" mostly means diesel (Fig. B.3.3).
- (c) Funnel: 429 sites → 51 able to self-supply → 14 with no net grid draw;
  alternatively, the contracted-customer split.
- (d) Optional map of requested GW by load zone.

**Sources for 5+:** ERCOT report; ERCOT historical peak data; LBNL 2024 US data
center energy report (cited in the filing); Texas SB 6 text (the curtailment
rule); Bloomberg, 11 Dec ($167 bn on-site power), or local coverage (KRIS-TV).

**Risk:** Low on sourcing, since the 146-page primary document has its own
figures. Overlap: "AI buildout debt" was covered recently, so frame this as
grid physics and speculative interconnection demand, not finance. Watch the
numbers: requested grid demand (177.4), gross peak (184.3) and nameplate (185)
are different measures, and the report itself warns against conflating them.
Secondary claims, such as Factrail's "61% of demand with no customer", are not
in the executive summary text. Use ERCOT's "two-thirds of facilities" figure
instead.

---

#### 2. `world-malaria-report-2026` — The 2025 malaria milestones were missed; the report shows by how much

**Angle:** WHO's World Malaria Report marks the 2025 checkpoint of the 2016–2030
strategy. It reports 287 M cases and 634 k deaths, incidence of 64.2 per 1,000 at
risk (more than four times the milestone), 38% of needed funding, and
artemisinin partial resistance spreading to 10 African countries.

**Primary documents (opened):**
- WHO report landing page, 9 Dec 2026 —
  https://www.who.int/teams/global-malaria-programme/reports/world-malaria-report-2026
  (links the full PDF on IRIS, the executive summary, Excel annexes, and an
  interactive data explorer for 2000–2025).
- WHO news release, 9 Dec 2026, "Malaria gains under pressure as disease changes
  and progress slows" —
  https://www.who.int/news/item/09-12-2026-malaria-gains-under-pressure-as-disease-changes-and-progress-slows
  - 287 M cases and 634 k deaths, of which 464 k (73%) were children under five.
  - Incidence of 64.2 per 1,000 at risk, more than four times the 2025 milestone.
  - US$3.55 bn available, 38% of need.
  - Partial artemisinin resistance confirmed or suspected in 10 African countries
    (up from 8). Insecticide resistance in 49 countries. *An. stephensi* found in
    9 African countries.
  - Vaccines in 25 countries. 2.5 bn cases and 15 M deaths averted since 2000.
    Endemic countries fell from 108 to 80.
- Full PDF and annexes not yet opened. The writer should pull the incidence and
  mortality time series from the Excel annex.

**Visuals supported:**
- (a) Line chart of incidence per 1,000 at risk, 2000–2025, against the
  GTS milestone path (the gap is the story).
- (b) Funding-available against funding-needed bars over time.
- (c) Map or dot chart of the African countries with artemisinin partial
  resistance (8 → 10) and the *An. stephensi* spread.
- (d) Deaths by age, with the under-5 share.

**Risk:** Strong data and fully open. The weaker side is audience fit (less
direct for ML builders) and adjacency to the recently covered UNAIDS data (also
global health, also off-track targets). The secondary press disagrees on
figures (one outlet reported 282 M and 610 k), so use the WHO figures only. An
annual report is "predictable" news, so the hook must be the 2025-milestone
verdict.

---

#### 3. `getty-stability-appeal` — UK appeal court: Stable Diffusion's weights are not a copy of the photos they were trained on

**Angle:** The Court of Appeal unanimously dismissed Getty's last copyright
theory against Stability AI. Weights that contain no substantial copy of a work
are not an "infringing copy", and "article" in the secondary-infringement
provisions means a tangible object. That leaves model distribution in the UK
largely outside copyright, on a fact pattern (Getty conceded there was no
memorisation) that the court stressed is narrow.

**Primary document (opened, full text extracted, about 25k words):**
- *Getty Images (US) Inc & Ors v Stability AI Ltd* [2026] EWCA Civ 1599, Moylan,
  Arnold and Meade LJJ. Handed down 10 Dec 2026, heard 11–12 Nov 2026. Copy
  hosted at
  https://chatgptiseatingtheworld.com/wp-content/uploads/2026/12/Getty-Images-v.-Stability-AI-file_3D7A0B9E-6190-41DF-B3AE-0C4A9CE39521.pdf
  (released to the National Archives. The writer should cite the
  caselaw.nationalarchives.gov.uk URL once found.)
  - Para 2: "Getty accept that the Model does not contain any copy of the whole
    or any substantial part" and "it is not suggested that the Model has
    'memorised' any of the Copyright Works, whether as a result of overfitting
    or otherwise". It also says different claims on different facts might lead
    to different outcomes.
  - The court overturned the High Court on two points. On Issue 1, "article"
    means a tangible object. On Issue 3, Stability did not distribute in the UK.
    On Issue 2, the "infringing copy" point, the court affirmed.
- Supporting: chatgptiseatingtheworld.com summary (10 Dec); the High Court
  judgment [2025] EWHC 2862 (Ch); 2d Cir. *In re OpenAI Copyright Litig.*,
  No. 25-1756 (4 Dec 2026, DMCA standing) on Justia.

**Visuals supported:**
- (a) Claims funnel: what Getty pleaded in 2023 (training, outputs, secondary
  infringement, trademark) → what survived trial → what survived appeal.
- (b) Mechanism diagram: training images → gradient updates → weights, with
  where the copy question attaches (and where memorisation would change the
  answer).
- (c) Comparison table: UK (Getty, CA 2026) against US (*Bartz v Anthropic*,
  *Kadrey v Meta*, the 2d Cir. OpenAI DMCA ruling) on the question each court
  actually decided.

**Risk:** Contested and legal-heavy, so it needs a careful writer to avoid
overclaiming ("training is legal in the UK" is wrong, because training happened
outside the UK and was not before the court). There is little published data,
so the visuals are mostly diagrams and tables. Getty may seek Supreme Court
permission. The official National Archives URL was not located in this pass.

---

#### 4. `benchmarks-first-exam` — Of 4,631 new AI benchmarks this autumn, one asked a question nobody could already answer

**Angle:** A census of 33,735 benchmark-related records (Jul–Nov 2026) puts each
new benchmark on a 13-level difficulty ladder. It finds that 74% still grade a
single fixed answer and that the field keeps building harder exams for answers
it already holds, which matters to anyone who picks models by leaderboard.

**Primary document (opened, abstract page):**
- Wu & Shang, "Benchmarks' First Exam: 13 Levels of AI Benchmarks",
  arXiv:2612.02337, v1 1 Dec 2026, v2 7 Dec 2026 — https://arxiv.org/abs/2612.02337
  - The census covers 29,891 papers, repos and datasets from 41 sources plus
    3,844 catalogue entries.
  - 4,631 records received a level, and 1 is "genuinely open". 74.0% are
    single-answer, flat from August to November.
  - A second labeller from another model family checked 1,500 records
    (κ = 0.78 on benchmark identification).

**Visuals supported:**
- (a) Histogram of benchmarks across levels L0–L12.
- (b) Monthly single-answer share, Aug–Nov.
- (c) Ladder diagram of the 13 levels with an example benchmark at each.

**Risk:** High. It is a two-author preprint with no peer review. The labelling
is LLM-based, so the "levels" are the authors' own construct. The "1 open
question" result depends on definitions. It is thin on independent sourcing for
5+ sources (it would lean on cited benchmark papers). It is also adjacent to the
recently covered "LLM novelty assessment" and "Epoch index" pieces. Only the
abstract was read, not the full PDF.

---

#### Also seen, not shortlisted
- Norwegian Offshore Directorate seabed-minerals reassessment (8 Dec): 141.5 Mt
  copper on a smaller area. Visual-friendly but niche.
- IEA Oil Market Report (11 Dec): 2026 demand falling 2.7 mb/d.
- WHO WASH deaths report (8 Dec): 3.8 M lives saved since 2000.
- GitHub Copilot model-provider degradation postmortem (2 Dec): too thin.
- Raman preprocessing benchmark (arXiv 2612.15816): solid but too niche.

#### Ranked recommendation
1. **`ercot-data-center-survey`**: best fit on every criterion. It is a fresh
   (10 Dec) 146-page primary filing with its own figures. The data supports 3–4
   visuals without effort. It speaks directly to ML-in-production readers about
   power, PUE and speculative demand. The firsthand caveats give it intellectual
   honesty.
2. **`getty-stability-appeal`**: highly relevant to model builders, with full
   judgment text in hand and a mechanism that can be drawn. It ranks lower
   because the visuals are diagrams and tables rather than data, and the legal
   nuance carries a risk of overclaiming.
3. **`world-malaria-report-2026`**: the richest open dataset and an unambiguous
   milestone verdict. It ranks lower on audience fit and on overlap with the
   recent UNAIDS piece.
4. **`benchmarks-first-exam`**: provocative for this readership, but sourcing is
   too thin (a non-peer-reviewed preprint with LLM-labelled data) for a Feature.
