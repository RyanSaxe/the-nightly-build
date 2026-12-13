# Editorial review: reinforcement-learning/ppo-implementation-details (editor/01)

## Correct

Thesis, from the draft alone: on CartPole none of Stable-Baselines3's four PPO defaults decides whether `ppo.py` learns, but once the rewards are paid in cents the single gradient clip over actor and critic lets the critic's gradient scale the actor's down until Adam's ε shrinks the actor's steps, and clipping each network by its own norm removes most of the slowdown.

Claims under it, and how each held:

1. Removing any one detail moves the learning-curve average by under a tenth, and every arm still balances the pole. I extracted both listings from the page and `ppo.py`, `vector_gae.py` and `hallway.py` from the three published lessons, and ran them with `uv run` exactly as printed. `first_step.py` and `ablate.py` reproduce the page's three outputs character for character. On seeds 8 to 15 the full defaults average 345.7, the arms without the clip, with ε at 1e-8 and with separate clips 372.0, 369.3 and 376.9, and every last point is at least 496.0. The conclusions hold. The ordering does not: removing normalization and the full defaults swap, and so do the init and all-four arms. The page said "the same ordering". Fixed to "the same conclusions".
2. Adam with ε turns a gradient rescaled by c into ε divided by c, its first step moves α·|g|/(|g|+ε), and the clip supplies c from one norm over both networks. Opened Kingma and Ba §2.1 (p. 2 to 3: "Assuming ε = 0", then the c and c² cancellation), PyTorch 2.15's Adam algorithm box and eps default, and the `clip_grad_norm_` description. The arithmetic holds: 6.8e-7/(6.8e-7 + 1e-5) is 6.37%, against 6.38 printed. 0.5/17.5 is 0.029. The prediction for 100-fold rewards (c near 0.00029, first-layer gradients near 7e-9, steps under a thousandth of α) matches the third output row.
3. Paid in cents the defaults drop to 66.2 (last point 120.9), and separate clips bring them back to 288.9 (448.2). Reproduced exactly. Seeds 8 to 15: the defaults score 67.3 (last point 127.5), separate clips 300.7 (427.9), no clip 255.3 and ε at 1e-8 253.4. The conclusions hold. On these seeds lowering ε recovers as much as removing the clip, so the page's "recovers less" now says less than separate clips, which holds on both seed sets. I also removed the ε half of the explanation directly. A throwaway copy of `ablate.py`'s run (`scratch/lesson/editor_check_eps.py`; run it there as `uv run editor_check_eps.py 100 1e-5,1e-8,1e-12 0 8`) keeps the shared clip at 100-fold rewards and sets ε to 1e-12, far below the actor's 6.4e-9. It scores 274.5 on seeds 0 to 7 and 273.5 on seeds 8 to 15. SB3's ε gives 66.2 and 67.3 there, and separate clips 288.9 and 300.7. Its controls at ε = 1e-5 and 1e-8 reproduce the page's 66.2 and 244.6. Nearly all of the slowdown goes through ε, so the explanation survives the removal of its cause. The check stays off the page.

Breaks and fixes:

- The dek said that with 100-fold rewards "the critic's gradient pushes the actor's below Adam's ε". The first output row already puts the first layer's median gradient at a fifteenth of ε at the default rewards, and the policy head's gradients at 100-fold rewards still move it 37% of α, so they are not far below ε. Rewritten to say the shared clip shrinks the actor's hidden-layer gradients far below ε (layer 1's printed 6.4e-9; layer 2's 0.04% step puts its median near 4e-9 by the first-step formula). The writer's main-idea sentence in `draft-handoff.md` carries the same imprecision; it is not on the page.
- "The parameter moves by a fixed share of α" on the first step. The share depends on |g|. Rewritten to say it depends only on |g| and ε.
- "Without the clip Adam would size their steps separately." Adam sizes every parameter separately with or without the clip. The point is that without it the critic's gradient cannot reach the actor's step. Rewritten to say so.
- The Adam figure's caption said "as PyTorch documents it", but PyTorch writes the learning rate as γ. The caption now says the page writes it α (the orchestrator's ruling on the symbol).
- Problem 1's answer said that at rewards of 0.01 the clip "rarely acts". The writer's exploration runs at that scale (`scratch/runs/scale001*.jsonl`) have the norm over 0.5 on 16% of minibatches, against 74% at the default rewards. Narrowed to "far less often than at the default rewards". My reruns of `ablate.py --scale 0.01` on seeds 0 to 7 and 8 to 15 match the writer's. Removing the clip moves the average by under 5 (353.5 to 349.3, 358.3 to 358.8), and removing normalization costs about 20 on both seed sets (333.8, 334.8), so "bear out both predictions" stands.
- "Ranked randomly sampled PPO configurations" described Andrychowicz's design loosely. They score each choice by the 95th percentile over about 2,000 sampled configurations per task (App. F.1 and J.1). Now "compared thousands of randomly sampled PPO configurations".
- The initialization split ("orthogonal layers with PyTorch's default initialization in the policy head learned as fast as the full defaults") is a check, not a printed result, which the brief allowed. I reran it with the writer's `explore.py` over seeds 0 to 15: 348.6, against 348.0 for the full defaults over the same seeds. It holds.

