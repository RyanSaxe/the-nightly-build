# editor brief: reinforcement-learning/one-step-actor-critic (02)

Inputs:
- everything in `editor/01/review-brief.md`, plus your own `editor/01/editorial-review.md`
- the lesson as you left it: /home/user/the-nightly-build/.nb-work/reinforcement-learning/one-step-actor-critic/library/reinforcement-learning/one-step-actor-critic.html
- the reader check report below

Output: `editor/02/editorial-review.md` in the artifact root

Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/one-step-actor-critic/library/reinforcement-learning/one-step-actor-critic.html --series reinforcement-learning --repo /home/user/the-nightly-build

This is the template's reader check (editorial direction, "Reader check"). Compare the reader's restatement with the writer's main-idea sentence; a mismatch means the page changes. For each place, first ask whether the passage can be cut; add explanation only where the main idea needs it; record the action on every place in the review. Item 2.1 (actor-critic learning early from a zero critic) looks like the most serious: either the page explains the mechanism the runs support (you may rerun the code; do not start new experiments) or it stops implying a contradiction. Tell me in your report whether your response changed the lesson's central explanation or rewrote a whole section, since that decides whether a second check runs. Run `./nb stamp` and the proof until BLOCK 0.

## Reader check report (verbatim)

**1. Main idea**
One-step actor-critic judges each move by its TD error, δt = Rt+1 + γv̂(St+1) − v̂(St), instead of Gt − v̂(St), so the policy can update after every move. Its average update is the policy gradient with qπ replaced by q̂, the critic's estimate of where each move leads. The critic's error in the current cell cancels as a baseline would. Its error in the next cell biases the update only where that error differs between the two moves. In the hallway, a critic that is 50 too high everywhere is therefore wrong only in cell 9, where it reverses the update. In exchange for that bias, the variance is much lower and learning is much faster.

**2. Where I got lost (worst first)**

1. **How actor-critic learns early when a zero critic gives no direction.** The lesson says: "An actor-critic agent that starts from w = 0 has no direction on average until its critic learns something." The next section starts from w = 0, and actor-critic's median is already at −55.0 after 100 moves. The section heading, "Learning from the wall without waiting for the door," suggests a mechanism, but no sentence names one. I would guess that cells the agent has visited go negative, so moves toward unvisited cells, which still read 0, look better. The lesson never says this. As written, the zero-critic result and Fig. 3 seem to contradict each other.

2. **The 11.40 → −3.60 step.** "The critic raises q̂(9, L) − q̂(9, R) by (0.8 − 0.2) × 50 = 30, and the predicted average for right falls from 11.40 to −3.60." A shift of 30 lowers the average by 15. With the formula η(s)π(R|s)π(L|s)[…], that works only if η(9) = 2 and π = 0.5. η(9) is never given; it is only in the collapsed hallway.py output. 11.40 also appears only as a bar height in Fig. 2. A related problem: "The predicted column applies the formula above with the exact η and π." No column is visible on the page, since Fig. 2 is a bar chart, so I could not tell what "predicted" refers to. Also, the "− 0.2" in "(0.8 − 0.2)" assumes I work out that right slips into cell 8 and left slips through the door. Only the 0.8 halves are stated.

3. **The per-state policy gradient theorem.** "Cell s then counts η(s) = Σt γt Pr(St = s) times… The first sum, weighted this way, is ∇J… by the policy gradient theorem." The earlier REINFORCE lesson derived only the episode form, E[Σt Gt ∇ln π]. It mentioned the per-state form only in passing, with ∝ and a normalized distribution. The sentence that would justify the step comes after it is used: "Running the same steps on REINFORCE's estimate gives that sum and nothing else…" I had to reread to see that this second sentence is the proof of the first, not a separate consequence.

4. **The component for right.** "With a table of preferences, ∇ ln π(a | s) touches only cell s's two preferences, and the component for right works out as follows." The factor π(R|s)π(L|s) comes from ∂π/∂θR, and that step is skipped. I could rebuild it from the earlier lesson's ∇ln π = x − Σπx, but the lesson gives no line for it.

5. **Why the Thomas sentence is there.** "Dropping I when γ < 1 is a separate error, which Thomas found in published natural actor-critic algorithms." "Natural actor-critic" is never explained; the baselines lesson called the related method a variant "the course hasn't taught". The hallway uses γ = 1, so I can't say what this sentence does for the lesson.

6. **The n-step and GAE paragraph.** "Sutton and Barto note that they let a method choose how much of this bias to take on. A later lesson's generalized advantage estimation averages them…" "Advantage" is not defined here or in the earlier lessons. The n-step lesson never discussed bias in the actor, so the claim floats.

7. **What "lands 82 from the average" measures.** "One episode's actor-critic estimate typically lands 82 from the average, and REINFORCE's lands 461 from it." Is this a standard deviation, for which cell's component, or pooled over all ten? The figure shows no spread or standard errors. So "within two and a half standard errors" also can't be checked against anything on the page.

**3. Sections I could skip and still explain the main idea**
- The actor_critic.py listing. The boxed update says everything the argument needs.
- The Sutton and Barto quote and the following paragraph on n-step returns and GAE.
- The Thomas sentence about I.
- The Fig. 4 paragraph ("After 4,000 moves…") and the figure itself.
- Arguably the whole "Learning from the wall" section, if the main idea is where the bias comes from rather than the speed-up. It is the only evidence for the speed claim in the subtitle, though, so it earns its place once item 1 is fixed.

**4. Results reported without saying what they mean**
- "their median critic is within 0.5 of the best policy's values (Fig. 4)". Every critic value is higher than the best policy's value, by up to 0.5 at cell 9 (−1.2 vs −1.7). The policy is slightly worse than the best, so its true values should be lower, not higher. The lesson doesn't say whether being 0.5 too high is good, expected, or a sign of something.
- "the held runs' lowest tenth stays behind past 1,000 moves". Fig. 3 shows the held 10th percentile falling to about −160 around 200 moves, well below the uniform start of −110. The lesson never says that some held runs get worse than where they started, or why.
- "every average lands within two and a half standard errors of the gradient, and other seeds scatter the same way". This doesn't say whether 2.5 SE is the expected spread across 10 cells or a loose fit, and no standard errors are shown.
- "82 … 461" (item 7 above). The lesson explains where the gap comes from but not its size. The sentence about step sizes being 256 times smaller is never tied back to it numerically.
- "REINFORCE's median run is at −35.1 after 4,000 moves". It is not said whether this is still improving or has stalled at its step size.
