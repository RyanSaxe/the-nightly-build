# Commission: reinforcement-learning/policy-learning-diagnostics

Authorized by `nb duty` for 2026-12-14 (open course). Template: lesson. Band 2,500–6,000 words,
2–5 flex sections, min 1 source. Pinned voice guide (writing-coach/01). Production required:
researcher, writer, editor on the inherited model at xhigh effort.

## Topic
Stage 5, the item after PPO implementation details: "Small test environments that expose bugs
in policy learning, and diagnostics such as entropy, KL, and explained variance." The DQN probe
ladder already ran (probe-environments-for-dqn), so this lesson does not rebuild a probe ladder.

## The one idea
Each of the three numbers PPO implementations log per update estimates a specific quantity
whose healthy value can be worked out: policy entropy (how far from deterministic the policy
is), approximate KL between the old and new policy over the batch (how far one update moved,
with the k1 vs. k3 estimators of Schulman's "Approximating KL Divergence" note, and why k3 is
unbiased and non-negative), and explained variance of the critic against its return targets
(1 − Var[target − V]/Var[target]). Derive what each estimates; then show that a planted bug
in the course's ppo.py moves the diagnostic it should and leaves the return curve unable to
say which part broke.

## Case to start from
The course's ppo.py from ppo-clipped-objective / ppo-implementation-details, on CartPole-v1,
or a probe small enough that each diagnostic's correct value can be computed by hand (e.g. a
one-step two-action environment where entropy and KL have closed forms). The writer picks the
environments and the bugs; at most two experimental results; removal test on the page for any
causal claim. Link lessons that introduced each environment and file reused.

## Researcher asks (only what the page will use)
Schulman's KL-approximation note (the k1/k2/k3 estimators and their bias/variance passage);
how Stable-Baselines3 v2.9.x and CleanRL compute and log approx_kl, entropy_loss and
explained_variance (file and line); the explained-variance definition in the library's
source; any standard guidance on healthy ranges (e.g. target_kl usage), attributed.

## Edition neighbours
daily-brief/2026-12-14; feature/rng-seeded-paper-data (unrelated).

## Recent patterns to break
The last four lessons each centre on one planted change and an ablation table, and their
headlines name a component then a consequence ("One gradient clip shared by actor and critic
holds back PPO…", "PPO's clip removes the reward for leaving the band, and ratios leave it
anyway"). Recurring phrasing to avoid: "paid in cents", "removal test" as a section's
headline, "the takeaway" restating the headline. Break the comma-and-clause headline shape.

## Model record
Orchestrator: this session's model. Roles: subagents on the inherited model; effort xhigh is
requested by series directive and passed via the subagent effort control where the runtime
honours it.

## Decisions after research (orchestrator)
1. Reframe the KL part: teach what the quantity is (KL between old and new policy over the
   batch's states), what k3 estimates and why it is unbiased and non-negative, and then what
   the libraries actually log (SB3: k3 averaged over the last epoch's minibatches, measured before
   each step; CleanRL: one minibatch). The gap between the two is part of the lesson.
2. Do not assume a bug moves only "its" diagnostic. The run reports every diagnostic for each
   planted bug and the page says what moved; Andy Jones's opposing view is stated fairly.
3. Explained variance needs a case with several states of different value; a single-state probe
   makes it 0 or NaN. The writer may use that as a problem or a sentence, not as the main probe.
4. The writer reads the course's own ppo.py (printed in ppo-clipped-objective and
   ppo-implementation-details) for its KL estimator, entropy sign and explained-variance timing.
5. CleanRL is cited from reading its source at fe8d8a0; it is not run.
6. No numeric "healthy range" for entropy or explained variance is asserted; only attributed
   KL guidance (PPO paper, Spinning Up, 37 details) and derivable anchors such as ln 2.
7. (After writer 01) Schulman's note is cited through the Internet Archive capture of
   2026-11-21 because joschu.net serves only http, which the proof blocks. Neither the writer nor
   the orchestrator could open web.archive.org from this session; the researcher read the
   original page directly, and CI's link check is the arbiter. Unused evidence (Spinning Up,
   scikit-learn, Amini's variance caveat in the body) stays out; that is the writer's call and stands.
