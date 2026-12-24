# Commission: reinforcement-learning/fast-environments

Edition: 2026-12-24. Neighbours in this edition: daily-brief/2026-12-24 (news brief) and one feature (topic set separately). No overlap expected.

## Topic and place in the course

Stage 6, "Fast environments, with speed measured on the laptop CPU the course uses." Stage 6 lessons published so far: ucb-and-regret, count-based-exploration-bonuses, random-network-distillation, recurrent-policies, masking-in-policy-gradients. Remaining after this one: curricula through level prioritization, and the stage-6 project. The course already taught the vector environment contract and autoreset (vector-environments-and-autoreset), PPO and its implementation details, and Gymnasium's single-environment contract (termination-and-truncation, checking-a-custom-environment). Link those where they are used.

## The one idea

An environment's step cost on a CPU is mostly per-call Python overhead, not the arithmetic of the dynamics. Writing the dynamics once over a batch of copies as array operations (a NumPy-vectorized environment that steps N copies in one call) pays that overhead once per batch, so throughput rises close to linearly in N until the arithmetic dominates. Gymnasium's SyncVectorEnv loops over Python copies and does not remove the overhead; AsyncVectorEnv spreads it over processes and pays inter-process communication instead. The lesson must show where each one's time goes, and give the reader a measurement method (steps per second, warm-up, wall clock vs. process time, fixed seeds, reporting the CPU) they can apply to their own environment.

## Case to start from

A small grid or point-mass environment the course already knows is acceptable, or a new one with simple dynamics; the writer picks. It must have a single-environment Gymnasium version and a batched NumPy version that produce identical trajectories under the same seeds and actions (an equivalence check belongs on the page), including autoreset handled per copy in the batched version consistent with the vector-environments lesson's convention.

## Boundaries

- Mention only: JAX environments (gymnax, etc.), PufferLib as a source of practical advice, speed claims measured on GPUs. A sentence and a pointer each at most.
- Do not teach a new RL algorithm. If training appears, use an off-the-shelf or previously printed agent and treat it as a consumer of steps (e.g., PPO's throughput with each environment form), at most one such result.
- At most two experimental results outside removal tests. Each experiment finishes in a few minutes on a laptop CPU. State the CPU and Python/NumPy versions the numbers came from, and say that the reader's numbers will differ in scale.
- Speed claims about a library must be checked against the library's current source or documentation (Gymnasium 1.x vector API, autoreset modes) as of today.
- A claim that overhead causes the gap must have a removal test on the page (for example, timing the step body with the Python call path removed, or measuring a no-op environment's step rate).

## Required contribution

The reader leaves with: a cost model (time per step ≈ fixed per-call overhead + per-copy work), measured numbers that fit it, and a batched environment they can reuse. The page's original work is the measured decomposition on one CPU, checked by the removal test.

## Production

Pinned voice guide (writing-coach/01). Roles at inherit model, xhigh effort, per production policy (required).

## Decisions after research (orchestrator)

- Scope the idea to light dynamics: "per-call overhead dominates" holds for cheap steps such as CartPole's or a grid; the page says, citing EnvPool's single-environment table, that heavy simulators gain far less from removing the Python path. Do not state the claim in general.
- Do not cite Gymnasium's "order of magnitude" or "thousands of times" claims as numbers. Report the page's own measured ratios. Gymnasium's paper Fig. 3 may be cited only for the qualitative point that Async vs. Sync ordering depends on hardware and step cost.
- The batched environment must use one generator per copy, seeded as SyncVectorEnv seeds copy i, so the equivalence check passes through resets. Gymnasium's CartPoleVectorEnv's single shared generator can be named as the reason it does not match after a reset.
- The N = 1 penalty and the fall at very large N are welcome if they fit the cost model; they count within the two-result limit only if reported as separate results.
- Hardware: runs happen on this session's CPU, not a laptop. The page states the actual CPU model, core count, Python and NumPy versions, and that the reader's laptop numbers will differ in scale; ratios and the shape of the curve are the claim, not absolute rates. Recorded deviation from "laptop CPU the course uses."
- Use Gymnasium 1.4.0 and NumPy 2.5.5 as pinned by vector-environments-and-autoreset.

## Decisions after editor/02 (orchestrator)

- Main-idea sentence, corrected and recorded: "A light step's cost is mostly each operation's fixed part, not arithmetic, so a step over arrays of N copies pays its operations' fixed parts once per call, not per copy (wording updated after editor/03)."
- Length: prose runs about 2,345 words against the lesson identity's ~2,200 prose target; the series word band (2,500–6,000 including code) is met. Accepted: the extra words are explanation the reader check required. No further cut for length alone.
- Reader check 2 (the last allowed) is run on the editor/02 page because editor/02 changed the central explanation and rewrote the step-removal section.
