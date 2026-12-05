# Editorial review: reinforcement-learning/prioritized-replay (editor/01)

## Correct

Thesis, from the draft alone: drawing replay by TD error puts the transitions the
estimates still get wrong into more updates, and the uneven draw reweights the
expected update. The importance-sampling weight undoes the reweighting. At full
strength it leaves uniform replay's expected update scaled by c ≤ 1, so the
correction is raised to full strength only at the end of training.

The claims under it, and how each held:

1. On the Blind Cliffwalk, drawing by |δ| needs about a tenth of uniform replay's
   updates from 10 states on, and uniform replay spends nearly all its updates on
   transitions whose error is below 0.1. Held. `cliffwalk.py` and `updates.py`,
   extracted from the page and run as printed, reproduce the printed output byte
   for byte. The handoff's seed check reruns: seeds 10–19 give 432,432 updates for
   uniform replay and 40,553 for α = 1 at 14 states, the same conclusion at
   4, 8 and 12 states.
2. Uncorrected, one table entry settles at the P(i)w_i-weighted average of its
   stored targets, and that point depends on α and β only through α(1 − β).
   Held line by line. P(i)w_i = P(i)^(1−β)·(min_j P(j))^β, and P(i)^(1−β) =
   p_i^(α(1−β)) / (Σ_k p_k^α)^(1−β), so every factor but p_i^(α(1−β)) is shared
   and can't move the zero of the sum. The derivation sets each priority to the
   current error, a condition the page didn't state; it does now. `coin.py` as
   printed reproduces byte for byte. Seeds 5–9 land within 0.002 of every printed
   mean. Two of four plays paying gives 0.500 (Problem 1). α = 0.5, β = 0 gives
   0.325, the same as α = 1, β = 0.5 (Problem 2). Step 1/4 gives 0.389 against the
   predicted 0.366, and step 0.02 gives 0.367, which supports the page's choice of
   0.05.
3. At β = 1, with the largest weight taken over the memory, P(i)w_i = min_j P(j),
   so the expected update is uniform replay's times c = N·min_j P(j). Held, and
   for any stored priorities, current or stale. With a per-minibatch maximum, as
   in the Revisiting Rainbow code, c changes from batch to batch. The page's
   `per.py` uses the memory and says why. `updates.py --beta 1` as printed
   reproduces byte for byte, and seeds 10–19 are slower than uniform replay at
   every size.
4. Rainbow's ablation ranked prioritized replay and multi-step targets as the
   costliest removals on Atari, and the ranking did not carry over to Revisiting
   Rainbow's nine small environments. Held against Hessel et al. p. 6 and
   Obando-Ceron & Castro Appendix F, Tables 4–6, p. 18, where no "Rainbow −" cell
   lists Prio.

Breaks, with what broke each and the fix:

- "On the Cliffwalk most transitions are learned early, so the smallest priority
  sits near ε" gave the wrong reason for a small c. I traced c through β = 1 runs
  (throwaway code, seeds 0–1, n = 6, 10, 14). It starts at 0.003–0.12. At 14
  states it sits near 0.9 for most of the run, because once most errors are small
  the mean priority is near ε as well. I replaced the sentence with one that
  follows from Algorithm 1 line 6 and the priority rule: new transitions enter at
  the largest priority, a replayed transition with a near-zero error drops to near
  ε, so c starts far below 1. No new number.
- "Read from the plot, the gap is widest early. At 25 million frames ... 63%,
  against Rainbow's 115%" was wrong in points. By the record's own readings of
  Figure 3, the distance to Rainbow grows from about 52 points at 25M frames to
  about 75–80 at 200M. The early difference is the separation of the two costliest
  removals (about 63% and 45%) from Rainbow and the other four ablations (about
  115% to 122%). I rewrote the paragraph from those readings and kept "read from
  the plot" and "about".
- "Agarwal and colleagues report a single run" read as if they had made one run.
  It now gives their words, that Rainbow's results "were reported using a single
  run" (p. 8, fn. 9), after a sentence saying Hessel et al. give no run count.
- "Positive and negative errors cancel only under equal weights" is false. They
  cancel under any weights, at a different point. It now says the errors cancel at
  the plain average only if every copy is drawn equally often.
- "Built the Blind Cliffwalk to show what uniform replay does with a reward it has
  stored once" didn't match §3.1, which introduces it "to understand the potential
  gains of prioritization" where rewards are rare. Narrowed to that.
- The card said the uneven draw "changes what the estimates converge to". It
  doesn't on the Cliffwalk, as the body shows. Now "can also change".
