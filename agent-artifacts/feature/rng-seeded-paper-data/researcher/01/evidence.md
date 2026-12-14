# Evidence record: feature/rng-seeded-paper-data (researcher 01)

Blacklight's report is public and can be opened. It is dated 10 December 2026 at
blacklight.science and comes with a downloadable CSV of all 500 flagged papers. The CSV
reproduces the commission's journal counts exactly: Nature Communications 168, PLOS One 47,
Nature 20, PeerJ 19, Communications Biology 14. The method is described only in outline. The
scanner, its seed and generator list, its match thresholds and its per-journal denominators are
not published. Each paper does get a written summary, and at least two papers get a "recipe"
page with reproduction code. I reproduced Blacklight's headline PLOS One case myself from the
Zenodo deposit. The oxygen-uptake column is `3.58 + 0.25*np.random.randn(15)` after
`np.random.seed(42)`, with a largest difference of 4.9e-15. I also found something Blacklight's
post does not state: the next three columns are the next 45 draws of the same stream. Their
means and SDs are exactly the "mean ± SD" figures printed in the paper's Results (3.39 ± 0.21,
226.1 ± 18.3, 6.9 ± 3.7). A Crossref check of all 500 DOIs on 14 December 2026 found no
retraction, expression of concern or other notice issued after the report. Nine papers carry
ordinary corrections, all dated before it. I found no statement from any publisher.

The evidence is thin in three places. The "lower hit rate" comparison: Blacklight's 0.45% for
Nature Communications appears only second-hand, in Dan Elton's blog post, quoting a private
remark by Blacklight's founder. Blacklight's own post gives no denominator. The false-positive
rate: no published per-paper false-positive estimate exists for either scan, and Neuroskeptic
argues that this gap is the main open question. The MATLAB (Nature) case: I could not run that
reproduction (see Limits). Nothing in the record says any flagged paper is fraudulent.
Blacklight explicitly makes "no claims about intent".

## Sources

```text
URL:         https://blacklight.science/posts/papers-report-rng-data/
Kind:        primary. Blacklight's own report, which authored the 500-paper claim and the method description
Establishes: firsthand that Blacklight claims 500 papers with values matching common
             seeded RNG output presented as data, with no disclosure that they were simulated; the scan
             scope ("over a million papers"); the two worked examples; Blacklight's caveats and the >1% estimate
Paraphrase:  Blacklight scanned the source data of over a million papers for sequences that common
             generators produce from common seeds. In each of the 500 presented, the values are plotted
             or tabulated as data, and Blacklight found no statement in the paper or SI that they were
             simulated. None has an editorial notice or retraction listed on Crossref. Most raw matches
             were legitimate (simulations described in the paper, plotting jitter, proteomics imputation)
             and were set aside. Journals that require bulk-accessible source data (e.g. Nature
             Communications) dominate the list, and Blacklight presents this as a reach effect. The scan
             catches only selected common RNGs and fixed seeds. Blacklight estimates the true share of
             empirical papers with RNG numbers presented as data at over 1%. It says the proportion with
             RNG data "has doubled in the last year, likely the result of AI tools making data
             fabrication easier". It does not know how the numbers came to be in each paper, makes no
             claims about intent, and suggests placeholders never replaced or simulations whose
             description was left out as possibilities.
Locators:    dateline "Dec 10, 2026" (<time datetime="2026-12-10">); intro paragraphs 1–3;
             "How we found this" (seed-42 randn chart; PLOS One example; Nature Fig. 2h example with
             78-row table); paragraph beginning "We scanned over a million papers…"; "This is the tip
             of the iceberg"; "Where do we go from here?"; closing italic disclaimer
Quote:       "We don't know how these numbers came to be in each paper, and we make no claims about
             intent. Some may be placeholders that were never replaced, or simulations whose
             description was left out."
Quote:       "The chances of a match this strong occurring by chance are around 1 in 10^200." (PLOS One case)
Quote:       "After setting those aside, we found thousands of examples of randomly generated numbers
             presented as real data." (see Contradictions)
```

