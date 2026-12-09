# Editorial review: reinforcement-learning/generalized-advantage-estimation (editor/01)

## Correct

Thesis, from the draft alone: GAE(γ, λ), the λ-weighted average of the n-step
advantage estimates, equals the (γλ)^k-weighted sum of TD errors, so λ sets how far
back each TD error reaches. λ = 0 is one-step actor-critic's δt and λ = 1 is
REINFORCE's Gt − v̂(St). Three claims sit under it.

1. **The identity and the backward recursion, which starts from 0 at both endings,
   where only the last TD error differs.** It held. I followed the regrouping line by
   line. `gae.py` reruns byte-identical and matches `by_definition` to 0.0 and 5.0e−14
   over 13,555 moves. I checked the cited passages in the PDFs. Sutton and Barto give
   eqs 12.2–12.3 on PDF pp. 311–312 and eqs 12.9–12.10 on pp. 318–319. The GAE paper
   gives eq 16 on p. 5 and credits the formula to earlier work on p. 2.
2. **With γ = 1, a critic error shared by every cell enters only through the door's
   TD error, so an intermediate λ biases every cell. An error in one cell fades as λ
   rises.** The mechanism held. `bias_by_lambda.py` and its `door` run rerun
   byte-identical: 15.00, 72.01 at 0.95 and 0 at 1. The removal test gives 0.00
   everywhere. One break was in the takeaway, which said "a critic's error in a few
   cells biases the actor less as λ rises." I tested every two-cell and three-cell +50
   error with `average_update`. Of the 165 cases, 162 fall at every λ on a grid of 12
   values and three do not. The worst is cells 5, 7 and 9, where the summed bias goes
   from 90.0 at λ = 0 to 96.1 at λ = 0.5. I narrowed the sentence to "a critic wrong
   in one cell", which is what the page shows. The writer's check of each single cell
   from 0 to 9 supports it too. This was an edit to fit the record. The reporting
   itself is sound.
3. **The spread stays flat to λ = 0.8 and then grows: 82, 79, 87, 106, 141, 272,
   462.** It held. `spread_by_lambda.py` reruns byte-identical in 62 s. I compared its
   loop with `check_bias.py` and found the same seed handling, the same reset stream
   and the same action draw. So "the 100,000 episodes of `check_bias.py`" is literally
   true, and its 82 matches.

Other breaks, each fixed:

- Why this matters said that averaging the n-step *estimates* gives the λ-return. The
  λ-return averages the n-step *returns*. Fixed.
- "The recursion matches the definition … over 221 cut episodes." The run has 300
  episodes, and 221 of them are cut. Fixed.
- Problem 1's answer said "k counts the moves between it and the cut move". That is
  off by one, because the move just before the cut has no moves between it and the
  cut, yet its factor is 0.5¹. It now reads "how many moves it comes before the cut
  move".
- A caption called S&B eq 12.10 "the same identity for the λ-return". Eq 12.10 is for
  the truncated λ-return G^λ_{t:t+k}. I moved the locator to the truncation sentence
  it supports, which now cites eqs 12.9–12.10, and dropped the caption sentence.

The commission's wrong weight left no trace. Each of the four (γλ)^k on the page
weights a TD error. The weight on the critic's value k moves ahead is printed as
γ^k λ^(k−1)(1 − λ). Its legend form, (γλ)^(k−1)γ − (γλ)^k, is the same quantity.

The heatmap (now Fig. 2) has 140 cells, and I checked each against the exact value.
Every drawn number rounds the printed two-decimal output, and every colour matches
its sign. Eight cells differ by 0.1 from a direct rounding of the exact value. This
comes from rounding twice: −0.3461 prints as −0.35 and is drawn as −0.4. That is
within the series rule.

Library behaviour, added for the restored paragraph. I fetched CleanRL `ppo.py` at
fe8d8a03 and SB3 `on_policy_algorithm.py` and `buffers.py` at v2.9.2 from
raw.githubusercontent.com. CleanRL L206 sets `next_done = np.logical_or(terminations,
truncations)`, and L222–230 is the loop. SB3 L234–245 adds `self.gamma *
terminal_value` to the reward when `TimeLimit.truncated` is set.