- The Figure 12 sentence left out two things the caption states: the curves are
  the rank-based variant, and full correction ran at uniform replay's step size.
  Both are on the page now.
- "The paper calls this 'weighted IS'". PER gives that label to folding w_i into
  the update (§3.4), not to the normalized weight. The referent is fixed.
- "With standard deviation 0.1" was stated as the paper's protocol. The paper
  writes N(0, 0.1), and the page now says the standard-deviation reading is ours.
- "Started proportional prioritization at α = 0.6" implied α is annealed. Table 3
  anneals only β. Fixed.
- The Fig. 3 caption described all four panels as shares of draws. The last plots
  share times weight. Fixed.

Citations: I opened every `data-nb-url` and every external `href` as printed. All
arXiv PDF and abstract URLs return 200, and the cited pages hold the cited
passages: PER pp. 2, 3, 4, 5, 6, 13, 14, 19; Rainbow pp. 3, 4, 6; Agarwal et al.
p. 8, fn. 9; Revisiting Rainbow p. 18. The session proxy refuses github.com to
curl. WebFetch of the printed address lands on `rainbow_agent_new.py` at commit
7cd2bc6, and the raw file at that commit has the 1/sqrt(P) weights and sqrt(loss)
priorities on lines 298–334, as cited. `data-nb-kind`: s1, s2 and s4 are primary
for their own experiments. s3 is secondary, since it reports Rainbow's run count
from outside and cites nothing. s5 is primary for its own code. It has the same
author as s4, and the page doesn't present it as independent. All five are right.

Headline: "Fully corrected prioritized replay averages to uniform replay with
smaller steps" is true of the expected update, but "averages to" doesn't say which
average. PER's Figure 12 caption says fully corrected prioritization was "on
average better" than uniform replay on four Atari games, so a reader who sees only
the headline would take it as a claim about results that the paper contradicts. I
retitled it to name the expected update. The body now quotes PER's own remark
(B.2.1, p. 14) that the normalization "reduces the effective average update in a
similar way to annealing the step-size". The Figure 12 paragraph says what the
identity leaves free, which is the update's spread, and attributes the network
argument to the authors (§3.4). That narrowing is an edit to what the derivation
supports. The reporting behind it is not thin.

## Reads well

What went, and why:

- "The next section shows why this memory allows that." It said nothing. The
  sentence before it already leaves the question open.
- "The ranking belongs to Rainbow's prioritized replay on Atari." It said nothing
  checkable. Hessel et al.'s own scope, "in the context of this specific
  combination", replaces it.
- "Early updates move with the bias". This was vague, and the lesson had the exact
  statement available. It now applies the α(1 − β) result to PER's schedule, which
  starts at an uncorrected α = 0.36 and ends at uniform replay's fixed point.
- "Steps of 1/4 threw the estimate far enough..." was figurative. It now reads
  plainly.

Clarity:

- "Weights" named both θ and the importance-sampling weights. θ is now "parameters"
  everywhere ("moves the parameters θ", "a network that can't fit every target",
  noisy nets' "parameters").
- "Its docstring" had no clear referent, and "The coin-flip Cliffwalk" was used
  before it was introduced. Both fixed.
- The α(1 − β) claim was asserted in one sentence. A two-line equation now shows
  the step, with the reason next to it.

Nothing came from the briefing or the voice guide's passages. The card's wording
differs from the commission's "one idea" sentence, and I found no borrowed clause
from Olah, Karpathy or Weng.

Against the recent record:

- The card opens from this lesson's problem and ends on Rainbow's finding, with no
  number and no "You will". No "This is the X, called Y".
- "Where uncorrected sampling settles" and "Why the correction is annealed" were
  back-to-back wh-clauses. The second is now "The weight at full strength", and
  its section label matches. In the first, "sampling settles" became "an
  uncorrected estimate settles", since the estimate is what settles.
- The draft dek ran 43 words as "X learns ... and overvalues ..., so ...", the same
  build as the multi-step lesson's dek. The new dek is one 27-word sentence that
  puts the subject first.

Where the draft ran flat: the start state's 0.155 sat in the results paragraph
with no reason given. It now says the bootstrapped targets carried the error back.

## The experience

I built the page with `nb preview` and captured it with Playwright at 390 px and
1,280 px in both themes. There is no horizontal page overflow and there are no
console errors. All three SVGs, regenerated by `figures.py` from the rerun output,
match the page byte for byte. Fig. 3's bars agree with the derivation (49.9% and
36.6%), and Fig. 2's points agree with `updates.py`. The captured Rainbow figure
reads on a phone, and its alt text agrees with the record's readings. The added
equation clipped at phone width on one line, so it is split over two lines and
now fits.