```text
URL:         https://blacklight.science/posts/papers-report-rng-data/data/seeded_in_paper.csv
Kind:        primary. Blacklight's published list, linked from the report as "Download as CSV"
Establishes: the list of papers is public: 500 rows with journal, year, title, citation count,
             DOI, source-data link and a bullet summary of the finding for each
Paraphrase:  500 rows, 500 with DOI links. 490 cite a source-data file; 10 say "No separate data file:
             the values were read from the published figures." Journal counts: Nature Communications 168,
             PLOS One 47, Nature 20, PeerJ 19, Communications Biology 14, Scientific Reports 12,
             Frontiers in Medicine 10, Frontiers in Psychology 10, Frontiers in Public Health 9, eLife 7,
             J Orthop Surg Res 7, JCI 6, Frontiers in Neurology 5, JCI Insight 5, Nature Methods 4.
             By publication year: 2014 2, 2016 1, 2017 2, 2018 2, 2019 5, 2020 6, 2021 18, 2022 21,
             2023 27, 2024 56, 2025 140, 2026 220.
Locators:    whole file (fetched 14 Dec 2026, HTTP 200, text/csv, 1,304 lines incl. multi-line summaries);
             PLOS One row = doi 10.1371/journal.pone.0344573; Nature row = doi 10.1038/s41586-021-03200-3
```

```text
URL:         https://blacklight.science/posts/papers-report-rng-data/recipes/Ns41586-021-03200-3/
Kind:        primary. Blacklight's detailed reproduction page for the Nature case
Establishes: Blacklight's method for one paper, in full and in public: generator, seed, draw
             indices, scale, rounding, a seed control, a check of the figure against the data, and SHA-256 hashes
Paraphrase:  For Hoijman, E. et al., "Cooperative epithelial phagocytosis enables error correction in
             the early embryo", Nature 590, 618–623 (2021), Fig. 2h: all 78 "direction angles" in
             Source Data Fig. 2, sheet "Fig2h", column F, rows 3–80, equal round(30*z, 4), where z is
             MATLAB `rng default` randn draws 1,159–1,236 counted from one. 78/78 match exactly.
             Control: rng(1)–rng(200) on the same draws with offset and scale refit gives 0/78. Best-fit
             multiplier 29.9999994. Binning the generated angles into the rose plot's 35 bins reproduces
             the published figure except two bars off by one count, whereas 99% of other 78-number
             stretches of the generator differ by at least 18 counts. The caption says 87 direction
             changes (n = 15 cells, 3 embryos), but the file has 78. The only simulations the paper
             describes are Monte Carlo runs of the clearance model (Extended Data Fig. 8). Blacklight did
             not examine the authors' GitHub code (github.com/stefanwieser/Clearance). Files hashed and
             downloaded on 2 December 2026.
Locators:    "How to recreate all 78 angles"; "First 12 rows" table; rose-plot comparison paragraph;
             "The caption lists more angles than the data file"; "What the paper reports";
             "Run the checks" (repro.py); "Limits of the checks"
```

```text
URL:         https://blacklight.science/posts/papers-report-rng-data/recipes/Ns41586-021-03200-3/repro.py
Kind:        primary. Blacklight's published code
Establishes: that Blacklight released runnable reproduction code for this case: a 67-line Python
             port of MATLAB's Mersenne Twister and 256-level ziggurat randn, self-checked against
             MATLAB's documented `rng default; randn(5)` output (0.5377, 1.8339, −2.2588, 0.8622, 0.3188)
Paraphrase:  The script downloads the Source Data from static-content.springer.com, checks 78/78, then
             runs the rng(1)–rng(200) control. I read it but did not run it (see Limits).
Locators:    whole file
```

