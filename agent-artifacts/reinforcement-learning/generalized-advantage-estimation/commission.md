# Commission: reinforcement-learning/generalized-advantage-estimation

Date: 2026-12-09. Authorized by `nb duty` (open section, no commission queue). Template: `lesson`. No tags.

## Assignment

- **Stage and topic.** Stage 5, "Generalized advantage estimation through the λ-return". The course has taught REINFORCE (`reinforce-and-the-policy-gradient`), baselines (`baselines-for-reinforce`), one-step actor-critic (`one-step-actor-critic`), n-step returns (`n-step-returns`), TD(0) and the sum-of-TD-errors identity (`learning-values-from-samples`), semi-gradient TD (`semi-gradient-td`), and termination versus truncation (`termination-and-truncation`). It has not taught the λ-return, eligibility traces, Gaussian policies, vector environments, or PPO.
- **The one idea.** The λ-return is a geometric average of the n-step returns, and the advantage estimate built from it, GAE(γ, λ), is the (γλ)-discounted sum of TD errors. λ chooses how much the actor's judgment of a move rests on the critic and how much on sampled rewards: at λ = 0 it is one-step actor-critic's δt, at λ = 1 it is REINFORCE's Gt − v̂(St). The weight (γλ)^k falls on the TD error δ_{t+k}; the critic's value k ≥ 1 steps ahead enters with weight γ^k λ^(k−1)(1−λ) (GAE paper eqs 14 and 16, per the evidence record). Raising λ admits more of the episode's noise, and it does not shrink every critic's bias: the lesson shows where it does and where it does not.
- **Decision recorded (orchestrator, after researcher/01).** The first version of this commission said a critic error k steps ahead enters with weight (γλ)^k and that larger λ shrinks the bias of any wrong critic. The researcher showed both are wrong: for the critic 50 too high in every cell, the bias that sat only in cell 9 at λ = 0 spreads to every cell at intermediate λ (summed bias 15.0 at λ = 0, 72.0 at λ = 0.95) and vanishes only at λ = 1, where the error becomes a fixed baseline. Critics whose errors differ between cells lose bias steadily as λ rises. The lesson teaches that contrast: bias as a function of λ for both kinds of critic (one result, computable exactly), and the variance cost of raising λ (the second result). The writer verifies the researcher's numbers by running them.
- **Case to start from.** The ten-cell slippery hallway from `one-step-actor-critic`, where a critic 50 too high in every cell reversed only cell 9's average update. That lesson's result is the λ = 0 end of this lesson's dial, and that lesson's check_bias.py also measured REINFORCE with a baseline, the λ = 1 end, so the hallway lets this lesson place both earlier results on one axis. Reuse `hallway.py` by import with a link to the lesson that printed it. The writer may extend the environment or pick a different one if the idea needs something the hallway lacks, and records why.
- **Derive in full.** Derive that the λ-weighted sum of n-step advantage estimates telescopes into Σ (γλ)^k δ_{t+k}, and derive the backward recursion A_t = δ_t + γλ A_{t+1} that implementations use, including what happens at termination and at truncation. Check the derivation with a run.
- **Experiments.** The writer chooses them, at most two results. They should show both what λ does to the bias from a wrong critic and what it does to variance, in numbers that a reader can check against the output.
- **Mention only** (a sentence and a pointer at most): backward-view eligibility traces, TD(λ) for the critic, and the λ used by PPO's reference implementations. PPO itself is a later lesson; name it only as where GAE is used next.

## Boundaries

- Rely only on the lessons listed above for RL. Define λ-return, GAE, and any symbol on first use.
- Do not teach Gaussian/continuous policies, vector environments, autoreset, or the surrogate objective. Those are later lessons.
- Any library behavior described (e.g. how a reference implementation computes GAE or bootstraps at truncation) must be checked against the current source at a pinned version and cited by file and line or function.

## Required contribution

The reader leaves able to compute GAE by hand for a short trajectory, to say for a given critic error where and by how much it biases the actor's average update at a given λ, and to implement the backward recursion correctly at both episode ends.

## Production

Per `nb production-policy --series reinforcement-learning` (required: true): researcher, writer, editor at model `inherit`, effort `xhigh`. Voice guide pinned; no writing coach invoked. Runtime: subagents run on the orchestrator's model via the Agent tool with effort xhigh; no deviation.

## Recent patterns to break (from the last three lessons)

- Headlines have all been one declarative sentence naming a number on the environment ("A critic that overrates every cell by 50 misleads its actor only beside the door"). Deks repeat the shape "X lets Y ..., at the price of ..." or "Subtracting ... cuts ... from A to B". Find a different construction for both.
- Section headings in the last lessons: "Judging one move from cell 7 before the episode ends", "Replaying the gradient check with four baselines", "Three critics judged on the same 100,000 episodes". Avoid a "Replaying/Three critics judged" style comparison heading again.
- Recurring phrase: "the runs here don't explain the gap" / "learn.py's runs don't show why". Do not use a variant as a section or paragraph closer.
- The last lesson ended its takeaway with a head-to-head figure ("reached −17.1 in 600 moves, while REINFORCE ... was at −35.1"). End on the lesson's own conclusion about λ instead.
- Bookend cards ("Why this matters", "The takeaway", "Background", "Go deeper") are template furniture; keep them.

## Neighbouring articles this run

Daily brief 2026-12-09 and one feature on the SWEDDIE soil-drying warming-experiments paper. No overlap expected with an RL lesson.

## Decision recorded (orchestrator, after writer/01)

The writer asked whether to cut more to reach the template's prose target. The required contribution includes implementing the backward recursion correctly at both episode ends, so the truncation point stays on the page: restore it as a short paragraph (about 70 words) on how the recursion bootstraps at truncation and stops at termination, with the CleanRL/SB3 difference in one sentence citing the evidence record's locators. The editor makes any further cuts to the prose target and chooses what goes; Fig. 2 is not protected.

## Decision recorded (orchestrator, after editor/01)

The editor-approved prose length of 2,339 words is accepted: the series is not strict, the counted band (2,500–6,000 including code) holds, and the remaining material is required by the commission. The narrowed wording on CleanRL's time-limit choice stands.
