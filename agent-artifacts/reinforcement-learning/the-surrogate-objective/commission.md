# Commission: reinforcement-learning/the-surrogate-objective

Run: scheduled, nb duty for 2026-12-11. Template: lesson. Tags: none.

## Assignment

Stage 5, next item in curriculum order: the importance-sampled surrogate objective and
limiting policy change by KL divergence. The course has taught REINFORCE, baselines,
one-step actor-critic, GAE and the vector environment contract (stage 5), and importance
sampling for off-policy evaluation (stage 2, off-policy-importance-sampling). It has not
taught PPO, clipping, trust regions or continuous-action policies.

The one idea: a policy-gradient method that takes several gradient steps on one batch of
episodes is optimizing a surrogate built from per-action probability ratios against the
policy that collected the batch. Its gradient equals the policy gradient exactly at the
collecting policy and drifts from the true objective's gradient as the new policy moves
away, so the update needs a limit on how far the policy moves, measured as the KL
divergence from the collecting policy.

Derive the surrogate in full from the policy gradient theorem and the importance-sampling
identity, including where it drops the change in state distribution, and show that its
gradient at the collecting policy matches the policy gradient. Use a run to check the
derivation and to show the surrogate's estimate of improvement diverging from the true
improvement as KL grows.

Case to start from: a small environment where the exact expected return of any policy
can be computed, so the surrogate's prediction can be compared against the truth at every
step. Decided: do not use the hallway with a critic 50 too high, which carried the last
three lessons. A different small tabular task is preferred (a reused or extended earlier
environment is allowed if the writer links the lesson that introduced it). The writer
chooses the environment and the experiments.

Scope boundaries: this lesson stops before PPO. A KL penalty and a KL-constrained step
(early stopping or a line search on KL) belong here. The clipped objective may get one
sentence and a pointer to the coming PPO lesson. Natural gradients, the Fisher matrix,
TRPO and monotonic improvement theory are "Mention only": one sentence and a pointer each,
at most.

Required contribution: a reader can write the surrogate loss, explain why reusing a batch
needs the ratio, and say quantitatively when the surrogate stops predicting the true
improvement on the lesson's environment.

Sources the lesson needs: the paper that introduced the surrogate with a trust region
(Schulman et al. 2015, TRPO), the conservative policy iteration bound it builds on (Kakade
and Langford 2002) if cited, and the PPO paper (Schulman et al. 2017) only for the KL
penalty variant and the pointer.

## Production

Policy: required: true. Researcher, writer, editor: model inherit, effort xhigh.
Writing coach: pinned voice guide, not invoked.
Actual: all roles run as subagents on the orchestrator's model (inherit) at effort xhigh.

## Neighbours in this edition

daily-brief/2026-12-11 (news) and a feature chosen by its researcher, outside reinforcement
learning (see the feature commission). No overlap.

## Decisions recorded during production

- Discounting (researcher query, decided by the orchestrator): the course's policy-gradient
  lesson (reinforce-and-the-policy-gradient) used undiscounted episodic tasks and noted the
  γ^t factor and Nota and Thomas only in passing. This lesson stays at γ = 1 on an episodic
  task, so the surrogate weights states by expected visits per episode and its gradient
  matches the policy gradient exactly at the collecting policy. Say in one sentence that
  TRPO states its bound for γ < 1 and that a discounted version needs the γ^t weight, linking
  back to that lesson. No bound is reproduced numerically on the page unless the writer
  adapts it correctly to the episodic case.
- The KL at which the surrogate stops predicting the true improvement comes from the
  lesson's own run; no source supplies it. TRPO's δ and PPO's d_targ are tuned values and
  are reported as such.
- Link TRPO's arXiv v5 throughout (the record's equation numbers follow it).

## Recent pattern notes (supplied to writer and editor)


From the last five lessons (vector-environments-and-autoreset, generalized-advantage-estimation,
one-step-actor-critic, baselines-for-reinforce, reinforce-and-the-policy-gradient).

Openers and deks
- Deks are one long sentence that pairs a mechanism with a number ("A critic 50 too high in
  every cell ...", "Subtracting the uniform policy's average return, −12, ..."). Three of the
  last five deks hang on the same planted error: a critic 50 too high. Do not plant a constant
  offset again.
- Headlines are a mechanism stated as a claim, often with "only" ("misleads its actor only
  beside the door", "gets only the door's TD error wrong"). Avoid "only" as the hinge.

Recurring phrasing to avoid
- "50 too high", "the door", "the hallway actor", "every cell" as the closing beat.
- "one copy at a time", "exactly" as the payoff word of a dek.

Outline shapes
- Section headings mostly name a cell or a number in the hallway ("Judging one move from cell 7",
  "With γ = 1, an error shared by every cell enters only at the door"). Break that: the
  environment this time should not be the hallway, and headings should not all be cell-anchored.
- Every recent lesson ends with a code section followed by the nb-note problems. A different
  closing order is welcome where the material allows it.
- Bookend cards (why/takeaway) are template furniture: required, not a habit.

## Decisions recorded after the reader check

- Reader check run once (editor/02 answered it). The editor reports no rewrite of the central
  explanation or of a whole section, so no second check runs.
- Length (editor query, decided): keep the KL-penalty paragraph and Problem 2; the commission
  puts the penalty in scope. Prose at about 2,234 words, slightly over the template's prose aim, is
  accepted. The strict band is not set for this series.
- Discounting note split across a sentence and a caption (editor query): accepted; both facts
  and the link remain.
- Working scripts (writer/01) moved out of the artifact root to the run scratchpad at delivery,
  because the artifact contract admits only brief and output files. Every listing the page
  needs is printed in full on the page; the off-page check scripts are described in the handoff.
