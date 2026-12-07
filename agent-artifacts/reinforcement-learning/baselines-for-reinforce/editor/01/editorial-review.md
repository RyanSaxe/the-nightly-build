# Editorial review: reinforcement-learning/baselines-for-reinforce (editor/01)

## Correct

Thesis, from the draft alone: subtracting from every return G_t a number b_t that is fixed
before A_t is drawn leaves REINFORCE's expected estimate equal to the gradient, and changes only
how single estimates spread around it. Four claims carry it.

1. **Cell 0 at p = 0.5 shows the mechanism by hand.** With v = (−12, −10, −6), the action values
   are −11 and −13, step 0's θ_R term averages +0.5 for b = 0, −12 and −24, and b = −12 closes the
   gap between the two actions' terms. I re-solved the three Bellman equations and recomputed every
   product and the cancellation −p(1 − p)b + (1 − p)pb. All hold. Problem 1 (cell 2, b = −6, +2.5,
   and +5.5/−0.5 at b = −12) also holds.
2. **The derivation.** E[b_t ∇ln π(A_t | S_t) | H_t] = 0 is correct, and so is the remark that
   episodes of random length are covered. Two labels were off. The figcaption numbered the
   equalities so that "the last" was the one using Σπ = 1, which is the third of four, and the next
   paragraph called the identity "the last two equalities" when it is the last three. Both now
   count the same way. The first equation's caption said Sutton and Barto write b(S_t) in equation
   13.10. The PDF (printed p. 329) writes b(s) there and b(S_t) only in 13.11, so the caption now
   says b(s).
3. **The replay of the gradient check.** I extracted `baseline.py`, `check_baseline.py` and
   `learn_baseline.py` from the page, put them beside `corridor.py`, `reinforce.py` and
   `check_gradient.py` taken from the previous lesson's HTML, and ran each with `uv run`. Both
   printed outputs match the page byte for byte, and `baseline.py` runs silently. The b = 0 rows
   equal the previous lesson's table. Every constant row's mean is within about one standard error
   in this seed. I recomputed the quadratic through the three constant rows: its lowest point is
   −12.33 at p = 0.5 and −91.4 at p = 0.05. That supports "near J(p)" and "below J(p) at p = 0.05",
   and it matches the writer's throwaway grid (−12.37, −91.3). The G_0 rows average −0.02 and
   0.26, as the derivation predicts.
4. **The learned w at one step size.** The medians stay within 0.01 at every printed count. The
   10–90 band is 34, 29, 28, 43 and 34% narrower at episodes 1,000 to 5,000, so "about a third"
   holds. I reran the writer's seeds 100–199 check (`throwaway/explore_long.py 100`) and got the
   saved output exactly: 32–38% narrower from episode 1,000 on. I checked every coordinate in the
   three SVG figures against the printed output, and they match.

Breaks, each fixed by an edit:

- "Williams introduced the baseline with this condition in 1992." Sutton and Barto's
  bibliographical remark (printed p. 338) says the baseline was introduced in Williams's 1987 and
  1992 work, and Williams himself credits reinforcement comparison to Sutton (1984). The citation
  supports the condition (§4, p. 234) and Lemma 1, not the introduction. The sentence now reads
  "Williams stated this condition for his reinforcement baseline in 1992". It moves to the end of
  the paragraph, so "So b_t may depend on…" follows from the derivation rather than from the
  attribution. In the Go deeper band, "the original proof" became "his proof" for the same reason.
  This narrows the sentence to what the record supports. Nothing thin is being hidden.
- "as in Sutton and Barto's code for their Figure 13.2." The file is Eric Graves's (source 4's own
  note, and Sutton and Barto p. 338 credit him for the chapter's corridor results). It now reads
  "Eric Graves's code for Sutton and Barto's Figure 13.2". I fetched the raw file:
  `self.w = np.zeros((1, 1))` and `--betas` default `[2**-6, 0.]` confirm w = 0 and α_w = 2^-6.
- The Chung et al. Go deeper row cited §3.1 for "baselines with equal variance". §3.1 is a
  two-arm bandit with b = −1 and has no equal-variance comparison. The equal-variance result is
  §2.1 and Fig. 1 (arXiv v3 p. 3), which I read. The row now points there and names natural policy
  gradient.
- Problem 2's answer called the other N − 1 returns "a baseline fixed before this episode's
  actions". Episodes played later are not fixed before. What matters is that this episode's
  actions can't affect them, and the answer now says that.

