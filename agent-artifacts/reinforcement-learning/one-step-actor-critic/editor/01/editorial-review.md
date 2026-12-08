# Editorial review: reinforcement-learning/one-step-actor-critic (editor/01)

## Correct

Thesis, from the draft alone: one-step actor-critic multiplies ∇ ln π by the TD error instead of G_t − v̂(S_t), so its actor can update after every move, and on average it follows the gradient computed with the critic's look-ahead values q̂(s, a). Its bias is the critic's next-cell error as that error differs between the two moves. The claims under it:

1. With exact values, δ_t averages to q_π − v_π, and its noise comes from one move. Held. I recomputed cell 7: q_π(7, R) = −1 + 0.8(−38) + 0.2(−68) = −45, nine above v_π(7) = −54, and left gives −9 the same way. The spreads (82 against 461) reproduce from the printed run.
2. The average episode update is ∇J + γ Σ_s η(s) Σ_a ∇π(a | s) ē(s, a), and the critic's error in the current cell drops out as a baseline. Held. The page's three equations match the researcher's derivation in the record's Contradictions section line for line: the same per-state term, the same reason −e(s) vanishes, and η(s) carrying γ^t. The page also states the formula for general γ, while every run uses γ = 1, so I checked γ = 0.9 separately. At a random policy with a critic error that differs by cell, I computed the expected update with I = γ^t from the model and compared it with a finite-difference gradient plus the bias term. They agree to 5 × 10⁻⁹. Under the same check a constant +50 error biases cell 9 alone.
3. The headline: a critic 50 too high in every cell misleads its actor only beside the door. Held, and more generally than the page shows. For a constant error c, cell s's bias is γ η(s) π(R | s) π(L | s) c [P(no exit | s, R) − P(no exit | s, L)]. The bracket is 0 in cells 0 to 8 for every policy and −0.6 in cell 9 for every policy, so the push away from the door does not depend on starting uniform. Measured −3.59 against a predicted −3.60, and −3.55 and −3.63 on seeds 3 and 4, which I had not used before.
4. Updating every move is what gives actor-critic its early lead over REINFORCE, and holding the updates to the end of the episode removes the lead. Held, with two narrowings listed below.

The γ = 1 choice where I is concerned: the paragraph after the box says I is γ^t, that it stays 1 with the hallway's γ = 1, and that dropping it when γ < 1 is a separate error (Thomas). The derivation keeps γ^t through I, and check_bias.py's docstring repeats the choice. Nothing missing.

Reruns. I extracted all four listings from the HTML into a clean folder and ran each with `uv run`. hallway.py, check_bias.py and learn.py match their printed outputs byte for byte, and actor_critic.py runs as a module. Seeds: check_bias.py with seeds 3 and 4 puts every REINFORCE average within 2.31 standard errors of the gradient and every actor-critic average within about 2 standard errors of the prediction, so "other seeds scatter the same way" stands. learn.py's three methods on seeds 300–399 give actor-critic −17.1 at 600 moves, the held version at −110 through 150 moves and level with actor-critic by 400, and REINFORCE at −35.9 after 4,000 moves. Removal tests: the v_π row (no critic error, no bias) and wait=True (no per-move updates, no early lead) are both in the printed outputs and both reproduce. Step sizes: I reran the writer's tuning on seeds 1000–1099 with α^w = 0.5. The mean-J rule picks 2⁻² for actor-critic and 2⁻¹⁰ for REINFORCE. At 2⁻⁷ and 2⁻⁸, REINFORCE's median is better, but its 10th percentile falls as low as −340 and −237. A uniform episode passes the 1,000-move cap with probability 1.7 × 10⁻⁵, which is under two of check_bias.py's 100,000 episodes, so the cap does not move its averages.

Breaks, and what I changed:

