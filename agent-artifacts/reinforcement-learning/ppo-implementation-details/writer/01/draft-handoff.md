# Draft handoff: reinforcement-learning/ppo-implementation-details (writer 01)

## Main idea (30 words)

None of PPO's four default details decides whether it learns CartPole; paid in cents, a gradient clip shared with the critic shrinks the actor's gradients below Adam's ε, and learning slows.

## Original work

No source measures any of SB3's four PPO defaults on CartPole or any discrete-action task. The lesson measures each one by removal across 16 seeds and derives from Adam's update and the global gradient clip why two of them change the actor's step size. From that derivation it predicts that paying rewards in cents will hold back the defaults, then confirms both the slowdown and its cause with a per-network-clip removal test.

## Proof

`nb stamp` then `nb check ... --series reinforcement-learning --repo /home/user/the-nightly-build` (links checked): BLOCK 0, WARN 0. No warning left on purpose. Prose word count by my own extraction (cards, captions, problems; no code, output, equations, drawings, bands or sources): about 2,100.

## Code

The listings are built from `.nb-work/reinforcement-learning/ppo-implementation-details/scratch/lesson/` (`first_step.py`, `ablate.py`, plus copies of `ppo.py`, `vector_gae.py`, `hallway.py` taken from the published HTML of the three earlier lessons). The page imports `ppo.py` and does not reprint it. I extracted both listings from the built article, checked them byte for byte against the files I ran, and reran `first_step.py` and `ablate.py` from that extracted copy. Both reproduce the printed output exactly. Timings on this 4-core box: `first_step.py` about 7 s; each `ablate.py` call about 4 min (56 runs, Pool(4)). The page's figure SVGs come from `scratch/figs.py` and the printed output (`scratch/runs/*.txt`). Fig. 1 and Fig. 3 show only the printed mean, min and max. Fig. 2 shows only numbers from `first_step.py`'s output.

## Seed and cell checks (for the editor to rerun)

Run each from `scratch/lesson/` with `UV_SYSTEM_CERTS=1 uv run ...`. The throwaway `scratch/explore.py` takes `'<arms json>' '<seeds json>' '<env json>'` and prints JSON lines. `scratch/summ.py` summarizes them (its "auc" equals the page's "average of 10 points", but in scaled units).

1. **Unused seeds, default rewards.** `ablate.py --seeds 8 16`. Averages: all four 345.7; −normalization 336.3; −init 312.6; −clip 372.0; −ε 369.3; −all four 323.0; clip each network 376.9. Every last-point mean is at least 496.0. The ordering and conclusions match seeds 0 to 7 (page: "Seeds 8 to 15 give the same ordering"). Saved in `scratch/runs/ablate_x1_8-15.txt`.
2. **Unused seeds, rewards ×100.** `ablate.py --scale 100 --seeds 8 16`. Averages: all four 67.3 (last 127.5); −normalization 191.8; −init 66.8; −clip 255.3; −ε 253.4; −all four 229.8; clip each network 300.7 (last 427.9). Same conclusions. On these seeds the separate clips beat removing the clip, and on seeds 0 to 7 the reverse holds (288.9 vs 302.6), so the page says "about as much" and doesn't rank the two. Saved in `scratch/runs/ablate_x100_8-15.txt`.
3. **The case the explanation fits worst: rewards ×0.01, where the gradient clip should rarely act.** `ablate.py --scale 0.01` and `--scale 0.01 --seeds 8 16`. Seeds 0 to 7: all four 353.5; −normalization 333.8; −clip 349.3; −ε 356.9; each network 345.7. Seeds 8 to 15: 358.3; 334.8; 358.8; 360.7; 362.1. Removing the clip, lowering ε and splitting the clip each change nothing, as predicted. Removing normalization costs about 20 on both seed sets, as predicted. Only the conclusion appears on the page, in Problem 1's answer. One part of the prediction failed: at ×0.01 the defaults are no faster than the no-clip arm at ×1 (366). One untested reading is that the critic's own small gradients now meet ε. I left that off the page.
4. **Initialization split (the brief's option).** `explore.py '[["orth"],["head"]]' '[0,...,7]'` and seeds 8 to 15, default rewards. "head" keeps orthogonal layers and gives the policy head PyTorch's default init: 349.7 (seeds 0 to 7) and 347.5 (8 to 15), against 350.2 and 345.7 for all four. "orth" uses PyTorch's default everywhere except a 0.01 orthogonal head: 332.7 and 337.2, against −init's 325.7 and 312.6. The page gives the conclusion without numbers: orthogonal layers with the default head learn as fast as the full defaults, the reverse of Andrychowicz's MuJoCo finding. Saved in `scratch/runs/split_x1_0-7.jsonl` and `sweep2.jsonl`.
5. **Removal test for the ×100 cause (on the page).** The arm "clip each network" keeps normalization, init and ε = 1e-5 and recovers 288.9 (last 448.2) from 66.2 (last 120.9). An earlier 4-seed exploration also ran ε = 1e-8 with no normalization, ε = 1e-8 with no clip, and VALUE_WEIGHT × 0.01 at ×100. The last recovered only to 198 on 8 seeds, which is why the page doesn't offer it as a fix: the critic's slow fit to 100-times-larger targets is untested and stated as untested.
6. **Reproduction of the prior lesson.** The ×1 "all four details" arm reproduces the prior lesson's 8-seed ppo.py series exactly (27.1, 67.4, ..., 500.0). The average of those ten printed points is 350.17, the page's 350.2. `uv run ppo.py` (seed 0) reproduces the prior lesson's printed output.
7. **First-step arithmetic.** In `first_step.py`'s output, layer 1's median |g| is 6.8e-7 and its step is 6.38% of lr, which matches |g|/(|g|+ε) = 6.4%. At ×100 the formula with ε = 1e-8 gives 6.4e-9/1.64e-8 ≈ 39%. That figure is derived and is not a printed number.

## Open questions and choices the editor should know

- **Learning-rate symbol.** PyTorch's docs write the learning rate as γ, but the course already uses γ for the discount, and Problem 2 needs it. The page writes the learning rate as α, Kingma and Ba's symbol, and says in the orientation that Adam's ε is not the clipped objective's ε (0.2).
- **Normalization at default rewards.** Its null result is not explained. The page says only that removing it changes the gradient's direction as well as its size, so the step formula can't predict it. Evidence contradiction 7 says the same and leaves mean subtraction unaddressed.
- **Initialization's slowdown on CartPole.** Not explained beyond the split check, and stated without a cause.
- **Code outside the evidence.** `TransformReward` (Gymnasium) and `nn.utils.get_total_norm` (PyTorch) come from my code, not the evidence record. Both ran under the pinned versions.
- **Line numbers.** The page cites SB3 ppo.py's clip at L274–278, as the evidence does. The prior lesson cited L273–278.
- **Andrychowicz.** The commission caps Andrychowicz at a mention, but the brief invites using their initialization finding. The page gives the study two short sentences, one for its design and one for its findings, and compares CartPole against them in the next two sentences.
- **Headline wording.** It says "holds back", not "stalls": the defaults' curve still climbs slowly at ×100 (about 26 to 121), so "stall" would overstate it.
