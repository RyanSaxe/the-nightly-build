# Editorial review: reinforcement-learning/reinforce-and-the-policy-gradient (editor/01)

## Correct

Thesis, from the draft alone: the gradient of a policy's expected return is the
average, over the policy's own episodes, of Σ_t G_t ∇ ln π(A_t | S_t, θ), and
REINFORCE climbs that estimate. The claims under it:

1. On the switched corridor no greedy policy reaches the goal, ε = 0.1 gives
   −44.2 and −82.1, and the best single-probability policy is p* = 2 − √2 ≈ 0.586
   at −(6 + 4√2) ≈ −11.66.
2. For γ = 1 the estimate's expectation equals ∇J exactly, because the dynamics
   leave ∇ ln Pr(τ | θ) and the rewards before step t average to zero against
   step t's score.
3. On the corridor, averages of 200,000 estimates match the exact gradient,
   dropping the 1/π breaks the match, and single estimates are mostly noise. The
   shortest episode's estimate points away from p*.
4. REINFORCE from p = 0.05 learns p ≈ p*.

Derivation, line by line:
- ∇J = Σ_τ ∇Pr G_0 = Σ_τ Pr ∇ln Pr G_0 = E[G_0 ∇ln Pr]. Holds. The caption
  says why the second line is needed.
- Pr(τ | θ) = Π π · p from a fixed S_0, so ∇ ln Pr = Σ_t ∇ ln π. Holds.
- G_0 to G_t: given the history to S_t (which fixes R_1 … R_t and whether step t
  happens), E[∇ ln π(A_t | S_t)] = 0, so every R_k with k ≤ t drops out of step
  t's term. Holds, and it is an equality at γ = 1. The draft went from
  "∇ ln Pr = Σ_t ∇ ln π" straight to "one more step removes terms" without saying
  that each step's score is multiplied by the whole G_0, or how G_0 splits at t.
  A reader had to supply that line. I added it in two short sentences.
- ∝ against =: the book's constant is the expected episode length, which is −J
  here because every step pays −1, so 82.1 at p = 0.05. Checked against the
  closed form.
- Softmax-linear score: ∇ ln π(a) = x(a) − Σ_b π(b) x(b) gives [1 − p, −(1 − p)]
  for right and [−p, p] for left. Holds. Every row sums to zero, so every
  estimate is [g, −g], as the check section says.
- Closed forms: J(p) = −2(2 − p)/(p(1 − p)); dJ/dp = 0 gives p² − 4p + 2 = 0;
  dJ/dθ_R = 2(p² − 4p + 2)/(p(1 − p)) = 75.89, 2.00 and 0 at the three test
  points; ε = 2(√2 − 1) ≈ 0.83; the shortest episode's θ_R component is 6p − 4,
  −3.7 at p = 0.05. All recomputed independently and all match.

Listings: I copied all four listings from the page into a fresh directory and
ran each with `uv run`. Code and output are byte-identical to the page and to
the writer's files. Run times: corridor 0.5 s, reinforce 0.5 s, learn 17 s
("about 15 seconds"), check_gradient 35 s ("under a minute"). Every number in
the prose is in that output or rounds one, or is a closed-form value from the
record. I checked the coordinates of Fig. 2's marked points and curve, and of
every median and percentile vertex in Fig. 3, against the closed form and
`learn.py`'s output. All match to the plotted precision.

Handoff checks rerun:
- `check_gradient.py 1/2/3`: the worst seed is 2.45 s.e. off (seed 1,
  p = 0.05, 74.64). The without-1/π column is 256.12–261.29, 0.95–1.01 and
  −4.83 to −4.90. Wrong-way shares are 35.5–35.6% and 49.0–49.1%. The
  conclusion holds. "Within a few standard errors" stands.
- `learn.py`'s loop on seeds 100–199 and 200–299: median p is 0.471 and 0.459
  at 1,000 episodes and 0.589 and 0.586 at 5,000. Holds.
- Sign by episode length (p = 0.05, seed 5): episodes under 10 steps never
  give a positive θ_R component (maximum −1.75). Episodes of 82–200 steps
  average +111.7, and longer ones +519. Holds.
- The cap: exact P(T > 1000) at p = 0.05 is 6.6e-7. Problem 2: J of the
  unswitched corridor rises on (0.01, 0.999) towards −3. Both hold.

One break, in the prose about the check: "each average lies about one standard
error from the exact value". The seed-0 distances are 0.71, about 0.9 and 0.33
s.e., so I changed it to "within one standard error".

