# Editorial review: reinforcement-learning/masking-in-policy-gradients (editor/01)

## Correct

Thesis, from the draft alone: a masked softmax is a policy π′ over the same logits, so
differentiating ln π′ is REINFORCE on π′. That estimate is unbiased for π′'s return and puts zero
gradient on every illegal logit. Scoring the unmasked softmax instead adds d(s) v(s)(π′ − π) on each
state's logits. The claims under it, and how each held:

1. On Huang and Ontañón's four-action example the masked gradient is (2/3, −1/3, 0, −1/3) and the
   unmasked one is (3/4, −1/4, −1/4, −1/4). sb3-contrib leaves −1.49e-08 on l2. Held. I checked
   the arithmetic by hand and against arXiv v3 pp. 2–3, which matches the FLAIRS pages. I reran
   `one_decision.py` and its output matched the printed block byte for byte. The residual is stated
   as the commission decided: exact zero for raw-logit masking, float32 rounding in MaskableCategorical,
   and its effect on training not measured.
2. The masked score is e_a − π′. The policy gradient theorem and the baseline identity hold for π′
   because the mask contains no θ. Held. The derivation follows the REINFORCE lesson step for step,
   and the γ^t factor matches that lesson's discounted form. Proposition 1 and its proof are on p. 3,
   as cited.
3. The naive estimate averages to ∂J′/∂l(s) + d(s) v(s)(π′ − π)(·|s), with π′ − π equal to
   π′(1 − Z) on legal moves and −π on illegal ones. Held. I rederived it, and the worked-example
   value (1/12, 1/12, −1/4, 1/12) is right. The Z → 0 limit d(s) π′(a|s) q(s,a) follows from the
   tabular gradient d π′ (q − v) plus the term. `check.py` reproduced byte for byte. A spot-check
   with `check.py 3` matched the handoff's `check_seed_3.out` exactly.
4. In training, naive REINFORCE drives the legal mass to zero exactly where v(s) < 0, and an exact
   v(s) baseline removes the gap. Held. `train.py` reproduced byte for byte, and `train.py 5` matched
   `train_seeds_5_9.out`. The removal test is on the page as the baseline rows.

Breaks, and what I did about each:

- "The naive agent ... moved close to at random farther out", and Problem 1's "why is that close to
  uniform in Hanoi?", overstated the result. I reran seed 0's naive run by distance from the goal
  (`editor/01/checks/naive_by_distance.py`, output beside it). The shortest-path move's probability
  is 0.80 at 8 moves out, 0.57 at 9 and 0.45 at 10. Only from about 11 moves out does it reach
  0.32–0.40, against 0.33–0.35 for a uniform choice. This is the 1/|q| fixed point: next to the
  positive states the move into one has a small |q|. I narrowed the body sentence to the shortest
  path within seven moves and a choice that grows more uniform with distance. I narrowed Problem 1
  to the states farthest from the goal and added one sentence to its answer explaining the darker
  ringed states, which Fig. 2 already shows. This narrows the claims to what the code prints. The
  reporting was not thin.
- The page said the paper's naive PPO agents "did not fall behind on return". Table 2 (p. 5) gives
  38.50 against 40.00 on 24×24. I changed this to "matched or beat masking's return on three of four
  maps". That agrees with the paper's own "best across almost all maps" (p. 6).
- "µRTS rewards are never negative ... By the derivation each shrinks the naive term." Under
  return weighting, a positive v(s) does not shrink the term. It turns the term toward lowering
  illegal logits until Z nears 1. Under PPO the weight is the advantage, so the sign of the rewards
  is not what the derivation acts on. I cut the rewards clause. The advantage clause stays and is
  tied to the page's own G_t − v(s) baseline rows. It is still marked as untested. I also stated
  both halves of the KL comparison: naive's KL comes from unmasked log-probabilities and masking's
  from masked ones. I cited `ppo_4x4.py` lines 463–486 for the second half and extended source 2's
  locator to match.
- The card said the mask "changes the distribution in every state". In a state where every move is
  legal it changes nothing. Corrected to "from state to state".

Citations. I opened every href and data-nb-url as printed. The FLAIRS page returns 200, after a
redirect to its /en/ path. Every github.com blob and tree URL returns 403 from this session, because
the proxy blocks GitHub repositories that are not attached to the session. The URLs themselves are
well-formed. I fetched each cited file at the cited commit or tag through raw.githubusercontent.com
and confirmed that each line range holds what the page cites it for: ppo_4x4.py 201–216 and
463–486, ppo_no_adj_4x4.py 347–353 and 417–439, distributions.py 42–70, ppo_mask.py 262–270 and
339–343, categorical.py 76–78. The link check in the proof treats the 403 as restricted, not
broken. All five sources are correctly marked primary. Sources 3 and 5 share a publisher, but the
page never uses one to corroborate the other. The headline, dek and subheads carry no title, role,
date or affiliation, and the quantities in them match the printed outputs.

## Reads well

What went:

