# Editorial review: reinforcement-learning/multi-step-dqn-targets (editor/01)

## Correct

Thesis, read from the draft alone: an n-step DQN target adds n stored rewards
before it reads θ⁻, so a reward moves back n transitions per target-network copy.
The n − 1 stored moves after the first came from the behavior policy and the
target carries no ratio for them, so it settles on the values of a policy that
follows b for n − 1 of every n moves, and beside a costly exploratory move that
can flip the greedy choice. Three claims carry it.

1. Propagation is counted per copy: after k copies the estimates are right within
   kn moves. Held. `uv run corridor_copies.py` reprinted the page's output byte
   for byte. Every one of the 264 shaded cells in Fig. 2, and every number in its
   two aria labels, matches that output. On seeds 10–19, which the writer did not
   use, n = 1 reached 80% of its final value exactly one cell per copy in all ten
   seeds. n = 3 reached it at cell 0 by copy 5 in nine seeds and copy 6 in one,
   and ended below 0.349 in every seed (0.279–0.342). The five-seed means ended at
   0.31 and 0.30, as the page says.
2. The uncorrected target settles on Rowland, Dabney and Munos's fixed point.
   Held. I read p. 3 and Proposition B.1 on p. 14 of arXiv v2. B.1 puts π at
   steps t ≡ n − 1 (mod n) and μ elsewhere, which for Q(x₀, a₀) means μ chooses
   a₁ … a₍ₙ₋₁₎ and π chooses aₙ. That is the page's "greedily for one move,
   follows b for the next n − 1", in p. 3's own order. With n = 5 every window
   from (start, ledge) ends with its episode, so the fixed point is b's return:
   0.9⁴·0.9⁴ − Σᵢ 0.1·0.9ⁱ·0.9ⁱ⁺¹ = 0.43047 − 0.26978 = 0.16069. That matches the
   researcher's `fixed_point.py` (0.161) and the runs' 0.162. The corridor's
   n = 3 estimate of 0.31 sits near the researcher's 0.301 fixed point for
   ε = 0.2.
3. The exact correction is a product of n − 1 ratios that is 0 at a non-greedy
   move, and cutting the window there removes the bias. Held. Sutton and Barto
   pp. 149, 150 and 153 and Munos et al. p. 3 say what the page cites them for.
   `uv run ledge_runs.py` reprinted the table's output byte for byte. On seeds
   40–59, which nobody had used, one-step and cut five-step agents took the
   ledge in 20 of 20 runs, three-step and five-step agents in 0 of 20, and the
   five-step ledge mean was 0.162 again. `uv run chains.py` passes `check_env`
   for both environments, and `uv run nstep_dqn.py --n 5` runs and picks the
   detour.

Breaks, each fixed:

- Fedus et al. p. 3066 says "the only additive variant that materially
  improves" is DQN with n-step. The draft said it was the only one that let DQN
  gain. PER's +1.5% is a gain. Added "materially".
- Hernandez-Garcia and Sutton. The draft said their 20-step Q-learning "beat two
  corrected 20-step methods, tree backup and Retrace, at every target-network
  period". Table 2's numbers are right. But p. 5 says every agent "behaved and
  estimated the action-values corresponding to an ε-greedy policy with ε = 0.1",
  so their tree backup and Retrace estimated ε-greedy values, and p. 8 puts the
  gap down to how much each target reads the target network. The next sentence
  in the draft said Retrace "cuts where `--cut` does", so the page told the
  reader those runs cut at non-greedy moves. They did not. I replaced the claim
  with the paper's p. 7 finding, which is the one the commission asked for:
  20-step Q-learning, the longest target tried, did better early and overall
  than any shorter one. Same source, narrowed to what it shows. The Go deeper
  line on this paper no longer sets the methods against each other.
- "None ... put a costly exploratory move beside the best path." This came from
  the researcher's judgment in the record, and nothing in the record supports it
  for 57 Atari games, many of which lose a life on a bad random action. Cut to
  "none measured the bias in the values", which the record supports for all three
  studies. This is narrowing to the record, not covering thin reporting: the
  ledge still stands on its own runs and derivation.
- The ledge equation printed 0.430 − 0.270 = 0.161, which does not subtract.
  It now prints the record's 0.4305 − 0.2698 = 0.161.
- The link on `dqn.py` went to `#removals`. The listing is printed in `#loss`.
- The takeaway said "that put the short path at about 0.16" after naming both n.
  0.16 is the five-step value; three-step sits at 0.256. It now says five-step.
- `--cut` settling "after 8 copies": the printed output first reads 0.35 at copy
  8, and the seed 10–14 mean reads it at copy 7. Now "after about 8 copies".

The brief's specific checks. "Uncorrected" in words is quoted from Ape-X, and
Fedus et al. use the word themselves. Rainbow appears only through its printed
loss, which "has no ratio". The fairness paragraph counts Rainbow among uses of
uncorrected targets, which describes that loss and puts no word in the paper's
mouth. Rainbow is never called ε-greedy, and the page states it set ε to 0.
Propagation is stated per copy in the Why band, the count and the takeaway. The
0.9 that is both 1 − ε/2 and γ stays apart: the formula is symbolic, the legend
names each factor, and the numbers appear only as 0.4305 and 0.2698. I kept
ε = 0.2 and reran nothing for it.