```text
URL:         https://doi.org/10.1371/journal.pone.0344573  (resolves to journals.plos.org/plosone/article?id=10.1371/journal.pone.0344573)
Kind:        primary. The flagged paper itself, which owns what it reports
Establishes: what the paper states as measured; its data-availability statement; dates; no on-page notice
Paraphrase:  Seyed Houtan Shahidi, "Assessing lactate stability at the minimum lactate steady state
             velocity in male trained middle-distance runners", PLoS One 21(3): e0344573. Received
             18 Sep 2025, accepted 22 Feb 2026, published 6 Mar 2026; editor Guanglei Qiu. The Results
             report mean V̇O₂ during the 3000 m trial as 3.58 ± 0.25 L/min, V̇CO₂ 3.39 ± 0.21 L/min,
             CHOox 226.1 ± 18.3 g/h, fat oxidation 6.9 ± 3.7 g/h ("as shown in Fig 1"). The Data
             Availability statement says all data are openly available on Zenodo (the deposit below).
             The page shows no correction, expression of concern or retraction (checked 14 Dec 2026).
Locators:    article header (dates, editor); Results paragraph on the 3000 m time trial preceding Fig 1;
             Data Availability statement
```

```text
URL:         https://doi.org/10.5281/zenodo.17702665
Kind:        primary. The author's own data deposit, cited by the paper as its data
Establishes: the deposited values that match the generator; I tested them directly
Paraphrase:  Zenodo record "Assessing Lactate Stability at the Minimum Lactate Steady State Velocity in
             Trained Middle-Distance Runners", creator Seyed Houtan Shahidi, published 2025-11-24.
             One file, "MLSS-Full Data.xlsx" (md5 c90a2d00b91f130101d9f652541a5368). Sheet1 has 15
             athletes × 21 measurement columns (VO2_3000 … Lactate-30min). Several columns contain
             negative fat-oxidation rates (e.g. FATox_6x800 athlete 2 = −5.00006; FAT_30min athlete 1
             = −3.0398), which cannot be physical.
Locators:    file "MLSS-Full Data.xlsx", Sheet1, columns B–E (VO2_3000, VCO2_3000, CHOox_3000, FATox_3000), rows 2–16
```

```text
URL:         https://moreisdifferent.blog/p/detecting-random-number-generator
Kind:        primary for Dan Elton's own scan and numbers (he authored them). Secondary, and the only
             source, for Blacklight's 0.45% Nature Communications hit rate, which he repeats from a
             private conversation with Blacklight's founder
Establishes: firsthand: Elton's corpus, method, counts, his NC hit rate of 0.073%, the overlap with
             Blacklight, his open-source code, the origin of the method. Merely repeats: Blacklight's 0.45%
Paraphrase:  Elton (Metascience Observatory) scanned tables, PDF vector graphics and supplementary files
             of about eight million open-access Europe PMC papers on one RTX 5090 GPU over 8–9 days. He
             correlates extracted number sequences against sequences from many generators and seeds. An
             AI screener (Sonnet 5.5, moving to Opus 5.5) removes innocent uses. He reports 419 papers with
             "top-level" findings (77 from tables, 237 from supplementary files, 105 from vector
             graphics), about 5 per 100,000 papers (0.0052%). He has reviewed 34 himself and found the
             screener right in 33. He states that Derik Kauffman, founder of Blacklight, told him
             Blacklight's NC hit rate in the Europe PMC corpus is 0.45%, against Elton's 0.073%. He
             explains the gap: Blacklight has scanned fewer papers ("over one million") but "much deeper":
             more seeds, more generator types, more ways the numbers might be used. A note added
             12 Dec 2026 says Blacklight also scanned some Nature papers not in Europe PMC. Elton says
             the overlap "is not that high". His opening releases 380 papers, 147 of which overlap with
             Blacklight's 500. The method traces to an anonymous PubPeer comment on a 2026 Nature
             Biomedical Engineering paper (NumPy seed 42 reproduced plotted x-coordinates to 3 decimals),
             surfaced by Neuroskeptic. Elton runs a null control with other seeds. Of his five cases, one
             (Frontiers in Nuclear Medicine meta-analysis) was retracted by Frontiers after his email; in
             another (Frontiers in Nutrition) the deposit itself labels the data "Synthetic practice
             dataset designed to match the manuscript's reported statistics; not real participant data",
             and an author agreed to retraction. Code: github.com/The-Metascience-Observatory/
             metascience-observatory-rng-detector (exists; HEAD 3210266b; I did not review it).
Locators:    post dated 2026-12-10 (post_date 23:58 UTC); intro paragraphs 3–4 (380 papers, 147 overlap);
             "The OG PubPeer comment"; "Scaling things up" (hit rate paragraph, NC 0.45% vs 0.073%,
             note added 12/12/2026); Case #2; Case #5; footnote 3 (AI screener, 33/34)
Quote:       "Derik told me his hit rate for Nature Communications papers in the Europe PMC corpus is
             0.45%. That is much higher my hit rate for Nature Communications, which was 0.073%."
```