Each narrowing above (the seed ordering, the clip at 0.01, ε's partial recovery) brings a sentence down to what the reruns print. None hides thin reporting, because the record and the reruns support the narrower sentence in full.

Labels in the headline, dek and subheads: "one gradient clip shared by actor and critic" matches SB3 v2.9.2 `ppo.py` L277, which clips `self.policy.parameters()` as one norm. "Lose three quarters of their final return" is 500.0 down to 120.9, a 76% drop. "Recover most of it" is 448.2. "By a tenth at most" holds for single removals: the largest single change is orthogonal initialization's 7%.

Links: I opened every `href` as printed. The two GitHub blob pages return 403 from this session's proxy, which is the session's gate and not GitHub's. Through WebFetch both land on the v2.9.2 files, and the cited line ranges (L84–100, L215–219, L274–278; L455, L468–472, L610–631) match the raw files at the tag. All three PyTorch 2.15 pages, both arXiv abstracts and PDFs, and the ICLR blog return 200. The PDF page anchors land on the cited sections (§2.1 p. 2; §3.2 p. 4; §3.3 p. 6; §3.7 p. 7). Every internal anchor exists in the published lessons. The proof's link check also passes.

`data-nb-kind`: all seven remaining sources are primary. SB3's source and PyTorch's documentation are the owners of what the code does, Andrychowicz and colleagues ran their study, and Kingma and Ba wrote Adam. No secondary is counted as an independent source.

## Reads well

What went:

- The orientation opened by restating the Why this matters card's first sentence ("`ppo.py` reproduces the PPO update of SB3 ... with four implementation details that SB3 switches on by default"), which the template rules out. It now opens on the single update step, keeping the links and the SB3 citation.
- The Why this matters card said "Where a removal changes the result, the cause should be something you can derive from the update and then break in the code." The takeaway opened "Whether an implementation detail matters is settled by removing it from a fixed implementation and training across seeds." Both are the commission's one-idea sentence ("settled by removing it across seeds ... a mechanism the lesson can name, derive and remove") reworded, in the same clause order. The card's sentence now states what the lesson finds, that paid in cents two details slow learning together through ε, in the lesson's own words. The takeaway's sentence is cut, and the takeaway opens on the CartPole finding.
- "Huang and colleagues, whose catalog of 37 details numbers these four, ran no ablations." It sat as the last sentence of the Andrychowicz paragraph and had nothing to do with the comparison either side of it. The commission caps the catalog at a sentence and a pointer, and the Go deeper row is the pointer. Cut, and the blog dropped from Sources, so seven sources remain.
- "This ε is Adam's, not the clipped objective's" is now a plain statement that the clipped objective's ε, 0.2, is a different constant.

What changed position: the cents link was attached to its second use. It now sits where the Adam section first predicts what paying in cents does, written as a conditional ("If CartPole paid in cents, 100 per step instead of 1, ..."). The cents section keeps a one-line reminder that values grow 100-fold and optimal policies stay.

What I lifted: Problem 1 described "a colleague's environment" that paid "0.01 for each step the pole stays up", which reads as a new environment. It is now a copy of CartPole paying 0.01 per step instead of 1, which is the case `ablate.py --scale 0.01` runs. The takeaway's "restored most of the loss" is now "recovered most of the lost return".

Recent record: the headline does not open "PPO's", the dek does not open "On CartPole-v1" and has no "times" clause, no heading leads with a coordinate or value, the Problems note does not open "Suppose", and none of the five recurring phrases appears. The takeaway closes on the separate-clip result. I found no clause lifted from the voice guide's quoted passages. The draft already ran near the guide's register, including the "I expected the gradient clip to help" remark, so I made no register changes.

## The experience

Rendered with `nb preview` and captured with Playwright at 390 and 1280 px in light and dark: no horizontal page scroll, no console errors, and every figure reads in both themes. In Fig. 2 the arrows meet their boxes and no labels overlap. Figs. 1 and 3 match `ablate.py`'s printed mean, min and max to the pixel arithmetic (x = 158 + 0.46 × score), and Fig. 2's twelve numbers match `first_step.py`'s output. Fig. 1 repeats its table, but it shares Fig. 3's axis so the two can be compared, and I kept it. Captions carry labels and sources only.

Prose word count on the rendered page: 2,121 words in the body (the two cards, headings, step titles, captions, the math legend, the paragraphs inside `details`, the problems and their answers), plus 55 in the headline and dek, 2,176 in all. Code, printed output, equations, SVG text, the reading bands and Sources are excluded. The draft stood at 2,124 plus 51 by the same count.

The weight falls on the Adam section, where the derivation predicts the 100-fold case before the run shows it, and the separate-clip arm then tests the cause. What it gives beyond its sources: the sources measure these details only on MuJoCo and give no mechanism for any of them. The lesson shows that on CartPole none of the four decides whether PPO learns, then derives from Adam's update why the shared clip and ε tie the actor's step size to the critic's gradient, predicts the reward-scale failure from that derivation, and confirms its cause by removal. That matches the handoff's original-work sentence. The headline's claim, that the shared clip holds PPO back when CartPole pays in cents, stands on the 66.2 against 288.9 comparison and its rerun.

## Edits

- Dek (page and `nb-meta`): rewritten to "Removed one at a time, Stable-Baselines3's four PPO defaults change how fast CartPole is learned by a tenth at most, but with every reward multiplied by 100 the shared clip shrinks the actor's hidden-layer gradients far below Adam's ε."
- Why this matters: the commission-derived sentence about deriving and breaking a cause replaced with "When the rewards are paid in cents, two of the details slow learning together. They act through Adam's ε, ..."
- Orientation, first paragraph: rewritten to open on the update step, without restating the card.
- Step 4: the antithesis about the two ε's rewritten as a plain statement.
- Removal section: "Seeds 8 to 15 give the same ordering" changed to "the same conclusions".
- Removal section, Andrychowicz paragraph: "ranked" changed to "compared thousands of"; the Huang sentence and its citation cut; "PyTorch's default head" changed to "PyTorch's default initialization in the policy head".
- Sources: the ICLR blog source removed; Kingma and Ba renumbered from 8 to 7.
- Adam figure caption: "as PyTorch documents it" changed to "from PyTorch's documentation, with the learning rate written α".
- Adam section: "moves by a fixed share of α" changed to "the share of α that the parameter moves depends only on |g| and ε".
- Adam section: "without the clip Adam would size their steps separately" changed to "without the clip the critic's gradient could not change the actor's step".
- Adam section, normalization paragraph: the 100-fold case recast as a conditional on paying in cents, with the reward-scale link moved here from the cents section; "measures exactly that step" changed to "measures that step".
- Cents section, first sentence: now a reminder without the link.
- Cents section: "recovers less, 244.6" narrowed to "recovers less than separate clips do, 244.6".
- Cents section: "stays what it was at the default rewards" changed to "is what it would be without normalization at the default rewards".
- Problem 1: question recast as a copy of CartPole paying 0.01 per step; answer's "rarely acts" narrowed; the answer's normalization sentence rewritten to say what shrinks.
- Takeaway: first sentence cut; "over eight seeds" added; "restored most of the loss" changed to "recovered most of the lost return".
- `nb stamp` rerun: words 4,037 counting code and output, 18 minutes, 7 sources.

## Decision

approve. Every claim held under the reruns and my removal check, and I fixed every break I found, so nothing blocks publication ahead of the reader check.
