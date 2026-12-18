# Commission: reinforcement-learning/soft-actor-critic

Authorized by `nb duty` for 2026-12-18 (open course, daily). Template: lesson.
Bands: 2,500–6,000 words (code and output count), 2–5 flexible sections,
min 1 source. Voice guide pinned by the series (`writing-coach/01/voice-guide.md`).
Production policy is required: researcher, writer and editor run at the
orchestrator's model, extra-high effort.

## Where the course stands

Stage 5's last listed topic is "Soft actor-critic and maximum entropy RL".
Yesterday's lesson, `maximum-entropy-rl` ("Paying for entropy turns the Bellman
max into a log-sum-exp"), taught the entropy-augmented objective, the soft
Bellman equation, the Boltzmann policy exp(Q/α)/Z, soft value iteration on a
tabular ring, and the α past which the payment outweighs reaching the goal. Its
introduction promised that "soft actor-critic, in a later lesson, is built on
these equations." Today's lesson delivers that.

Prerequisites the course has taught and the lesson may reuse with links:
replay buffers and target networks (`dqn-replay-and-target-networks`), double
Q-learning (`double-q-learning`), Gaussian policies and Pendulum-v1 with its
torque clip (`gaussian-policies`), actor-critic (`one-step-actor-critic`),
reporting across seeds (`reporting-results-across-seeds`), and tuning vs.
evaluation seeds (`tuning-and-evaluation-seeds`).

## Topic and the one idea

Topic: soft actor-critic.

The one idea: with continuous actions the soft Bellman equation's log-sum-exp
(an integral over actions) and the normalizer Z cannot be computed, so SAC
replaces soft value iteration's exact Boltzmann policy with a parameterized
policy trained to minimize the KL divergence from π to exp(Q/α)/Z. Z does not
depend on the action, so it drops out of the gradient; sampling the action as a
differentiable function of noise (the reparameterization) lets that gradient
pass through Q. The critic is soft policy evaluation from samples. Derive the
policy objective from yesterday's equations in full and check the derivation
with a run.

Case to start from: Pendulum-v1, the environment `gaussian-policies`
introduced (link its rules there), with a tanh-squashed Gaussian policy. The
tanh squash replaces the clip that lesson analysed, and the log-probability
needs its change-of-variables correction; teach that where the code first needs
it. A case where exp(Q/α)/Z can be computed exactly (for example a one-dimensional
action with a hand-written Q) is a legitimate way to check the KL step, and the
writer may use it.

Twin critics with the minimum, Polyak-averaged targets, and automatic tuning of
α are parts of the standard algorithm. Use them as the code needs them, tied to
the lessons that taught their foundations; automatic α tuning gets at most a
short passage unless it is the second result. They are not the idea.

Left to the writer: the experiments (at most two reported results), the causes
to test with removal flags, and the page's structure. Every experiment must
finish within a few minutes on a laptop CPU.

## Boundaries

- Do not re-derive the soft Bellman equation; link yesterday's lesson and state
  what it established.
- Do not teach TD3 or DDPG (mention-only in the curriculum). Clipped double Q
  may be credited to Fujimoto et al. in a sentence.
- Do not present SAC's Atari/MuJoCo benchmark claims as checked by the lesson.
- Stable-Baselines3's SAC may appear as a reference run only if its current
  version and defaults are confirmed by the researcher.

## Recent-pattern notes (for writer and editor)

Recent lesson headlines are a single declarative claim naming a mechanism
("Paying for entropy turns the Bellman max into a log-sum-exp", "The seeds that
pick a setting can't also score it", "Pendulum-v1's torque clip drops out of a
Gaussian policy's gradient"). Deks very often open with "On <environment>, ..."
or with a number ("Fifty seeds that..."); avoid both openings today. Section
headings in the last lessons often name a symbol-level fact ("The score for the
mean and for log σ", "How far the best of k means overshoots"); vary the shape.
Several recent lessons end the takeaway by restating the run's headline number
then a second paragraph on a limit; vary the close. The why/takeaway bookends,
the nb-note problems and the Go deeper band are template furniture and are not
habits to avoid.

## Models and effort

Researcher, writer, editor: inherit (session model), xhigh — as required.
Writing coach: not run; voice guide pinned by the series.

## Decisions after research (orchestrator, recorded)

From researcher/01/evidence.md:
1. SAC is built from soft policy iteration, not soft value iteration. The
   critic evaluates the current policy, V = E_π[Q − α log π]. Present it that
   way. The gap between that target and yesterday's log-sum-exp backup is
   α times the KL from π to the Boltzmann policy (zero exactly when π is
   Boltzmann); the writer may derive and use this link, since it ties the
   actor's objective to yesterday's equation. Do not present the critic as an
   approximation of the soft-optimal backup.
2. The policy improvement lemma and convergence theorem are proved for finite
   action spaces and exact minimization. State that scope; do not claim they
   guarantee improvement on Pendulum.
3. Keep two claims separate: Z is constant in the action, so it drops out of
   the objective's gradient; the reparameterization carries the gradient
   through Q (the authors justify it as lower variance than the
   likelihood-ratio estimator). Write the KL in symbols, D_KL(π(·|s) ‖
   exp(Q(s,·)/α)/Z(s)), and cite 1812.05905 Eq. 4 for the α form.
4. A Stable-Baselines3 reference run is optional. If used, pin 2.9.2,
   establish its Pendulum result in the lesson's own run, and compare entropy
   on the same action scale (SB3 measures it on [−1, 1]).
5. No Atari claims (the SAC papers report none).
