# Commission: reinforcement-learning/one-step-actor-critic

Authorized by: `nb duty` for 2026-12-08 (open section, no commission queued).
Template: lesson. Word band 2500–6000 (not strict). min_sources 1. Voice guide pinned by the series (`writing-coach/01/voice-guide.md`, written by `nb start-article`), so no writing-coach runs.

## Where the course stands

Stage 5 has begun: `reinforce-and-the-policy-gradient` (6 Dec) derived REINFORCE on Sutton and Barto's switched corridor, and `baselines-for-reinforce` (7 Dec) showed that any baseline fixed before the action leaves the estimate unbiased, learned a Monte Carlo baseline w, and closed its first problem on the point that a constant baseline can match only one cell's value, so the baseline should vary with the state. Stage 2 taught TD(0) prediction, n-step returns and semi-gradient TD; stage 4 taught DQN.

Decision recorded: stage 4's "What Rainbow's ablation found about its parts" has not had a lesson (the prioritized-replay lesson touched it in one section). The course has already moved into stage 5 and is mid-sequence on policy gradients, so tonight continues stage 5. The Rainbow ablation remains owed before stage 6 begins.

## The topic and the one idea

Topic: "Baselines and actor-critic", the actor-critic half.

One idea: one-step actor-critic replaces REINFORCE's return Gₜ − v̂(Sₜ) with the one-step TD error δₜ = Rₜ₊₁ + γ v̂(Sₜ₊₁) − v̂(Sₜ), learned by a state-value critic. That lets the actor update at every step without waiting for the episode to end, and it makes the policy-gradient estimate biased by exactly the critic's error, where a baseline alone never did. The derivation should show where the bias comes from: δₜ's conditional expectation given (Sₜ, Aₜ) is q_π(Sₜ, Aₜ) − v_π(Sₜ) only when v̂ = v_π, and the gap is γ E[v̂(Sₜ₊₁) − v_π(Sₜ₊₁)] − (v̂(Sₜ) − v_π(Sₜ)), of which only the next-state term survives the average over actions.

Generalized advantage estimation and the λ-return are a later lesson; mention only that n-step and λ versions sit between this and REINFORCE, with a link to `n-step-returns`.

## The case to start from

Build a new small episodic environment, not the switched corridor. Requirements: state values that differ across states so a state-dependent critic is plainly needed; tabular softmax preferences per state (so the policy is not aliased, unlike the corridor); small enough that v_π and the exact gradient can be computed by solving the Bellman equations, so the critic's error and the actor's bias can be measured exactly; episodes long enough that waiting for the end of the episode costs something. Link the baselines lesson and the REINFORCE lesson where their pieces are reused. The writer chooses the environment's details and the experiments, within the series prompt's limit of two experimental results plus their removal tests.

## Sources

Sutton and Barto, 2nd ed., §13.5 (one-step actor-critic, the boxed algorithm) is the core. Barto, Sutton and Anderson (1983) for the origin of the actor-critic architecture is optional and should be cited only for what the page takes from it. Nothing beyond what the page uses.

## Neighbouring articles this run

- daily-brief/2026-12-08 (news digest; no overlap)
- feature (topic pending; will not be an RL lesson topic)

## Recent patterns to break

- Headlines of the last two lessons both follow "<subject> <verb> <estimate/gradient>" with "unbiased" or "exact gradient" as the payoff ("Any baseline fixed before the action leaves REINFORCE's estimate unbiased"). Do not land on "unbiased"/"biased" as the final word of the headline.
- Deks lead with a numeric before/after ("cuts the standard deviation ... from 27.1 to 16.7"). Choose a different dek construction.
- Section headings in the last two lessons used "What b changes in cell 0's first step", "Where the corridor's rules drop out", "Does the average match the exact gradient?". Avoid "What X changes in", "Where X drops out", and a question heading.
- "We'll show that" opened the derivation section in the baselines lesson; open the derivation differently.
- Both lessons start "We start on the switched corridor with...". Start elsewhere.

## Roles

| Role | Model | Effort | Note |
| --- | --- | --- | --- |
| writing-coach | — | — | pinned voice guide, not run |
| researcher | inherit (orchestrator model) | xhigh | required |
| writer | inherit | xhigh | required |
| editor | inherit | xhigh | required |

## Decision after research (orchestrator, researcher/01)

The researcher's corrections are adopted and supersede the commission's wording above:
- The bias is the critic's next-state error as it varies with the action: at state s, γ Σₐ ∇π(a|s) Σ_{s'} p(s'|s,a)[v̂(s') − v_π(s')]. v̂ = v_π is sufficient, not necessary. The page derives this itself; no source states it for the discounted episodic case.
- The derivation and code keep I = γᵗ as in the boxed algorithm (or use γ = 1 and say so). Dropping γᵗ is a separate bias (Thomas 2014) and gets at most a sentence.
- Quote Sutton and Barto from the 2020 printing only. Its p. 331 says the bias is not due to bootstrapping as such.
- Barto, Sutton and Anderson 1983: describe it as the design the field now calls actor-critic, with its adaptive critic computing the TD error; do not say it coined "actor-critic".
- Compatible function approximation (Sutton et al. 2000) may get one sentence saying what it requires; the course does not schedule it, so no forward link.

## Decision at delivery (orchestrator)

The reader check ran once after editor/01; editor/02 answered it without changing the central explanation or rewriting a section, so no second check runs. W-LENGTH-HIGH (6,062 stamped words against the non-strict 2,500–6,000 band) is accepted: the added text answers the reader check, and the remaining material carries the main idea or is required by the series.
