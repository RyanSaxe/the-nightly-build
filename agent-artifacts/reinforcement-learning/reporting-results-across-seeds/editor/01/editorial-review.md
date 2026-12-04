# Editorial review: reinforcement-learning/reporting-results-across-seeds (editor/01)

## Correct

Thesis, from the draft alone: a claim that one design beats another is a claim
about two distributions over seeds, so a report shows every run and a bootstrap
interval. The interval's width shrinks as 1/√n, which sets the seeds a gap
needs, and at few seeds it covers less than its stated 95%. Under it:

1. Two three-seed reports of the same Key and Door comparison disagree (no-wait
   +4.7, then baseline +0.3). Held. Fig. 1's dots, bars and labels match
   `runs.py` output exactly.
2. The resampled mean has variance ((n − 1)/n)·s²/n, and at three seeds the
   percentile interval is exactly [min, max], so coverage is
   1 − P(X > μ)³ − P(X < μ)³. Held. I rederived both. 2787/4000 runs score
   above 9.55, which gives 0.634, and the simulation gives 0.641. Hesterberg
   Sec. 3.2 (p. 22, opened) states the same factor.
3. Coverage climbs toward 95% only at 80 to 160 seeds, and dropping the 310
   zero runs restores the symmetric 75% with misses split both ways. Held on
   the printed `--drop-failures` output.
4. Removing wait gains about 0.2 in the mean and about 0.4 in the IQM, and the
   difference comes from extra zero runs without wait. Held. I reran the
   handoff's unseen-seed check on seeds 4000-7999 myself and got +0.20
   [−0.01, +0.41] and +0.35 [+0.13, +0.55] for the mean, +0.45 and +0.46 for the
   IQM, and more zero runs without wait in both reports. The derived three-seed
   coverage on that population is 0.648.

Every listing (`runs.py`, `bootstrap.py`, `coverage.py`, `coverage.py
--drop-failures`, `gap.py`) reran byte-identical to its printed output in a
folder holding only those files and the published `keydoor.py`. The cache took
3 min 5 s on 4 cores. `q_learning` and `solved` match `project.py` verbatim.
Every SVG coordinate in Figs. 1 to 4 matches the printed numbers.

Breaks and fixes:

- **Headline.** "Miss the true mean a third of the time" understated the miss
  rate. The run misses 35.9%, the formula 36.6%, and the derived rate on all
  three of the handoff's other populations is 35-37%. I changed it to "more than
  a third" and added "95%", because the claimed level is what makes the miss
  rate news. Why this matters said "about two times in three". It now gives
  64%.
- **Small-n width shortfall.** Handoff check 4 says the derived √((n − 1)/n)
  factor is the only cause of the narrow three-seed width. It isn't. Width × √n
  is 7.72 against 12.31 (0.63), and √(2/3) is 0.82. I computed the rest off the
  page: three-run reports average s at 0.75σ with the zero runs in and 0.85σ
  with them dropped, because 78% of three-seed reports draw no zero run. The
  page placed "starts out too narrow" next to the factor and never reconciled
  18% with 37%. I added two sentences: the factor accounts for about half, most
  of the rest comes from s, and most three-seed reports include no zero run. The
  printed `--drop-failures` widths (4.45 against 6.27) are the removal test for
  that last clause.
- **The comparison's own number had no interval.** The dek, the section and
  the 3,900-seed arithmetic all used the pooled +0.22 as a bare point estimate,
  in a lesson whose rule is to report an interval for the quantity claimed. I
  added two lines to `gap.py` that resample the pooled gap. It prints [+0.08,
  +0.36], and no earlier output line changed. The page and dek now carry the
  interval.
- **IQM framing.** "The IQM gives a steadier answer" presented it as a better
  estimate of the same thing, against the commission's decision. It now opens
  as a different quantity and says the IQM never counts the zero runs.
- **Agarwal locators.** App. A.3 says "at least 20-30 runs per task". The page
  had dropped "at least", and I put it back. Sec. 1 says 3-10 runs are
  "prevalent in deep RL". It isn't a survey, so "the deep RL papers they
  surveyed" went.