```text
URL:         https://neuroskepticbsky.substack.com/p/false-positives-in-science-forensics
Kind:        secondary. Commentary on both scans by an outside party (Neuroskeptic) who has no stake in either list
Establishes: the strongest published critique: neither scan has estimated a false-positive rate
Paraphrase:  Neuroskeptic defines the per-paper false-positive rate as roughly the per-table rate times
             tables per paper, with the per-table rate roughly the per-variable rate times variables per
             table. The per-variable rate depends on data length, number of seed sequences searched,
             minimum match length and correlation, significant figures, and search flexibility (e.g.
             matching a 15-number fragment starting deep in a stream, "as Blacklight did in a case").
             This cannot be computed from first principles, but it could be estimated empirically by
             running the detector on about a million dummy papers generated with other seeds. As far as
             Neuroskeptic can see, neither Kauffman nor Elton has done this. Real data with trends would
             make the true rate higher than that estimate. Credits the PubPeer commenter "Karanasa
             maureri" with the original method.
Locators:    post dated 2026-12-13; main text paragraphs on Per-Paper/Per-Table/Per-Variable FPR;
             "generate a set of say 1 million dummy papers"; footnotes 4 and 7
```

```text
URL:         https://api.crossref.org/works/{DOI}  (queried for each of the 500 DOIs on 14 Dec 2026; human-facing record is https://search.crossref.org/?q={DOI})
Kind:        primary for registered editorial notices: Crossref is where publishers register
             corrections, EoCs and retractions as "updated-by" relations
Establishes: the state of formal notices on the 500 papers as of 14 Dec 2026
Paraphrase:  All 500 DOIs resolved (0 errors). 11 records carry an "updated-by" relation. Nine are
             corrections: 10.1038/s41586-021-04051-8 (Publisher Correction, 2022-01-12),
             s41586-025-09257-8 (Author Correction, 2025-07-30), s41586-026-10464-0 (Author Correction,
             2026-06-09), s41467-021-21680-9 (2021-04-21), s41467-024-50876-y (2024-09-19),
             s41477-026-02238-3 (Author Correction, 2026-11-27), pone.0329123 (2025-12-04),
             pone.0323457 (2026-03-09), s41598-026-66387-3 (2026-10-23). Two are PLOS "new version"
             records (pbio.3003649, 2026-09-02; pcbi.1012022, 2024-04-24). None is a retraction or an
             expression of concern, and none is dated after 10 Dec 2026. The two featured papers
             (pone.0344573, s41586-021-03200-3) have no updated-by relation and no notice DOI pointing
             at them (filter=updates: returned 0 for each).
Locators:    `updated-by` field of each works record; `filter=updates:{DOI}` query for the two featured papers
```

## Reproduction (original work, run 14 Dec 2026, NumPy 2.5.3, legacy `np.random.seed`)

Code 1: the VO2 column and a seed control.

```python
import sys, hashlib, numpy as np, openpyxl
path = sys.argv[1]                                  # MLSS-Full Data.xlsx from Zenodo 17702665
print("MD5 of file:", hashlib.md5(open(path,'rb').read()).hexdigest())
ws = openpyxl.load_workbook(path, data_only=True)["Sheet1"]
vo2 = np.array([r[1] for r in ws.iter_rows(min_row=2, max_row=16, values_only=True)], float)
np.random.seed(42)
gen = 3.58 + 0.25*np.random.randn(15)
print("max |deposited - generated| =", np.max(np.abs(vo2-gen)))
print("mean, sd(ddof=1):", vo2.mean(), vo2.std(ddof=1), "mean+sd:", vo2.mean()+vo2.std(ddof=1))
best = (np.inf, None)                               # control: seeds 0..9999 except 42, free offset+scale
for s in range(10000):
    if s == 42: continue
    np.random.seed(s); z = np.random.randn(15)
    A = np.c_[np.ones(15), z]; coef, *_ = np.linalg.lstsq(A, vo2, rcond=None)
    err = np.max(np.abs(A@coef - vo2))
    if err < best[0]: best = (err, s)
print("best other seed:", best)
```

