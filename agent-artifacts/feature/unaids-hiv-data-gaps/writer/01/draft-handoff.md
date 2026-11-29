# Draft handoff: feature/unaids-hiv-data-gaps (writer 01)

Original work: the article splits UNAIDS's 2024-to-2025 rise in imputed
knowledge-of-status and viral-suppression values by region, by weighting Table
A1.3 with the fact sheet's regional populations (about 70% and 89% of the two
rises come from western and central Europe and North America), and so
separates that rise from the 2025 US funding cut; it also sets UNAIDS's four
conflicting PrEP-decline figures side by side.

Proof: `nb check ... --series feature` with links: BLOCK 0, WARN 0,
PUBLISHABLE. 1194 words against the hard 1200 limit, so any editor addition
needs an equal cut. Chart rendered and inspected (chart-1.py / chart-1.png),
and the page checked at phone width in dark mode and at desktop width in light
mode.

Choices the editor should know about:
- The decomposition is labelled as the paper's calculation in the figure
  caption and the chart script docstring. In the opener it appears as
  "weighting each region by its people with HIV" and not under the paper's
  name, to keep the piece from narrating itself.
- "About 15%" and "~442,000" for the Fig 1.7 global bars come from the
  researcher's geometry readings. The table caption says they are read from
  bar geometry and not printed.
- The amfAR and preprint timeline entries use the record's paraphrase. The
  preprint was read through a fetch tool, so its sentence about MOUs barring
  disclosure should be checked against the medRxiv text before publication.
- I left out the minor contradiction between the report text and Fig 1.7 on
  regional PrEP rises (6–32% against labels of +10/+16/+28/+18%) for space,
  since the argument does not use the regional rises.

Open questions for the orchestrator:
- The article never says which regions depend most on US funding, because the
  record asserts it without a source. It calls western and central Europe and
  North America "high-income" and gives eastern and southern Africa's share of
  people with HIV. If a cited source for PEPFAR's regional concentration is
  available, one clause in section 2 would make the separation from the cut
  explicit.
- The press release's PrEP sentence and the KFF and preprint wording were read
  through a fetch tool (curl 403). The quoted fragments match the record.
