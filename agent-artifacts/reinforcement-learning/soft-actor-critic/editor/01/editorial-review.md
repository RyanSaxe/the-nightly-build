# Editorial review: reinforcement-learning/soft-actor-critic (editor/01)

## Correct

Thesis, from the draft alone: with a continuous action SAC cannot compute exp(Q/α)/Z, so it fits a
squashed Gaussian by minimizing D_KL(π ‖ exp(Q/α)/Z), in which log Z is an added constant that the
loss leaves out, and the reparameterized draw carries ∇aQ to the actor. Under it:

1. The worth identity makes the closest squashed Gaussian the one with the highest worth, and the
   sampled loss differs from α·KL by −α log Z. Held. `squashed_gaussian.py` prints a constant 0.060
   in the last column, and −α log Z = 0.5 × 0.1208 = 0.060. log Z = log(√π/2 · erf 4) = −0.1208, and
   the standard deviation of exp(−(a − 2)²) is 1/√2 = 0.71. Both check by hand.
2. log π needs the change of variables, and `--no-correction` shows the loss running off without it.
   Held. The handoff's seeds 1–4 and three starting points (rerun) give the same result.
3. Everything the actor learns about the task comes through ∇aQ (`--detach`). Held, and it holds by
   construction too, since a detached torque leaves only the entropy term in the actor's gradient.
   The rerun swing-up check gives 20/20 episodes held upright for seeds 0–3 and 0/20 for seed 0 with
   `--detach`.
4. On Pendulum-v1 a trained actor trails its critics' KL projection, and the gap closes once the
   critics stop moving. This one broke as written. It holds for the median visited state and not
   beyond. I reran `projection.py` for seeds 0–9 (`editor/01/checks/spread.py`, output beside it).
   After the polish the median excess is 0.011–0.090 in every seed. The mean stays at 0.14–0.43
   nats, and 9–22% of states keep an excess above 0.25 nats. The writer's `diag` check found the
   same thing and recorded it in the handoff, but three places on the page dropped the qualifier:
   the dek, the sentence "So the actor ... reaches its critics' projection once they hold still",
   and the takeaway's last sentence. I put the median back into all three. In the body I added one
   sentence saying that at a minority of states the excess stays large with the critics frozen and
   that we did not find out why. The cut is a real limit of the reporting, so the page states it.
   The moving-target explanation stands for the median: in `gap_over_time` (rerun), 1,000 SAC
   steps with moving critics leave seed 2 at 0.40 and seed 3 at 0.60, and 250 frozen-critic steps
   bring every cut to 0.104 or less. Because of that 0.104, "closed it at every point" became
   "brought it to about 0.1 nats or less".

The writer's own algebra, as the brief asked:

- Critic target against the log-sum-exp backup. Averaged over a′ ∼ π, the target is
  r + γ E_π[Q̄ − α log π] = r + γ(α log Z̄(s′) − α D_KL(π ‖ π̄*)). The soft backup from the same
  target critics is r + γα log Z̄(s′). The shortfall is γα·KL to the target critics' Boltzmann
  policy. Correct. The draft left it unclear which critics the Z and π* belonged to, so I added
  "under the target critics".
- The factor 2. With a = 2 tanh u, da/du = 2(1 − tanh² u), so log π = log N(u) − log 2(1 − tanh² u).
  Correct. The code's `log(2) - u - softplus(-2u)` form equals log sech u, so the code matches the
  equation.
- 10¹². 100⁶ = 10¹², but per state. The sentence read as if it were the total for a minibatch, so I
  added "per state".

Reruns. I extracted the three listings from the page as printed and ran all five commands with
`uv run` in a clean folder. All five outputs match the page byte for byte. One `sac.py` run took
61 s and `projection.py` took 2 min 49 s, so "about 50 seconds" became "about a minute" and "about
2½ minutes" became "under three minutes". Every number in the prose appears in, or rounds from,
these outputs. The two-bumps check for Problem 1 also reproduces.