Output (abridged):

```text
MD5 of file: c90a2d00b91f130101d9f652541a5368
max |deposited - generated| = 4.884981308350689e-15
deposited 3.70417853825281   generated 3.7041785382528083
deposited 3.5454339247072    generated 3.5454339247072038
deposited 3.74192213452517   generated 3.741922134525173
... (all 15 agree to ~15 significant figures; deposit stores 15 sig figs)
mean, sd(ddof=1): 3.582587131083335 0.2485389395036814  mean+sd: 3.8311260705870165
control: best other seed in 0..9999 after free offset/scale fit: seed 5543 max abs error 0.24161570616636574
```

The mean + SD of the deposited values, 3.83113, is the "Mean+SD 3.83113" label that Blacklight's
CSV summary says Figure 1 prints. The best of 9,999 other seeds, even with offset and scale fitted
freely, misses by 0.24 L/min, roughly one full SD.

Code 2: four consecutive columns from one stream.

```python
np.random.seed(42)
for col, mu, sd in [(1, 3.58, .25), (2, 3.39, .21), (3, 226.1, 18.3), (4, 6.9, 3.7)]:
    gen = mu + sd*np.random.randn(15)          # same stream, next 15 draws each time
    print(col, mu, sd, "max abs diff", np.max(np.abs(gen - X[:, col])))
```

```text
1 3.58 0.25 max abs diff 4.884981308350689e-15     VO2_3000
2 3.39 0.21 max abs diff 4.440892098500626e-15     VCO2_3000
3 226.1 18.3 max abs diff 4.547473508864641e-13    CHOox_3000
4 6.9 3.7 max abs diff 3.552713678800501e-14       FATox_3000
```

A free search over stream offsets 0–1,985 with fitted (μ, σ) found offsets 0, 15, 30, 45 and
recovered exactly these (μ, σ), with no input from the paper. They are the "mean ± SD" values the
paper's Results print for V̇O₂, V̇CO₂, CHOox and fat oxidation. The generator parameters and the
reported summary statistics are the same numbers.

Code 3: the chance of a coincidental match at the precision a paper prints. Model: the true
measurements are an independent sample from the same N(μ, σ) the generator used, which is the
case most favourable to coincidence. A printed value at d decimals matches when the measurement
falls in the same rounding interval, so P(match) is the product of the normal mass of each interval.

```python
from math import erf, sqrt, log10
Phi = lambda x: 0.5*(1+erf(x/sqrt(2)))
def log10_p(vals, mu, sd, d):
    h = 0.5*10**-d
    return sum(log10(Phi((v+h-mu)/sd) - Phi((v-h-mu)/sd)) for v in vals)
np.random.seed(42); vals = 3.58 + 0.25*np.random.randn(15)
for d in (1, 2, 3, 4): print(d, log10_p(np.round(vals, d), 3.58, 0.25, d))
```

```text
1 decimals: log10 P(all 15 match) = -15.2
2 decimals: log10 P(all 15 match) = -30.0
3 decimals: log10 P(all 15 match) = -45.0
4 decimals: log10 P(all 15 match) = -60.0
14 decimals (density × 1e-14): log10 P = -210.0     (Blacklight states ~1 in 10^200)
Monte Carlo check, first 3 values at 1 decimal: empirical 2.967e-03 vs analytic 3.017e-03
Nature Fig. 2h, 78 angles at 4 dp under N(0, 30): log10 P = -477.7 (my calculation from Blacklight's table)
log10 of an extravagant search space (2^32 seeds × 10^6 stream offsets × 10^4 (μ,σ) × 10 generators) = 20.6
```

