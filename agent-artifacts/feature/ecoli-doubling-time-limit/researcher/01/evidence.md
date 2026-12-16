# Evidence: feature/ecoli-doubling-time-limit (researcher 01)

## Read this first: the commission's summary is wrong in two places

**1. Growth did not rise during the biofilm period. It fell.** The commission
says "for roughly the first 20,000 generations growth rose through biofilm on
the vessel walls rather than faster division." The preprint reports the
opposite: during the 4-hour-transfer phase the measured planktonic growth rate
of all lineages *declined* by roughly 5 percent (Fig. 1G; one-sided binomial
test, p = 0.031), and the authors attribute the decline to the cost of the
adhesion machinery that biofilm formation selected for. Biofilm raised fitness
*in the machine* by letting cells escape dilution; it did not raise any
measured growth number. The Nature feature states this correctly ("over the
first 20,000 generations, the growth rates slowed down"). The angle survives
and in fact sharpens: selection in the vessel rewarded a behaviour that made
the cells worse at the trait the experiment existed to select.

**2. "Inflated read-out" is not what the preprint reports.** The commission
asks for a drawing showing "how wall growth seeds the liquid and inflates the
read-out," i.e. that wall growth made the *reported* doubling time look
better than it was. The preprint does not claim this. The machine's own
optical-density traces show the biofilm directly (Fig. 1C: within-cycle OD
excursions during the 4-hour period, gone after the change to 2 hours), and
every doubling-time number in the paper comes from separate external OD
readers running planktonic cells in clean tubes (Methods, "High-resolution
growth curves"; Extended Data Fig. 2). The mechanism to draw is a *selection*
mechanism, not a measurement artefact: attached cells survive dilution because
dilution removes liquid, and they are then left behind at chamber-to-chamber
transfer. The authors' model makes that explicit (Supplementary Note 2). What
wall growth corrupted was the *selective pressure*, not the reported figure.
A visual built on "inflated read-out" would misstate the paper.

Everything else in the commission checks out: doubling time about 19 min to
16.73 min, eight populations, roughly 19,000 generations before the protocol
change, 4 h to 2 h transfers, parallel mutations across independent lines,
larger cells, slower DNA replication, worse starvation survival. Two cautions
on the last three, in Numbers and Contradictions below: the size increase is
not described as a cost, and the replication slow-down was found in one of
two populations tested.

---

The evidence here supports a full account of the experiment's design, the
19,000-generation protocol change and its consequences, the quantitative
trade-offs, and the authors' own model of why a 2-hour transfer interval kills
adhesion. It is thin in one place that the commission asked for: **no named
outside researcher has commented on this preprint in any source I could
reach.** The Nature feature quotes only the paper's own authors. What I have
instead is a competing *primary* claim from a named outside group (Lingchong
You's lab at Duke), which reports a shorter E. coli K-12 doubling time by a
different method and directly contradicts the Nature headline's framing. That
is a real outside position, but it is a published claim and not a comment on
this work. See Limits.

## Sources

```text
URL:         https://www.biorxiv.org/content/10.64898/2026.11.28.767365v1
Kind:        Primary. The authors ran the experiment and own every figure and
             measurement in it. Posted 2026-11-30, CC-BY 4.0, 45 pages,
             version 1, not peer reviewed (the bioRxiv banner states this on
             every page).
Establishes: Firsthand: the apparatus, the protocol and its mid-experiment
             change, all growth-rate and doubling-time measurements, the
             sequencing, the phenotype assays, and the model of attachment
             selection.
Paraphrase:  Eight E. coli populations descended from strain VH1000 (a close
             MG1655 variant with the pyrE defect repaired and lacI/lacZ
             deleted) were held in permanent exponential phase in automated
             dual-chamber turbidostats for 60,000 generations, about two
             years. Cells grow in one 10-ml chamber while the other is
             sterilized with bleach and rinsed, and roughly a tenth of the
             culture is moved to the clean chamber on a fixed timer. The
             transfer is the penalty on cells that stick to the glass: a
             dilution removes liquid and spares them, but a transfer leaves
             them behind. The original timer was 4 hours. Around 19,000
             generations population D learned to build a measurable biofilm
             inside that window, adhesion rose in every lineage, the fim
             switch flipped on, and planktonic growth rate fell. The authors
             halved the interval to 2 hours; the biofilms vanished, adhesion
             reverted, and growth rate rose steeply and passed the ancestor's
             for the remaining 40,000 generations.
Locators:    Abstract; Results, "Long-term adaptation in a dual-chamber
             turbidostat" (pp. 2-3); Fig. 1A-G and caption (p. 3); Methods,
             "Growth conditions" and "Strains and barcoding" (p. 10);
             Supplementary Note 1, "Reactor design" (p. 26).
Quote:       On the design's purpose: the authors set out "to run the least
             eventful long-term evolution experiment possible, by asking what
             happens when selection is freed from the need to chase each new
             crisis or opportunity" (Introduction, p. 1). On how that turned
             out: "Instead, the first 60,000 generations proved remarkably
             eventful" (Discussion, p. 10).
```

```text
URL:         https://www.biorxiv.org/content/10.64898/2026.11.28.767365v1
             (same document; separate entry for the quantitative core)
Kind:        Primary.
Establishes: Firsthand: every figure in the Numbers section below.
Paraphrase:  The ancestor grows with a stable doubling time of about 19
             minutes in this medium. By 60,000 generations the fastest strain
             reaches 16.73 plus or minus 0.10 minutes, which the authors call
             a 14 percent gain in growth rate over the ancestor and "among the
             fastest ever recorded for E. coli." Motility was lost entirely by
             30,000 generations. Exponential-phase cell volume rose 15 to 70
             percent. Starvation viability after 24 hours fell 17 to 52
             percent against an ancestor that held nearly full viability.
             Chromosome replication time rose from 34.5 to 38.1 minutes in
             population F while that population grew faster than the ancestor.
Locators:    Results p. 3 (doubling time, Extended Data Fig. 2A); Fig. 1G
             (full doubling-time series); Fig. 3A (motility), 3B (size), 3E-F
             (starvation); Fig. 5C and Results, "Paradoxical slow-down of DNA
             replication" (p. 9).
Quote:       On what the replication result does and does not mean: the
             authors conclude it "demonstrates that DNA replication is not a
             bottleneck for fast growth, even at doubling times way below that
             of the ancestor" (p. 10). This is the sentence that stops the
             slow replication from being read as a cost of speed.
```

```text
URL:         https://www.biorxiv.org/content/10.64898/2026.11.28.767365v1
             (same document; separate entry for the attachment model, which
             is the paper's own answer to "why did halving the interval
             work?")
Kind:        Primary.
Establishes: Firsthand: a quantitative account of when sticking to the wall
             pays and when it does not, as a function of the transfer
             interval.
Paraphrase:  The authors model a cell that spends a fraction of its time
             attached. Attachment buys survival at each in-place dilution and
             costs the cell its descendants at each transfer, plus whatever
             growth it gives up while attached. Under the 4-hour protocol
             there are about 8.7 dilutions per transfer cycle, so the
             dilution benefit accumulates and attachment pays unless attached
             cells grow more than about three times slower than free ones.
             Under the 2-hour protocol there are about 2.7 dilutions per
             cycle, the benefit shrinks while the transfer penalty stays
             fixed, and attachment stops paying once attached cells are even
             moderately slower. Halving the interval cut the per-cycle fitness
             advantage of attachment by more than eightfold in the case most
             favourable to attachment.
Locators:    Supplementary Note 2, "Model Development" (pp. 28-30), the
             critical-penalty result at eq. 25 (p. 31), and "Summary and
             limitations" (p. 40); Extended Data Figs. 11-14 (pp. 33-35).
Quote:       The frontier is not fixed: "Faster planktonic growth can
             therefore widen the range of costly adhesion phenotypes that are
             able to invade, so the earlier 12% threshold is specific to the
             20-minute growth rate at the time of protocol change, rather than
             a fixed long-term bound" (Supplementary Note 2, "Changing growth
             rates," p. 39).
```

```text
URL:         https://www.nature.com/articles/d41586-026-04030-x
Kind:        Secondary. Nature's news desk reports on the preprint from
             outside the authoring group. Ewen Callaway wrote it; it carries
             no author of the paper. Gated: the page serves roughly the first
             two thirds and then requires a login. The portion served covers
             everything cited here.
Establishes: Repeats, not establishes: the doubling times, the generation
             count, the biofilm episode and the protocol change. Establishes
             firsthand only the on-record statements its reporter obtained.
Paraphrase:  Callaway reports the experiment ran continuously for two years
             apart from the COVID-19 pandemic and other interruptions, and
             that the LTEE took about 25 years to reach a comparable
             generation count. He writes that the first prototype was not as
             hands-off as hoped and that bleach spills were common. He credits
             Antoine Vigouroux and Sadık Yıldız with conducting the
             experiment, and reports the group's ambition to reach more than
             one million generations.
Locators:    Lede and the section "Evolving to divide quickly"; published
             2026-12-10 (the page's own datePublished field); doi
             10.1038/d41586-026-04030-x.
Quote:       Paulsson, described by Nature as "a biophysicist at Harvard
             University in Cambridge, Massachusetts," is quoted: "We want to
             see what happens to cells as you're pushing the limits of what is
             possible in cell division." Vigouroux, described as having
             "conducted the experiment along with fellow systems biologist
             Sadık Yıldız while working in Paulsson's laboratory at Harvard,"
             is quoted on the prototype: "Anything that could go wrong did."
Note on titles: Nature's "biophysicist at Harvard University" is looser than
             the preprint's own affiliation line, which places Paulsson at
             Harvard Medical School (Department of Systems Biology, per the
             bioRxiv corresponding-author record). Use the preprint's. Porse
             and Steel are at the Department of Engineering Science,
             University of Oxford, UK, not Harvard. Vigouroux and Yıldız are
             marked equal first authors.
```

```text
URL:         https://www.biorxiv.org/content/10.64898/2026.08.05.743033v1
Kind:        Primary, for its own claim. Hamrick et al., corresponding author
             Lingchong You, Duke University, posted 2026-08-06. This group
             owns its 15.9-minute figure; it is not a comment on the Paulsson
             work. Cited as reference 2 in the Nature feature.
Establishes: Firsthand: that a different selection scheme produced a faster
             E. coli K-12 clone than the Paulsson lineages, and that its speed
             came with a measured cost.
Paraphrase:  Using a "Red Queen" synthetic gene circuit to suppress
             slow-growing cells, the Duke group evolved MG1655+FHr for about
             70 days, roughly 1,000 generations. After removing the circuit, a
             top clone reached a maximum specific growth rate of 2.61 per
             hour, a doubling time of 15.9 minutes, against 18.1 minutes for
             evolved controls and 20.3 minutes for the ancestor. The gain came
             with roughly a threefold increase in lag time. The authors argue
             the long-standing 20-minute plateau is "a multi-trait optimum
             under conventional batch selection rather than an absolute
             constraint."
Locators:    Abstract (via the Crossref deposit of the preprint's JATS
             abstract and the bioRxiv record for doi
             10.64898/2026.08.05.743033).
Quote:       The abstract opens: "The laboratory Escherichia coli K-12 strain
             has doubled no faster than ~20 minutes for decades. This plateau
             could reflect a biophysical limit or simply the way batch culture
             selects on growth rate."
Caveat:      I read this one's abstract and metadata, not its full text. Any
             claim the article makes about this paper beyond the abstract
             needs the PDF opened first.
```

```text
URL:         https://pmc.ncbi.nlm.nih.gov/articles/PMC7239375
Kind:        Primary for the theoretical bound, and a Paulsson-lab document.
             Author manuscript of Reuveni, Ehrenberg and Paulsson, "Ribosomes
             are optimized for autocatalytic production," Nature 547, 293-297
             (2017), doi 10.1038/nature22998. Reuveni and Paulsson at Harvard
             Medical School; Måns Ehrenberg at Uppsala University.
Establishes: Firsthand: why a hard floor on bacterial doubling time exists at
             all, which is the background the 16.7-minute figure is measured
             against. Nature's feature cites it as reference 3, so it is the
             lab's own stated frame for "the limits of cell division."
Paraphrase:  Because ribosomes are what build ribosomes, the time a ribosome
             needs to produce a new set of ribosomal proteins sets a lower
             bound on how fast a cell can double: each extra ribosome that
             shares the translation burden is also one more ribosome that has
             to be made. The authors put that floor at roughly 6 minutes and
             say it "appears to explain the observed limits on bacterial
             growth."
Locators:    Introduction, unnumbered opening section; the bound is restated
             in the Fig. 4B legend as "the bound on generation time set by
             ribosome production."
Quote:       "the ribosome doubling time places a hard bound on the cell
             doubling time, since for every additional ribosome to share the
             translation burden there is also one more to make."
Caution:     The paper gives no numeric minimum doubling time for E. coli.
             The ~6 minutes is the ribosome self-production time, not a
             predicted minimum generation time. Do not write "the theoretical
             floor is 6 minutes."
```

```text
URL:         https://theprint.in/science/bacteria-evolved-divide-faster-cutting-reproduction-time/3124012/
Kind:        Secondary, and second-hand at that: ThePrint (Janaki Pande,
             2026-12-11) re-reports the Nature feature and attributes its one
             Paulsson quote to Nature. It establishes nothing firsthand.
Establishes: Only that the Nature account propagated. Useful solely as
             confirmation that no additional named source entered the story
             downstream.
Paraphrase:  Repeats the 16.7-minute, 19-minute, 60,000-generation, eight-
             population and 4-hour-to-2-hour figures, and the Lenski
             comparison.
Locators:    Full article, 2026-12-11.
```

## Contradictions

- **The commission against the preprint, on the direction of growth during
  the biofilm era.** Covered at the top of this file. The commission says
  growth rose; Fig. 1G shows it fell. The Nature feature agrees with the
  preprint.
- **The commission against the preprint, on what wall growth corrupted.**
  The commission's "inflates the read-out" framing is not in the paper. Wall
  growth distorted the selection, and the reported doubling times come from
  external readers on planktonic cells. Covered at the top.
- **"Fastest-growing bacteria" (Nature's headline) against the Duke
  preprint.** Hamrick et al. report 15.9 minutes for an E. coli K-12 clone,
  faster than the 16.73 minutes here, four months earlier, and Nature's own
  reference list cites that preprint. The preprint's own wording is the
  careful one, "among the fastest ever recorded for E. coli," not the
  fastest. Nature's headline is also loose in a second way: Vibrio natriegens
  divides in under 10 minutes and is the standard holder of the
  fastest-bacterium title. Any sentence in the article about records should
  track the preprint's hedge, not the headline.
- **The commission's "faster cells paid in size" against the preprint's own
  reading.** The preprint does not treat the size increase as a price paid.
  It reports a 15 to 70 percent volume increase in exponential phase, notes
  the same direction was seen in the LTEE (Grant et al. 2021), and treats
  stationary-phase morphology as a *latent* trait drifting without selection,
  diverging "in seemingly random directions" between lineages with no
  correlation to the exponential-phase change. Size is a correlate of speed
  in this paper, not a cost of it.
- **The commission's "paid in DNA replication" against the preprint's
  conclusion.** Replication slowed in population F (34.5 to 38.1 min,
  p = 0.008) and did not change in population B (p = 0.78). Only two evolved
  populations were tested. The authors' stated reading is the reverse of a
  cost: slow replication shows that replication is "not a bottleneck for fast
  growth." They offer two speculative explanations, gene-dosage reallocation
  toward the origin and mutation-rate reduction, and label both unresolved.
- **Trade-off against accumulated damage.** The authors test whether the
  degraded traits track the number of fixed mutations and find they do not:
  cell width p = 0.50, length p = 0.54, starvation AUC p = 0.77. Their
  reading is that these are "active trade-offs, rather than the passive
  accumulation of mutations in stationary-phase circuits." This is the
  preprint's strongest claim that speed cost something, and it rests on the
  absence of a correlation across five lineages, which is weak evidence in
  the usual direction: a null result with n small.
- **Internal, on the protocol change's generality.** The 2-hour interval
  suppresses adhesion for the growth rate the cells had *at the time*. By
  60,000 generations the cells are faster, which widens the range of costly
  adhesion phenotypes that could invade (Supplementary Note 2, p. 39). The
  authors also raise "evolutionary hysteresis": adhesion established under
  the permissive protocol might persist under the stricter one. The route was
  closed, not sealed.

## Numbers

```text
Figure: Ancestor doubling time, about 19 min (stated as "a stable doubling
        time of ~19 min")
Owner:  Vigouroux et al. 2026, Results p. 3
Scope:  Strain VH1000 in Tryptic Soy Broth at 37 C, in the OD range 0.01-0.1
```

```text
Figure: 16.73 +/- 0.10 min, fastest strain at 60,000 generations
Owner:  Vigouroux et al. 2026, Results p. 3, citing Extended Data Fig. 2A
Scope:  Best single lineage, external OD readers, same medium and
        temperature. Described as a 14% growth-rate gain over the ancestor.
        Fig. 1G shows all five tracked lineages ending between roughly 16 and
        18 min, so 16.73 is the best line, not the cohort.
```

```text
Figure: 60,000 generations; 8 populations maintained; 5 analysed (A, B, C, D,
        F); about 2 years elapsed; about 80 generations per day
Owner:  Vigouroux et al. 2026, Abstract; Results p. 2; Introduction p. 2
Scope:  Three of the eight reactors were taken over by descendants of one
        population during the first half and are treated as "partial replays."
        Discovered at 35,000 generations via sequencing; barcodes added near
        35,000 generations; no cross-contamination since.
```

```text
Figure: Transfer interval 4 h, then 2 h from about 19,000 generations
Owner:  Vigouroux et al. 2026, Fig. 1B caption; Results p. 2
Scope:  About one tenth of the culture moved to the clean chamber per
        transfer; roughly 2-fold in-place dilutions between transfers;
        minimum inter-dilution gap 0.33 h. Mean dilutions per cycle: 8.7
        under 4 h, 2.7 under 2 h.
```

```text
Figure: Biofilm appeared within 2-3 h of arrival in a new tube, in
        population D, at roughly 19,000 generations
Owner:  Vigouroux et al. 2026, Results p. 2, Fig. 1BC
Scope:  One population first; adhesion then rose in all lineages
```

```text
Figure: Adhesion up to 39 +/- 5-fold over the ancestor
Owner:  Vigouroux et al. 2026, Results p. 2, Fig. 1D
Scope:  Crystal violet assay at about 3.5 h of growth, normalized to the
        ancestor, all lineages, all p < 0.004 (two-sided Welch with
        Benjamini-Hochberg correction)
```

```text
Figure: About 5% decline in planktonic growth rate during the 4-h phase
Owner:  Vigouroux et al. 2026, Fig. 1G; restated in Supplementary Note 2
        p. 35 as "approximately 5%"
Scope:  All lineages, measured in separate external OD readers, one-sided
        binomial test p = 0.031. This is the number the commission has
        backwards.
```

```text
Figure: fimH, 903 bp, received 9 mutations including parallel mutations at
        the same residue; V77A previously reported in short-term selection
        for non-specific adhesion
Owner:  Vigouroux et al. 2026, Results p. 2, Fig. 1F
Scope:  Across the five tracked lineages, during the 4-h phase
```

```text
Figure: Attachment's per-cycle log fitness advantage cut more than eightfold
        by halving the interval; under 4 h attachment pays unless attached
        cells are more than about three times slower (critical penalty
        0.7 of the free-growth rate); under 2 h the critical penalty falls to
        about 0.46, i.e. attachment stops paying once attached cells double in
        more than about 37 min against 20 min for free cells
Owner:  Vigouroux et al. 2026, Supplementary Note 2, eq. 25 and p. 31;
        "Summary and limitations" p. 40
Scope:  Model with dilution ratio D = 0.5 and transferred fraction T = 0.1,
        evaluated in the best case for attachment (no growth penalty) and
        across attachment/detachment timescales. Literature estimates of the
        attached-state penalty are of order half the free rate, which puts
        the real cells on the "attachment not selected" side under 2 h.
```

```text
Figure: Motility: sharp decline in all lineages by 15,000 generations, gone
        entirely by 30,000
Owner:  Vigouroux et al. 2026, Results p. 6, Fig. 3A, Extended Data Fig. 6
Scope:  Microscopy of exponential cultures plus soft-agar assay for lineages
        A and F. The authors note flagella consume roughly 10% of the cell's
        energy budget (citing Schavemaker and Lynch 2022).
```

```text
Figure: Exponential-phase cell volume +15% to +70%
Owner:  Vigouroux et al. 2026, Results p. 6, Fig. 3B
Scope:  60,000-generation populations against the ancestor. Stationary-phase
        diameters diverged with no correlation to the exponential change, and
        no significant link to the number of fixed mutations (width p = 0.50,
        length p = 0.54, regression slope t-test, DF = 6).
```

```text
Figure: Starvation viability down 17-52% after 24 h
Owner:  Vigouroux et al. 2026, Results p. 7, Fig. 3E
Scope:  Evolved lineages against an ancestor that "retained nearly full
        viability after 24 hours" and only began decaying after a one-day
        delay. BacTiter-Glo ATP luminescence, three replicates, measured
        every 24 h over 3 days from the onset of stationary phase. Loss of
        viability showed no significant relation to mutation count
        (p = 0.77, DF = 3, Fig. 3F).
```

```text
Figure: Chromosome replication time 34.5 +/- 0.3 min (ancestor) to
        38.1 +/- 0.5 min (population F), a 10% increase, p = 0.008;
        population B unchanged, p = 0.78
Owner:  Vigouroux et al. 2026, Results p. 9, Fig. 5C
Scope:  Two evolved populations only (B and F), re-sequenced in exponential
        phase with growth rate recorded simultaneously; two-sided Dunnett's
        test. Origin-to-terminus read-count ratios: 3.71 +/- 0.04 (WT),
        3.94 +/- 0.03 (B), 4.57 +/- 0.01 (F).
```

```text
Figure: fhuA, the most mutated gene: 1 multi-residue deletion, 4 mobile
        element insertions, 7 frameshifts, 2 premature stop codons; by 60,000
        generations every population but one had fixed exactly one fhuA
        variant
Owner:  Vigouroux et al. 2026, Results p. 7, Fig. 4A
Scope:  All tracked populations. fhuA is the ferrichrome transporter and the
        entry point for phage Phi80, which was present in the ancestor's
        chromosome as a prophage from the start, producing virions
        continuously at up to 20 PFU/ul at OD 0.1. A putative
        lysogenic-to-lytic conversion is visible as a population collapse in
        the machine's OD trace for population C at about 49,000 generations.
```

```text
Figure: Hypermutators: 3 lineages, with mutation-rate increases of
        40 +/- 2-fold (mutS G696E), 8.5 +/- 2-fold (mutL 6-bp deletion) and
        4.4 +/- 0.4-fold (pMutS promoter point mutation); mutS(G696E)
        reverted to wild type in every branch
Owner:  Vigouroux et al. 2026, Results p. 4, Fig. 2AB, Extended Data Fig. 3AB
Scope:  Per generation, relative to non-mutators, across the experiment
```

```text
Figure: Parallel hotspots: rpsG C-terminus (three lineages fixed the same
        L157* nonsense truncating the S7 ribosomal protein by 23 residues,
        one fixed a 14-bp deletion in the same area, L159P on its way to
        fixation in a fifth); prfB Thr246 mutated four times independently;
        glyQ Glu48 fixed three times
Owner:  Vigouroux et al. 2026, Results p. 5, Fig. 2F
Scope:  Five tracked lineages. The authors identify these as reversions of
        "domestication scars" peculiar to MG1655: against a database of 2,623
        diverse wild-type strains, MG1655's rpsG and prfB alleles are both
        already reported to cause defects, and its glyQ Glu48 allele occurs
        in 0.2% of wild strains.
```

```text
Figure: LTEE comparison: 12 populations, daily manual transfer for 38 years,
        about 25 years to reach 60,000 generations, against about 2 years
        here; mutation fixation rate per unit time an order of magnitude
        higher in the turbidostat
Owner:  Vigouroux et al. 2026, Introduction p. 1 and Results p. 4 (fixation
        rate), citing Lenski 2023 and Good et al. 2017
Scope:  This is the one sentence of LTEE context the commission allows. The
        preprint, not the Nature feature, is the source for it.
```

```text
Figure: Competing claim: 15.9 min doubling time, 2.61 /h maximum specific
        growth rate, against 18.1 min for evolved controls and 20.3 min for
        the ancestor, with about a 3-fold increase in lag time
Owner:  Hamrick et al. 2026 (Lingchong You, Duke), doi
        10.64898/2026.08.05.743033, abstract
Scope:  Clone RQ70 in shake-flask culture after about 1,000 generations of
        amplified selection with a Red Queen gene circuit, circuit then
        removed. Different strain background (MG1655+FHr), different medium,
        different assay. Not directly comparable to a turbidostat doubling
        time, which is exactly why the comparison needs stating carefully if
        the article makes it.
```

## Limits

- **No named outside researcher has commented on this preprint.** This is the
  commission's one explicit requirement I could not meet. The Nature feature
  quotes Paulsson and Vigouroux only. Lenski appears in it as background and
  is not quoted. ThePrint reproduces Nature's Paulsson quote. Searches across
  general and science press found no independent comment, critical or
  otherwise. The substitute available is the Duke group's competing primary
  claim, which is a named outside *position* (Lingchong You, corresponding
  author, Duke University) on the same question of whether the 20-minute
  plateau is a real limit, and it reaches a different answer by a different
  route. Treat it as a rival result, never as a comment on this work, and do
  not write that anyone "questioned" the Paulsson findings. If the article
  needs a genuine outside voice, the orchestrator should decide whether to
  commission one or to drop the requirement.
- **The Nature feature is gated partway through.** I read the portion served
  without a login, which covers the lede through the fhuA and phage
  paragraph. If a later section of that piece contains further outside
  comment, I did not see it. The two quotes recorded above are verbatim from
  the served portion.
- **The Duke preprint was read as abstract and metadata only.** I did not
  open its full text. Nothing beyond its abstract should be attributed to it.
- **No tabulated source data.** The preprint ships figures, not data tables.
  The authors publish figure-generating code and genetic-variant datasets at
  https://github.com/Antovigo/Perpetual_exponential_growth, which I did not
  open. If the article wants a redrawn doubling-time chart rather than a
  captured figure, that repository is where the Fig. 1G series would come
  from, and somebody has to check what is actually in it.
- **No per-lineage doubling-time values are printed in the text.** Only
  16.73 +/- 0.10 min for the best strain is given numerically. Fig. 1G and
  Extended Data Fig. 2A plot the rest. Reading values off those plots is
  estimation, and the article should not state a precise number it took from
  a pixel.
- **The paper does not identify where the limit on division speed sits.** The
  commission asks "what the post-fix lines show about where the limit sits."
  The honest answer from this preprint is that they do not show a limit.
  Growth rate was still rising at 60,000 generations (Fig. 1G), the authors
  explicitly plan to continue, and the one mechanism they tested as a
  candidate bottleneck, DNA replication, they rule out. What the lines show
  is which traits degraded on the way, not where the floor is. An article
  claiming the experiment located the limit would overstate it.

## Source assets

```text
Asset: Figure 1, panels B and C, p. 3 of the preprint PDF. Panel B is the
       experiment's timeline bar: "4 h transfers" running from 0 to about
       19,000 generations, then "2 h transfers" to 60,000, with the
       annotation "19,000 generations / D evolves <4h biofilm formation."
       Panel C is the machine's own optical-density trace over a 10-hour
       window, drawn twice: during the 4-h period, with labelled biofilm
       excursions and OD climbing to about 0.2; during the 2-h period, with
       "biofilm disappears" and a clean sawtooth.
Shows: Exactly what the protocol change did, in the instrument's own
       readings, in one picture. The sawtooth is the dilution cycle; the
       departures from it are the wall population. This is the single
       strongest visual in the paper for the commission's central section.
Crop:  Must keep the generation axis of panel B and both halves of panel C
       together, since the whole point is the before-and-after. Must keep the
       OD axis labels and the time axis in hours. The "biofilms" and "biofilm
       disappears" annotations are part of the evidence and must not be
       cropped out. Do not crop to the 4-h half alone.
```

```text
Asset: Figure 1, panel G, p. 3. Doubling time in minutes against generations
       (0 to 60,000) for each of the five tracked lineages, as five small
       panels in a row, with individual replicate points, a median line, a
       shaded band, and a vertical dashed line marking the transfer-interval
       change.
Shows: The rise and fall: doubling time drifting upward or flat through the
       4-h phase, then falling steadily after the dashed line to between
       about 16 and 18 minutes. The dashed line is what makes it an argument
       rather than a trend.
Crop:  The dashed line and its "4 h | 2 h" label must survive any crop, and
       so must the y-axis in minutes. Cropping to a single lineage loses the
       parallelism across independent populations, which is half the point.
```

```text
Asset: Figure 1, panel A, p. 3. Three stacked schematics comparing daily
       dilutions (the LTEE: lag, exponential growth, starvation over 24
       hours), a single-chamber turbidostat (exponential growth, then
       "biofilm escapes dilutions"), and the two-chamber design (alternating
       growth and cleaning in paired reactors, with transfer arrows).
Shows: Why the second chamber exists, in one picture: it is the only thing
       that penalizes a cell stuck to the glass. This is the mechanism the
       commission wants drawn, and the paper's own drawing already states it
       correctly.
Crop:  Keep all three rows. The argument is comparative, and the middle row
       (the plain turbidostat, with its explicit "biofilm escapes dilutions"
       label) is the one that explains the problem the design solves.
```

```text
Asset: Extended Data Figure 1, panels A and B, p. 20. Engineering drawing of
       the dual-chamber machine's liquid-handling layer: water, medium and
       bleach feeds, solenoid valves, the two reactors L and R, waste and
       transfer lines; panel B shows the three states as simple icons
       (growth, sterilization, transfer).
Shows: Panel B in particular reduces the whole apparatus to three states and
       would carry a redrawn SVG diagram faithfully.
Crop:  Panel B alone is usable and legible. Panel A is dense with valve
       symbols and would need to run large or not at all.
```

```text
Asset: Figure 3, panel E, p. 6. Relative ATP signal against days of
       starvation (0 to 3), five small panels, each plotting the ancestor
       against one evolved lineage, with shaded min-median-max bands over
       three replicates.
Shows: The ancestor's flat first day against the evolved lineages' immediate
       drop. The shape difference, a delay rather than a slope, is clearer
       here than any single percentage.
Crop:  Keep the WT trace in every panel kept; an evolved curve without its
       paired ancestor says nothing.
```

```text
Asset: Figure 5, panel C, p. 9. Total chromosome replication time in minutes
       for WT, B and F, with the two p-values (0.78 and 0.008) printed on the
       figure.
Shows: That the slow-down is one population out of two tested, and the figure
       prints the null result alongside the positive one.
Crop:  Must keep all three strains and both p-values. Cropping to WT and F
       would turn a two-population result into a general one.
```

```text
Asset: Extended Data Figure 18, p. 40. Maximum tolerable adhesion machinery
       cost against attached-state growth penalty, with one curve per
       planktonic doubling time (20, 18, 16, 14 min), a horizontal dashed line
       at the observed 5% adhesion cost, and a vertical line at the
       literature's 50% attached-state penalty, with the regions labelled
       "Favour attachment" and "Oppose attachment."
Shows: The invasion frontier, and the finding that it moves: as the cells get
       faster, the region favouring attachment grows. This is the figure
       behind the preprint's own caution that the 2-hour fix is not permanent.
Crop:  The two reference lines and the two region labels are the content.
       Without them it is four unlabelled curves.
```

## Discarded

```text
https://www.biorxiv.org/content/10.64898/2026.11.28.767365v1.full.pdf: not
  discarded as a source, but recorded here as a fetch note. bioRxiv rate-
  limits aggressively and returned 429 for roughly 25 minutes before serving
  the PDF. It is gated by rate limit, not dead. The address to cite is the
  landing page, https://www.biorxiv.org/content/10.64898/2026.11.28.767365v1,
  not the .full.pdf route I fetched through.
https://research.draconitic.com/paper/97xt9jghrwxw3: abstract reproduction
  with no figures or full text. Adds nothing the preprint does not own.
https://jclub.com.au/a/10.64898/2026.11.28.767365: an AI-generated summary of
  the abstract, explicitly not written by the authors. Not citable.
https://positron.today/posts/2026-12-10-what-the-worlds-fastest-growing-bacteria-reveal-about-evolut/:
  an unbylined aggregator summary of the Nature feature, naming no
  researchers. A retelling of a retelling.
https://hitechub.com/what-the-worlds-fastest-growing-bacterium-reveals-about-evolution/:
  returns HTTP 410 Gone. Aggregator of the Nature feature in any case.
https://theprint.in/science/bacteria-evolved-divide-faster-cutting-reproduction-time/3124012/:
  read and recorded above, but carries no independent reporting. Its one
  quote is Nature's. Use it for nothing the Nature feature does not already
  support.
https://www.nature.com/articles/nature23287: wrong DOI, reached by guess. It
  is a retraction note on an unrelated Cdc6 paper. The Paulsson ribosome paper
  is nature22998.
https://www.mpg.de/21897436/cell-division-at-record-speed: Max Planck release
  on Vibrio natriegens, surfaced while checking the "fastest bacterium"
  claim. Relevant only as background to the headline caveat, and I did not
  open it far enough to cite. If the article makes the Vibrio comparison,
  somebody must open a primary source for it first.
```

## Orchestrator addendum (2026-12-16): owning source for the flagellar cost figure

- Source: Paul E. Schavemaker and Michael Lynch, "Flagellar energy costs
  across the tree of life", eLife 2022;11:e77266. Kind: primary (owns the
  estimate). Opened at https://pmc.ncbi.nlm.nih.gov/articles/PMC9323006/
  (elifesciences.org returned 406 from this runtime).
- Locator: Results, section "Bacteria – cost of the E. coli flagellum":
  > "Thus, the costs of constructing and operating flagella relative to the
  > whole-cell energy budget are 5.0% and 5.2%, respectively."
- Locator: Results, Table 1: combined relative total cost for all E. coli
  flagella, 10.2%.
- Supports: E. coli's flagella cost about 10% of the whole-cell energy
  budget (5.0% to build, 5.2% to run), on these authors' estimate. Cite this
  ahead of the preprint for that figure.
