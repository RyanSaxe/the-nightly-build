# Editorial review: reinforcement-learning/one-step-actor-critic (editor/02)

This review answers the first reader check. It starts from the page as editor/01 left it.

## Correct

**Restatement against the main idea.** The writer's sentence: one-step actor-critic weights ∇ ln π by the TD error, so its actor updates every move, and its gradient is off only by how the critic's next-cell error differs between actions. The reader's restatement says the same thing. Update every move, average update with q̂ in place of q_π, current-cell error cancels as a baseline, next-cell error matters only where it differs between moves, and the +50 critic is wrong only in cell 9, where it reverses the update. The reader adds that the bias buys lower variance and faster learning, which the page shows and Sutton and Barto state. There is no mismatch, so the page's central explanation did not need to change.

**New text checked against the record and the printed output.**
- The hallway form of the actor's comparison: q̂(s, R) − q̂(s, L) = 0.6 [v̂(s + 1) − v̂(s − 1)] in cells 1 to 8, 0.6 [v̂(1) − v̂(0)] in cell 0, and −0.6 v̂(8) in cell 9, with γ = 1. I derived each row from the hallway's rules: −1 per move, slip 0.2 to the other move's target, the wall, and 0 past the door. Against v_π, cell 7 gives 0.6 × (−38 + 68) = 18, which matches q_π(7, R) − q_π(7, L) = 9 − (−9) from the orientation section. Cell 9 gives 22.8, and 2 × 0.25 × 22.8 = 11.40 is the printed gradient. With v̂(8) = 12 it gives −7.2, and the predicted component is −3.60, which is also printed.
- η(9) = 2 is hallway.py's printed visits row. π(R | 9)π(L | 9) = 0.25 at the uniform policy.
- The first-move arithmetic. The agent starts in cell 0 and w starts at 0, so the first TD error is −1 whatever happens. The box's critic step with α^w = 0.5 sets w(0) = −0.5 and leaves every other cell at 0, and the cell-0 row then gives 0.3 > 0. This follows from actor_critic.py's own lines, so no new experiment stands behind it.
- The spread definition, "the square root of the ten components' summed variances", is check_bias.py's docstring and code. 461 / 82 = 5.6.
- "All twenty averages land within two and a half standard errors" holds: the largest gap in the printed v_π block is 2.43, for REINFORCE in cell 5. On seeds 3 and 4, which I ran in editor/01, the gaps change size and sign cell by cell.
- "Still rising": REINFORCE's median goes from −48.2 at 2,000 moves to −35.1 at 4,000 in the printed output.
- The critic above the best policy's values: learn.py prints the median critic above v_* in every cell from 1 to 9, by up to 0.5. I looked at the same 100 runs' final critics off the page. The mean critic is also above each run's true v_π beside the door, at −1.40 against −1.68 in cell 9, and 79% of runs overestimate there. Nothing in the lesson's runs isolates a cause, so the page says so and stops.

Listings are unchanged. I re-extracted all four from the final HTML, and they and their printed outputs are byte-identical to the versions I ran and matched in editor/01.

Thomas (2014) is gone from Sources. Sutton and Barto is now the only source, which meets min_sources 1.

## Reads well

Each place the reader got lost, with the action taken:

