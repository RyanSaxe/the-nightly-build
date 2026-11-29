# Editorial review: feature/unaids-hiv-data-gaps (editor/01)

## Correct

Thesis, from the draft alone: most of the 2024-to-2025 rise in UNAIDS's
imputed shares comes from western and central Europe and North America, whose
data UNAIDS says were under review, while the African regions' shares barely
moved. Under it: (1) a regional decomposition of Table A1.3 puts about 70% of
the knowledge-of-status rise and nearly 90% of the viral-suppression rise in
that region; (2) UNAIDS has published three sizes for the 2025 PrEP fall, and
only the 13% comes with its country set and its South Africa exclusion;
(3) the direct evidence that the US cut damaged HIV data comes from PEPFAR's
reporting chain, not from UNAIDS's estimates.

Claim 1 held. I recomputed the decomposition from the record's Table A1.3 rows
and the fact sheet weights: knowledge of status WCENA +4.27 of +6.03 points
(70.9%), Latin America +0.83, ESA +0.51, WCA +0.25, AP +0.17, MENA -0.01;
viral suppression WCENA +3.82 of +4.30 (88.9%), LA +0.63, ESA +0.56, WCA
-0.60, MENA -0.11. The reconstructed globals are 3.8% to 9.8% and 6.9% to
11.2%, against the printed 4/10 and 7/11. The chart script's arrays match the
record, and the record's Table A1.3 matches the annex PDF row for row. Two
breaks inside the claim: the opener said both rises were weighted "by its
people with HIV" (viral suppression is weighted by people on treatment); I
moved the method out of the opener to section 2, where it is stated
correctly. "High-income region" has no source in the record, and the region
includes central European and Balkan countries that would need one. I cut it
in both places. That narrows to what the record supports and changes nothing
the argument needs.