Citations. Every printed `href` lands on its source (four arXiv abstract pages at the cited
version and the Gymnasium Pendulum page). I read the cited passages in the PDFs and found one
locator error. 1812.05905v2 Eq. 3 is in §4.1 on p. 5, not §4.2. I corrected the in-text locator
and the sources-list locator. What each citation is cited for is unchanged. "Intractable in
general" is S1 §4.1, p. 4, word for word. The v1 likelihood-ratio estimator and its baseline that
cancels log Z are §4.2, Eqs. 10–11, p. 6. Every `data-nb-kind` is primary and correctly so: the two
Haarnoja versions are the authors' own, Fujimoto et al. own clipped double Q, and Farama owns the
Pendulum documentation. The page claims no independent corroboration between the two SAC versions.

Headline and dek. The headline's "Why" is answered in "Fitting the squashed Gaussian without Z":
SAC can't compute Z in general, and log Z drops out of a loss that is constant in it. The headline
does not overclaim, since `sac.py` never evaluates Z.

The two W-SENTENCE-DENSITY warnings are on the TeX source of the α·KL split and the one-draw
gradient. I confirmed this by running the engine's sentence splitter on the page. They are not
prose and they stand.

## Reads well

Cut:
- "The derivation used two separate facts." This came from the briefing. It is decision 3 of the
  commission reworded in the same clause order, and it announces a count. The point underneath it
  belongs to the lesson, so I rewrote the paragraph in the lesson's own terms. Z left the loss
  before the reparameterization entered, so REINFORCE's estimator would also do without it
  (Problem 2), and Haarnoja and colleagues chose the reparameterization for lower variance. The
  old closing clause only repeated the ∇aQ legend, so it went.
- "`sac.py` puts these together." It says nothing. I folded it into the next sentence, which also
  fixes the old wording's suggestion that the first 1,000 random steps went unstored.
- "Five more seeds behaved the same way." It was vague. It became the finding: seeds 5 to 9 also
  ended below 0.1 nats.
- "over 200,001 torques" and "against the grid's 1.058 and 0.494". These are numbers the output
  already prints, and the paragraphs read faster without them.