**Question for the orchestrator.** The evidence record says CleanRL's authors chose
to treat truncation as termination "on purpose and say so". The blog's sentence ("for
high-fidelity reproduction, we did not implement the correct handling") is about the
authors' blog implementation, which links to vwxyzjn/ppo-implementation-details, not
to CleanRL's `ppo.py`. The blog also says that CleanRL "built their PPO
implementation to match implementation details in ppo2" and that ppo2 does not
estimate the terminal value at truncation. So I wrote only what the source states:
CleanRL merges the flags "as OpenAI's original PPO code did". I also reworded Go
deeper 03 to say that the note explains why "the authors' PPO, like OpenAI's" ends a
cut episode as a termination. I am working on that narrowed wording. Tell me if the
record holds a passage I have not seen.

Hrefs:

- arXiv abs and PDF links, the ICLR blog and the Andrychowicz abs page each return
  200.
- The S&B PDF returned 503 twice and then 200, a flaky host, as the researcher also
  found.
- The MIT Press page, s1's printed href, returns 403 to automated clients from here,
  so I could not confirm it lands. Five published lessons use the same href.
- The sandbox proxy refuses github.com. WebFetch of both blob URLs showed the files at
  the pinned commit and tag, and the raw files confirm the line numbers.

Kinds:

- S&B, the GAE paper and the PPO paper are primary for their own definitions and
  settings.
- CleanRL `ppo.py` and SB3's `on_policy_algorithm.py` are primary because the code is
  the thing described.
- Huang et al. is primary for how CleanRL's PPO was built and for their own reading
  of ppo2. Huang's code sits in the CleanRL repository, so the page does not present
  the two as independent.

Warnings:

- W-SENTENCE-DENSITY is the TeX source of the first `nb-math` equation. Replacing
  that equation in a probe copy clears the warning, and there is no prose to split.
- W-CITE-DENSITY on `orientation` covers the worked case built from `gae.py`'s
  output, so no action is needed under the series direction.
- A new W-CITE-DENSITY on `constant-error` followed my cut of the Schulman quote. The
  section is now derivation plus `bias_by_lambda.py` runs, which is the same case.

## Reads well

What went:

- "In between, each move ahead multiplies a TD error's weight by γλ." This repeated
  the equation directly above it and said nothing new.
- "The weights on later errors explain the contrast." It announced the explanation,
  and the next sentence gives it.
- "At λ = 1 all the weight sits on the full return, and the result still holds." This
  caption repeated the paragraph that follows it.
- "where −15.00 turned the gradient's 11.40 into the earlier lesson's −3.60". This
  repeated numbers already covered by "That was the earlier lesson's result."
- The seed sentence in the `spread_by_lambda.py` summary repeated the docstring. I
  also removed "by +15.00" from Problem 2's answer, which stated the change twice.
- The Schulman quote ("introduces bias only when the value function is inaccurate")
  went for length. It was not slop. The derivation on the page stands without it, and
  Go deeper 01 points to the passage.
- The TD-error definition sentence in the opening case was shortened. An earlier
  lesson taught the TD error, and Fig. 1 prints the values.

What I lifted:

- "Raising λ also costs noise" now reads "adds noise".
- The heading "a constant critic error" became "an error shared by every cell", so
  the heading, the body and the takeaway use one term.
- The takeaway's "averages … with weights …, which weights …" now reads "which puts
  the weight (γλ)^k on". The takeaway had left out the second result, so I added the
  spread in one clause. It still ends on the λ conclusion, as the commission asked.
- The truncation paragraph lost "of moves" and a comma splice ("and they differ").

Briefing leakage: none found. The card's "You will compute it by hand…" sentence
covers what the commission's required contribution covers, but it does not follow
that sentence's order or wording. It is the template's third part.

Recent record:

- The headline is not a number-on-environment sentence.
- The dek avoids the "lets … at the price of" and "Subtracting … cuts" molds. I tried
  "yet" in the dek and dropped it, because `reinforce-and-the-policy-gradient`'s dek
  turns on "yet".
- No heading takes the "Replaying" or "Three critics judged" shape, and no paragraph
  closes on a "runs don't explain" variant.

The register is the guide's throughout, and no passage needed lifting toward it.

## The experience

