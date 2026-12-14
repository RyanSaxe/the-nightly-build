# Editorial review: reinforcement-learning/policy-learning-diagnostics (editor/01)

## Correct

Thesis, from the draft alone: each of the three numbers PPO libraries log has
limits fixed by its definition, so a reading that sits on a value only a bug
can put it at names the variable to check, even when the return curve and most
other readings go wrong together.

Claims under it, and how each held:

1. k3 averages to KL(π_old ‖ π_new) and is non-negative per sample, so a working
   PPO logs zero only when every sampled ratio is 1. Held. E[r] = 1 under
   π_old, ln x ≤ x − 1 with equality only at 1, and λ = 1 is the only
   multiplier that keeps every sample non-negative (the derivative at r = 1 must
   vanish). Table 1 and the closed-form numbers recompute: H(0.6, 0.4) = 0.6730,
   KL = 0.02041, k1 = −0.1823 / 0.2231, k3 = 0.01768 / 0.02314,
   P(Binom(64, ½) ≥ 36) = 0.191, P(n_L ≤ 30) = 0.354. Fig. 1's curves and dots
   match −ln r, 1 − r and k3 at the plotted coordinates.
2. SB3 2.9.2 logs the mean k3 over the last epoch's minibatches, each taken
   before that minibatch's step, and CleanRL logs one 128-sample minibatch's
   k3. Held. I could not open the github.com blob pages (this session's proxy
   refuses them), so I checked the same files from git: tag v2.9.2 at 0cdcd20
   (ppo.py L198, L205, L248–252, L262–265, L284, L287, L290; utils.py L49–65;
   buffers.py L438) and CleanRL at fe8d8a0 (L255–257, L284, L295–297,
   L303–305). Every cited line says what the page says.
3. Explained variance can't exceed Var(E[R̂ | S]) / Var[R̂], which falls to 0
   once every state has the same value. The writer's unsourced derivation is
   right, but it stopped one step short of the bound that the card and the
   takeaway assert. It showed the explained variance of the critic that
   predicts each state's mean and called that critic "the best" without saying
   why no other critic scores higher. Applying the law of total variance to
   R̂ − V(S) gives Var[R̂ − V(S)] = E[Var(R̂ | S)] + Var(E[R̂ | S] − V(S)), so
   the bound holds for any critic, and for whatever targets the critic's own
   values produce. I added that sentence. The CartPole floor (every value
   1/(1 − γ) = 100 under truncation bootstrapping) is right, and the healthy
   run's 12.6 → 0.07 and 0.87 → 0.05 match the output.
4. The ratio bug logs k3 = 0.0000 at every update while entropy falls and the
   exact KL is about 5 nats. The critic bug holds explained variance near zero
   while the targets vary. Andy Jones's opposing view is quoted and partly
   borne out. One break: the page said explained variance under the critic bug
   "rounds to 0.00 at every update". The printed output shows 0.02, 0.01, 0.02,
   0.01, 0.01, 0.01 at updates 2 to 7. I changed it to "never exceeds 0.02",
   changed "at zero" to "near zero" in the takeaway, and fixed Fig. 3 panel D's
   aria-label to match. The sentence "The states differ in value, and the
   critic explains none of the difference" inferred something no run measured,
   so I replaced it with the comparison the output does support: the healthy
   critic reached 0.87 at the same target spread. That narrowing follows the
   record. It does not hide thin reporting.

Other fixes to accuracy:

- "SB3's version comes close" was true only of eight-seed means. My throwaway
  check (`scratch/editor01/kl_spread.py`, healthy runs, seeds 0–15) puts
  logged/exact at a median of 1.00 with a 10–90% range of 0.75–1.45. In 29% of
  updates the two differ by more than a quarter (27% on the unused seeds
  8–15). The seed-mean gap is 0.0015 on seeds 0–7 and 0.0013 on seeds 8–15.
  The page now says the estimate tracks the exact KL on average and that the
  gap within one run is often much wider. It gives no numbers there, as the
  series rule requires for checks kept off the page.