Dek and headline: the dek's "can point REINFORCE away from the best policy" is
what the worked case shows. At p = 0.05 the estimate's θ_R component is −3.7,
which lowers p while p* is higher, and Problem 1 extends that to every p below
2/3. "Average to the exact gradient" is the check's finding. The headline is
the derived claim, and the derivation supports it.

Sources. I opened every href and cited passage.
- Sutton and Barto PDF (http, 200): Example 13.1 and its "less than −44 and
  −82, respectively" and "about 0.59 / about −11.6"; equations 13.2–13.5, 13.8
  and 13.9; "the average length of an episode"; the box's "e.g., to 0"; Figure
  13.1's three step sizes; "may be of high variance and thus produce slow
  learning"; the historical remarks on Marbach and Tsitsiklis. All on the
  printed pages the locators give, with the PDF at printed + 22. The quoted
  ε-greedy values follow the book's order (right, then left), and the draft
  listed them the other way round. I reordered the sentence so the numbers sit
  in the quote's order.
- MIT Press href: Akamai returns 403 to this client. The ISBN is the second
  edition's. This is the house convention used across the course's earlier
  lessons. The proof does not block on it.
- gravesec/chapter_13_figures: GitHub's web 403 is the session proxy's, not
  the repository's. I cloned it read-only. `figure_13_1.py` sets
  `theta = np.log([[19], [1]])` ("5% chance of taking action 'right'") and
  `--max_timesteps` defaults to 1000. The book's code page lists the
  repository as chapter 13's code. The locators stand.
- Sutton et al. 2000, PDF p. 3 (printed 1059): Theorem 1 "in either the
  average-reward or start-state formulations", and the following paragraph's
  "first discussed for the average-reward formulation by Marbach and Tsitsiklis
  (1998) … We extend their results to the start-state formulation". Matches.
- Nota and Thomas v3: Theorem 4.4 (p. 3), "not a gradient, even locally". The
  abstract's "many policy gradient methods omit the outer discount factor"
  supports "a common practice". Matches.
- Williams 1992: the DOI resolves to a Springer JavaScript challenge, so the
  journal PDF could not be reopened here. The author's copy on the UMass course
  page has the definition and the "reinforcement baseline" wording, and prints
  the acronym with the word "times", not "x". The record's "x" was read from the
  journal and I could not check it. The acronym is trivia for this lesson, so I
  cut the clause rather than ask. The credit sentence keeps the "reinforcement
  baseline" quote, which both copies print.

`data-nb-kind`: all five are primary, each for what it is cited for: the book
for its own example, equations and history remarks, the figure code for its own
settings, and each paper for its own theorem. No claim depends on two
independent sources, so nothing is overstated.

RL terms: every term is taught on the page or linked to the lesson that taught
it. I added links where the body used an earlier idea without one: "action
values" (action-values-from-samples), and Gymnasium and the joint Bellman solve
now link by idea instead of by "the termination lesson" and "the first lesson".
Two places used terms the course has not taught. "Average reward" is now glossed
as continuing tasks scored by average reward per step, in the credit sentence
and in Go deeper 03. "Summed eligibilities" in Go deeper 02 is now "summed
gradients of ln π".

## Reads well

Cut:
- The Williams acronym expansion. It does nothing for the main idea, and its
  printed form could not be checked (see Correct).
- "Sutton and Barto's step size", which made 2^−13 sound like the book's only
  choice. It is now the middle of Figure 13.1's three.

Rewritten because the phrasing came from the briefing:
- "That ε is chosen from outside the learning" was the commission's "ε is set
  from outside", reworded. The point is the article's own, so it now reads
  "Someone would have to set that ε by hand."

Rewritten because the sentence was wrong or broken:
- In Why this matters, "A greedy policy on action values is one of them" had
  no plural for "them" to refer to. I merged it into the opening sentence.
- "Only the average over episodes is the gradient" stated the sample average as
  the expectation. It now reads "approaches the gradient".
- The takeaway's last sentence claimed the estimate trains "any policy" with no
  scope. The derivation is for episodic tasks, so it now says so.

Recent record: Why this matters closed on "You will compute it by hand …", the
same opening that ends the probe-environments card ("You will plant six …")
and close to the "you can predict" closers the writer brief flagged. I replaced
it with a sentence about the corridor episode. The headline carries no number,
and the five headings are built differently from each other: a noun phrase, a
"Where" clause, a question the section answers, and a label. Neither breaks the
recent pattern. The dek's "X, yet Y" contrast differs from the recent deks'
forms and is a contrast the page establishes. I kept it.

