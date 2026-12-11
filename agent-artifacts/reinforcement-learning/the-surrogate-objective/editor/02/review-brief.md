# editor brief: reinforcement-learning/the-surrogate-objective (02)

Inputs: as in editor/01/review-brief.md (same files), plus:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/the-surrogate-objective/agent-artifacts/reinforcement-learning/the-surrogate-objective/editor/01/editorial-review.md: your first review
- The reader check report below, copied verbatim
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/the-surrogate-objective/agent-artifacts/reinforcement-learning/the-surrogate-objective/editor/02/editorial-review.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/the-surrogate-objective/library/reinforcement-learning/the-surrogate-objective.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive for
background. Where something you need is missing, ask me.

This is the reader-check round the series direction requires (section "Reader check" of
editorial-direction.md). Compare the reader's restatement with the main-idea sentence. For each
place, first ask whether the passage can be cut; add explanation only where the main idea needs
it. Record the action on each place in the review. Place 1 (the baseline in collect) looks like
a real correctness gap in the stated reasoning: verify it against the code and the math, and fix
the statement. Keep the lesson near its length: cuts the reader marked skippable are available.
After edits, rerun any printed listing you touch exactly as printed, `nb stamp`, and the proof
until BLOCK: 0. Say in the review whether your changes rewrote the central explanation or a
whole section (that decides whether a second reader check runs).

## Reader check report (verbatim)

The reader opened only the page text, six page images, the five linked earlier lessons and the
reader background, and ran nothing.

# 1. Main idea in my own words
To get several gradient steps out of one batch of episodes, you optimize a stand-in for the return. That stand-in is the surrogate L. It is J(θold) plus, for each state, the old policy's visit count times the new policy's average old-advantage in that state. A batch can estimate it by weighting each logged action's advantage by πθ/πold for that action alone. At θold, L equals J in both value and gradient. But L ignores the fact that a new policy visits states at different rates, so its error is Σs (change in visits) × (gain per visit). That error is second order in how far the policy moves. If you keep climbing L you eventually leave the region where it tracks J: on the corridor the surrogate keeps predicting gains after p has passed the optimum. So you cap the steps with a limit on the average KL from πold. On the corridor, δ = 0.01 stops near the best achievable gain.

# 2. Where I got lost (worst first)
1. The baseline in `collect` doesn't add up as written. "a shared b shifts the surrogate equally at every θ. Setting b to the batch's average Gt makes that shift 0, so the surrogate's value is the predicted gain." The term that b adds is −b × (steps per episode), because each ratio averages 1. That is zero only when b = 0, so the shift from b alone can't be what becomes 0. What actually vanishes is the combined offset Σs dold(s)(vold(s) − b). That happens because the average of Gt over steps is the visit-weighted average of vold. Neither that offset nor that fact is stated. The paragraph before this one calls Ât "the batch's estimate of Aold(St, At)", but Gt − b with one b for every cell isn't an estimate of Aold per cell. I couldn't tell whether the surrogate is still correct per step or only correct in total.
2. Slope 8 vs. gradient 2.00/2.06. The text says "L(p′) = J(0.5) + 8(p′ − 0.5) … slope … = 8". Then it says "At p = 0.5 the batch's gradient is 2.06, against the exact 2.00. The batch's surrogate is a straight line in p whose slope that gradient sets". After that, "the surrogate's gradient is 1.82" at step 18, although L is a straight line. It's never said that 2.00 is the gradient with respect to θR, and that it equals 8 × p(1 − p). That also explains why the gradient of a straight-line L changes along the climb. The conversion first appears in Problem 2 ("75.89, divided by 0.05 × 0.95"). It's needed here.
3. "its share of 1.2 million steps" (`collect` paragraph). The batch size (100,000 episodes) is only given in the next paragraph, after the code. The 12 steps per episode, which comes from J(0.5) = −12, is left for the reader to work out.
4. "TRPO's theory gives a penalty of this kind, on the largest KL over states, for discounted tasks with γ < 1, where the surrogate needs the factor γt that the policy-gradient lesson set aside." I can't say why this sentence is here. Is it saying TRPO's bound doesn't cover this γ = 1 corridor? "the surrogate needs the factor γt" is never explained. The earlier lesson only mentions γt for the gradient.
5. "The middle line is the policy gradient theorem in its per-state form". The earlier lesson only mentions the per-state theorem in one sentence (with ∝ and the on-policy distribution). It never writes Σs d(s) Σa ∇π(a|s) q(s, a). The Background blurb promises "the per-state policy gradient theorem", but I can't check this line against anything I've been taught.
6. "Without rt, the steps climb the sum of Ât ln πθ(At | St), whose value is not an estimate of the gain. PPO's authors report…" Nothing says why anyone would climb that objective. (It's the usual autodiff loss for REINFORCE, but no lesson presents it as an objective.) So I can't tell what this sentence is warning against.
7. "LCPI of proximal policy optimization" (caption of the batch-form equation). "LCPI" is undefined. Its link to conservative policy iteration only shows up later, in Go deeper.
8. "one_batch.py prints the small case". It's not said which small case. I assume it's Fig. 1's p′ = 0.8 numbers. The visit counts 7.5, 6.25 and 1.25 are also given without derivation.
9. "as the steps move p, the two gradients separate". The sentence doesn't say which two gradients (the surrogate's and J's). The phrase "the exact surrogate" is also new here (exact dold and Aold) and isn't defined.

# 3. What I could skip and still explain the main idea
- The penalty paragraph ("A penalty is the other way…"), and with it Problem 2.
- "Each step on the batch follows L's gradient…", from "Converting the states too…" to the PPO quote.
- The Ilyas et al. sentence about sampling noise.
- "Other starts from p = 0.05 to 0.9…"
- The equation-number cross-references to TRPO (eq. 1, 2, 3, 4, 14) in the captions.

# 4. Results reported without saying what they mean
- "Other starts from p = 0.05 to 0.9 … at a KL of 0.01 the true gain already falls short of the exact surrogate's prediction by a fifth or more." It doesn't say what this implies for δ = 0.01 at those starts: is δ still about right, or too loose? This sits awkwardly with the later claim that δ = 0.01 "kept nearly all the available gain". No output is shown for it either.
- Fig. 2 panel B (step 40, KL 0.23; step 60, KL 0.38; true gain near −8). These are plotted but never discussed in the text.
- "TRPO … used δ = 0.01 … in all its experiments". It isn't said whether the corridor's good result at 0.01 is a coincidence or a reason 0.01 generalizes.
- "PPO … found this did worse than clipping rt". There's no indication of how much worse, or on what.
- "Fig. 1's gap … −5.4, cell by cell". It's computed, but nothing ties it back to say that the cell-1 visit shift accounts for most of the gap.
