# Commission: reinforcement-learning/reinforce-and-the-policy-gradient

Series: reinforcement-learning (open, course), template `lesson`, not strict. Bands: 2,500–6,000 words including code and output, 2–5 flex sections. At least 1 source.
Authorized by: `nb duty` for 2026-12-06.
Voice: the pinned series guide (`writing-coach/01/voice-guide.md`); no writing coach was run.

## Topic and place in the course

Stage 4 (deep value methods) is complete: DQN with replay and target networks, double Q-learning, multi-step targets, probe environments, reporting across seeds, and prioritized replay with Rainbow's ablation (`prioritized-replay`). This lesson opens stage 5 (policy gradients) with its first two items taken together for discrete actions: a parameterized policy, the policy gradient theorem, and REINFORCE. Continuous actions (Gaussian policies) get their own later lesson; this one gives them at most a sentence and says a later lesson teaches them. Baselines and actor-critic are the next item: this lesson may show the variance problem that motivates a baseline but does not teach baselines.

The course has never taught a policy that is learned directly. Every agent so far acted greedily or ε-greedily on action values (`action-values-from-samples`, `epsilon-greedy-exploration`, `sarsa-and-q-learning`), and function approximation was taught through semi-gradient TD (`semi-gradient-td`). Monte Carlo returns were taught in `learning-values-from-samples`; importance sampling in `off-policy-importance-sampling`. The lesson can rely on those and must teach everything else about policy gradients: the softmax policy over action preferences, the log-derivative (score function) identity, the theorem, the sample estimate.

## The one idea

The gradient of a policy's expected return can be estimated from the policy's own episodes without a model and without differentiating the environment: ∇J(θ) = E[Σ_t G_t ∇ log π(A_t|S_t, θ)] (with the discount factor as the lesson states it), and REINFORCE ascends that sample estimate. Derive it in full from the log-derivative identity, for episodic tasks, and check the derivation with a run: the average of many REINFORCE gradient estimates matches the exact gradient of J computed another way.

## Case to start from

Sutton and Barto's short corridor with switched actions (Example 13.1, 2nd ed.): three non-terminal states that look identical to the agent (every state gets the same feature vector), reward −1 per step, and in the second state the actions are reversed. Any deterministic policy, and so any greedy or ε-greedy policy on these features, does badly; the best stochastic policy goes right with probability about 0.59. The case shows what a parameterized stochastic policy can represent that a greedy policy on action values cannot, and it is small enough that J(θ) has a closed form for checking the derivation. Build it as a Gymnasium environment (link `termination-and-truncation` or the lesson that introduced the Gymnasium contract). The experiments beyond the gradient check, the causes to test and the page's structure are the writer's; at most two experimental results.

## Neighbouring articles in this edition

A Daily Brief and a Feature; neither touches RL. No overlap.

## Recent patterns to break

The last six lessons headlined as "<finding with a number> on <named environment>" and section headings were mostly clause-length declaratives with a number ("Three more seeds reverse the ranking", "At three seeds the interval holds the true mean in 64% of reports"). Several recent "Why this matters" bands opened by restating the previous lesson's mechanism. Open from this lesson's own problem; build headings differently from each other; the headline need not carry a number.

## Model and effort record

Production policy `required: true` for this series. Researcher, writer, editor: inherit the orchestrator's model (opus), xhigh effort. Writing coach: not run (pinned guide).

## Decisions after research (researcher/01)

- Derive for the undiscounted episodic case (γ = 1), where the estimator's expectation equals the gradient exactly; the book's "∝" constant is the expected episode length. Mention in a sentence where γ^t enters when γ < 1 and point to Nota & Thomas for the common practice of dropping it; no derivation of the discounted case.
- Start the learner from a poor policy, as the book's own code does (p(right) = 0.05, θ from log[19, 1], value −82.1). A run from θ = 0 starts at −12.0, within 0.35 of the optimum, and teaches nothing.
- State the optimum exactly from the closed form J(p) = −2(2−p)/(p(1−p)): p* = 2 − √2 ≈ 0.586, J* = −(6 + 4√2) ≈ −11.66. Say the book gives "about 0.59" and "about −11.6". The derivation of the closed form belongs on the page only if it is short; it is the lesson's check, not its idea.
- Narrow the claim about value methods: deterministic policies never reach the goal, and ε-greedy with a small fixed ε does badly (ε = 0.1 gives −44.2 / −82.1); a large tuned ε can match the optimum. Say that plainly: the point is that a parameterized policy learns the probability, where ε is set from outside.
- −11.66 is the best a policy that can't tell the states apart can reach; the MDP's optimum with state information is −3. Label it that way and do not call it v*.
- Credit: Williams (1992) introduced the REINFORCE class (which already includes a baseline term); the per-step return-to-go update is the form in Sutton & Barto §13.3, so cite the update to the book and the name to Williams. The policy gradient theorem: Sutton et al. (2000) for the start-state form and the name "policy gradient methods"; Marbach & Tsitsiklis obtained the expression first for average reward. One sentence of credit, no more.
- Code: numpy only, no torch. Pins: gymnasium 1.4.0, numpy 2.5.5 (requires-python ≥ 3.12). Gymnasium 1.4.0's `check_env` rejects an observation array reused across calls; return a fresh observation each step. Truncate episodes (the book's code caps at 1,000 steps) and link the lesson that taught truncation.
- Rerun every throwaway number in the record before using it.

## Decisions after the first draft (writer/01)

- Sutton & Barto: cite the MIT Press book page as the source URL with the authors' PDF page locators, as earlier lessons in the course do (https to incompleteideas.net fails, and the proof rejects http source links). Decided by the orchestrator.
- The gravesec chapter_13_figures repository could not be reopened from the writer's environment; file and function locators stand, and the editor reopens it if reachable.
- Williams's acronym: the editor checks the printed form if the paper is reachable; otherwise keep the evidence record's form.
- W-SENTENCE-DENSITY on the TeX derivation is accepted: it is math markup, not a prose sentence.