- The dek ended "...on the four-disk Tower of Hanoi needing 73 to 134 moves from the start, against
  the masked agents' 15". The MaskablePPO lesson's dek has the same build: agents on the four-disk
  Tower of Hanoi needing a range of moves, set against a masked baseline. That repeated the recent
  record. The new dek carries this lesson's own result instead, the sign rule.
- The last paragraph of the first section restated the card's problem almost clause for clause:
  the theorem was derived for one policy, and the mask changes the distribution. That repeated the
  page itself. I replaced it with the one fact the next section needs: a single decision has one
  mask, and in an environment the network never reads the mask. Its old "the logits never see it"
  had an abstraction acting, and that went with it.
- The card's last sentence, "With the derivation you can tell ...", had the same build as the UCB
  lesson's "the gaps alone tell you ...". That repeated the recent record. The new sentence names
  what this lesson adds: predicting the states where the unmasked score stalls REINFORCE.
- Two corrections in the takeaway. "Exactly zero ... when the raw logits are masked" put an
  implementation caveat on a mathematical identity. The new wording says the score is zero, and
  raw-logit code computes that zero exactly. "Until a baseline cancelled it" suggested one run that
  changed partway. The baseline runs are separate, so it now says "unless".

What I lifted: I split the long mechanism paragraph in the training section into two. One covers
the negative states and the other the positive states and Fig. 2. "The last line" became "The
output's last line". I split one three-clause sentence about PPO. Elsewhere the draft already reads
at the voice guide's register: short steps, the purpose before each step, one example carried
through. I found no clause borrowed from the briefing files or from the passages the voice guide
quotes.

## The experience

I built the page with `nb preview` and captured it with Playwright at 390 and 1280 px, in light and
dark. Nothing overflows at 390 px, and every display equation fits its 312 px box.

Fig. 1 reads cleanly at both widths. In Fig. 2, the graph's edges were drawn under semi-transparent
nodes and showed through every pale ringed node. That made the fill the reader is asked to judge
hard to read in exactly the naive states. Each node now sits on an opaque disc in the figure's
background colour, so the fill reads against the background as the legend does. The two
aria-labels now describe what is drawn: four far states where the masked run takes a longer route,
and naive fills that fade toward uniform with distance rather than "random" everywhere.

Length: 2,086 words of prose on the rendered page. The count covers both cards, captions, equation
legends, details summaries and problems, and leaves out equations, code, printed output, drawing
text, the reading bands, sources and citation marks. The writer's draft counts 1,992 the same way.
That is within the identity's target, so no cut was needed, and the paper paragraph stays at its
current length.

What the piece gives beyond its sources: Huang and Ontañón prove that the masked gradient is a
policy gradient. This page writes out what the naive gradient averages to, checks both against an
exact Hanoi gradient, and shows in training that the sign of v(s) picks out the states where the
naive run fails. That matches the original-work sentence in `draft-handoff.md`. The headline's
claim, that masking keeps REINFORCE unbiased because the masked softmax is a policy, is what
sections two and four establish.

## Edits

- nb-meta dek and dekline: new dek on the sign rule, replacing the 73-to-134-moves comparison.
- Why this matters: "REINFORCE's gradient was derived" became "The policy gradient theorem was derived".
- Why this matters: "in every state without the network seeing it" became "which the network never reads, changes the distribution from state to state".
- Why this matters: last sentence rewritten to predicting the states where the unmasked score stalls REINFORCE.
- orientation: closing paragraph replaced. One decision has one mask, the network never reads it, so the policy run is not the network's softmax.
- training: mechanism paragraph split in two, and "The last line" became "The output's last line".
- training: "moved close to at random farther out" became the shortest path within seven moves of the goal and a choice closer to uniform farther out.
- training, paper paragraph: return claim narrowed to "matched or beat masking's return on three of four maps".
- training, paper paragraph: "rewards are never negative" clause cut, and the advantage sentence recast against the page's baseline rows, still marked untested.
- training, paper paragraph: KL clause now names both log-probability sources, with a new citation to ppo_4x4.py lines 463–486.
- Sources: source 2's locator now includes ppo_4x4.py lines 463–486.
- Problem 1: question narrowed to the states farthest from the goal.
- Problem 1 answer: one sentence added on why the ringed states nearest the goal keep more probability on the move inward.
- Takeaway: zero-on-illegal-logits sentence recast, and "until" became "unless".
- Fig. 2: opaque backing discs (var(--wash)) under all 160 nodes and 54 rings.
- Fig. 2: both panel aria-labels corrected.
- Reran `nb stamp`: words 4679, reading_minutes 20, sources 5.

No listing, printed output or number from a run was changed. All three listings, rerun as printed
with `hanoi.py` from the Q-learning lesson, still match the page byte for byte.

Proof, run with the brief's exact command after stamping: BLOCK: 0, WARN: 2, verdict:
PUBLISHABLE. W-SENTENCE-DENSITY fires on the TeX source of the masked-score equation, not on prose.
W-CITE-DENSITY fires on `exact-check`, a section made of a printed run, and the series prompt
exempts it.

## Decision

approve. The argument is right and fully supported, and every fault I found was mine to fix,
so nothing goes back to the writer.