Other claims checked against the sources: Sutton and Barto eq. 13.10, the line under it ("any
function, even a random variable, as long as it does not vary with a"), "for MDPs the baseline
should vary with state", the boxed algorithm updating w and θ inside the step loop, Figure 13.2's
legends (2^-9 with 2^-6, against 2^-13) and its caption, and p. 331's v̂(s, w) = w are all in the PDF
copy, at the printed pages the locators give. Williams p. 234 (the condition), pp. 249–250 (Fact 2,
Lemma 1) and p. 245 (§8.3, the Bernoulli unit that converges to the inferior output with b = 0
and positive rewards) say what the page says. Greensmith, Bartlett and Baxter Theorem 13
(pp. 1489–1490) weight J_β by (∇μ/μ)², and the page's "for a related estimator" keeps the
commission's scope. Chung et al. p. 3 has b* ± ε with equal variance under natural policy
gradient, with ε = −1/2 sometimes reaching a suboptimal arm and ε = +1/2 always reaching the
optimal one.

The sentence on the pseudocode now says what follows: from the second step on, their w has
absorbed returns that include rewards after A_t, so their baseline depends on the action it
scores. This states the commission's point in one sentence and does not reopen the matter.

Hrefs, opened as printed. Springer's PDF URL starts a PDF download in Chromium (curl gets a
JavaScript challenge). doi.org resolves to the Springer article. JMLR and arXiv return the PDFs,
and both abstract pages load. The GitHub file page loads. The incompleteideas.net PDF returned 503
to curl and WebFetch, but Chromium started the download, so the cited-passage links land. The
MIT Press page in the sources list (s1's href) returned 403 "Access Denied" from an Akamai edge to
curl, Chromium and WebFetch. Every Sutton and Barto citation in the library uses the same
address. I left it and put it to the orchestrator below. All internal anchors (#orientation,
#rules-drop-out, #average-vs-exact, #reinforce-run, #value, #computing, #gradient-monte-carlo)
exist on the linked lessons and hold what the sentences say.

Source kinds: all five are marked primary. Sutton and Barto own eq. 13.10, the box and Figure 13.2.
Williams, Greensmith et al. and Chung et al. prove their own results, and Graves's file is the
code itself. Each is used only for what it owns. The one place the book was secondary, Williams's
priority, is no longer claimed.

## Reads well

Cut: "On a corridor whose returns are all negative, b = 0 is a poorly placed constant." It said
nothing the sentence before it (b = 0 sits 12 above J(0.5)) and the sentence after it (the lowest
point is near J(p)) had not already shown. It graded the constant rather than measuring it.

Rewritten where the point was the article's own:
- "so G_0 − b is positive after the better action and negative after the worse one" now gives the
  averages the paragraph has just computed, +1 and −1. The original was false for a real G_0, and
  the next sentence turns on that.
- Problem 1's "which is why Sutton and Barto write…" assigned them a motive. They give their own
  reason (high- and low-valued states need different baselines), and the answer now says they
  make the same point.

Nothing in the body came from the briefing files. The main-idea wording ("changes how single
estimates spread") is the orchestrator's restated idea, and the page has earned it with the runs,
so it stays. No passage the voice guide quotes is echoed. The register matches the guide: the
writer says what each step is for ("To see what the action alone contributes…", "We'll show that
cell 0's cancellation holds in every state"), and the derivation sets up its result before it
starts, as the Weng note asks. No paragraph ran flat enough to lift.

Against the recent record:
- **Dek.** The draft dek opened on the procedure, not on the environment, so it did not repeat
  the "In Sutton and Barto's switched corridor, …, yet …" frame. It did end on that same noun
  phrase, and "−12" belonged to an unnamed policy. It now reads "Subtracting the uniform policy's
  average return, −12, from every step's return on the switched corridor cuts the standard
  deviation of one episode's gradient estimate from 27.1 to 16.7." That is 28 words, with the
  finding last and no echo of the prior dek's opening phrase.
- **Title.** I kept "Any baseline fixed before the action leaves REINFORCE's estimate unbiased".
  It is one claim with no trailing qualifier, and the derivation proves it. It is the page's
  largest claim, and it holds.
- **Headings.** The first heading, "Cell 0's first step, scored against three baselines", and the
  third, "Replaying the gradient check with four baselines", ended the same way. The first is now
  "What b changes in cell 0's first step". The four headings are now a noun clause, a claim, a
  gerund phrase and a claim, and read in order they give the argument.
- **Takeaway.** It ends on the run's numbers and names no next topic, so it does not close like
  the previous lesson.

The edges read clean, and the article's last sentence carries its own nouns and numbers.
W-SENTENCE-DENSITY stands. I removed the aligned TeX block from a scratch copy, and the warning
disappeared, so the 46-word "sentence" is the three-line derivation and not prose.

## The experience

I built the page with `nb preview` and captured it with Playwright at 390 and 1,280 px in both
themes. The page has no horizontal scroll, and the math renders. Figs. 1 and 2 read correctly in
both themes, with no overlaps. The only console error is the file:// catalog fetch.

What the page gained: Fig. 3 plotted the result, a band about a third narrower, as two
overlapping translucent bands on a 0–0.7 axis, where a gap of 0.02–0.03 was hard to see. I added
a lower panel to the same figure. It plots each band's width (90th minus 10th percentile) at the
printed counts, computed from `learn_baseline.py`'s output by an off-page script
(`editor/01/bandwidth.py`, run as `python3 bandwidth.py <saved output>`). The panel shows the narrowing from episode 1,000 on, and also
the near-tie at episode 200, which the prose's "from episode 1,000 on" already allows for. Its
labels carry no derived numbers. The caption and the prose now point to it, and the upper
panel's aria-label says "dotted", to match the line and the caption.

Prose length, counted on the rendered page under the lesson identity's rules (cards, headings,
captions, legends, details notes and problems in; equations, code, output, drawings, bands and
sources out): 2,046 words, plus 10 in the title and 28 in the dek. This is near the 2,000 target
and under 2,200, so nothing needs to be cut. The writer's estimate of about 2,190 used a looser
token count. `nb stamp` records 3,846 words with code, inside the commission's 2,500–6,000.

The piece does not drag. Its weight sits in the replay section and the learning section, which
are the two results.

What it gives beyond its sources: it puts the derivation's three predictions (the mean is unchanged
for any constant, the spread bottoms out near the average return, and an action-dependent
baseline erases the mean) on the same 200,000 episodes the course already scored. It also runs
Sutton and Barto's learned baseline at one step size, which separates the baseline from the
16-fold step change bundled into their Figure 13.2. At one step size the baseline narrowed the
runs and did not speed the median. This matches the handoff's original-work sentence.

## Edits

- Dek (nb-meta and dekline): now names the uniform policy, moves "on the switched corridor"
  before the verb and drops "Sutton and Barto's", and ends on 27.1 to 16.7.
- Heading "Cell 0's first step, scored against three baselines" → "What b changes in cell 0's
  first step".
- Orientation: "G_0 − b is positive after the better action and negative after the worse one" →
  "averages +1 after the better action and −1 after the worse one".
- Orientation: the baseline citation's locator → "§13.4, equations 13.10 and 13.11".
- First equation caption: "b(S_t)" → "b(s)" for equation 13.10.
- Derivation caption: "the last holds because the probabilities sum to 1" → "the third holds…".
- "The last two equalities are the identity" → "The equalities after the first are the
  identity".
- Williams sentence rewritten ("stated this condition for his reinforcement baseline in 1992")
  and moved after "So b_t may depend on…" and "It may not depend on…".
- Replay section: moved "(Fig. 2)" to the standard-deviation clause, which is what Fig. 2 plots.
- Replay section: deleted "On a corridor whose returns are all negative, b = 0 is a poorly placed
  constant."
- Learned-w section: split the pseudocode sentence, adding that from the second step on their
  baseline depends on the action it scores.
- Learned-w section: "Sutton and Barto's code for their Figure 13.2" → "Eric Graves's code for
  Sutton and Barto's Figure 13.2".
- Fig. 3: added a lower SVG panel with the 10–90 band width per method, from the printed
  output. Caption gains "The lower panel plots each band's width." Upper aria-label "dashed" →
  "dotted".
- Learned-w prose: "(Fig. 3, lower panel)" after "about a third narrower".
- Problem 1 answer: "which is why Sutton and Barto write" → "Sutton and Barto make the same point
  when they write".
- Problem 2 answer: "form a baseline fixed before this episode's actions" → "come from other
  episodes, which this episode's actions can't affect, so they act as a baseline".
- Go deeper, Williams: "the original proof" → "his proof".
- Go deeper, Chung et al.: "§2.1 and §3.1, where baselines with equal variance send a policy to
  different places" → "§2.1 and Fig. 1, where two baselines with equal variance send natural
  policy gradient to different policies".
- Ran `nb stamp` (words 3,846, 17 minutes, 5 sources), then the proof: BLOCK 0, WARN 1
  (W-SENTENCE-DENSITY on the aligned TeX, which stands).

## Decision

approve. Every break was a label, an attribution or a pointer that could be fixed in place, and
the argument and both results hold against the sources and the reruns.