- "the held runs' lowest tenth trails until about 2,000 moves" did not repeat. On seeds 300–399 the held 10th percentile is still −21.7 at 2,000 moves, against actor-critic's −16.4. Both seed sets agree that it trails at 1,000, so I narrowed the sentence to "stays behind past 1,000 moves". The runs support that sentence, and the reporting is not thin.
- "larger steps … sank some runs below where they started": at the chosen 2⁻¹⁰, about half the tuning runs also dip below −110 at some checkpoint, and the lowest tenth by under 8 points. What separates the larger steps is how far the runs fall, so the sentence now says "far below".
- "the median actor-critic run moves right with probability 0.99 …": learn.py takes a median per cell across runs, not one run. I reworded the paragraph and Fig. 4's caption as medians over runs.
- Background row 05 said the TD error averages to q_π(s, a). It averages to q_π(s, a) − v_π(s). Fixed.
- The dek said "a gradient that is wrong". The gradient is right, and the method's average update is what moves off it. Fixed in the dek and in nb-meta.
- "The critic makes left look better by (0.8 − 0.2) × 50 = 30" read as though left now beats right by 30. The critic raises q̂(9, L) − q̂(9, R) by 30, from −22.8 to +7.2. Reworded.
- "the TD error points the same way as REINFORCE's judgment on average" is now "has the same average", which is what the arithmetic shows.

Citations. I opened every href as printed. The MIT Press page refuses automated clients with 403. A search index lists that exact URL as the book's MIT Press page (ISBN 9780262039246), so a reader's browser lands on the book. The incompleteideas.net PDF returned 503 twice and then served on retry, which matches the researcher's note. Its page anchors fit the locators, since printed page + 22 in chapter 13 gives PDF pages 353, 354 and 359. Thomas's PMLR page and PDF resolve, and p. 441 says the algorithms "are missing a γ^t term". The Bhatnagar et al. preprint resolves, with Lemmas 3 and 4 and the "error or bias" sentence present. The NeurIPS abstract page resolves. Kinds: Sutton and Barto are primary for the algorithm, the box and the bias sentence. Thomas is primary for his own result. The page claims no independence between them. The quote matches the record's 2020 text word for word. In the headline and dek, "50" is check_bias.py's v_π + 50, "beside the door" is cell 9, and "one-step actor-critic" is the book's name for the box.

## Reads well

What went:

- The 1983 pole-balancer paragraph, three sentences with two sources. It is not slop, but a reader can explain the main idea without it, and the page was past the template's ~2,200 words. I cut it as a whole idea and removed Barto, Sutton and Anderson from Sources. The paper stays as Go deeper row 02, rewritten to stand alone in the commission's terms ("the design now called actor-critic").
- The card's closing sentence, "Generalized advantage estimation, later in the course, mixes δ_t and G_t." The recent record has this mold: both earlier policy-gradient cards close on "<methods>, later in the course, <verb>". I removed it from the card. The commission's GAE pointer now follows the n-step sentence in the bias section, in a different construction.
- "the judgment waits 54 moves", an abstraction acting. REINFORCE waits now.
- "this reduction in variance", a bare "this". It now names the critic's lower variance.

What I lifted. The card stated the method's name before the idea, so I reordered it to the template's order: the TD error takes G_t's place, and then the method is named. The derivation said "The first sum, weighted this way, is ∇J" without saying why. That step is the policy gradient theorem from the REINFORCE lesson, so it is now named and linked, and J is defined there. I split a 44-word Go deeper sentence that the proof flagged. Fig. 3's caption now ends like Figs. 2 and 4.

The draft was not running flat. It says what each step is for before taking it, the derivation opens by saying what it will show, and each paragraph leads with what happens in the case. I found no clauses borrowed from the Olah, Karpathy or Weng passages. The commission's environment requirements reach the page only as the page's own comparison with the switched corridor's agent, which I kept. Against the recent record, the headline does not end on "unbiased", the dek opens with no numeric before and after, no heading uses "What X changes in", "Where X drops out" or a question, the derivation does not open "We'll show that", and the body opens on the hallway, not "We start on".

## The experience

