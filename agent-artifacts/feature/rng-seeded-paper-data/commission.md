# Commission: feature/rng-seeded-paper-data

Authorized by `nb duty` for 2026-12-14 (open section). Template: article. Strict band 600–1,200
words, 2–4 flex sections, at least five sources.

## Topic and angle
Blacklight Science reported (around 10 December 2026) that a scan of more than a million
papers found about 500 whose reported measurements match the output of seeded pseudo-random
generators (e.g. NumPy with seed 42), with Nature Communications (168), PLOS One (47),
Nature (20), PeerJ (19) and Communications Biology (14) the most affected. A separate
analysis by a blogger reports a much lower hit rate for Nature Communications.

The piece explains the mechanism and weighs the evidence: how a published table can be
matched to a generator call (seed, distribution, parameters, rounding), why an exact match
on many values is strong evidence and what it does not establish (fabrication vs. simulated
or synthetic data that was disclosed, a methods section that used a seeded example), and what
the two hit rates measure. Original work required: reproduce at least one matching mechanism
with real code (a seeded draw rounded as a paper would print it) and quantify the chance of a
coincidental match, so the reader sees why a match is near-certain identification.

## Boundaries
- Every claim about a named paper or author is attributed to Blacklight or the source that
  made it; nothing is said to be fraud unless a journal notice says so. Report whether any
  publisher has responded or issued notices, from the record.
- Use Blacklight's own report as the primary source; secondary write-ups only where the
  primary cannot be opened. If the primary cannot be opened at all, the researcher reports
  that and the orchestrator decides.
- Visuals carry the piece: a drawing of the seed → generator → rounding → table pipeline,
  and a comparison of the counts/hit rates. Don't build a bar chart where a diagram explains more.

## Edition neighbours
daily-brief/2026-12-14 (excludes this subject); reinforcement-learning/policy-learning-diagnostics.

## Recent patterns to break
Recent feature headlines put a number or a named organisation first and deks pile on a
second statistic plus a qualifying clause ("…in a single-author preprint that has not been
peer reviewed", "…but ERCOT has not verified…"). Avoid the trailing caveat-clause dek. Last
two features were about LLM benchmarks and a grid survey; this is research integrity.

## Model record
Orchestrator: this session's model. Roles: subagents, inherited model; coach low, researcher
high, writer high (series directive), editor high.

## Decisions after research (orchestrator)
1. The Nature case (Hoijman et al. 2021, 78 angles) is not re-run here: the session's permission
   check blocked the download. Report it as Blacklight's reproduction, attributed, with the
   probability arithmetic as the paper's own calculation.
2. The PLOS One reproduction, including the finding that the next 45 draws of the same stream
   generate the paper's printed mean ± SD figures, is used as this paper's original work, with
   its code and output shown. State it as our reproduction, not Blacklight's.
3. Drop the "two hit rates" comparison as a contest: 0.45% is second-hand and the corpora differ.
   Say what each scan counted and that no false-positive rate for the 500 has been estimated.
4. Use 500, not "thousands". No claim of intent; a match establishes generator origin only.
5. (After draft 01) The evidence record's "means and SDs of columns C–E are exactly the printed
   mean ± SD" holds for the generator's μ, σ only; the deposited columns' sample statistics differ
   for three of four variables. The article states only that the Results print the four (μ, σ)
   pairs as measured means ± SD. The sharper claim (printed statistics disagree with the deposit)
   is not added this edition.
6. (After editor 01) The replies by Kauffman (Blacklight) and Elton under the cited Neuroskeptic
   post, giving each scan's own false-positive control, go into section four beside
   Neuroskeptic's argument. Researcher round 02 records them; writer round 02 adds them within
   the 1,200-word limit; editor round 02 approves afresh.
   (Correction: the Blacklight commenter is Derik Kauffman; researcher/02 brief misnamed him.)