From the briefing: the Why card's fourth sentence followed the commission's one-idea sentence
nearly word for word ("drawing each action as a function of noise lets the gradient pass through
the critic"). I rewrote it in the lesson's terms: log Z adds the same amount for every policy, and
the reparameterization carries the critics' slope in the torque into the actor's weights. The card
also gave the KL direction in words ("its KL divergence to"). Decision 3 and Contradiction 2 ask
for symbols, so it now reads D_KL(π ‖ exp(Q/α)/Z). Nothing on the page borrows from the voice
guide's quoted passages.

Repeated the recent record: the body opened "Take one state of Pendulum-v1", which is the opener of
`policy-learning-diagnostics` ("Take one CartPole state") and close to that of
`vector-environments-and-autoreset`. It now opens on the environment's torque range and states the
hand-written critic declaratively. The dek keeps its two-clause ", and" shape, which
`gaussian-policies` also used. I left it, because the rewrites I tried read worse. The headings
vary in shape, and the takeaway avoids the number-then-limit close.

Lifted and corrected:
- The Fig. 1 caption carried an interpretation ("A squashed density always falls to zero at the
  bound"). It now sits in the prose as the reason the minimum KL is 0.066 and not zero.
- The legend said the loss was built "from the actor's draws and log-densities alone". The loss
  also needs Q, so the legend now says it needs those and Q, but not Z.
- "Widening u lowers the loss without limit, while tanh keeps every torque inside ±2" now names the
  mechanism: α log π falls without limit, and a bounded Q can't push back.
- "the max did in double Q-learning" became Q-learning's max in the double Q-learning lesson.
- "The target is a fixed policy's soft value" became "backs up", since the target is r + γV.
- The soft-policy-iteration sentence was recast so it parses.
- "It draws u" became "Each member draws u".
- The identity is now named "the worth identity" in section 1, so that the name is already known
  when section 3 uses it.
- The takeaway's "soft worth" became "worth" and its ∂Q/∂a became ∇aQ, to match the body.
- "analysed" became "analyzed".
- Two first-mention links were added: critic to one-step actor-critic and REINFORCE to its lesson.

The draft's register matches the voice guide: short steps, the purpose before each derivation,
and a reason beside each line. Nothing was running flat enough to need a rewrite toward it.

## The experience

I built the page with `nb preview` and captured it with Playwright and Chrome at 390 px in dark
mode and at 1,280 px in light mode. Nothing overflows horizontally at either width, and every
display equation fits at phone width. In Fig. 1, Fig. 2 and both panels of Fig. 3 the labels are
legible in both themes and the arrows reach their boxes. Fig. 3's KL labels match the output of
`projection.py`, and the curves match `figure_data.json`, whose KLs equal the printed ones. Its
description of the actor's density as "much of its weight below 1" holds: 56% of the actor's
weight lies below torque 1. I considered adding a slope chart of the five seeds' median excess.
Fig. 3 and one sentence of ranges already carry that result, so I left the components as they were.

Prose words, counted with the template's exclusions: 2,150 including the headline and dek, so
about 2,100 in the body, cards, captions and problems. My edits added about 85, most of them the
minority-state sentence and the card. It is under the 2,200 trigger.

What the piece gives beyond its sources: it derives SAC's actor loss from the course's worth
identity, checks in a case where Z can be computed that log Z only shifts that loss, shows that the
tanh correction and ∇aQ are both needed, and measures on Pendulum's single torque how far a trained
actor sits from its own critics' KL projection, which neither paper does. The handoff's
original-work sentence says the same, except that its "freezing the critics closes that gap" needs
"at the median state". With that qualifier, both statements survive.

## Edits

- nb-meta dek and dekline: added "at its median state".
- Why card: KL written as D_KL(π ‖ exp(Q/α)/Z); the briefing-shaped fourth sentence rewritten as
  two sentences in the lesson's terms.
- Orientation ¶1: new opener; "critic" linked to one-step-actor-critic.
- Orientation ¶2: "over 200,001 torques" cut; "per state" added to the 10¹² sentence.
- Orientation ¶3: "It draws" became "Each member draws"; "identity" became "worth identity".
- Orientation ¶4: sentence added on why the KL can't reach zero, moved from the Fig. 1 caption.
- Fig. 1 caption: interpretive sentence removed.
- Split-equation legend: "draws and log-densities alone" became "draws, their log-densities and Q,
  but not Z".
- Actor-loss ¶ on Z and the reparameterization: rewritten; REINFORCE linked.
- "analysed" became "analyzed".
- Adam ¶: grid values cut from the sentence.
- No-correction ¶: mechanism sentence recast.
- Critics ¶1: "is" became "backs up"; locator changed to "§4.1, Eq. 3, p. 5; §4.2, Eqs. 5–6, p. 6".
- Critics ¶2: "under the target critics" added; soft-policy-iteration sentence recast.
- Critics ¶3: double Q-learning clause corrected.
- `sac.py` ¶: first two sentences recast; "about 50 seconds" became "about a minute".
- Projection ¶1: purpose of freezing added.
- Details note: "about 2½ minutes" became "under three minutes".
- Results ¶: last sentence replaced with the seeds 5–9 finding.
- Closing ¶: narrowed to the median state; minority-state limit added; "closed it at every point"
  became "about 0.1 nats or less".
- Takeaway: "soft worth" became "worth"; ∂Q/∂a became ∇aQ; last sentence narrowed to the median
  visited state.
- Sources list, s2 locator: "§4.1 (Eqs. 3–4), p. 5; §4.2 (Eqs. 5–9), p. 6".
- Restamped with `nb stamp` (words 5,121, 22 minutes). Proof: BLOCK 0, WARN 2 (the TeX density
  warnings above), PUBLISHABLE, with and without `--check-links`.
- No listing or printed output changed. `writer/01/article_src.html` is now stale; the library copy
  is canonical.

## Decision

approve. The argument holds, and the one overreach, a median result stated as a general one, is
narrowed on the page with its limit stated.
