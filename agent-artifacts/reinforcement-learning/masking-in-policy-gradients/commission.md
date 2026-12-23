# Commission: reinforcement-learning/masking-in-policy-gradients

Run date: 2026-12-23. Source: scheduled `nb duty`, open series, one article.

## Topic and place in the course

Stage 6, item "Masking in policy gradients and why the gradient stays valid". Stage 6 has covered
bandits and UCB, count bonuses, random network distillation, and recurrent policies. The published
lesson `action-masking-in-maskable-ppo` (2026-11-18) taught masking from the environment-design side
and promised this lesson in its own words: "A later lesson on masking in policy gradients shows why
a gradient taken through the masked distribution is still a policy gradient." Deliver that promise.
`action-masking-in-q-learning` covered the value-method side. Do not reteach either.

## The one idea (direction, not wording)

A masked softmax defines a new, legitimate policy whose parameters are the same logits. The score
function of that masked policy is what a masked implementation differentiates, so the policy
gradient theorem applies to it unchanged: illegal logits receive exactly zero gradient and the
estimate is unbiased for the masked policy's return. The writer settles the final 30-word sentence.

## Case to start from

Start from a small case where the derivation can be checked exactly: a single state (or a
one-step decision) with a few actions, one of them illegal, where the masked policy's gradient can
be written out by hand and compared with an automatic-differentiation result. Then carry it to an
environment whose legal set varies by state. Reusing the four-disk Tower of Hanoi from
`action-masking-in-maskable-ppo` is allowed and would let the lesson compare with that lesson's
numbers; a new small environment is equally allowed if it shows the idea more plainly. Link the
lesson that introduced whichever environment is used.

## Boundaries and required contribution

- Derive the masked score function in full and check it with a run.
- The lesson must show what goes wrong when the gradient is not taken through the masked
  distribution. Candidate failure cases for the writer to choose among (at most two experimental
  results): sampling from the masked policy but computing log-probabilities from the unmasked
  logits; or PPO's ratio computed with a mask at update time that differs from the one used at
  rollout (mask not stored in the buffer). Each causal claim needs its removal test on the page.
- Huang and Ontañón (2020), "A Closer Look at Invalid Action Masking in Policy Gradient
  Algorithms", is the paper that introduced the analysis; the researcher locates the exact section
  and page of its gradient argument and its experiments.
- Code: Python files with inline script metadata, runnable with `uv run`, laptop CPU, minutes.
  Print every file a listing needs. Inline SVG charts for the lesson's own runs.
- End with an `nb-note` of two or three problems with answers in `details`.
- Mention-only items stay mention-only.

## Neighbours in this edition

The Daily Brief (2026-12-23) and one Feature run tonight. Neither covers RL; the brief's technology
items are directed away from RL training results so the edition does not double up.

## Production

Series production policy is `required: true`: researcher, writer and editor at the orchestrator's
model and effort `xhigh`. Pinned voice guide, so no writing coach invocation. Record actual model
and effort below as roles run.

| Role | Model | Effort |
| --- | --- | --- |
| researcher/01 | inherit (orchestrator's model) | xhigh |

## Decisions recorded during production

- "Exactly zero gradient on illegal logits": true of masking applied to the raw logits before the
  softmax (torch.where / -inf fill); in sb3-contrib 2.9.2, which masks after normalization, it
  holds only to float32 rounding. The lesson states the distinction precisely and does not repeat
  the earlier lesson's unqualified sentence. A correction to the published
  `action-masking-in-maskable-ppo` lesson is outside this run (one article per series); it is
  reported to the owner, not made here.
- Citation: Huang and Ontañón, FLAIRS-35 (2022), with its page numbers, noted as the published
  version of the 2020 arXiv preprint (2006.14171; v3 matches FLAIRS).
- The derivation of what the naive estimator (sample masked, differentiate unmasked log-prob)
  estimates is the lesson's own work; the record's identity (naive score − masked score = π′ − π,
  nonzero mean under π′) is a lead the writer must derive and check, not cite.
- Failure cases: the paper's own return results do not favour masking over naive, so the page
  must not claim they do. The lesson's runs show the failure. Per the record, REINFORCE with raw
  returns exposes the naive bias; mask-not-stored only matters when the mask is not a function of
  the observation. Choose at most two results.
- Environment choice remains the writer's; Tower of Hanoi reuse is allowed.

| writer/01 | inherit | xhigh |
| editor/01 | inherit | xhigh |

## Delivery note

The role check scripts (researcher/01/checks, writer/01/checks and code, editor/01/checks) were
moved out of the artifact tree at delivery, because the artifact record holds only each role's
two Markdown files. Every listing the lesson runs is printed on the page; the throwaway checks
named in draft-handoff.md and editorial-review.md are not part of the published record.