In section 2, "this region's 2025 values" followed a sentence about eastern
Europe and central Asia, so it read as EECA. Figure 2.7's 91%/97% are WCENA's
(EECA's are 83%/86%). I named the region. "The annex publishes regional
estimates only for..." misattributed a general UNAIDS rule to the annex
document; it now reads "UNAIDS publishes". "Spiked before" became "the same
table still holds that region at 62% ... in 2020 and 66% in 2023", which is
what the 2026 annex prints.

Claim 2 held, with two narrowings. "No UNAIDS document reconciles June's 38%
with November's 13%" claimed more than the record can: the June brief itself
was never found. It now says neither release nor the report reconciles them.
"The report does not say which it is" now says whether the 2.6 million
includes South Africa. All four PrEP figures and both key-population pairs
match the press releases, UN News and the report text, which I reopened.

Claim 3: three breaks, all fixed from the sources.
- The timeline said PEPFAR's Q1-Q3 results "are never released". KFF says they
  were not released; the medRxiv preprint says "an earlier inadvertent release
  included all four quarters" (January 2026). The entry duplicated the April
  entry anyway, so it now carries KFF's other finding: PEPFAR stops reporting
  on key populations.
- amfAR p.18 says partners reported "interruptions in access to necessary data
  systems", not that they lost access. Reworded.
- The draft called the preprint "not yet peer-reviewed". The record shows it
  published as J Int AIDS Soc 2026;29(8):e70182, the version UNAIDS cites. It
  now reads "a medRxiv preprint since published in the Journal of the
  International AIDS Society", and the source note is corrected. This departs
  from the commission's wording ("labelled as not peer-reviewed"). The
  orchestrator should confirm. The text we cite is still the preprint.

Disclosure sentence, checked against the medRxiv text (Conclusion): "This is
potentially the last data set PEPFAR will ever release" and "Under the terms of
the memoranda of understanding (MOUs) that the U.S. State Department is
currently signing with partner governments, public disclosure of data from
those data sets is prohibited". The draft's "would bar disclosure" turned a
present prohibition into a conditional and left out who signs. It now reads:
"the State Department's agreements with partner governments bar public
disclosure of the national data meant to replace it." The 3.9%, 31,746,
441,822 and true-zero statements match the preprint's Results and Methods.

Headline, dek and subheads: region names, years, percentages and the 13%-38%
range all check against the annex, report and releases. Every source `href`
returns 200 with the source itself (two PDFs and the fact sheet as PDF, both
press releases, UN News, KFF, the amfAR PDF, the medRxiv full text). Kinds
hold under the authorship-and-stake test. The five UNAIDS documents are
primary for their own figures. UN News is secondary: outside the report's
authors, though inside the UN. KFF is secondary on PEPFAR's numbers. amfAR's
survey and the Honermann preprint are primary for their own work. The two
share an author, and the article never presents them as independent of each
other.

## Reads well

Went:
- "The table sorts the 2025 figures by the record each stands on." It said
  nothing the table's caption did not already say.
- The closing timeline entry, "UNAIDS says its estimates do not yet show the
  cuts". It repeated the first table's top row and had no body.
- "28% in nominal ones". A second unit for a figure the argument uses once.
  The constant-dollar 26% stays.

Lifted: the opener now defines "imputed" in UNAIDS's own words ("as opposed to
being estimated by or for the country", annex p.13) before the piece relies on
it. The PrEP sentence in the opener named three figures without saying which
output gave each, so it now says report, press release and June. The
direct-measurement sentence in section 4 now names PEPFAR's partners, since
the amfAR survey and the preprint are not PEPFAR's own output. No borrowed
phrasing from the voice guide's exemplars and no leaked briefing sentence
turned up. The last sentence passes the placeholder test: it names the 6% and
2% baseline and the document that will settle the question.

## The experience

Headline: "Western and central Europe and North America drive the rise in
imputed HIV data" did not say whose data or which rise, and "drive" claimed
all of a rise that is 70% to 89% one region's. It now reads "Most of UNAIDS's
rise in imputed HIV data comes from western and central Europe and North
America". This keeps the region, names the institution, puts the finding's
size into "most", and avoids the recent "X counts/omits Y" shape. The dek is
unchanged. It carries what the headline leaves out.

The chart is right and is the piece's original work. At phone width its labels
rendered at about 6px. `nb chart` exports at a fixed 1200x675, so I raised the
font sizes, shortened the axis title and fixed an overlap between the axis
title and the ticks. It is more legible now but still small on a phone. Both
tables scroll inside their frames, and neither theme scrolls the page
sideways. Checked at 390px dark and 1280px light.

Beyond its sources: UNAIDS prints regional imputed shares but never says where
the global rise comes from. This piece computes that and shows it is one
region under review, not the regions that lost US funding. It also sets
UNAIDS's PrEP figures side by side, which no UNAIDS output does. That matches
the handoff's original-work sentence.

## Edits

- Headline rewritten in `<title>`, nb-meta and h1.
- Opener: defined imputation with the annex's wording; dropped the
  misstated weighting and "high-income"; PrEP sentence attributes each
  figure to its output.
- Cut the table lead-in sentence.
- Section 2: Figure 2.7 sentence names WCENA; "UNAIDS publishes"; 2020/2023
  sentence says "the same table still holds"; cut "high-income".
- Section 3: "Neither release nor the report reconciles"; "whether it
  includes South Africa".
- Section 4: cut the nominal 28%; named PEPFAR's partners; replaced the
  Q1-Q3 "never released" entry with the key-population entry (KFF);
  "had interrupted access to data systems"; removed the 24 Nov entry.
- Preprint now labelled as since published in JIAS; disclosure sentence
  rewritten to the preprint's terms; s9 data-nb-note corrected.
- chart-1.py: larger fonts, shorter axis title, axis-title standoff,
  removed ignored width/height; chart-1.png re-rendered with `nb chart`.
- Restamped: 1193 words; `nb check` BLOCK 0, WARN 0, PUBLISHABLE.

## Decision

approve. The argument holds against the annex, and every break was a wording
or attribution error that could be fixed from the sources.
