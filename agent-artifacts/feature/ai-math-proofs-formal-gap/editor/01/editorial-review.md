# Editorial review: feature/ai-math-proofs-formal-gap (editor/01)

## Correct

Thesis, from the draft alone: the checks openai/math supplies end when Lean's kernel accepts a proof of a formal statement OpenAI publishes, and whether those statements say what the conjectures say has been tested outside OpenAI for three of 386 families. Under it: (1) most of the late-2026 named claims are stated in Lean, 17 of 24 in full and 3 in part; (2) the repository's two Lean lists disagree with each other and with the README's "~42%"; (3) 477 of 504 challenge files add definitions someone has to read, and the outside checkers say in their own words that statement fidelity is a separate question. All three held.

Numbers, rerun with `python3 -I join.py` in a scratch copy (every output CSV byte-identical): 821 manuscripts and 386 families; catalogue 172/719 (23.9%) on 7 October and 238/821 (29.0%) on 31 December; scope pages 339 (47.1%) and 415 (50.5%); 108 families with a scope page and no catalogue entry; 377 of 719 surviving 6 October manuscripts with no Lean; 28 of 39 family 389 papers without it, and these are the only post-6-October manuscripts without Lean; 349 of 371 main results with a Comparator config; 504 challenge files, 477 with definitions; every table row's lines and definitions match challenge_files.csv. The 24 named claims split 17/3/4 in named_claims_dec.csv. Seven families rerun is Sutherland's 381 to 387. BSD 2 of 11 on the published commit and 11 of 11 after two author patches match Rubinstein's "Where things stand" paragraph.

The quotes and attributions match the pages I opened: Rubinstein ("a separate matter", his summary page; "Read by hand", check page), Sutherland's standing sentence (on his ERH page; the exotic-four-sphere page shows the (O)⇔(A) equivalence proved in Lean from Mathlib alone), the Xena post ("around 38" of "the 290", "And OpenAI never claimed that it did!"), and the Lean FRO and Mathlib Initiative statement ("both the statement and the proof", a community-written Mathlib-only challenge file matched). Comparator README guarantee 1 is quoted exactly. Titles check against the evidence record's affiliation pages.

The headline, which the orchestrator asked about. The field is `review: status: unchecked`, a single key at the end of lean/formalization.yaml. It covers the whole file and is not recorded per paper. I confirmed it reads `unchecked` in all twelve release snapshots. In the Mathlib Initiative template it sits under "review status" after the "fidelity" block, and its allowed values run unchecked | agent-reviewed | self-assessed | peer-reviewed | author-verified. The old headline, "OpenAI's formalization catalogue marks its own review 'unchecked'", was accurate word for word. It still let a reader who sees only the headline conclude that OpenAI's results are unchecked in general, when 17 of the 24 named claims carry machine-checkable statements and seven families passed outside reruns. I rewrote the headline to the piece's top measured rung, "Outside checks of OpenAI's Lean statements reach three of 386 families". The "unchecked" status moves to the dek, and the body now says it is one status for the whole file and gives the schema values above it. The denominator is all families, with or without Lean, which is how the opener and the ladder count. 258 families have any Lean.

Breaks and fixes:
- The opener presented "24 named claims" as a category in OpenAI's changelog. It is the researcher's hand coding. The opener now says the changelog, read claim by claim, reports 24 conjectures and named problems as settled.
- "17 come with a Lean statement a machine can check" mixed up the statement and the check. It now says they are stated in full in Lean, with a proof for the kernel to check.
- The withdrawal: history.md says the sign error invalidated an argument in the first paper and the construction the two dependent papers used. The draft said it "broke a construction two of them used", which left out the first paper. Fixed.
- "For each formalized result OpenAI publishes a Comparator challenge" contradicted the ladder's 349 of 371. Changed to "most".
- The ladder rung "Statement read against the conjecture" did not fit 381, which was proved equivalent to another formal statement, or 387, which was an AI-assisted audit. It now reads "Statement compared with the claim", and the aria-label names the three kinds separately.
- "Prints on each page": Sutherland's sentence is on seven named pages and not, as far as the record shows, on all of them. Changed to "his verification pages".
- "the 4D Poincaré family" could be read as a claim about the conjecture. It now names family 381 as a claimed counterexample.
- The table's 387 row left out the AI-assisted statement audit, and its caption did not cite the BSD page. Both fixed.
- "Scope page" was used before it was defined. It is now defined where it first appears.
- "The gap sits in the 6 October bulk release" had no clear referent. Rewritten to say which manuscripts sit there.