I built the page with `nb preview` and captured it with Playwright at 390 px and 1,100 px, in light and dark, before and after the edits. Nothing overflows and the console shows no errors. I checked each figure against printed output. Fig. 1's values are hallway.py's. Fig. 2's points are check_bias.py's, including −3.59 in cell 9. I decoded Fig. 3's polylines back to learn.py's table at −80.1, −55.0, −110.0, −35.1, −175.2 and −146.6. Fig. 4 is learn.py's final table. Fig. 3 also shows something the prose does not explain: the lowest tenth of actor-critic runs and of held runs first falls below −110. The page makes no claim about why, and the series prompt allows that. A reader check may raise it.

Prose on the final rendered page comes to 2,336 words by the writer's counter, which skips one-letter words, and 2,517 when every token and math-legend gloss is counted. Before my edits the two counts were 2,364 and 2,546. That is still past ~2,200 after one whole idea was cut. I looked for a second whole idea and found none the main idea can spare. The zero critic is the only test of the bias formula with an error that varies by cell, and it tests all ten cells. The series prompt requires Fig. 4, and the template requires the problems.

What the page gives that the sources don't: a derivation, for the discounted episodic case no source states, of which critic errors bias one-step actor-critic, checked cell by cell where everything can be solved exactly. That includes a critic error that leaves every cell unbiased except the one beside the exit, where it reverses the update. The writer's original-work sentence says the same. I reread the headline last. It holds at every policy, not only the uniform one the run uses.

## Edits

- nb-meta dek and header dek: "at the price of a gradient that is wrong wherever" became "at the price of an average update that is off the gradient wherever".
- Why this matters: the idea now comes before the method's name ("The TD error … can take its place … Using it that way is one-step actor-critic, in which …").
- Why this matters: cut "Generalized advantage estimation, later in the course, mixes δ_t and G_t."
- Background row 05: "which the TD error averages to" became "whose difference from v_π(s) is what the TD error averages to".
- Orientation: "so the judgment waits 54 moves on average and carries every slip" became "so REINFORCE waits 54 moves on average to judge the move, and G_t carries every slip".
- Orientation: "points the same way as REINFORCE's judgment on average" became "has the same average as REINFORCE's judgment".
- Actor-critic section: cut the 1983 pole-balancer paragraph and its three citations.
- Sources: removed s3 (Barto, Sutton and Anderson 1983). Re-stamped, sources = 2.
- Go deeper row 02: rewritten to stand alone without the body paragraph.
- Go deeper row 04: the compatibility condition is now spelled out in a second sentence (action values, linear in ∇ ln π, fitted by least squares).
- Bias section: "is ∇J" became "is ∇J, the gradient of J(θ) = v_π(0), by the policy gradient theorem", linked to the REINFORCE lesson.
- Bias section: added "A later lesson's generalized advantage estimation averages them, with weights that shrink as n grows." after the n-step sentence.
- Three critics: "The critic makes left look better by (0.8 − 0.2) × 50 = 30" became "The critic raises q̂(9, L) − q̂(9, R) by (0.8 − 0.2) × 50 = 30".
- Learning: "trails until about 2,000 moves" became "stays behind past 1,000 moves".
- Learning: "sank some runs below where they started" became "sank some runs far below where they started".
- Learning: "Sutton and Barto give this reduction in variance as the reason a critic is often worth its bias" became "Sutton and Barto give the critic's lower variance as the reason it is often worth its bias".
- Learning: "By 4,000 moves the median actor-critic run moves right … and its critic is within 0.5" became "After 4,000 moves, the actor-critic runs' median policy moves right … and their median critic is within 0.5".
- Fig. 3 caption: "at the move counts learn.py prints" became "by moves played", and "Numbers from the output of learn.py." was added.
- Fig. 4 caption: "The median actor-critic run after 4,000 moves" became "Actor-critic after 4,000 moves, as medians over 100 runs".
- No code, printed output or chart data changed. Ran `nb stamp` and the proof.

## Decision

approve. Every claim held or now says only what the runs support, the listings reproduce their printed output exactly, and no publication-blocking change remains before the reader check.
