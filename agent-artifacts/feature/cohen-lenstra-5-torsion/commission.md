# Commission: feature/cohen-lenstra-5-torsion

Series: feature (open), template `article`, strict. Bands: 600–1,200 words, 2–4 flex sections. At least 5 sources.
Authorized by: `nb duty` for 2026-12-05. Topic chosen by the orchestrator from a scouting pass (alternates: State of Open Data 2026, UNDP HDR 2026, UKHSA week-49 flu).

## The story

On 3 December 2026 Google DeepMind posted, in its `superhuman` GitHub repository, a 191-page preprint with Carlo Pagano that claims the average size of the 5-torsion subgroup of class groups of imaginary quadratic fields is the value the Cohen–Lenstra heuristics predict, with a companion preprint on the second moment of 3-torsion. The repository says the work was done "semi-autonomously" by an AI harness with Pagano steering, and that Lean verification was carried out. Primary: https://github.com/google-deepmind/superhuman/tree/main/cohen_lenstra

## The angle

What the result is and where it sits: the Cohen–Lenstra heuristics (1984) predict the distribution of p-parts of class groups for odd p; until now the only proven average of this kind for imaginary quadratic fields was 3-torsion (Davenport–Heilbronn 1971), plus later results (e.g. Bhargava's work on 2-torsion/related averages, Fouvry–Klüners on 4-ranks). The feature lays out the record of which cases were proven, by whom and when, and the predicted values for each p, so a CS/math-degreed reader sees exactly what changed on 3 December. Second: how the paper itself says the work was divided between the people and the AI system, in the paper's own words, and what has and has not been checked (peer review, outside verification, whether the Lean code is published). Report what the documents say; do not adjudicate whether the proof is correct.

Make the verification status explicit in the piece, sourced. If the researcher finds that the claim has been withdrawn, publicly disputed, or that the documents do not say what the scout reported, tell me before the writer starts.

## Visuals (writer decides)

The material supports: a timeline of proven Cohen–Lenstra-type averages; a table of predicted averages by prime with proven/open status; a diagram of the workflow the paper describes. Each section is built around one visual.

## Neighbouring articles in this edition

Daily Brief 2026-12-05 (news; it will not cover this preprint — the brief researcher was told only to avoid RL topics, so if the brief picks it, I will move the brief off it). RL lesson on prioritized replay. No overlap.

Recent related coverage: daily-brief 2026-11-22 led with a Lean proof of the Riemann Hypothesis by Levent Alpöge; feature 2026-11-30 on LLMs judging novelty. Don't frame this as part of a trend of AI proofs; it is its own result.

## Recent patterns to break

Recent feature headlines state a number-laden finding about a named document ("Gaia DR4 publishes...", "MLPerf's GRPO benchmark stops..."); deks start with "On <source>'s estimates" or "In <person>'s preprint". Headings run as short declaratives with a figure ("Ergo reads 29 to 60 GB per token", "One record per transit, 129.6 billion in all"). Vary these.

## Model and effort record

Writing coach: capable, low. Researcher: capable, high. Writer: capable, high. Editor: inherit, high (required).

## Decisions after research (researcher/01) — these supersede the angle above where they differ

- The prior record is not "only 3-torsion". Proven averages over imaginary quadratic fields before this: n = 2 (elementary/genus theory), 3 (Davenport–Heilbronn 1971), 4 (Fouvry–Klüners), all powers of 2 (Smith), 6 (Koymans–Lemke Oliver–Sofos–Thorne, arXiv Dec 2025). The new result is the first odd prime beyond 3. The timeline and table use this record. Bhargava's 2005 result concerns cubic fields; leave it out of the quadratic-field record or label it exactly.
- Cohen and Lenstra (1984, §10 H) asked whether Davenport–Heilbronn could be extended "with p = 3 and α = 2 or with p = 5 and α = 1". The two preprints address those two cases; Part II reaches the first only as an upper bound. This is the piece's spine: a 42-year-old question in two parts, one answered as an asymptotic, one as a bound.
- The theorem is for imaginary quadratic fields, ordered by |discriminant|; state its normalisation exactly (average of #Cl(K)[5] → 2).
- Verification: the claims are the authors' own. Not peer reviewed, not on arXiv (Part I says "in the coming weeks"); Lean formalizations announced but not in the repository; no named outside assessment found as of 5 December. Say all of this plainly and sourced.
- Division of labour: quote the three labels as the documents give them — "semi-autonomously" (title-page footnotes), "type [A]" (with the Aletheia taxonomy's definition), "steered by Pagano" (README) — and let the reader see they differ. Use Part I §1.5's account of the harness's successive steps as the workflow visual, if the writer uses one.
- Date: the commit is 02:31 UTC 3 December. Use 3 December (UTC) and don't fight coverage that says 2 December.
