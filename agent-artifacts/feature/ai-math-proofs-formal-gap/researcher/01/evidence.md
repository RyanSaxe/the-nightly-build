# Evidence record: feature/ai-math-proofs-formal-gap (researcher 01)

## Open questions for the orchestrator (decided provisionally, keep working)

1. **The commissioned angle holds only in part.** The files join reliably, so the fallback is not needed. The second half of the angle fails: the largest named-conjecture claims of November and December are *among* the formalized results. Every family released after 6 October carries Lean code, and 17 of the 24 named claims I coded from the December changelog have a Comparator statement. What the files do show is a gap at three other places: (a) the 6 October bulk release, where 377 of 719 surviving manuscripts have no Lean code at all; (b) sub-claims inside formalized families (Mumford–Tate, Erdős–Mollin–Walsh, RH for symmetric powers, Fontaine–Mazur in Hodge–Tate weights 0 and 1); (c) the rungs above "the kernel accepts it": whether the formal statement says what the conjecture says, and whether the paper's own argument is right. The catalogue rates its review status `unchecked`. My provisional choice: keep the subject and the join, and reframe the angle to "what each level of checking establishes, measured release by release". The claim ladder becomes the spine, and "the biggest claims are the unchecked ones" is dropped. If you want the original angle strictly, the honest finding is that it is false for December.
2. **The README's "~42% top-line results formalized" cannot be reproduced from the repository's files.** The sentence first appears on 7 October ("300 / 719 = ~42%") and is unchanged through 31 December. The two defensible file-based measures give 23.9% (catalogue) and 47.1% (Lean scope pages) on 7 October, and 29.0% and 50.5% on 31 December. I report all three and do not guess what "top-line result" means. If you can ask OpenAI, that is the question.
3. **Release date for the 25 December batch.** The `history.md` heading says December 25. The merge commit is 2026-12-26 23:10 −0800 (27 December 07:10 UTC, which is the date Rubinstein uses). I label it 25 December, as the changelog does.

## Summary

The evidence supports a dated, rerunnable measure of verification coverage for github.com/openai/math, built from the repository's own files at each of its 12 release merge commits (6 October to 31 December 2026). Coverage depends on which repository file you trust. The formalization catalogue (`lean/formalization.yaml`, "papers with a formalized main result") covers 238 of 821 manuscripts (29.0%). The per-family Lean scope pages (`lean/docs/NNN.md`) list 415 of 821 (50.5%). The README says "~42%" and has said so, unchanged, since 7 October. Split by release, the 6 October bulk is the thin part: 24.1% catalogued and 47.6% with any Lean. Later releases are mostly fully covered, with one large exception. The 31 December "arithmetic tensor curve" series has Lean code for 11 of its 39 papers. The commission expected the headline named conjectures to be the unformalized ones, and for November–December they are not. RH (as Mathlib defines it), weak and strong BSD, Beal, abc, Schanuel, the 4D smooth Poincaré counterexample, unforced Navier–Stokes blowup and GRH for GL_n all have Comparator statements. Two outside mathematicians re-ran the machine checks for families 381–387, and every check passed, though BSD needed two author patches to fit in memory. Both checkers say in their own words that the checks do not settle whether the formal statements say what the papers claim. The evidence is thin in three places. No outside check exists for the 31 December families (released the day before this record). No human statement-fidelity review exists beyond Rubinstein's hand reading of the RH/ERH statements and AI-assisted audits of the BSD statements. No refereeing of any paper is reported anywhere.

## Join method (rerun with `python3 -I data/join.py`)

Files: `/home/user/the-nightly-build/.nb-work/feature/ai-math-proofs-formal-gap/data/`