Citations: I could not open the printed github.com addresses (s1 to s6, s11, s12) from this session because the proxy refuses github.com web pages with a 403. The same paths on the same branches resolve at raw.githubusercontent.com (history.md, README.md, CONTENTS.md, lean/formalization.yaml, lean/ComparatorChallenges/README.md, lean/docs/385.md, comparator master README, schema v0.4), so the printed blob and tree URLs point at files that exist. The non-GitHub hrefs (s7 to s10, s13, s14) all returned 200. Every `data-nb-kind="primary"` holds: each source is the document that made its claim. Rubinstein's two pages are separate documents by one author, and the piece does not present them as independent corroboration.

The piece does not imply that any theorem is true or false. "Failed" does not appear.

## Reads well

What went:
- "The 31 December release added claims of the Grand Riemann Hypothesis for GL_n and finite-time blowup for the unforced 3D Navier–Stokes equations." Cut for the word band. The table and the closing carry those families.
- The closing sentence "the catalogue that lists them reads unchecked" repeated the ladder paragraph and ended the piece on a slogan. The section now ends on the fact: the 31 December families have had no outside check, including the 737-line cosmic censorship statement.
- "Challenge files behind December's headline claims": "headline" was the paper's own selection presented as a category. The caption now names families 384 to 390.
- The old dek mostly repeated what the opener says. The new dek carries what the headline leaves out (seven reruns, the catalogue's own status), and it avoids the attribution-frame openings listed in the recent-pattern notes.
- A few filler words went ("at all", "too").

The register already matched the voice guide: level, with "stated in Lean", "machine-checked" and "proved" kept apart. The Rubinstein and Sutherland passages say what a check establishes and what it leaves open in the same sentence. No clause borrowed from the exemplars or the briefing was found. The headings are built differently from one another and from the recent record's numeric-finding headings. The new headline is short and avoids the "N of M X beats" mould.

## The experience

The ladder now counts statement checks by kind, and its rung label fits all three. I checked it in nb preview with Playwright at 390 px and 1280 px, light and dark. There are no overlaps, and the shortened label fits. The chart is unchanged. Its data matches coverage_by_snapshot.csv, and the README line starts on 7 October, as the changelog does.

What the piece gives beyond its sources: the repository publishes its manuscript map, catalogue, scope pages and challenge files separately, and the outside checkers each cover a few families. Joining them gives a per-rung count at 31 December that no single file states, and it shows that the README's "~42%" matches neither of OpenAI's own lists. This matches the original-work sentence in draft-handoff.md.

## Edits

- Headline and nb-meta title: "Outside checks of OpenAI's Lean statements reach three of 386 families".
- Dek (page and nb-meta): "Outside mathematicians have rerun OpenAI's machine checks on seven families, and the repository's own formalization catalogue rates its review status 'unchecked'."
- Opener: 24 is now the changelog read claim by claim; "stated in full in Lean, with a proof for its kernel to check, and 3 in part"; "examined outside OpenAI ... each in a different way".
- Cut the 31 December Grand Riemann Hypothesis / Navier–Stokes sentence.
- Withdrawal sentence corrected to match history.md.
- "For each formalized result" changed to "For most formalized results".
- Ladder rung renamed "Statement compared with the claim"; aria-label lists the three kinds; caption "step" changed to "rung".
- Scope page defined at its first use.
- Review-status sentences: one status for the whole file, `unchecked` at all twelve releases, listed in the schema ahead of agent-reviewed, self-assessed, peer-reviewed and author-verified.
- Coverage sentence compressed (same four figures).
- "The gap sits in..." rewritten as where the manuscripts without Lean sit.
- Table caption now names families 384 to 390 and cites s10; the 387 row adds "AI-assisted audit".
- Rubinstein's affiliation spelled out as the University of Waterloo.
- Sutherland "on each page" changed to "on his verification pages"; family 381 named as a claimed counterexample to the smooth 4D Poincaré conjecture.
- Closing section reordered: the Lean FRO and Mathlib Initiative certification, then who publishes openai/math's challenge files, then the 31 December families with no outside check.
- nb stamp: 1,198 words, 14 sources, 5 min. Proof: BLOCK 0, WARN 0, PUBLISHABLE.

## Decision

approve. The argument holds and every figure reproduces. The changes needed to make the headline fair and the counts exact are made above.