1. **Learning early from a zero critic.** The page seemed to contradict itself: check_bias.py's zero critic gives the actor no direction, yet actor-critic gains from the first checkpoint. Cutting would not fix this, because the main idea needs it. The sentence "An actor-critic agent that starts from w = 0 has no direction on average until its critic learns something" came out of the zero-critic paragraph. The learning section now has a paragraph that says why. check_bias.py held the critic fixed, but learn.py's critic updates before the actor on every move. After one move w(0) = −0.5 and every other cell is still 0, so cell 0's difference is 0.3 and the actor's average update already favors right. That mechanism comes from the algorithm's construction and the page's own formula, and it makes no claim about later dynamics that the runs don't measure. The reader guessed "moves toward unvisited cells look better" as a general rule. I didn't write that, because a TD step does not always lower a cell's value.
2. **The 11.40 → −3.60 step, the "predicted column", and the "(0.8 − 0.2)".** Added explanation. The bias section now gives the hallway's difference as one equation, with a caption stating cell 9's door and slip probabilities. The cell-9 paragraph now names η(9) = 2 and π(R)π(L) = 0.25 and works both numbers through −0.6 v̂(8). The "predicted column" sentence now says the printed output gives a standard error and the formula's prediction for each cell. That is where the predictions live, since Fig. 2 doesn't plot them.
3. **The per-state policy gradient step.** Reordered so the reason comes before the conclusion. Given (s, a), REINFORCE's G_t − v̂(S_t) averages to q_π(s, a) − v̂(s), so the same steps give the first sum alone. That estimate averages to ∇J (linked to the REINFORCE lesson), so the first sum is ∇J. The bare appeal to "the policy gradient theorem" is gone, because that lesson derived only the episode form.
4. **The π(R | s)π(L | s) factor.** Added one sentence. The gradient and bias terms add up per cell to η(s) Σ_a ∇π(a | s) q̂(s, a). Then the softmax derivative of π(R | s) with respect to the right preference is π(R | s)π(L | s), and π(L | s)'s is the negative.
5. **The Thomas sentence.** Cut. The hallway uses γ = 1, "natural actor-critic" is untaught, and the commission allowed this point at most a sentence, not at least one. The sentence before it still says that I is γ^t and stays 1 here. I removed Thomas from Sources.
6. **The n-step and GAE paragraph.** Cut my own editor/01 sentence about generalized advantage estimation, since "advantage" is untaught. Kept the n-step mention the commission requires, and anchored it in the page's own results. With n = 1 the return gives δ_t and its bias. When the n moves reach the door, the critic enters only at S_t, as in REINFORCE, and the bias is gone. Sutton and Barto's note about choosing the amount of bias follows from that. The Go deeper row for Bhatnagar et al. used "advantage" too. It now says the TD error averages to q − v.
7. **"Lands 82 from the average".** Added the definition in one clause, the square root of the ten components' summed variances, and stated the ratio, more than five times as far. The standard errors are named as part of the printed output.

Sections the reader could skip, with the decision on each:
- **The actor_critic.py listing.** Kept. learn.py imports it, and the series prompt requires every imported file printed in full.
- **The quote and the n-step paragraph.** Quote kept. It is the 2020 printing's statement that the bias doesn't come from bootstrapping, which the commission's post-research decisions name, and it is two lines. n-step mention kept as the commission requires, rewritten as above.
- **The Thomas sentence.** Cut, as item 5.
- **The Fig. 4 paragraph and figure.** Kept. The series prompt asks every lesson to show what the agent learned, not only whether it improved.
- **The learning section.** Kept. The reader agrees it is the only evidence for the speed claim.

Results reported without saying what they mean:
- **Critic above the best values.** The old "within 0.5 of the best policy's values" went. The page now says the median critic sits above the best policy's values by up to 0.5, which no policy's true values can do, and that the runs don't explain the gap.
- **The held runs' lowest tenth.** It is not only the held version. Actor-critic's own lowest tenth starts at −146.6 after 50 moves, below the start. One sentence now says that in both versions the lowest tenth first falls below −110 (Fig. 3) and that learn.py's runs don't show why. The editor/01 phrase about it trailing past 1,000 moves went with it. Explaining the dip would need a new experiment, which this brief rules out.
- **"Within two and a half standard errors".** Now says these are sampling-noise gaps that change size and direction on other seeds.
- **82 against 461 and the 256-fold step size.** The spread is now defined and its ratio given. I did not tie the ratio to 256 by number, because the spread ratio does not set the step-size ratio by itself. The step-size sentence stays as the tuning result it is.
- **REINFORCE at −35.1.** Now "and still rising".

Slop and recent-record checks on the new sentences. None opens on "Note", "Consider" or a fluff phrase. No new heading or dek. The one new equation carries its own caption. One 40-word sentence the proof flagged in the new learning paragraph is now two sentences.

## The experience

I rebuilt the page with `nb preview` and captured it with Playwright at 390 px and 1,100 px, in light and dark. Nothing overflows and the console shows no errors. The first version of the new equation used a `cases` layout, and at phone width its condition column was clipped off the right edge, so a reader couldn't tell which row was which cell. I rebuilt it as aligned rows with the condition first ("s = 0:", "s = 1, …, 8:", "s = 9:"). It now fits at 390 px in both themes. No chart changed, and no chart data changed.

The hallway equation now carries most of the page. It is what the actor follows in this environment, and the +50 critic's cell-9 result, the zero critic, the first move from w = 0 and Problem 1's answer all read off it. Problem 1's answer now uses it too: cell 8's value appears only in the differences for cells 7 and 9, and its own difference doesn't use v̂(8). The answer's numbers are unchanged.