Each printed decimal costs a factor of about 10 per value (15 decimal orders per added digit
across 15 values). The look-elsewhere correction matters at low precision. Fifteen values at one
decimal (10^-15.2) are beaten by a search space of 10^20.6, so a short, coarsely printed match
could be coincidence. At two decimals the 15-value match (10^-30) still clears the same search
space by about nine orders of magnitude. The 14-digit deposit (10^-210) and the 78-angle Nature
case (10^-478) clear it by hundreds. Identification is near-certain when the sequence is long
and the printed precision high. A short, low-precision match is weak evidence. This is
Neuroskeptic's point made quantitative, and it applies to the borderline tail of a list, not to
the featured cases.

## Contradictions

- **"500" vs "thousands".** Blacklight's intro says "500 published scientific papers" and "each of
  the 500 presented here". Later the same post says "After setting those aside, we found thousands
  of examples of randomly generated numbers presented as real data." The post does not say whether
  "thousands" counts examples (tables or figures) or papers, or whether 500 is a curated subset. The
  writer should use 500 papers, as listed, and not repeat "thousands" as a paper count.
- **Nature Communications hit rate, 0.45% vs 0.073%.** The figures come from different corpora and
  depths: Blacklight scanned over 1M papers, deeper and with more seeds and generators, plus some
  Nature papers outside Europe PMC; Elton scanned about 8M Europe PMC papers more shallowly. They
  are not two measurements of one quantity, and Blacklight's figure is unpublished and second-hand.
  As an arithmetic check only: 168 NC papers ÷ 0.45% implies about 37,000 NC papers scanned.
  Blacklight gives no denominator, so this is an inference and not a figure. Elton gives no NC
  numerator or denominator either, only the rate and a per-journal chart.
- **Overlap.** Elton says 147 of his 380 released papers overlap Blacklight's 500, and calls the
  overlap "not that high". Elsewhere in the same post he counts 419 top-level findings. 380 is the
  released set and 419 the screened-in count, and the post does not reconcile them.
- **"No editorial notices" vs Crossref.** Blacklight says none of the 500 has editorial notices or
  retractions on Crossref. Crossref shows nine ordinary corrections, all predating the report. These
  are not editorial notices in the integrity sense (no EoC, no retraction), so Blacklight's claim
  holds if "editorial notice" means expression of concern. I did not read the nine corrections to
  see whether any concerns the flagged data.
