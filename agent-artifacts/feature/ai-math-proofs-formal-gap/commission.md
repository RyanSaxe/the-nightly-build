# Commission: feature/ai-math-proofs-formal-gap

Authorized by `nb duty` for 2027-01-01: open section, no commissions. Template `article`, strict, 600 to 1,200 words, 2 to 4 flex sections, at least five sources. Writer runs at high effort because the visuals carry the piece.

## Topic and angle

Subject: OpenAI's public repository of machine-written mathematics manuscripts (github.com/openai/math), whose changelog (`history.md`) records dated releases through 31 December 2026, the last adding series that claim, among other things, the Generalized Riemann Hypothesis and finite-time blowup for 3D Navier–Stokes. The repository keeps a catalogue of Lean formalizations (`lean/formalization.yaml`) and its README says that some unformalized results "could have issues".

Working angle, for the researcher to confirm or break: the collection's headline claims and its machine-checked claims are different sets, and the gap can be measured from the repository's own files. Join the manuscript list, the dated release log and the formalization catalogue to show, release by release, what share of results has a Lean formalization, and whether the largest claims (named conjectures) are among the formalized ones. A first rough pass by the scout (counting folders, not papers) suggested December releases are far more formalized than October's; the researcher redoes this properly and records the method.

Original work, in one sentence: the repository publishes the three lists separately, and the piece joins them into a dated measure of verification coverage and checks it against the size of the claims.

Why now: the 31 December release is the largest set of named-conjecture claims so far.

## What the piece owes

- What a Lean formalization does and does not establish. A machine-checked proof establishes the formal statement, and that statement must match the conjecture as mathematicians state it. Say what the repository's Comparator step checks, from its own documentation. Record any mathematician's published caution by name with a primary locator (the scout saw one attributed to Andrew Sutherland only via secondary coverage; find the primary or leave it out).
- Fairness to the project: state in its own words what it claims and what it says about unverified results; record the October withdrawal of three papers for a sign error from the changelog. No independent refereeing is reported; say so only if the researcher confirms it.
- Independent context: at least one outside source (for example Quanta's 23 December year-end piece, a mathematician's public assessment, or the Lean/Mathlib community's statement on the project). Vague attribution is banned; name who.
- Visuals from real material: coverage by release (stacked counts or share formalized), and a "claim ladder" or equivalent drawing of what each level of checking establishes. Built from the repository's files, committed as data with the chart script.

## Boundaries

- The piece never states or implies that any claimed theorem is true or false. It reports what has been checked and by what.
- Not an AI-hype or AI-doom piece, and not a benchmark-evaluation piece (the 2026-12-13 feature covered LLM benchmark contamination; do not reuse its frame).
- If the repository's files cannot be joined reliably, or the primary documents do not support the angle, the researcher says so at once; the fallback topic is the WHO World Malaria Report 2026 (9 December 2026), decomposing the rise in cases since 2015 into population-at-risk growth and incidence change.

## Recent patterns to break

- Recent feature headlines run long and number-dense, often "X had A where B calls for C" or "One of seven … beats …". Write a shorter headline.
- Recent deks open with an attribution frame ("By the forensic team's calculation", "The safety board ties…", "Their Nature summary argues…") or "For three of the other six…". Build this dek another way.
- Recent section headings are mostly numeric findings or process nouns ("Rerunning KDD 2024's recommenders", "NFPA 68 asks for 40 to 84 m² of vent"). Vary the construction.
- Recent openers start on a date and an agency. Open on the finding.

## Neighbouring articles in this edition

Daily Brief 2027-01-01 (news; no technology item on this repository, so the two do not overlap) and the Reinforcement Learning lesson opening the games stage (zero-sum games and minimax). The feature must not drift into RL.

## Production

Policy profile balanced: researcher high, writer high (series override), writing coach low, editor high (required, model inherit). All roles run on the orchestrator's model.

## Decisions after research (orchestrator)

- The angle changes. The research found that most of November's and December's named-conjecture claims come with Lean code and Comparator challenges (17 of 24 covered, 3 partial, 4 not covered). The claim that "the biggest claims are the unformalized ones" is false, and the piece must not make it. The new spine is the claim ladder: what each level of checking establishes, with a measurement at each level. The levels run from posted, to Lean code accompanying the paper, to catalogued formalized main result, to Comparator passing, to an outside rerun, to a human check that the challenge statement says what the paper and the conjecture say, to refereeing. The finding is that the project's checks stop at the kernel accepting a challenge statement. The catalogue rates its own review `unchecked` at every release. 477 of 504 challenge files add definitions someone must read. The outside checks (Rubinstein, Sutherland, the Xena count) say in their own words that statement fidelity is a separate question.
- Original work: joining the repository's files gives a dated, per-level count that no single file states. The two files also disagree with each other (108 families have a scope page but no catalogue entry, and the Mumford–Tate mismatch).
- Coverage figures: give both measures, each defined (catalogue, 238 of 821; Lean code accompanies the paper, 415 of 821). Attribute the README's "~42%" to the README and say the files do not reproduce it. Do not guess what "top-line result" means.
- Release dates follow the changelog headings, and the chart's data note says so.
- Fair to the project: quote the README's own caution, record the 7 October withdrawal of three papers (none had Lean code), and record the outside reruns that passed. The BSD batch is reported as passing 2 of 11 on the published commit because of memory limits and all 11 after two author patches. The word "failed" appears only if the sources use it. The 31 December families have had no outside check, since they were released the day before publication; say so.
- The Hadwiger–Nelson changelog omission is optional. Use it only if it supports the ladder.
- The Xena count is attributed to the post, with its signature as recorded. The BSD statement audit was AI-assisted, and the piece says so if it uses it.
- The slug stays. The headline is the piece's own finding, not the slug's.
- After the draft: "named claims" is the paper's own coding of the changelog, not OpenAI's category, and the page must make that plain wherever the 24 appears. Count the statement checks by kind (one read by hand, one proved equivalent to an independently written statement, one AI-assisted audit) and never lump them as "checked by mathematicians".