I built the page with `nb preview` and captured it with Playwright at 390 and 1,100
px in both themes. The page has no horizontal scroll, and its 10 KaTeX blocks render
with no errors. On a phone, Table 1 scrolled inside its wrapper. Changing its first
header from "moves" to "n", the caption's own symbol, lets it fit (343 px in 348).
The heatmaps are legible at 390 px, and red and blue read in both themes.

What the page lost: the old Fig. 2, which repeated Fig. 1's five moves under the +50
critic. The commission left it unprotected. The paragraph and Fig. 1 still carry the
point, and `gae.py`'s output prints the +50 TD errors and estimates. The heatmap is
renumbered Fig. 2.

What it gained: the restored paragraph on CleanRL and Stable-Baselines3 at a time
limit. It sits after `gae.py`'s check and turns Problem 1 into a measurement of what
CleanRL's choice costs.

Length: 2,339 prose words, counted on the page. The count includes both cards,
captions, table cells, problems and summaries. It leaves out equations, code, output,
SVG text, the reading bands and sources. The draft had 2,402 before the restoration
added about 70. The page is still about 140 words past the 2,200 line. What remains
is both commissioned results, the removal test, the derivation at both endings, the
commissioned library paragraph and the series' two problems. The next whole items are
the half-life sentence (20 words, and the page's only figure for how far back a TD
error reaches) and the PPO λ sentence (12 words). Neither closes the gap. I kept both
and leave it to you to accept the length or name a bigger cut. The cell-8 contrast is
the only item large enough, and the commission requires it.

What the piece gives beyond its sources: it places the hallway's two earlier results
on one λ axis. It then shows, by exact computation with a removal test, that a critic
error shared by every cell reaches the actor only through the terminating TD error.
Raising λ therefore spreads that bias to every cell before λ = 1 cancels it. The GAE
paper's informal account of what λ trades does not show this. The handoff's
original-work sentence says the same. The headline, the piece's largest claim, is
established by the derivation and the `gae.py` check.

## Edits

- Why this matters: "Averaging the n-step estimates" → "Averaging the n-step returns"; "five moves of the hallway" → "five hallway moves".
- Orientation: shortened the TD-error definition sentence.
- Table 1: rewrote the caption more tightly; changed the first header from "moves" to "n".
- λ-return section: cut "In between, each move ahead…"; cut the S&B eq 12.10 caption sentence and its cite.
- Weight equation caption: cut the λ = 1 sentence.
- Truncation paragraph: one cite now covers S&B §12.3 eqs 12.9–12.10, pp. 296–297; trimmed "of moves" and the comma splice.
- `gae.py` introduction: tightened; "over 221 cut episodes" → "Over 300 episodes, 221 of them cut by the cap … at both settings".
- Added the library paragraph after `gae.py`'s output, citing CleanRL ppo.py L206 and L222–230, Huang et al., and SB3 on_policy_algorithm.py L234–245.
- Sources: added s3 CleanRL ppo.py at fe8d8a0, s4 Huang et al. 2022 and s5 SB3 2.9.2 on_policy_algorithm.py; PPO paper renumbered s3 → s6.
- Heading: "a constant critic error" → "an error shared by every cell".
- Constant-error section: cut the Schulman quote and its cite.
- Deleted old Fig. 2 and its "(Fig. 2)" reference; renumbered the heatmap from Fig. 3 to Fig. 2.
- `bias_by_lambda.py` introduction: "It samples no episodes, because…".
- Heatmap paragraph: cut the repeated −15.00, 11.40 and −3.60.
- Cell-8 paragraph: cut "The weights on later errors explain the contrast."
- Spread section: "costs noise" → "adds noise"; cut the duplicate seed sentence from the details summary.
- Problem 1: the prompt names CleanRL's loop; fixed the off-by-one in k.
- Problem 2: cut "by +15.00".
- Takeaway: reworded the weights sentence; "a few cells" → "a critic wrong in one cell"; added the spread clause.
- Go deeper 03: reworded the truncation note to match what the blog says.
- Ran `nb stamp`: sources = 6. Proof: BLOCK 0, WARN 3, all explained above.

## Decision

approve: the claims hold after the fixes above, every listing reruns as printed, and
the proof shows BLOCK 0. The remaining length is a trade for the orchestrator to
make, and it does not call for a different argument.