- **"Doubled in the last year".** The CSV has 140 papers for 2025 and 220 for 2026 (a partial year
  to about December). Blacklight's claim is about the proportion, and it gives no per-year
  denominators. The raw counts alone do not test it, and the causal clause ("likely the result of
  AI tools") is Blacklight's speculation.
- **Against the commission's angle.** Neuroskeptic argues that neither scan has estimated a
  per-paper false-positive rate. That challenges "a match is near-certain identification" as a
  claim about the whole list. It does not challenge the featured cases: Blacklight's recipe runs a
  200-seed control on the Nature case, my 9,999-seed control on the PLOS case misses by about 1 SD,
  and the probabilities above show that long, high-precision matches leave no room for chance. The
  piece should keep the two claims apart: certain for exhibited long matches, unquantified for the
  list as a whole.
- **Generated is not the same as fabricated.** Elton's Case #5 shows a deposit that labels itself
  "Synthetic practice dataset… not real participant data", an RNG match where the deposit, but not
  the paper, discloses the simulation. A match establishes that the published values came from a
  generator. It does not establish why, or that no measurement took place (Elton's Case #3 raises
  the possibility that the figures are real and only the supplementary file is simulated).

## Numbers

```text
Figure: 500 papers flagged
Owner:  Blacklight report + CSV
Scope:  from a scan of "over a million papers"; Blacklight calls it a floor ("tip of the iceberg"), selected RNGs and fixed seeds only; as of 10 Dec 2026
```
```text
Figure: Nature Communications 168; PLOS One 47; Nature 20; PeerJ 19; Communications Biology 14; Scientific Reports 12
Owner:  Blacklight CSV (my count of the journal column)
Scope:  count of the 500 listed papers; no per-journal denominators published
```
```text
Figure: by year 2014:2 2016:1 2017:2 2018:2 2019:5 2020:6 2021:18 2022:21 2023:27 2024:56 2025:140 2026:220
Owner:  Blacklight CSV (my count of the year column)
Scope:  the 500 papers; 2026 is a partial year; raw counts, not rates
```
```text
Figure: >1% of empirical papers (Blacklight's estimate of the true share with RNG numbers presented as data)
Owner:  Blacklight report
Scope:  an estimate, method not given
```
```text
Figure: 0.45% Nature Communications hit rate (Blacklight)
Owner:  no primary; reported second-hand by Elton from a private remark by Derik Kauffman
Scope:  "Nature Communications papers in the Europe PMC corpus"
```
```text
Figure: 0.073% Nature Communications hit rate (Elton)
Owner:  Elton blog post
Scope:  his Europe PMC scan; numerator and denominator not given
```
```text
Figure: 419 top-level findings out of ~8 million papers = ~0.0052% (~5 per 100,000)
Owner:  Elton blog post
Scope:  Europe PMC open access; 77 tables, 237 supplementary files, 105 vector graphics; AI-screened, 34 human-reviewed (33 confirmed)
```
```text
Figure: 380 papers released by Elton, 147 overlapping Blacklight's 500
Owner:  Elton blog post
Scope:  as of 10 Dec 2026
```
```text
Figure: PLOS One VO2 = 3.58 + 0.25·randn(15), seed 42; max deviation 4.9e-15 L/min
Owner:  Zenodo 17702665 (data), reproduced by me; Blacklight report (claim)
Scope:  15 runners, Sheet1 column B
```
```text
Figure: VCO2 3.39±0.21, CHOox 226.1±18.3 g/h, FATox 6.9±3.7 g/h = draws 16–60 of the same seed-42 stream
Owner:  Zenodo 17702665, reproduced by me; parameters printed in the paper's Results (pone.0344573)
Scope:  columns C–E, 15 values each
```
```text
Figure: chance of coincidental match ~1 in 10^200 (Blacklight); my figure 10^-210 at 14 decimals
Owner:  Blacklight report; my Code 3
Scope:  15 values; null = independent sample from the same normal
```
```text
Figure: coincidence probability for the same 15 values printed at 1/2/3/4 decimals: 10^-15.2 / 10^-30.0 / 10^-45.0 / 10^-60.0
Owner:  my Code 3
Scope:  most-favourable null; before look-elsewhere correction (search space ~10^20.6 in a generous model)
```
```text
Figure: Nature Fig. 2h: 78/78 angles = round(30·z, 4), MATLAB rng default randn draws 1,159–1,236; 0/78 for rng(1)–rng(200)
Owner:  Blacklight recipe page (not independently run by me)
Scope:  Source Data Fig. 2 sheet Fig2h F3:F80; my probability for 78 values at 4 dp under N(0,30): 10^-477.7
```
```text
Figure: Crossref notices: 0 retractions, 0 EoCs, 9 corrections (all before 10 Dec 2026), 2 "new version" records
Owner:  Crossref works records
Scope:  all 500 DOIs, checked 14 Dec 2026
```

Seed-42 standard-normal series (first 15 `np.random.randn` draws after `np.random.seed(42)`),
reconstructed from the VO2 column as (v − 3.58)/0.25 for a chart:
0.4967, −0.1383, 0.6477, 1.5230, −0.2342, −0.2341, 1.5792, 0.7674, −0.4695, 0.5426, −0.4634,
−0.4657, 0.2420, −1.9133, −1.7249.

## Limits

- Blacklight's scanner is not public. The seed list, generator list, match criteria, number of
  papers per journal and the review process behind the 500 are undisclosed. Only the per-paper
  summaries in the CSV and the recipe pages are public.
- Blacklight's 0.45% Nature Communications rate has no primary source. It exists only as Elton's
  report of a private conversation.
- No false-positive rate has been published for either scan, so I cannot say what share of the 500
  is secure. My calculation covers individual cases only.
- I did not run Blacklight's MATLAB reproduction for the Nature paper. My attempt to download the
  Springer source data and run repro.py was blocked in this session. The 78/78 result rests on
  Blacklight's page and published code. My 10^-477.7 figure uses the values printed in Blacklight's
  own table.
- I found no statement from Springer Nature, PLOS, PeerJ or any other publisher responding to the
  report, and no news report quoting one. Absence from search is not proof that none exists.
- I did not read the nine pre-existing corrections to see whether any touches the flagged data.
- I did not review Elton's rng-detector code or his per-journal normalized chart values (images only).
- Why the numbers are in any paper (fabrication, placeholder, undisclosed simulation) is not
  established for any paper on Blacklight's list. No journal notice says fraud.

## Source assets

```text
Asset: "The first 15 draws of np.random.randn() with seed 42" line chart, in "How we found this", Blacklight report
Shows: the fixed shape of the seed-42 stream, which the VO2 figure then repeats
Crop:  keep axis labels and the chart title; it may be better redrawn from the 15 values above
```
```text
Asset: PLOS One figure with deposited values overlaid, captioned "Oxygen uptake in a 3000 m time trial for 15 athletes, from Figure 1 of PLOS One (2026)…", Blacklight report; original is Fig 1 (top-left panel) of pone.0344573
Shows: a published physiology figure whose points are seed-42 output
Crop:  keep the "Mean+SD 3.83113" dashed-line label and the caption's DOI; omit the other three Fig 1 panels
```
```text
Asset: Fig. 2h rose plot, Hoijman et al. Nature 590 (2021), at nature.com/articles/s41586-021-03200-3/figures/2, and Blacklight's published-vs-generated bin-count comparison on the recipe page
Shows: a polar histogram of "direction angles" that is a stretch of MATLAB randn, and that the image matches the 78 generated values bin for bin
Crop:  keep panel h only with its rings and legend; for the comparison, keep both rows and the two mismatched bins
```
```text
Asset: "Papers with randomly generated numbers presented as data, by journal" horizontal bar chart, Blacklight report top
Shows: the journal ranking
Crop:  keep the top five bars with labels; the commission prefers a diagram to a bar chart, so the CSV counts may serve better
```
```text
Asset: Elton's per-journal hit-rate chart normalized by Europe PMC paper counts, "Using the outputs for (albeit crude) metascience research", moreisdifferent.blog
Shows: how the ranking changes when divided by journal size
Crop:  keep axis and journal labels; values are not given in text
```
```text
Asset: Zenodo "MLSS-Full Data.xlsx" Sheet1, columns B–E
Shows: the raw 15-significant-figure values; a table of deposited vs generated values is the clearest exhibit
Crop:  N/A (data, not image)
```

## Discarded

```text
https://wccftech.com/ai-powered-investigation-uncovers-500-scientific-papers-presenting-randomly-generated-numbers-as-real-data-even-flagging-a-nobel-prize-winners-study/: secondary rewrite of Blacklight; primary available
https://news.lavx.hu/article/blacklight-finds-500-papers-presenting-random-numbers-as-measured-data-including-in-nature-and-nature-communications: secondary rewrite; primary available
https://mlq.ai/news/ai-scan-finds-500-papers-whose-data-match-random-number-generators/: secondary rewrite; its "closed-source and anonymous" critique is better sourced from the report itself and from Neuroskeptic
https://i10x.ai/news/random-numbers-as-data-500-papers-ai-audits-blacklight-alzheimers-images: secondary aggregator; adds nothing primary
https://glonce.com/blacklight-and-a-blogger-flag-hundreds-of-papers/: secondary summary of both posts; both primaries read directly
https://kongchang.com/en/articles/reproducing-blacklight-s-prng-data-allegations-with-claude-28-verifications-and-the-ai-plagiarism-detection-dilemma: unattributed third-party reproduction; not needed given my own reproduction (seen only as a search snippet)
https://x.com/moreisdifferent/status/2131179808528732596: social post; superseded by Elton's blog post
```