- **Inputs.** `raw/snapshots/<commit>/` holds `CONTENTS.md`, `README.md`, `history.md` and `lean/formalization.yaml` at each first-parent merge commit on `main`, extracted with `git show` from a blobless clone of https://github.com/openai/math (the GitHub API and github.com web pages were refused by this session's proxy; `git clone` worked). `raw/lean_docs_tree.txt` is `git ls-tree -r <commit> lean/docs` for each release, and `raw/lean_docs_blobs/<sha>` holds the 273 distinct scope-page blobs. `raw/challenges_a2bbc6fd/` holds all 504 Comparator challenge `.lean` and 504 `.json` files at the 31 December commit. The current `raw.githubusercontent.com` copies of the four main files are byte-identical to snapshot `a2bbc6fd` and to the scout's copies. `raw/SHA256SUMS` and `raw/release_commits.txt` record hashes and commit dates.
- **Release commits** (first-parent merges; commit 2710f995 of 12 October only locks PR conversations and is skipped): adc7f124 (6 Oct, initial), fd4aeeb2 (7 Oct), 7ef5c0cc (26 Oct), 4eaee875 (29 Oct), f5702854 (23 Nov), 3344da59 (24 Nov), 231fff3d (4 Dec), 0a7d702b (12 Dec), d8a83e95 (14 Dec), 25d68c07 (19 Dec), 0364b3e0 (25 Dec heading; merged 26 Dec Pacific), a2bbc6fd (31 Dec). Each merge date matches a `history.md` heading. The initial commit has no heading.
- **One result.** A *manuscript*: one `&emsp;[title](preprints/...)` line in `CONTENTS.md`. A *family*: one numbered `**NNN. Title.**` block. Family counts from the parser match the README's headline counts at every release (for example 821 and 386 at 31 December).
- **Formalized, strict tier ("catalogue").** The manuscript's PDF path appears as a `sources[].id` in `lean/formalization.yaml` at that release, after stripping `../`. 238 of 240 current entries match; the two that do not are `Taming-implies-compatibility-on-four-manifolds-September-23-2026` and `VP-and-VNP-are-different-November-23-2026` (no longer in `CONTENTS.md`; see `unmatched_sources.csv`).
- **Formalized, loose tier ("Lean docs").** The manuscript is listed above `## Scope` in a `lean/docs/NNN.md` page at that release. OpenAI's own scope pages say some of these papers' main results are not formalized (for example 385: "the formalization does not cover the main results of the other three papers"), so this tier means "Lean code accompanies it", not "its main result is checked".
- **Release date of a manuscript.** The earliest release whose `CONTENTS.md` lists it, matched by normalized title *or* by preprint directory with the trailing version date removed. Titles and directory dates both change on revision (the 7 October fixes "update references and version dates"). Without the directory fallback one retitled family 377 paper is misdated to 12 December.
- **Release cohort of a family.** The first release whose `CONTENTS.md` contains the family number. One artefact: family 379 first appears on 23 November as the single *VP and VNP are different* paper and is replaced on 24 November by seven papers, so use the manuscript-level file for dated charts.
- **Named-claim families** (`named_claims_summary.csv`): a title containing "conjecture", "hypothesis" or "problem". This is a crude text filter and the rest of this record does not depend on it. The December claim table (`named_claims_dec.csv`) is hand-coded from the `history.md` release notes against each family's `lean/docs` page, with locators in the last column.
- **Outputs.** `coverage_by_snapshot.csv` (each release's own files), `coverage_by_manuscript_release.csv` (current status by the release that added each manuscript), `coverage_by_cohort.csv` (family cohorts), `families_current.csv`, `manuscripts_current.csv`, `challenge_files.csv` (line counts, definition-like declarations, Formal Conjectures header, imports outside Mathlib for all 504 challenge files), `named_claims_dec.csv`.

## Sources

```text
URL:         https://github.com/openai/math/blob/main/README.md   (read as raw file at commit a2bbc6fd; earlier versions from each snapshot)
Kind:        primary; OpenAI's own description of its repository
Establishes: firsthand what OpenAI claims about provenance, verification status and caveats
Paraphrase:  The repository holds manuscripts and proof artifacts from an unnamed internal OpenAI model, evaluated on open problems after existing math evaluations saturated. The collection has results "at different stages of verification"; not all have Lean formalizations; some unformalized results "could have issues". OpenAI calls the manuscripts "a form of raw research data, rather than polished academic papers" and defers to the community on credit and precedence. 821 manuscripts in 386 families. Roughly 4,000 problems were posed; each result used on average three hours of ChatGPT Pro thinking compute. The "~42% top-line results formalized" sentence is present at every release from fd4aeeb2 (7 Oct) on; at adc7f124 (6 Oct) it read "Many, but not all, of the manuscripts have been formalized."
Locators:    opening paragraphs; "Navigating the collection" bullets 1 and 4; "How the results were produced"
Quote:       "Some of the unformalized results could have issues. We will endeavor to fix any such issues quickly."
Quote:       "The repository has ~42% top-line results formalized."
Quote:       "In our view, these manuscripts are best understood as a form of raw research data, rather than polished academic papers." (added after 6 October; present at a2bbc6fd)
```

```text
URL:         https://github.com/openai/math/blob/main/history.md
Kind:        primary; OpenAI's changelog
Establishes: dated release contents, the withdrawal, the 300/719 figure, the one announced human review group
Paraphrase:  7 October: a sign error in "Algebraicity of Weil classes on split abelian eightfolds" invalidates a stabilization-trace cancellation argument and the construction used by two dependent papers, so three manuscripts were withdrawn (that paper; "Algebraicity of Kuga–Satake Correspondences for K3 Surfaces"; "The rational Hodge conjecture for products of K3 surfaces"); 14 others revised; "6 formalizations and 5 other additions" bring "the total percentage of top-line results formalized to 300 / 719 = ~42%". 26 October: "The Exponential Time Hypothesis is False" released with "An independent working group of computer scientists led by Russell Impagliazzo, Ramamohan Paturi, and Ryan Williams will examine and explain the proof." 12 December: an N.B. that Levent Alpöge announced on 7 December results on several of the same problems (families 383, 384) obtained with Claude. 31 December: families 388–391, including the arithmetic tensor curve series, whose note says proofs of some results "have also been established elsewhere" and makes no priority claim.
Locators:    headings "October 7, 2026" (Withdrawals; Additional Formalizations), "October 26, 2026", "December 12, 2026" (final N.B.), "December 31, 2026" (final N.B.)
Quote:       "This brings the total percentage of top-line results formalized to 300 / 719 = ~42%."
Note:        The catalogue grew from 162 to 173 sources between adc7f124 and fd4aeeb2, i.e. +11, matching "6 formalizations and 5 other additions". So the catalogue is what OpenAI counts, but 300 matches neither the catalogue (172 matched) nor the scope pages (339) at that commit.
Note:        The 31 December merge also upgraded family 158 from "The Euclidean plane cannot be colored with five colors" to "The chromatic number of the Euclidean plane is seven" (Hadwiger–Nelson, with Lean per lean/docs/158.md), adding two manuscripts dated 9 December. history.md does not mention it. The changelog is not a complete record of claim changes.
```

```text
URL:         https://github.com/openai/math/blob/main/CONTENTS.md
Kind:        primary; OpenAI's manuscript map
Establishes: the manuscript and family lists used as the denominator; the per-family Lean links
Paraphrase:  Each family block states the result and, for 258 of 386 families at a2bbc6fd, ends with "([Lean](lean/docs/NNN.md))". Manuscript lines link to PDFs whose directory names end in a version date.
Locators:    "Manuscript map" table; family anchors such as family-384, family-389
```

```text
URL:         https://github.com/openai/math/blob/main/lean/formalization.yaml
Kind:        primary; OpenAI's formalization catalogue in the Mathlib Initiative formalization.yaml v0.4 format
Establishes: which papers OpenAI lists as having a formalized main result; declarations; review status
Paraphrase:  Header comment: "Catalog of papers with a formalized main result." 240 sources at a2bbc6fd (162 at the initial commit). status.scope "Partial progress."; 371 main_results declarations, 349 with a comparator_config. automation.methods: agent. review.status: unchecked at all 12 releases.
Locators:    line 2 (header comment); sources (from line 11); status (line 1341); automation and review (lines 2807–2812 at a2bbc6fd)
Quote:       "review:\n  status: unchecked"
Note:        Inconsistent with the scope pages in both directions. 108 families have a scope page but no catalogue source. The catalogue lists "The Mumford–Tate conjecture for abelian varieties" (line 1022) though lean/docs/382.md says the Comparator statements do not cover it. It also lists the RH-for-symmetric-powers paper, whose extension lean/docs/386.md excludes.
```

```text
URL:         https://github.com/mathlib-initiative/formalization.yaml/blob/main/schema/v0.4.schema.json
Kind:        primary for what the catalogue fields mean (the schema the OpenAI file declares in its first line); authored by the Mathlib Initiative, not OpenAI
Establishes: the defined review-status ladder
Paraphrase:  review.status is described as "unchecked | agent-reviewed | self-assessed | peer-reviewed | author-verified | other/freeform". automation.method "agent" is one of manual | copilot | agent | autonomous | other.
Locators:    properties.review.properties.status.description; properties.automation
```

```text
URL:         https://github.com/openai/math/tree/main/lean/docs  (pages cited: 003, 005, 013, 017, 158, 379–391)
Kind:        primary; OpenAI's per-family scope statements
Establishes: which claims of each family have Comparator statements, and OpenAI's own exclusions
Paraphrase:  384: Lean proves ERH for every number field, the classical RH and GRH for primitive Dirichlet characters. 385: "The Lean proof of Beal's conjecture differs from the proof in the first paper, and the formalization does not cover the main results of the other three papers." 381: "The formalized proof differs from the arguments in the accompanying papers." 382: "The Comparator statements do not cover ... the Mumford–Tate conjecture for abelian varieties" and "do not state decidability of the real exponential field". 386: the third paper's "extension to higher symmetric powers is not part of this formalization"; the Tate conjecture is formalized only in dimension at most two over a finite field. 389: lists 11 of 39 papers; the Fontaine–Mazur statement is the unramified case. 003: "The paper's later applications are not included." 017: the Flint–Hills consequence "is outside this selected statement". 158: "The results of Finite tests for Euclidean distance colorings are outside the scope of this formalization."
Locators:    each page's "Scope" section and "Comparator links" table
```

```text
URL:         https://github.com/openai/math/tree/main/lean/ComparatorChallenges  (README plus the challenge files in data/raw/challenges_a2bbc6fd/)
Kind:        primary; OpenAI's formal statements with `sorry`, and their Comparator configs
Establishes: the exact formal statements; their size; whether they reuse Mathlib or third-party statements
Paraphrase:  The README only says how to run it: install comparator, landrun and lean4export, then `lake env comparator ComparatorChallenges/QuasiRiemannHypothesis.json` (plane coloring uses con-leche --verified). ExtendedRiemannHypothesis.lean (116 lines) states RH as Mathlib's `RiemannHypothesis` and is headed "Copyright 2026 The Formal Conjectures Authors ... This file was modified." 18 of 504 challenge files carry that header (Beal, BSD, NavierStokes, Schanuel, SmoothPoincare, ClassicalABC, FCStrongBSD, ShaAV among them). GrandRiemannHypothesis.lean is 328 lines with 44 definition-like declarations and no such header. CosmicCensorship.lean is 737/128, NumberFieldBSD.lean 636/74, BlochKato.lean 661/68. Across all 504: 116,832 lines, median 84.5, 38 files over 500 lines, 15 over 1,000 (largest EditApproximation.lean, 19,169). 477 of 504 declare at least one def/structure/class/inductive/abbrev/instance on top of Mathlib. Two challenge modules (CartierChartCompactnessSupport, CharacterVarietiesAllSeamsSupport) import OAI.* repository modules.
Locators:    lean/ComparatorChallenges/README.md; challenge_files.csv; ExtendedRiemannHypothesis.lean header and lines 55–111; NavierStokes.lean module docstring ("For each positive viscosity, we negate (A) and (B) and retain (C) and (D).")
```

```text
URL:         https://github.com/openai/math/commits/main   (read via git clone; the web page was refused by this session's proxy)
Kind:        primary; the repository's own commit record
Establishes: release dates and the state of every file at each release
Paraphrase:  25 commits; 12 release merges from adc7f124 "Initial commit" (2026-10-06 14:58 −0700) to a2bbc6fd "Merge pull request #12 from openai/codex/update-12-31" (2026-12-31 14:34 −0800). Branch names are openai/codex/update-MM-DD.
Locators:    data/raw/release_commits.txt
```

```text
URL:         https://github.com/leanprover/comparator/blob/master/README.md
Kind:        primary for what Comparator checks; authored by the Lean developers (leanprover organization), not by OpenAI
Establishes: Comparator's guarantee and its assumptions
Paraphrase:  If Comparator succeeds, every theorem in the solution named in the config is guaranteed to prove the same statement as in the challenge, use no axioms beyond the permitted list, and be accepted by the Lean kernel. This holds under stated assumptions, the first being that the challenge file's imports and lakefile "are controlled by you or trustworthy". It says nothing about whether the challenge statement is the intended mathematics. The project has been merged into Lean core as `lake comparator` from Lean v4.35.0.
Locators:    "Deprecation"; "Introduction", numbered assumptions 1–6 and guarantees 1–3
Quote:       "1. Prove the same statement as provided in `Challenge` 2. Use no more axioms than listed in `permitted_axioms` 3. Be accepted by the Lean kernel"
```

```text
URL:         https://www.math.uwaterloo.ca/~mrubinst/openai_erh/  and  https://mrubinst.github.io/openai-erh-lean-check/
Kind:        primary; an outside mathematician's own check of family 384
Establishes: firsthand that the ERH/RH/GRH Lean proofs pass every machine check at commit 0a7d702b; his hand reading of the statements; his caution on what that means
Paraphrase:  Michael Rubinstein, Professor, Department of Pure Mathematics, University of Waterloo (title from uwaterloo.ca/pure-mathematics/contacts/michael-rubinstein). Run with Claude Code on University of Waterloo compute servers on 12 December. 1,083 modules (about 200,000 lines) importing only Mathlib and Lean; all compile; only propext, Classical.choice, Quot.sound; kernel replay accepted 1,083 of 1,083; Comparator accepted both challenge files ("Your solution is okay!"); nanoda, con-ron, con-leche, Lean's kernel and its paranoid build accepted the export; lean4lean for Lean 4.34 checked 820,536 declarations. Checklist row "The theorem statements say what they should: Read by hand ... RH is Mathlib's own RiemannHypothesis."
Locators:    summary page final paragraph; check page "Checklist", "What exactly is claimed", "What a successful check will and won't mean"
Quote:       "These checks show that the Lean statements follow from the axioms of Lean. It is a separate matter, discussed on that page, to read those statements and confirm that they say what the Riemann Hypothesis and its extension say."
Quote:       "Reading the statements is a human task; what the machine checks is that the proofs establish these statements from the three standard axioms."
Quote:       "It would say nothing about the other results in the repository, and nothing about the manuscript beyond the fact that its main theorem is true."
```

```text
URL:         https://www.math.uwaterloo.ca/~mrubinst/openai_bsd/  and  https://mrubinst.github.io/openai-bsd-lean-check/
Kind:        primary; the same outside mathematician's check of family 387
Establishes: firsthand that the published BSD commit did not pass the official Comparator on 9 of 11 challenges for memory reasons, passed after two author patches; his AI-assisted statement audit with caveats
Paraphrase:  On commit 0364b3e0: 18,108 modules (3,580,522 lines) compile; 11/11 axiom-clean; official Comparator 2/11 passed, "the remaining 9 hit unpatched kernel-unfolding memory limits"; leanchecker replay 18,085/18,108 with 0 rejections. On a tree with two author "opacity" patches (6 proof files, 0 challenge files), 11/11 Comparator and all kernels passed. A statement audit "AI-assisted, independent Gemini + Claude reviews" found no vacuous statements, but records scope caveats. NumberFieldBSD "Continues L only to Re s > 1 and a disk around 1; global meromorphic continuation and functional equation are not claimed". KatoMainConjecture: "No defect found, lower confidence / specialist human audit still needed". Status dated 2026-12-30 22:34 UTC.
Locators:    check page "Where things stand"; Checklist rows "Comparator on all 11 challenge configs"; "Statement fidelity audit"
Quote:       "Reading the definitions in the challenge files to confirm they match the intended mathematical objects is a separate human task"
```

```text
URL:         https://math.mit.edu/~drew/erh/ , /beal/ , /schanuel/ , /leopoldt/ , /abc/ , /vojta/ , /zilber-pink/ , /exotic4sphere/ , /openai-bsd/ , /full-bsd/
Kind:        primary; an outside mathematician's own verification pages
Establishes: firsthand independent machine checks for families 381–387; his standing caution; recorded difficulties
Paraphrase:  Andrew V. Sutherland, "Senior Research Scientist in the mathematics department at MIT" (math.mit.edu/~drew/). Each page names the commit and says every step running proof code ran sandboxed without network. ERH (0a7d702b): 1,081 modules, 199,784 lines; all pass; re-run on 24 December on two isolated machines with byte-identical exports. Beal (d8a83e95): all pass; "OpenAI's scope document says that the Lean proof of Beal's conjecture differs from the proof in the accompanying paper"; first export check exhausted memory and was rerun. Schanuel: all pass; one whole-closure kernel replay ran out of memory (384 GB) after 24 h 35 min, "Not a verdict"; lean4lean passes. Exotic four-sphere: OpenAI (231fff3d) and an Anthropic development (Alpöge, posted by Ciprian Manolescu) share no code and state the result differently; Sutherland proved the statements equivalent in Lean. openai-bsd (25d68c07): 48 of 48 checks pass; "Not covered: the Riemann hypothesis for the symmetric powers of elliptic curves, claimed in the paper but not formalized according to the scope document." full-bsd (0364b3e0): 88 of 88, nine challenges only with two author patches that "the repository has contained ... since its commit a2bbc6fd79ca of 31 December 2026".
Locators:    each page's opening status paragraph; erh "Added 24 December 2026"; beal "About these two challenges"; openai-bsd "Not covered"; full-bsd first paragraph
Quote:       "The statements checked are those in OpenAI's challenge files; whether they say what the papers claim is a separate question, not settled by these checks." (identical on erh, beal, schanuel, abc, vojta, leopoldt, zilber-pink pages)
Note:        This is the primary for the caution the scout saw attributed to Sutherland in secondary coverage.
```

```text
URL:         https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/
Kind:        primary for its author's argument; posted by "xenaproject" on the Xena Project blog, whose About page is signed Kevin Buzzard (Imperial College London teaching context). Outside OpenAI.
Establishes: a four-question ladder for reading "checked in Lean"; his count of Lean code that does not state the main theorem; his statement that the tests had not been systematically done for the OpenAI release as of 12 November
Paraphrase:  The four questions: (1) does the Lean statement match the informal statement; (2) does the code compile; (3) does the code prove the theorem as stated (answered by lake comparator); (4) does the code exploit a kernel bug (answered by lake comparator --paranoid and independent kernels). Even if all pass, the PDF's proof may still be wrong; he cites the Navier–Stokes lost-in-translation paper. Of "the 290 OpenAI theorems which come with Lean code, around 38 of them have the property that the Lean code does not even state, let alone prove, the main theorem of the paper. And OpenAI never claimed that it did!" Example: paper 194 (Lech's multiplicity conjecture) has Lean for Corollary 5.4, not the headline result. Statements can need thousands of lines of definitions (the Formal Conjectures Hodge-conjecture PR: over 10,000 lines on top of Mathlib).
Locators:    Introduction paras 1–2; "Question 1" (290/38 and Lech example); "Question 3"; "Question 4"; "One final remark"
Quote:       "for many of the papers in the OpenAI theorem dump, these questions have not yet all been answered affirmatively (but there is nothing stopping people from answering these questions, and I have no reason to believe that any of the tests below will fail, it's just that people didn't do them yet)."
Note:        Calls the release "722 mathematics papers, around 45% of which came with some Lean code"; my scope-page measure at adc7f124 is 330/722 = 45.7%.
```

```text
URL:         https://arxiv.org/abs/2610.08144
Kind:        primary for its authors' analysis; outside OpenAI
Establishes: a documented case where an OpenAI Lean formalization proves different, weaker intermediate estimates than its paper
Paraphrase:  Alexander Bastounis, Fabian Circelli, Anders C. Hansen (corresponding author, a.hansen@damtp.cam.ac.uk), "Navier-Stokes lost in translation", submitted 6 October 2026. It concerns OpenAI's separate repository openai/NavierStokesAndEuler (commit f9e8bc5) for the forced "Finite time blowup for Navier–Stokes" paper, not openai/math family 388. Example 3.1: the paper's Lemma 8.6 eq. (8.19) bounds with m+4 derivatives, the cited Lean estimate needs m+5; §3.2 finds the Lean counterpart of (10.19) not semantically faithful. They claim nothing about whether OpenAI's paper proof is correct.
Locators:    abstract; §1 paras on mistranslation types and Disclaimer; Example 3.1 eqs. (3.1)–(3.2); Remark 3.2; §3.2
Quote:       "Disclaimer: We do not make claims about the correctness of OpenAI's NL proof, we only make statements about mistranslations into Lean."
```

```text
URL:         https://leanprover-community.github.io/blog/posts/riemann-hypothesis/
Kind:        primary; joint statement by the Lean FRO and the Mathlib Initiative (about a different proof)
Establishes: what the Lean community itself requires before certifying a statement and proof; contrast case
Paraphrase:  On 21 November 2026 the two bodies certified "both the statement and the proof" of Levent Alpöge's Lean proof of RH (released 20 November). The grounds: the statement is Mathlib's vetted RiemannHypothesis; it compiles; a community-written, Mathlib-only challenge file was matched by comparator and con-leche --compare; several kernels accepted the export. It cites the Xena four criteria. I found no comparable statement about openai/math.
Locators:    whole post, four numbered criteria
```

```text
URL:         https://uwaterloo.ca/pure-mathematics/contacts/michael-rubinstein ; https://math.mit.edu/~drew/
Kind:        primary for titles and affiliations only
Establishes: Rubinstein: "Professor", Pure Mathematics, University of Waterloo. Sutherland: "Senior Research Scientist in the mathematics department at MIT", also "an AI safety researcher at the Institute for Responsible Super Intelligence (RESI)".
Locators:    page description meta / first paragraph
```

## Contradictions

- **README versus its own files on the formalized share.** README: "~42%" (unchanged since 7 October; history: 300/719). Catalogue: 172/719 = 23.9% on 7 October and 238/821 = 29.0% on 31 December. Scope pages: 339/719 = 47.1% and 415/821 = 50.5%. Neither repository file gives 300 at any release. Xena (12 November) says "around 45%" came with some Lean code. Secondary reports say OpenAI told Quanta "about half" early on. I did not open Quanta, so that figure is not usable.
- **Catalogue versus scope pages.** 108 current families have a scope page and a CONTENTS Lean link but no catalogue source (for example 005 Catalan's constant, 013 Ostmann, 017 irrationality exponent of π, whose scope pages say the main assertion is formalized). Family 386 has 4 catalogue sources and a scope page but no Lean link in its CONTENTS block. The catalogue lists the Mumford–Tate paper as having "a formalized main result" while scope page 382 says the Comparator statements do not cover the Mumford–Tate conjecture.
- **Commission's angle versus December data.** Every family released after 6 October has Lean code. In `named_claims_dec.csv`, 17 of 24 December named claims are covered, 3 partial and 4 not covered. The unformalized ones are secondary claims (Mumford–Tate, Tarski decidability, Erdős–Mollin–Walsh, RH for symmetric powers), not the family headline. The scout's direction, that December is more formalized than October, is confirmed: 24.1% catalogued for the 6 October cohort against 65 of 102 (63.7%) for later releases, or 74 of 102 with any Lean.
- **"Formalized" versus "the paper's proof checked".** OpenAI's own scope pages say the Lean proofs of Beal (385) and of the 4D smooth Poincaré counterexample (381) differ from the papers' arguments. Bastounis–Circelli–Hansen document the same kind of divergence for OpenAI's separate Navier–Stokes repository. A Lean pass certifies the formal statement, not the PDF.
- **"Passes Comparator" on the published commit.** For family 387, Rubinstein's official Comparator run passed 2 of 11 challenges on the published commit 0364b3e0, with 9 stopped by memory limits. All passed only after two author patches, which reached the public repository on 31 December (Sutherland, full-bsd).
- **Changelog completeness.** `history.md` is not a complete log. The family 158 upgrade to "chromatic number seven" (Hadwiger–Nelson) on 31 December is not mentioned.
- **Independent refereeing.** No source reports refereeing or journal acceptance of any openai/math paper. The only human review announced in the repository is the ETH working group (26 October), with no outcome reported. This is absence of evidence from the sources I read, not proof of absence.

## Numbers

```text
Figure: 821 manuscripts, 386 families
Owner:  CONTENTS.md / README.md at a2bbc6fd (parser count agrees)
Scope:  current catalogue, 31 Dec 2026; 722/372 at the 6 Oct initial commit; 719/372 after the 7 Oct withdrawals
```
```text
Figure: 238 of 821 manuscripts (29.0%) in the formalization catalogue
Owner:  lean/formalization.yaml sources joined to CONTENTS.md (join.py)
Scope:  31 Dec 2026; 240 catalogue entries, 2 unmatched
```
```text
Figure: 415 of 821 manuscripts (50.5%) listed in a lean/docs scope page; 405 (49.3%) in neither
Owner:  lean/docs/*.md joined to CONTENTS.md (join.py)
Scope:  31 Dec 2026
```
```text
Figure: "300 / 719 = ~42%" top-line results formalized
Owner:  history.md, October 7 section; README "~42%" from 7 Oct to 31 Dec
Scope:  OpenAI's own figure; definition of "top-line result" not given; not reproducible from the files
```
```text
Figure: Series by release (catalogue share / scope-page share of all manuscripts at that release)
Owner:  coverage_by_snapshot.csv (each release's own files)
Scope:  6 Oct 162/722 = 22.4% / 330 = 45.7% | 7 Oct 172/719 = 23.9% / 339 = 47.1% | 26 Oct 175/721 = 24.3% / 343 = 47.6% | 29 Oct same | 23 Nov 176/722 = 24.4% / 344 = 47.6% | 24 Nov 184/730 = 25.2% / 352 = 48.2% | 4 Dec 185/736 = 25.1% / 358 = 48.6% | 12 Dec 197/748 = 26.3% / 370 = 49.5% | 14 Dec 198/752 = 26.3% / 374 = 49.7% | 19 Dec 201/756 = 26.6% / 378 = 50.0% | 25 Dec 210/764 = 27.5% / 386 = 50.5% | 31 Dec 238/821 = 29.0% / 415 = 50.5%
```
```text
Figure: Series by manuscript release date (catalogue / scope-page only / no Lean; of manuscripts)
Owner:  coverage_by_manuscript_release.csv
Scope:  current status (31 Dec files). 6 Oct: 173 / 169 / 377 of 719 | 26 Oct: 2/0/0 of 2 | 24 Nov: 9/0/0 of 9 | 4 Dec: 1/5/0 of 6 | 12 Dec: 12/0/0 of 12 | 14 Dec: 1/3/0 of 4 | 19 Dec: 4/0/0 of 4 | 25 Dec: 8/0/0 of 8 | 31 Dec: 28/1/28 of 57 (55 in families 388–391 plus 2 unannounced family-158 papers). Post-6-Oct total: 65 / 9 / 28 of 102. All 28 unformalized are family 389 papers.
```
```text
Figure: Family 389 (arithmetic tensor curve): 11 of 39 papers listed in its Lean scope page and in the catalogue
Owner:  lean/docs/389.md; formalization.yaml
Scope:  31 Dec release
```
```text
Figure: Title-named conjecture/hypothesis/problem families: 6 Oct cohort 56 of 102 with any Lean (54.9%), 34 catalogued (33.3%); other 6 Oct families 189 of 270 (70.0%), 103 (38.1%); later releases 7 of 7
Owner:  named_claims_summary.csv (text filter on CONTENTS titles)
Scope:  current status; crude filter, see Join method
```
```text
Figure: December named claims: 17 covered, 3 partial, 4 not covered (24 coded)
Owner:  named_claims_dec.csv, hand-coded from history.md against lean/docs pages
Scope:  releases 24 Nov to 31 Dec
```
```text
Figure: 504 Comparator challenge configs; 116,832 lines of challenge statements; median 84.5 lines; 38 over 500 lines; 15 over 1,000; 477 of 504 add definitions on top of Mathlib; 18 carry the Formal Conjectures header
Owner:  lean/ComparatorChallenges at a2bbc6fd (challenge_files.csv)
Scope:  31 Dec 2026
```
```text
Figure: Headline challenge statement sizes (lines / definition-like declarations): ExtendedRiemannHypothesis 116/3 (Formal Conjectures, Mathlib RH); Beal 29/1; BSD 61; NavierStokes 264/11 (Formal Conjectures, Clay A–D); GrandRiemannHypothesis 328/44; NumberFieldBSD 636/74; BlochKato 661/68; CosmicCensorship 737/128
Owner:  challenge files at a2bbc6fd
Scope:  line counts include comments and licence headers
```
```text
Figure: 371 main-result declarations, 349 with a Comparator config; review.status "unchecked" at all 12 releases
Owner:  lean/formalization.yaml
Scope:  31 Dec 2026 (185 declarations at 6 Oct)
```
```text
Figure: ERH proof closure 1,083 modules, ~200,000 lines (Rubinstein) / 1,081 modules, 199,784 lines (Sutherland)
Owner:  Rubinstein and Sutherland check pages
Scope:  commit 0a7d702b; the two count the solution closure slightly differently
```
```text
Figure: BSD family 387: official Comparator 2 of 11 on published commit; 11 of 11 after two author patches; 18,108 modules, 3,580,522 lines
Owner:  Rubinstein openai-bsd-lean-check
Scope:  commit 0364b3e0, status 2026-12-30 22:34 UTC
```
```text
Figure: 290 OpenAI theorems with Lean code, ~38 whose Lean does not state the paper's main theorem
Owner:  Xena Project post, 12 Nov 2026
Scope:  author's count at that date; method not given
```
```text
Figure: 3 manuscripts withdrawn on 7 Oct for one sign error; 14 revised; 13 more re-cited
Owner:  history.md, October 7
Scope:  none of the three had Lean code (absent from the 6 Oct catalogue and scope pages)
```

## Limits

- What "top-line result" means in OpenAI's 300/719 could not be established. No file-based definition reproduces 300.
- No outside machine check of families 388–391 (31 December) was found. The release is one day old.
- No outside machine check of any 6 October family was found among the pages I read.
- No human statement-fidelity review of the GL_n (389), cosmic-censorship (390) or Navier–Stokes (388) challenge files was found. For 387 the audit is AI-assisted. For 384, Rubinstein read the statements by hand.
- No refereeing or journal acceptance of any paper is reported. The ETH working group's outcome is not reported.
- Quanta's 23 December year-end piece was not found as an article (search shows a video only) and was not used.
- The scope-page tier includes papers whose main results OpenAI says are not formalized, and the catalogue also contains at least one such paper (Mumford–Tate). Neither tier means "main theorem verified" without the per-family reading done for December in `named_claims_dec.csv`. That reading was not done for the 372 October families.
- The named-claim text filter is crude. The December table is hand-coded and covers claims named in history.md, not every theorem.
- I did not build or run any Lean code. Machine-check results are the outside checkers' reports.

## Source assets

```text
Asset: history.md, "October 7, 2026" section, Withdrawals and Additional Formalizations paragraphs
Shows: OpenAI's own withdrawal notice and the 300/719 = ~42% sentence
Crop:  keep the heading date and both paragraphs whole; omit the Fixes list
```
```text
Asset: lean/formalization.yaml, the three lines "automation: methods: - method: agent" and "review: status: unchecked" (end of file)
Shows: the catalogue's self-rated review status, beside the schema's ladder (unchecked | agent-reviewed | self-assessed | peer-reviewed | author-verified)
Crop:  keep both keys; pair with the schema description line
```
```text
Asset: lean/ComparatorChallenges/ExtendedRiemannHypothesis.lean, the riemannHypothesis docstring and theorem (lines 49–59), against GrandRiemannHypothesis.lean's 316 lines before its statement
Shows: a Mathlib-anchored statement vs a statement resting on hundreds of lines of new definitions; the material for a "claim ladder" rung
Crop:  keep the Formal Conjectures header on the first; for the second, the file length is the point, not a code excerpt
```
```text
Asset: lean/docs/385.md Scope paragraph 2; lean/docs/382.md Scope final paragraph
Shows: OpenAI stating in its own words what is not covered and that the Lean proof differs from the paper
Crop:  the two sentences verbatim
```
```text
Asset: Rubinstein, openai-erh-lean-check, "Where things stand" box and "What a successful check will and won't mean" paragraph
Shows: every machine rung passed, and the checker's own line on what that does not settle
Crop:  keep the date/commit and the caution sentence
```
```text
Asset: Rubinstein, openai-bsd-lean-check, "Where things stand" (published 2/11 Comparator vs 11/11 patched)
Shows: "passes" depended on patches and memory
Crop:  keep both the published-commit and patched-tree figures
```
```text
Asset: Sutherland verification pages, the standing sentence "The statements checked are those in OpenAI's challenge files; whether they say what the papers claim is a separate question, not settled by these checks."
Shows: the outside checker's boundary in his own words
Crop:  sentence plus page title and commit
```
```text
Asset: Xena post, the four question headings
Shows: an outside expert's ladder that maps directly onto the claim-ladder drawing
Crop:  the four headings only
```
```text
Asset: Bastounis–Circelli–Hansen, Figure 3 / eqs. (3.1)–(3.2)
Shows: a concrete m+4 vs m+5 divergence between paper and Lean
Crop:  keep both equations and the caption; note it concerns openai/NavierStokesAndEuler
```
```text
Asset: Computed series in data/coverage_by_snapshot.csv and coverage_by_manuscript_release.csv
Shows: catalogue and scope-page shares by release against the flat README 42% line; stacked tiers by release date
Crop:  n/a (chart from data)
```

## Discarded

```text
https://arxiv.org/abs/2608.14673: abstract read; audits reviews of ten results OpenAI announced on 1 August 2026, not the openai/math collection
https://math.mit.edu/~drew/gln/: read; checks constantterm/gln (anonymous), not openai/math
https://www.math.uwaterloo.ca/~mrubinst/ (home): used only to find his subpages; lists non-OpenAI releases too
https://www.unite.ai/..., https://cellcog.ai/blog/openai-math-results/, https://dev.to/jimclydegm/..., https://digialps.com/..., https://ultrathink.ai/..., https://www.sanctity.ai/..., https://redreamality.com/..., https://wpnews.pro/..., https://goremy.ai/..., https://lilithai.dev/..., https://www.centerconsulting.com/..., https://technews.woxter.com/..., https://www.shippingskool.com/..., https://startupfortune.com/..., https://interestingengineering.com/..., https://letsdatascience.com/..., https://the-decoder.com/..., https://alphasignal.ai/..., https://sherafy.com/..., https://pacificstack.substack.com/...: seen only as search-result summaries, not opened; secondary; every claim they carry that I use was taken from the primary instead
https://github.com/josephberenji-stack/oai-math-referee-case-study: search snippet only (claims a Hodge configuration mismatch); not opened, not used; could be checked if the writer wants the Hodge case
Quanta Magazine 23 Dec year-end piece: not located as an article; not used
```