Length. Prose by the writer's counter is now 2,546 words, up from editor/01's 2,336, and the stamped page count is 6,062. That adds a W-LENGTH-HIGH warning against the commission's 2,500–6,000 band, which the commission marks "not strict". I cut the Thomas sentence and my GAE sentence this round, and tightened the new paragraphs, Fig. 1's caption, two Go deeper rows and the learning setup. Every addition answers a place the reader got lost on the main idea. Taking out another whole idea would cost a result the main idea rests on: the zero critic, the problems, or the critic-and-policy figure.

## Edits

- Actor-critic section: cut "Dropping I when γ < 1 is a separate error, which Thomas found in published natural actor-critic algorithms." and its citation.
- Sources: removed s2, Thomas 2014. Re-stamped, sources = 1.
- Bias section, the ∇J paragraph: "The first sum … is ∇J … by the policy gradient theorem. Running the same steps on REINFORCE's estimate …" became "REINFORCE's estimate shows what the first sum is. Given S_t = s and A_t = a, its G_t − v̂(S_t) averages to q_π(s, a) − v̂(s), so the same steps turn it into the first sum and nothing else. That estimate averages to ∇J, the gradient of J(θ) = v_π(0), so the first sum is ∇J."
- Bias section, before the component equation: replaced "With a table of preferences, ∇ ln π(a | s) touches only cell s's two preferences, and the component for right works out as follows." with the per-cell sum η(s) Σ_a ∇π(a | s) q̂(s, a), q̂ = q_π + γē, and the softmax derivative sentence.
- Bias section: after "The actor compares the two moves by the critic's values of where each leads," added the hallway reduction sentence, a new nb-math block for q̂(s, R) − q̂(s, L) by cell, and "The actor moves right wherever this difference is positive, however wrong the values in it are."
- Bias section, n-step paragraph: cut "A later lesson's generalized advantage estimation averages them …". Added "With n = 1 the return gives δ_t and its bias. When the n moves reach the door, the critic enters only at S_t, as in REINFORCE, and the bias is gone." "they let a method choose" became "n-step returns let a method choose".
- Three critics, setup: "The predicted column applies the formula above with the exact η and π." became "Its printed output also gives each average's standard error and, for each cell, the prediction from the component formula with the exact η and π."
- Three critics, spread paragraph: now says "all twenty averages", that gaps of that size are sampling noise changing size and direction on other seeds, and how the spread is measured (square root of summed variances, about 82 against about 461, more than five times as far).
- Three critics, cell-9 paragraph: rewritten through the hallway difference, with η(9) = 2, π(R | 9)π(L | 9) = 0.25, +22.8 → 11.40 and −7.2 → −3.60.
- Three critics, zero-critic paragraph: "δ_t is then the same for both moves" became "Every difference in the hallway's equation is then 0". Cut "An actor-critic agent that starts from w = 0 has no direction on average until its critic learns something."
- Learning, setup: merged the two opening sentences into one (same content).
- Learning: "REINFORCE's median run is at −35.1 after 4,000 moves" became "… after 4,000 moves and still rising".
- Learning: added the paragraph on learning from a zero critic: held fixed in check_bias.py, updated first in learn.py, w(0) = −0.5 after one move, cell 0's difference 0.3.
- Learning, waiting paragraph: "By 400 moves the two medians agree, though the held runs' lowest tenth stays behind past 1,000 moves." became "By 400 moves the two medians agree. In both versions the lowest tenth of runs first falls below the uniform policy's −110 (Fig. 3), and learn.py's runs don't show why."
- Learning, Fig. 4 paragraph: "and their median critic is within 0.5 of the best policy's values" became a separate sentence saying the critic sits above the best values by up to 0.5, which no policy's true values can do, and the runs don't explain the gap.
- Fig. 1 caption: the two sentences restating the cell-7 move became "and the two outcomes of a move right from cell 7 with their TD errors".
- Problem 1 answer: reworked through the hallway difference, with the same numbers (27.0 → 18.0, 11.40 → 14.4).
- Go deeper row 02 (Barto, Sutton and Anderson): shortened to the design and §VIII.
- Go deeper row 03 (Bhatnagar et al.): "the TD error as an advantage estimate" became "Lemma 3 shows that the TD error averages to q − v when the values are exact, and Lemma 4 gives the bias term".
- No code, printed output or chart changed. Ran `nb stamp` and the proof.

## Decision

approve. The reader's restatement matches the main idea, every place the reader got lost is now cut or explained from the page's own construction and printed output, and the proof has no blocks.
