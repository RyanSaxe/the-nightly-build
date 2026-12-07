# Commission: reinforcement-learning/baselines-for-reinforce

Authorized by `nb duty` for 2026-12-07 (open section, no commission queued). Template `lesson`, not strict, 2,500-6,000 words including code and output, 2-5 flex sections, at least 1 source. Production policy is required: researcher, writer and editor on the orchestrator's model at xhigh effort. The pinned series voice guide is in `writing-coach/01/voice-guide.md`; no writing coach runs.

## Where the course stands

Stage 4 (deep value methods) is complete through `reporting-results-across-seeds` and `prioritized-replay`. Stage 5 began on 6 December with `reinforce-and-the-policy-gradient`: softmax policy over preferences, the start-state policy gradient derived on Sutton and Barto's switched short corridor, REINFORCE with no baseline, a check that the average of 200,000 single-episode estimates matches the exact gradient, and the finding that at p = 0.5 one episode's estimate has standard deviation 27.1 and 48.9% of single estimates point the wrong way. That lesson closed by naming the next topic: subtracting a baseline from G_t to reduce variance. Its files `corridor.py` and `reinforce.py` are printed there and may be imported with a link.

## Topic and the one idea

Topic: baselines for REINFORCE (curriculum stage 5, "Baselines and actor-critic", first half only).

The one idea: subtracting from G_t any baseline b(S_t) that does not depend on the action leaves the expected gradient exactly unchanged, because the expectation of the score function under the policy is zero; the choice of b changes only the variance. Derive this in full and check it with a run.

Out of scope for this lesson: actor-critic, bootstrapping a critic's estimate into the target, GAE, and continuous-action policies. Name actor-critic as the next step in at most a sentence. The variance-minimizing baseline is a side result: give it a sentence and a pointer at most, no derivation.

## Case to start from

Start on the switched short corridor so the reader can compare directly with the previous lesson's numbers (27.1 standard deviation and 48.9% wrong-sign estimates at p = 0.5). The corridor's states are aliased, so any state-value baseline there collapses to a constant. If the lesson needs a case where a state-dependent baseline b(s) = v̂(s, w) learned alongside the policy (REINFORCE with baseline, Sutton and Barto §13.4) does what a constant cannot, the writer may extend the corridor or build a small new environment with observable states whose returns differ. Choose for the idea, and link the lesson that introduced any reused environment.

The experiments, the causes to test, and the page structure are the writer's.

## Recent patterns to break (for writer and editor)

- The last two lesson titles are long declarative claims with a trailing qualifier ("...yet the estimates from 200,000 episodes average to the exact gradient"; "...scaled down"). Write a title and dek that do not repeat that "X, yet/scaled down Y" two-part shape.
- The last two deks both open with an environment prepositional phrase ("In Sutton and Barto's switched corridor, ..."; "...learned a 14-state Blind Cliffwalk in a tenth of..."). Open this dek differently.
- Recent section headings include a question ("Does the average match the exact gradient?") and several noun-phrase headings about cells and states ("Three cells the agent can't tell apart", "One paying transition in thirty"). Do not reuse the "count + noun the agent can't X" shape.
- The previous lesson's paragraphs about Sutton and Barto's ∝ versus = and Williams's definition are background already taught. Do not re-explain them; link that lesson.

## Recorded decisions

- Slug chosen by the orchestrator: `baselines-for-reinforce`.

## Orchestrator decisions (after researcher 01)

- The one idea is restated: an action-independent baseline leaves the expected gradient unchanged and changes how single estimates spread around it. Do not claim it changes "only the variance" in a way that implies identical learning behaviour; Williams §8.3 and Chung et al. (2021) are recorded against that.
- In the lesson's code, hold the baseline's parameters w fixed within each episode and update them after it, so the derivation's condition (baseline independent of the action given the state) holds exactly. Sutton and Barto's boxed algorithm updates w during the episode; say so in a sentence where it matters.
- Do not present Figure 13.2 as a same-step-size comparison; it runs the two methods at step sizes 16 times apart.
- The corridor cannot show a state-dependent baseline beating a constant (aliased states). If the lesson shows b(s) = v̂(s, w) doing what a constant cannot, use an extended or new environment with observable states whose returns differ.
- The variance-minimizing baseline: one sentence at most, citing Greensmith, Bartlett and Baxter (2004) for its form (returns weighted by the squared score), not as the exact optimum for the course's episodic estimator.
- (after writer 01) Larger step sizes: kept off the page. The lesson reports two results; the step-size finding (summed vs per-step update order, 2^-9 to 2^-7) is not the main idea and would be a third. The throwaway checks stay in the handoff.
- (after writer 01) No state-dependent-baseline environment this lesson. The commission made it optional; Problem 1 carries why one constant cannot match every cell. Actor-critic, next, will use a learned state value.
- (after editor 01) Keep the MIT Press URL for Sutton and Barto in Sources, the course's convention; its 403 here is not treated as a broken link. In-text links go to the free PDF.
- (at delivery) Throwaway code moved out of the artifact pairs, which hold only brief and output: writer/01/code -> workspace scratch/writer-01/code, editor/01/bandwidth.py -> scratch/editor-01/bandwidth.py. Not published; the printed listings on the page are the reproducible record.
