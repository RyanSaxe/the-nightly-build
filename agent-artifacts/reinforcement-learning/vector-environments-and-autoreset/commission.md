# Commission: reinforcement-learning/vector-environments-and-autoreset

Run: scheduled edition of 2026-12-10, authorized by `nb duty` (open section, no commissions).
Template: lesson. Voice guide: pinned series guide (writing-coach/01). Production policy
is `required`: researcher, writer and editor run at the orchestrator's model at xhigh effort.

## Where the course stands

Stage 5 (policy gradients) is under way. Published so far in stage 5:
`reinforce-and-the-policy-gradient` (12-06), `baselines-for-reinforce` (12-07),
`one-step-actor-critic` (12-08), `generalized-advantage-estimation` (12-09). The curriculum's
next stage-5 topic is "the vector environment contract and autoreset". The course has
taught Gymnasium's single-environment contract and its terminated/truncated flags
(`termination-and-truncation`), and has used Stable-Baselines3 agents off the shelf
(`training-an-off-the-shelf-agent`, `action-masking-in-maskable-ppo`) without explaining
how they batch environments. It has never shown a vector environment's interface.

## Topic and the one idea

Topic: Gymnasium's vector environment contract and its autoreset behaviour.

The one idea: a vector environment steps N copies in lockstep and restarts each copy on
its own when its episode ends, so a rollout buffer holds several episodes per column with
their boundaries at different rows. Which row carries the boundary, and where the last
observation of the ended episode lives, depend on the autoreset mode. An advantage
computation (the GAE pass from the 12-09 lesson) that reads the buffer under the wrong
assumption bootstraps one episode's value from another episode's first state or trains on
a step that never happened.

The lesson teaches the contract itself (batched spaces, `num_envs`, arrays of rewards and
flags, the info dict's per-key masks) and then the autoreset modes as Gymnasium documents
them, and shows what each mode demands of the code that reads the rollout. The default
mode's extra step after an episode ends must be recognised and masked, and a truncated
episode still bootstraps from its own final observation, which the same-step mode returns
in `info` and the next-step mode returns on the step that ends it.

## Case to start from

Reuse the hallway (`hallway.py`) and the GAE pass (`gae.py`) the 12-08 and 12-09 lessons
printed, and link those lessons. The reason is a real one: a batched GAE over N hallway
copies can be checked exactly against the single-environment GAE the last lesson printed,
so a boundary error shows up as a mismatch at named rows. Wrap the hallway with a time
limit so both kinds of ending occur in one rollout. The writer may build a different small
environment instead if the hallway cannot show some part of the idea; record why.

## Boundaries

- Do not teach PPO, the surrogate objective, or minibatching. Those are the next lessons.
  The lesson may say in one sentence that PPO consumes rollouts collected this way.
- Do not explain Stable-Baselines3's algorithms. A sentence on how SB3's VecEnv reports
  the terminal observation is allowed if the researcher confirms it, as a pointer.
- Async versus sync vectorization: say what each does and when it pays, in a few
  sentences. Any speed claim must come from a run on the laptop CPU, or be cut.
- Mention only (one sentence, a pointer): JAX environments, PufferLib's vectorization.
- Version facts (autoreset mode names, defaults, where final observations live, the info
  dict layout) must match the Gymnasium release current on 2026-12-10, which the
  researcher confirms. Pin that version in the scripts' inline metadata.

## Required contribution

A reader who finishes can write the loop that collects a rollout from a vector
environment and computes advantages that respect every episode boundary under the default
autoreset mode, and can say what changes under the same-step mode. The lesson's original
work: an exact cross-check of a batched GAE against the single-environment GAE, with the
boundary bug planted and caught.

At most two experimental results. Any causal claim gets a removal test on the page.

## Neighbouring articles tonight

A daily brief (news, six items) and a feature, neither on reinforcement learning. No overlap.

## Recent-pattern notes (from the last four lessons)

- The phrase "a critic (that overrates every cell by / 50 too high in every cell)" opened
  two consecutive deks and recurs in the body of both. Do not reuse that critic or that
  phrasing as a hook.
- The last four headlines are all "<subject noun phrase> <present verb> <consequence>"
  sentences of 10-15 words; three of four deks pack a numeric result into a long
  "X, and at Y that Z" sentence. Vary the dek's construction.
- Section headings in recent lessons often read as "<number or quantity> <verb>s ..." and
  "The X follows the Y" statements; avoid copying heading shapes from 12-08 and 12-09.
- Every recent lesson opens its first body section on "We start from the hallway ...".
  Do not open that way.
- Template-required bookends and the Background/Go deeper bands are furniture, not habits.

## Decisions log

(Record orchestrator decisions on queries here.)
- Researcher asked whether to source the JAX and PufferLib pointers: yes, as an addendum
  to evidence.md (one URL each). The writer may drop either pointer if it does not help.
- Version: Gymnasium 1.4.0 (researcher-confirmed current on 2026-12-10). Note make_vec
  takes autoreset_mode via vector_kwargs.
- Writer decisions accepted: PufferLib pointer dropped (GPU-only, no bearing on reading a
  Gymnasium buffer); gymnax kept as one sentence. Headline shape and the async-pays-off
  sentence (reasoning, not a run) are the editor's call; the commission's rule is that a
  speed claim needs a run on this machine or is cut.
- Delivery: nb prepare-pr accepts only the brief/output pair per role, so the researcher's,
  writer's and editor's runnable check scripts were moved out of the artifact tree to the
  workspace's role-checks/ directory (not published). Their results stand in the records.