Lifted: the derivation's G_0-to-G_t step now states each step's term and the
split of G_0 before it removes anything (see Correct). Why this matters went
from 161 to 148 words, inside the template's 100–150. Elsewhere the draft holds
the voice guide's register: it gives a step's purpose before the step ("To
climb, the policy needs a parameter that sets p"), and reminders are one
sentence long. I found no place running flat enough to rewrite.

## The experience

I built the page with `nb preview` and captured it with Playwright at 390 px
and 1280 px in light and dark. The page has no horizontal overflow. Code
listings scroll inside their own blocks on a phone. The console shows no errors.
All three SVGs follow the theme. Fig. 1's arrows reach their cells, and the two
dashed arcs under cells 1 and 2 nest without crossing labels. Fig. 2's four
labels clear the curve. In Fig. 3 the "best p = 0.586" label touches the top of
the shaded band between 3,500 and 5,000 episodes but stays legible in both
themes. All ten equations render without clipping at phone width, including
the two-line split forms. The page needs no new component, because the check's
printed table and the three figures already carry the comparisons.

Prose by the template's rule (bookend paragraphs, captions, legends, problems,
details text; no equations, code, output, SVG text, bands or sources): 2,156
words, plus 29 in headings. That is under the 2,200 line. Stamp: 4,316 words in
all.

The two results teach the idea. The gradient check is the derivation's test,
and its without-1/π column is the removal test for the log-derivative step. The
learning run shows the climb ending at the probability no greedy policy can
hold.

What the page gives beyond its sources: it derives the undiscounted episodic
policy gradient as an exact equality, then checks it against the corridor's
closed-form gradient, with a removal test of the 1/π step and a hand-worked
episode whose estimate points away from p*. The book states the theorem only
up to ∝ and never computes an exact gradient or a single episode's estimate.
This matches the handoff's original-work sentence.

## Edits

- Why this matters: merged the first two sentences ("…a greedy policy on action values always picks the same action, so it either loops forever…").
- Why this matters: replaced the "You will compute it by hand…" closer with "One corridor episode is small enough to work by hand, and it shows why a single estimate can point the wrong way."
- Orientation: linked "action values" to action-values-from-samples#greedy-over-q.
- Orientation: "Solving the equations together, as the first lesson solved its grid's" → linked "Solving the three equations jointly".
- Orientation: reordered the ε-greedy values to −44.2 and −82.1, "mostly right and mostly left", to match the quoted order.
- Orientation: "That ε is chosen from outside the learning" → "Someone would have to set that ε by hand".
- Orientation: "a Gymnasium environment with the reset and step of the termination lesson" → linked "Gymnasium environment".
- Derivation: added "Step t's term is ∇ ln π(A_t | S_t, θ) times the whole return G_0. At step t that return splits in two. R_1 + ⋯ + R_t came before the action A_t, and G_t follows it."
- Derivation: "One more step removes terms that only add noise" → "The rewards that came before the action only add noise".
- Derivation: "Removing those rewards … leaves G_t, the return from step t" → "Dropping those rewards … leaves G_t" (the legend defines G_t).
- Derivation: "Only the average over episodes is the gradient" → "Only the average over many episodes approaches the gradient".
- Derivation: "The flag log=False multiplies…" → "The flag log=False, for the check below, multiplies…".
- Derivation: "obtained it for average reward" → "obtained it for continuing tasks scored by average reward per step".
- Check section: "lies about one standard error from" → "lies within one standard error of".
- REINFORCE section: cut the Williams acronym clause.
- REINFORCE section: "with Sutton and Barto's step size α = 2^−13" → "with α = 2^−13, the middle of the three step sizes in Sutton and Barto's Figure 13.1".
- Takeaway: last sentence → "In any episodic task, the same estimate can train any policy whose log-probabilities you can differentiate, using only its returns."
- Go deeper 02: "summed eligibilities" → "summed gradients of ln π".
- Go deeper 03: "for average reward and a start state alike" → "for a start state and for average reward per step alike".
- Restamped. Proof with links: BLOCK 0, WARN 1. The warning is W-SENTENCE-DENSITY on the TeX source of the aligned ∇J derivation, already accepted in the commission.

## Decision

approve. The derivation, every listing and every number survive a rerun, and the
only fixes needed were edits to the page, made above.
