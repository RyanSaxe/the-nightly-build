# Draft handoff: feature/ai-math-proofs-formal-gap (writer 01)

## Open questions

None blocking. Two choices to check:

1. "Three of 386 families" had a statement-level check beyond the kernel: 384 (Rubinstein, by hand), 381 (Sutherland proved OpenAI's statement equivalent in Lean to the independent Alpöge/Manolescu statement) and 387 (Rubinstein's AI-assisted audit). I counted 381 because the check is of the statement, not only of the proof. If the editor reads "against the conjecture" strictly, the count is one by hand plus two others. The ladder spells out all three.
2. The opener's "24 named claims, 17 covered, 3 partial" is the researcher's hand coding of the history.md release notes (named_claims_dec.csv), cited to the changelog and the scope pages. "Named claims" is the researcher's category, not OpenAI's.

## Original work

The article joins the repository's manuscript map, formalization catalogue, Lean scope pages and challenge files at each release with the outside checkers' pages. The result is a per-rung count of what has been checked and by whom, which no single file states, and it shows that the README's "~42%" matches neither of the repository's own lists.

## Proof

`nb check ... --series feature --repo /home/user/the-nightly-build` (links included): BLOCK 0, WARN 0, PUBLISHABLE. Stamped at 1,183 words (strict band 600 to 1,200, so the editor has about 15 words of room), 14 sources, 5 min.

## Visuals

- Fig. 1: claim ladder, inline SVG using theme variables, 400-unit viewBox. Checked in nb preview with Playwright at 390 px and 1280 px, light and dark. No overlaps.
- Fig. 2: chart-1.py (data inline from coverage_by_snapshot.csv, dates per the history.md headings, as the docstring and caption say). Labels are direct, with no legend, so the text stays legible on a phone. Checked in the same four modes.
- The challenge-file table scrolls sideways on a phone through the runtime wrapper. That is the expected behaviour.

## Voice and commission notes

- The piece makes no claim that any theorem is true or false. "Failed" does not appear. The BSD result is given as 2 of 11 on the published commit with memory limits and 11 of 11 after two author patches.
- The Xena count is attributed to the post, and its About page is signed by Kevin Buzzard. The BSD statement audit is described as AI-assisted.
- The Hadwiger–Nelson changelog omission and the Bastounis–Circelli–Hansen paper are left out because of the word band.