- "where the same start reads −0.693" for SB3's entropy_loss implied SB3 would
  log −0.693 at the first update. SB3 averages over the update's minibatches
  (the researcher's run logged −0.686). It now says a uniform policy reads
  −0.693.
- "The course's healthy runs log 0.003 to 0.010" described seed means and now
  says so.
- "It stores ln π_old of the action taken" contradicted Fig. 2 and the course's
  ppo.py, which stores both pushes. It now says the update uses only the
  action taken.
- "The logged KL is k3" in the takeaway now names SB3 and CleanRL, since other
  libraries log k1 or k2.

Reruns and checks. I extracted diagnose.py from the article and ppo.py,
vector_gae.py and hallway.py from their lessons, ran all three commands as
printed, and got byte-identical output. They took 2 min 43 s in total on four
cores. Every number in the prose, captions and aria-labels matches the printed
rows. All twelve Fig. 3 polylines match the outputs to within 0.11 px.

Quotes: I checked Schulman's quote against the live http page. The k1
paragraph is 4 and the k3 paragraphs are 8–9 when a display equation's trailing
fragment is counted with its paragraph. The Jones and 37-details quotes are
verbatim, and the PPO paper's Figure 2 caption on p. 4 reads "about 0.02".

Links: arxiv abs and pdf, the ICLR blog, andyljones.com and the Amini abs all
return 200. web.archive.org reset the connection from this session, as it did
for the writer. archive.org's availability API reports the 20261121142537
capture with status 200. Decision 7 stands, and CI's link check decides.

All eight `data-nb-kind="primary"` labels hold. Each source owns the claim it
is cited for: Huang and colleagues own their approx_kl observation, and Jones
owns his view. No independence between sources is claimed.

## Reads well

What went:

- "You'll be able to read a PPO log, find a reading…, and name the variable"
  repeats the recent record. The same stock phrase closes the cards of
  baselines-for-reinforce, one-step-actor-critic and ppo-implementation-details.
  "a reading no working update could produce" also overclaimed for explained
  variance, because a healthy run scores near zero once CartPole is solved. I
  replaced it with the lesson's own contrast: a zero KL beside a falling
  entropy against an explained variance near zero on a solved task.
- "Each of these training diagnostics estimates a quantity whose correct value
  follows from its definition" came from the briefing. It is the commission's
  "estimates a specific quantity whose healthy value can be worked out" with
  the clause order kept. The point is the article's own, so I rewrote it as
  "the definition of each one limits what it can read".
- "Two things about the update can be computed exactly: …" announced a count
  ahead of the case. It is now one plain sentence.
- "The larger difference is where each number comes from." was a line built to
  be quoted. It is now "The two numbers also take π_old from different places."
- "Entropy and the KL check the actor's update, and explained variance checks
  the critic" restated the previous section's opening. I cut it.
- "EV* falls below 1 when the targets vary within a state" repeated the
  paragraph above it. I cut that clause.
- The critic bug's KL ranges (0.004–0.007 against 0.006–0.009) went in favour
  of a plain comparison. Panel C carries the numbers, and the template asks
  for few numbers.

Lifted:

- The dek's "makes a copy of the course's PPO log an approximate KL…" read
  "PPO log" as a noun phrase. It is now "drives a copy of the course's PPO to
  log a KL…".
- The section 5 heading claimed each bug pushed "a different diagnostic",
  which the section itself qualifies with Jones. The heading now states the
  section's conclusion: each bug pins one diagnostic on a value its definition
  singles out.
- "Targets vary within a state" now gives the reason: the pushes after a state
  are random.
- SB3 is spelled out at its first use.
- Hopper is named as a robot task.
- "the authors of the 37 implementation details" became "Huang and colleagues".
- "it and measure's differ" became a sentence with both subjects named.
- I split three sentences that the density check flagged after my edits.

The register was already close to the voice guide: purpose before each step,
short sentences, and the derivation set up Weng's way. I found no passage
copied from the voice guide's quoted exemplars. The opener starts from a
hand-computed state, not a run's number. The headline drops the comma-and
shape. No heading uses "removal test", and the takeaway does not restate the
headline.

## The experience

I built the page with nb preview and captured it with Playwright (chromium
1243) at 390 px and 1280 px in light and dark. Horizontal overflow and console
errors are zero in all four views. Fig. 1, Fig. 2, the four panels of Fig. 3
and Table 1 are legible in both themes.

Optional, not required:

- Table 1's header uppercases k1 and k3 to K1 and K3.
- Fig. 1's "1 − r, the tangent" label sits a little left of the dashed line.

The element captures of Fig. 3 show the sticky site header over panel A. That
comes from the capture method, not from the page.

Prose on the rendered page, counted with code, output, equations, math legend
terms, SVG text, reading bands and sources removed, is 2,168 words in the body.
With the headline and dek it is about 2,215, inside "about 2,200". The
writer's counter gives 2,289 with the header, because it keeps legend terms.
The proof stamps 4,386 words and a 19-minute read.

What the piece gives beyond its sources: it turns three logged numbers into
checks with limits derived from their definitions, including an
explained-variance ceiling that no source states. It then shows on the
course's own PPO which reading each of two planted bugs pins, while the other
readings drift the way Jones predicts. That matches the original-work sentence
in draft-handoff.md. The headline, the piece's largest claim, holds for both
bugs the page tests, and the body states Jones's limit on it.

## Edits

- Dek (visible and nb-meta) rewritten to remove the "PPO log" garden path.
- Why this matters: the briefing-derived idea sentence and the stock "You'll be able to" close are rewritten, entropy is given as a ceiling instead of a start, and the explained-variance overclaim is fixed.
- Orientation: the counted-signpost sentence is replaced.
- Orientation: "keeps less / stores ln π_old of the action taken" is corrected to "uses only the action taken", and the sentence is split.
- Orientation: Schulman's objection now attributed as the reason for k1's variance.
- logged-kl P1: "The quantity behind the logged KL" is rewritten, and SB3 is defined at first use.
- logged-kl P2: "comes close" is narrowed to "tracks on average", and a no-number sentence on the per-run gap is added (editor rerun check).
- logged-kl P3: the opening line is rewritten.
- logged-kl P4: Hopper is glossed, the 37-details attribution is rewritten as Huang and colleagues, and "healthy runs log" is scoped to seed averages.
- logged-kl P5: SB3 entropy_loss sentence corrected to a uniform policy reading −0.693.
- explained-variance P3: the reason targets differ within a state is added.
- explained-variance P4: the general bound (another critic adds Var(E[R̂ | S] − V(S))) is added.
- explained-variance: the EV* caption now states it is the highest score any critic can reach.
- explained-variance P5: the redundant clause is cut and the missing comma added.
- Section 5 heading rewritten to the section's conclusion.
- Section 5 P1: the repeated opening sentence is cut, and the two bug sites are named.
- Section 5 ratio-bug paragraph: "The two readings contradict each other" became "The logged KL contradicts both".
- Section 5 critic-bug paragraph: "rounds to 0.00 at every update" corrected to "never exceeds 0.02", and the unsupported inference is replaced by the healthy critic's 0.87 at the same spread.
- Section 5 closing paragraph: KL ranges are replaced by a comparison, "at the score" became "within 0.02 of", and the sentence is split.
- Fig. 3 panel D aria-label: the critic bug is given as 0.00–0.02, and "as its policy becomes deterministic" became "while its entropy falls to near 0".
- Problem 1: "probe" now links probe-environments-for-dqn#ladder.
- Takeaway: rewritten to state the limits, name SB3 and CleanRL for k3, and end on the two pinned readings, with "near zero" for explained variance.
- Restamped with nb stamp. Final proof: BLOCK 0, WARN 0, PUBLISHABLE, with link checks.

## Decision

approve. Every correctness break was fixable from the printed output and the
cited code, I made those fixes directly, and nothing in the argument needs a
redraft. The template's reader check comes next.