- **Smaller fixes.** "Overlap almost entirely" overstated an overlap of about
  70% of each interval. "Each n from 3 to 160" now reads seven seed counts.
  "So one report's interval clears zero and the other's doesn't" now says what
  a 2-standard-error gap implies: a report clears zero about half the time
  (Φ(0.17) ≈ 0.57, consistent with the handoff's four reports).

Sources. Every printed `href` and `data-nb-url` was opened. The arXiv, JMLR and
PyPI addresses return 200. The rliable archive banner reads "archived by the
owner on Oct 15, 2025" (fetched today). Both Efron DOIs resolve through Crossref
to the right articles. Taylor & Francis and Project Euclid refuse automated
clients, so I read Efron 1979 (Sec. 2, steps 1-3) and Efron and Gong (Sec. 5,
eq. 16, credited to Efron 1981c) from the scans the evidence names. The Patterson
quote is verbatim on printed p. 14. Sec. 4.4 runs pp. 29-32. Colas Sec. 3.2
resamples each algorithm separately, pp. 9-10. All seven `data-nb-kind="primary"`
labels hold: each document is cited for its own method, finding or status.

## Reads well

Nothing in the draft was filled from a pattern. The edges carry reporting.
"Key and Door's scores are far from symmetric" ends the derivation and is the
question the next section answers. "A width measured on a few pilot seeds
therefore understates how many seeds a gap needs" follows from the run.

Two sentences went for misstating the record rather than for slop: "a steadier
answer" and "the papers they surveyed". "Reports this small are common" replaces
the bare Agarwal sentence, so the citation now does a job in the paragraph. Two
clumsy phrases were rewritten: "so it takes them from Key and Door" and "the
earlier lesson", which was ambiguous after a link to the DQN lesson. I found no
clause lifted from the commission or the voice-guide passages.

Against the recent record: Why this matters closes on a measured finding, not a
forecast. The dek opens on a noun phrase, not a participle or quantity. Neither
"one line of expectation" nor "a line each" appears. The headline keeps the
house "<artifact> <verb> <object> with a number" shape, which the commission
allowed.

## The experience

The page reads in order: a reversal the course can't yet explain, the bootstrap
worked on the three runs from that reversal, the derivation, the coverage run
that checks it, and the earlier lesson's open question settled. Each figure sits
beside the prose that reads it. All four figures and both equations render at
390 px and 1280 px in light and dark, with no page overflow and no console
errors. Table 1 is 500 px wide on a 348 px card at phone width. The runtime
scrolls it as documented, but nothing signals the hidden second column. The
`txt` label column's phone minimum of 14rem leaves no restructure that fits, so I
left it. That belongs to the furniture, not to this piece.

Prose count on the rendered page: 2,212 words, excluding headings, title, dek,
summaries, code, printed output, SVG text, equations, reading bands and sources.
With headings it is 2,267. That is about the 2,200 ceiling, so no whole idea was
cut.

What the piece gives beyond its sources: an exact, checkable account of why a
three-seed percentile interval undercovers (it is [min, max], so it misses
whenever all runs fall on one side of μ). The account is confirmed on the
course's own 4,000-run population, and it resolves the wait comparison that the
same-design lesson left open, with intervals. That matches the handoff's
original-work sentence except for one claim: the spread derivation explains
only part of the small-n width shortfall, and the page now says so.

## Edits

- Headline (title, nb-meta, h1): "a third of the time" changed to "more than a third of the time", and "95%" added.
- Dek (nb-meta and header): "version" changed to "agent", and "put its lead at 0.22 starts" changed to "put its lead between 0.08 and 0.36 starts".
- Why this matters: "about two times in three" replaced with "it does so in 64% of reports", split into two sentences.
- Orientation: Agarwal sentence rewritten as "Reports this small are common: … call 3 to 10 runs per task prevalent in deep RL".
- Orientation: the run-cost paragraph now says the lesson stays with Key and Door, names `scores` as the function that trains the 8,000 runs, and names the lesson `keydoor.py` comes from.
- Fig. 2 math caption cite: Hesterberg locator given p. 22 and `#page=22`.
- Coverage: "at each n from 3 to 160 seeds" changed to "at each of seven seed counts from 3 to 160".
- Coverage: added two sentences apportioning the three-seed width shortfall between √(2/3) and s.
- Coverage: "needed 20 to 30 runs" changed to "needed at least 20 to 30 runs".
- Removing wait: "overlap almost entirely" changed to "overlap over most of their width".
- Removing wait: added the pooled gap's 95% interval [+0.08, +0.36], and split the sentence.
- Removing wait: the 2-standard-error sentence now says a report's interval clears zero only about half the time.
- Removing wait: the IQM paragraph opens as "measures a different quantity", and the zero-run sentence moved ahead of the IQM gap.
- `gap.py`: the pooled block now resamples the gap and prints its interval. The sd moved to its own labelled line, and the docstring notes the closing lines. Rerun, and the printed output replaced.
- `nb stamp` rerun: words 4,666, 20 min, 7 sources.

## Decision

approve. The argument holds on every rerun and source. Each break was a number,
label or framing fixable from the record and the lesson's own code, and all of
them are fixed on the page.