Every inline `data-nb-url` opens: Sutton and Barto PDF pages 154, 170, 171, 172
and 175 are printed pages 132, 148, 149, 150 and 153; AAAI PDF pages 3, 4 and 6
are proceedings pages 3217, 3218 and 3220; the arXiv and PMLR PDFs load at the
cited pages. Of the source-list hrefs, arXiv, PMLR and NeurIPS load. The AAAI OJS
page serves a bot check to scripts, and MIT Press answers curl with 403. Both are
the publishers' own records, the earlier lessons cite MIT Press the same way, and
`nb check` with links passes. I could not see what a browser gets there. All
seven `data-nb-kind="primary"` labels hold: each paper is cited only for its own
equation, experiment or statement.

## Reads well

What went, and why:

- "The count is per copy, not per update." An antithesis restating the sentence
  before it.
- "The count assumes that every stored move went right" sat after the count it
  conditions. It now opens the count.
- "The importance-sampling lesson corrected for b ..." described an earlier
  lesson. It now names the idea.
- "One exploratory move sets the weight to 0." A random pick can be the greedy
  move, so the page now says "non-greedy" there and in the tree-backup sentence,
  one word for the one idea.
- The Retrace sentence sat in the fairness paragraph, away from tree backup and
  `--cut`, which it is compared with. It moved beside them and split in two.
- "In larger tasks" was the generic phrase where "On Atari and on mountain car"
  was available.
- The Why band's "the moves inside each window" used "window" before the page
  defined it, and included A_t, which needs no correction.
- Problem 2's answer said no target reads θ⁻. A window cut by the time limit
  does, and the course has taught truncation.
- The takeaway's last line, "brought the ledge back", now says what happened to
  the agents.

Nothing came from the briefing files. The commission's "a mix" and "grows with
n, ε and the age of the data" do not appear, and neither does any clause from the
voice guide's quoted passages. Against the recent record: the headline does not
open with "Each" or use "only if", the dek leads with the mechanism, the Why
band closes without a stock opener, and no heading is a "The fix" or "Why X runs
Y" form. The headline's "the ledge" became "a ledge", because the dek never
introduces one for somebody arriving from a link. The draft was already close to
the guide's register, and nothing needed lifting beyond the splits above.

## The experience

I built the page with `nb preview` and captured it with Playwright at 390 and
1,280 px in both themes. All three drawings, the four equations, the table and
the problems render with no overlap and no arrow short of its target. The page
never scrolls sideways (scrollWidth equals the viewport), and KaTeX reports no
errors. Fig. 3's routes match the table's 20, 0, 0, 20.

Prose on the rendered page counts about 2,100 words: 2,103 in the body
including captions, table cells, problems, answers and listing summaries, and
2,147 with headings. That is under 2,200.

What the page gives beyond its sources: a per-copy count of how far an n-step
DQN target carries a reward, which no source states, checked on a corridor, and
Rowland et al.'s fixed point turned into a number anyone can compute by hand on a
ledge, where the runs land on it and cutting the window removes it. The
handoff's original-work sentence says the same. The fairness paragraph was the
heaviest stretch, and it is now shorter and narrower. The headline, reread last,
claims what the n = 3 rows show.

After the last edit, `nb stamp` and then the brief's `nb check` with links gave
BLOCK 0, WARN 4, PUBLISHABLE. The four warnings are the exempt kinds: both W-SENTENCE-DENSITY hits are
the TeX of the ratio and ledge equations, and W-CITE-DENSITY flags the worked
case and the lesson's own run.

## Edits

- Headline, `<title>` and `nb-meta` title: "the ledge" to "a ledge".
- Why band: "The moves inside each window were made" to "The stored moves after the first were chosen".
- n-step-target: the every-move-right assumption moved to the start of the count.
- n-step-target: cut "The count is per copy, not per update."
- n-step-target: added "the first k with 3k ≥ 11" to the four-copy prediction.
- n-step-target: `dqn.py` link from `#removals` to `#loss`.
- behavior-moves: split the sentence on A_{t+1} … A_{t+n−1} in two.
- behavior-moves: "The importance-sampling lesson corrected for b" to "Importance sampling corrects for b".
- behavior-moves: "One exploratory move" to "One non-greedy move".
- behavior-moves: tree-backup sentences recast; Retrace sentence moved here from ledge and split.
- behavior-moves: `--cut` "after 8 copies" to "after about 8 copies".
- ledge: "In larger tasks" to "On Atari and on mountain car".
- ledge: Fedus claim narrowed with "materially".
- ledge: Hernandez-Garcia and Sutton claim replaced with their p. 7 finding; locator now Section 4.2, p. 7.
- ledge: "none ... put a costly exploratory move beside the best path" narrowed to "none measured the bias in the values".
- ledge: "puts one there" to "puts a costly exploratory move beside the shortest path".
- ledge equation: 0.430 − 0.270 to 0.4305 − 0.2698.
- Problem 2 answer: truncated windows still read θ⁻.
- Takeaway: "learned its value in 5 copies" to "settled after 5 copies"; "that put the short path" to "five-step targets valued the short path"; last sentence made literal.
- Go deeper 04: describes Section 4.2's sweep instead of setting methods against each other.
- Sources renumbered to first citation (Munos et al. 5, Fedus et al. 6, Hernandez-Garcia and Sutton 7) after the Retrace move.
- `nb stamp` rerun.

## Decision

approve. The argument holds on rerun and on new seeds, and every break was a
sentence I could correct from the record and the sources.