The page gained a derivation step the reader can follow and the Figure 12 scope.
It lost nothing.

Prose on the rendered page comes to 2,645 words, up from 2,365. The count covers
cards, captions, legends, notes inside details and problems. It leaves out the
headline, dek, code, output, equations, drawings, bands and sources. The identity's
trigger is about 2,200, and the commission's decision is to cut for reading, not
to a count. The added words are corrections and attribution. If the orchestrator
wants a whole cut, the candidates are Problem 2 and the sentence on Revisiting
Rainbow's code. Neither carries the main idea.

Beyond the sources, PER says prioritization changes the solution, that β
"interacts with" α, and that the normalization acts like a smaller step. The lesson
makes each exact. An entry settles at the P(i)w_i-weighted average of its targets,
that point depends only on α(1 − β), and full correction leaves uniform replay's
expected update times c. Runnable code checks each one. That agrees with the
handoff's original-work sentence.

## Edits

- Headline: "Fully corrected prioritized replay averages to uniform replay with smaller steps" → "Full correction leaves prioritized replay with uniform replay's expected update, scaled down" (h1, title, nb-meta).
- Dek: rewritten as "Prioritized replay without its weights learned a 14-state Blind Cliffwalk in a tenth of uniform replay's updates but overvalued a move that pays one time in four." (dekline, nb-meta).
- Why this matters: "also changes" → "can also change".
- Orientation: the Cliffwalk's purpose narrowed to §3.1's.
- Orientation: N(0, 0.1) marked as read as a standard deviation.
- Orientation: "until the reward has come back three states" → "until Q(1, right) is learned".
- Drawing section: "Its docstring" → "The docstring of per.py ... its calls".
- Drawing section: memory size folded into the results sentence, and "both counts grow" scoped to 10 states on.
- Drawing section: "needed only a few dozen" → "made only a few dozen".
- Drawing section: deleted "The next section shows why this memory allows that."
- Heading: "Where uncorrected sampling settles" → "Where an uncorrected estimate settles".
- Fixed-point section: "weights θ" → "parameters θ".
- Fixed-point section: the cancellation sentence corrected and split, and "shared weights" → "a network".
- Fixed-point section: "The coin-flip Cliffwalk" → "A coin-flip version of the Cliffwalk".
- Fig. 3 caption: the last panel described as share times weight.
- Fixed-point section: "calls this" → "calls folding w_i into the update".
- Fixed-point section: added the P(i)w_i equation (two lines) and the sentence on the shared factor.
- Fixed-point section: the prediction's condition that priorities equal current errors.
- Fixed-point section: the start state's bias tied to bootstrapping, and the step-1/4 sentence made plain.
- Heading: "Why the correction is annealed" → "The weight at full strength"; section label `annealed-correction` → `weight-at-full-strength`.
- Full-strength section: replaced the ε sentence with the c-starts-far-below-1 sentence.
- Full-strength section: added PER B.2.1's step-size quotation with its citation.
- Full-strength section: "where the uncorrected runs made dozens" added to the large-update sentence.
- Full-strength section: α "used", β "started at 0.4".
- Full-strength section: replaced "Early updates move with the bias..." with the α(1 − β) = 0.36 → 0 reading of PER's schedule.
- Full-strength section: Figure 12 paragraph rewritten with rank-based variant, uniform step size, the mean-and-spread sentence and PER §3.4's argument, cited.
- Rainbow: noisy nets' "weights" → "parameters".
- Rainbow: plot-reading paragraph rewritten from the record's 25M and 200M readings.
- Rainbow: "The ranking belongs to..." replaced with Hessel et al.'s "in the context of this specific combination", cited.
- Rainbow: run-count sentences recast with Agarwal et al.'s words.
- Rainbow: Revisiting Rainbow split into two sentences, MinAtar glossed, "never found" → "in none of the nine", and "Their version" → "Their prioritized replay differed from Rainbow's".
- Takeaway: "the Blind Cliffwalk" → "a 14-state Blind Cliffwalk".
- Takeaway: last sentence now says schedules keep part of the bias early.
- `nb stamp` rerun: words 5,327, 23 minutes, 5 sources.

## Decision

approve. The argument stands, and every break was fixable from the record, the
papers and the reruns. Proof after the edits: `nb check` with links checked gives
BLOCK: 0, WARN: 0, PUBLISHABLE.
