# Commission: reinforcement-learning/ppo-implementation-details

Authorized by `nb duty` for 2026-12-13, open mode. Template `lesson`. Word band 2,500 to 6,000 counting code and output; prose target about 2,000 words per the template identity. At least one source. Pinned series voice guide (writing-coach/01/voice-guide.md); no coach invoked.

## Where the course stands

The last two lessons were `the-surrogate-objective` (several steps on one batch climb a surrogate; a KL limit is needed) and `ppo-clipped-objective` (2026-12-12). The latter built `ppo.py` on CartPole-v1, matched Stable-Baselines3 v2.9.2's update to float32 rounding, and listed four implementation details that SB3's defaults switch on: per-minibatch advantage normalization, orthogonal initialization with zero biases, gradient-norm clipping at 0.5, and Adam's ε of 1e-5. It said in so many words that the next lesson tests them, and its Go deeper band pointed at Huang and colleagues' "The 37 Implementation Details of PPO" as the next lesson's subject. This lesson keeps that promise. Stage 5 curriculum item: "PPO built against a reference run, and the implementation details that decide whether it works." The reference-run half is done; this lesson is the second half.

## Topic, idea, case

- Topic: which of PPO's implementation details decide whether it works, tested by removing them from the course's `ppo.py`.
- The one idea (the writer may sharpen it after running, and records the final 30-word sentence in draft-handoff.md): whether a detail matters is a property of the detail and the task, settled by removing it across seeds, and a detail that matters does so through a mechanism the lesson can name, derive and remove. The lesson teaches the mechanism of the detail(s) that the removal runs show matter, not a catalog of all 37.
- Case to start from: `ppo.py` exactly as printed in `ppo-clipped-objective`, on CartPole-v1, the course's reference PPO. A later lesson may import a file printed in an earlier lesson if it links that lesson, so the writer may import `ppo.py` rather than reprint it, provided the listing runs exactly as printed.
- Environment: CartPole-v1 to start. If a detail's mechanism cannot act on CartPole (for example, advantage normalization when the rewards are all +1 and the scale is fixed), the writer may change one property of the environment, such as the reward's units, to make the mechanism act, and says so. Link the lesson that introduced CartPole (the DQN replay and target networks lesson) and `ppo-clipped-objective`.

## Boundaries

- At most two experimental results, per the series prompt. A removal sweep across the four details and seeds counts as one result; the mechanism test for the detail that matters counts as the second. Removal tests for a causal claim belong to the result they explain.
- Each experiment finishes within a few minutes on a laptop CPU. Pin the same versions the previous lesson used (gymnasium 1.4.0, numpy 2.5.5, torch 2.15.0 CPU index) unless they no longer resolve; record any change.
- Mention only, a sentence and a pointer at most: the remaining 37-detail catalog, value-function clipping and learning-rate annealing (SB3 leaves both off by default), and the large-scale study by Andrychowicz and colleagues if the researcher confirms it.
- If the runs show that none of the four details changes the outcome on CartPole across seeds, that is a finding the lesson reports plainly; then the second result shows the condition under which one does.
- Every seed and cell check goes in draft-handoff.md for the editor to rerun.

## Recent patterns to break (for writer and editor)

- Headlines of the last eight lessons are claim sentences, often naming an environment feature and a number ("A critic that overrates every cell by 50 misleads its actor only beside the door"). Keep the claim form; do not open the headline with "PPO's" (yesterday's did).
- Deks repeatedly begin "On CartPole-v1, ..." or with a number-laden clause built on "times"; vary.
- Recurring phrasing across recent lessons: "lands within float32 rounding", "from the course's code", "the switched corridor", "past the edge its advantage favours", "a change in visits times its gain per visit". Do not carry these over.
- Section headings recently lead with a coordinate or value ("At p′ = 0.7 ...", "After 320 steps ..."). Build headings differently from each other.
- Problems note: recent ones open with "Suppose ..."; vary the first problem's opening.

## Roles and production

Production policy is required for this series: researcher, writer and editor run at the orchestrator's model (inherit) and xhigh effort. Researcher first; writer once evidence exists (voice guide already pinned); editor after the writer's clean proof.
