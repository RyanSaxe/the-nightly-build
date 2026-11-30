# Editorial review: reinforcement-learning/dqn-replay-and-target-networks (editor/01)

## Correct

Thesis, from the draft alone: a gradient step on a Q-network moves the bootstrap target it is chasing, by a gradient ratio k that sits near 1 on CartPole, and DQN answers with a target network that holds the target still between copies and a replay buffer that trains on random past transitions. Under it:

1. To first order, one step leaves δ[1 − α‖∇Q‖²(1 − γk)] of the TD error, and k = 0 for a table, 2 for the w → 2w fragment and about 1 for a CartPole network. Held on the arithmetic: α‖∇Q‖² = 0.2138, the moving-target step closes 0.55%, and the formula's 0.775 and 0.980 match the run's 0.775 and 0.981. The fragment's k = 2 and the Problem 2 factors (1.098, 1.98, 1.0027 per update) check. It broke on scope. I reran the writer's k check (`kappa2.py`, three fresh networks, about 1,900 transitions each): k ran 0.80 to 1.12 when the best action at s′ was the action updated and −0.23 to 0.12 otherwise, about half the transitions each way. "A CartPole network sits near k = 1" and the takeaway's "On CartPole, k is near 1" now carry that condition. The headline "Each step on a Q-network raises the target it aims at" claimed every step and an upward direction. Half the steps barely move the target, and a step with a negative error lowers it. The headline now says "moves".
2. Freezing θ⁻ turns the semi-gradient update into a gradient step on a fixed regression loss, and B = 1 with a copy every step recovers it. This held against the Nature Methods and Sutton and Barto eq. 16.3. Three Nature locators pointed at PDF p. 6 for passages on p. 7: the quoted "often also increases" sentence, the gradient, and the recovery of Q-learning. I moved them, and the Go deeper link, to p. 7.
3. Replay with a moving target sends the start estimate past 1,000, and a target network keeps it near 100. `removals.py` and `one_update.py`, rerun exactly as printed, reproduced the page byte for byte. Both figures match their outputs to within 0.07 SVG units. The break was the cause sentence. "Replay repeats the update on every stored transition" rested on a semi-gradient run that lived only in the handoff, and the series prompt wants a cause's removal test printed with its number. I added that run to `removals.py` as a fifth version (buffer 1, batch 1, C = 1), reran the script, and printed it. Its peaks are 102 to 111. On unseen seeds 5 to 9 they are 97 to 114, and the four original rows reproduce the writer's unseen-seed table exactly. The explanation held, and Fig. 3 now draws the fifth line.
4. Removing replay lowered the return, and removing the target network had no consistent effect. Held on both seed sets: 439 vs 308 and 404 vs 260, against 439 vs 378 and 404 vs 418.

The "no policy can earn more than 100" bound states γ = 0.99 in the orientation paragraph. It did not in the dek, the results paragraph, Fig. 3's legend or Fig. 3's text alternative. The page's own returns reach 500, so "ten times what any policy earns" was wrong as printed. Each of those places now names the discount.

Other breaks, each fixed: Fig. 1's caption said neither run changes after update 20, but the moving run gains 0.019. Fig. 3's text alternative gave 1,500 as the upper bound where the output reaches 1,666. "About 2.8 GiB of CUDA libraries" was the total of torch, CUDA and Triton wheels (2,851 MiB in the record's run R1b), so the sentence now says torch and its GPU libraries. The Atari sentence's "lowered the score without either part" read as removing both parts. I corrected it against Extended Data Table 3 and then cut it for length. Problem 2's answer said the gap "shrinks by 1 − α" where it shrinks by that factor.

Sources. Every printed address was opened. The S&B source entry linked https://incompleteideas.net, whose certificate fails (curl reports a self-signed certificate), and the proof refuses its http form. The entry now links the publisher's page at mitpress.mit.edu, as eight published lessons in this course do. The passage links still open the http PDF at p. 461, and the note says so. github.com, PyPI, doi.org and mitpress.mit.edu answered scripted requests from this container with 403 or a bot challenge, not a missing page. Every other address returned the document. Kinds: S&B moved from primary to secondary, because the page cites only §16.5, where Sutton and Barto describe DeepMind's method from outside DeepMind, which is how the evidence record classes it. The other seven are their claims' owners. Van Hasselt et al. define "the Tsitsiklis and Van Roy example" on p. 2 (Fig. 1a) as the two-state w → 2w example. The page now names it that way, the course's own fragment, where the draft gave a name it never introduced. The record is silent on this, not in conflict with it, and the citation is the same passage plus its p. 2 definition.

## Reads well

Cut because the next sentence said all of it: "The two parts arrived separately."

Cut as repetition inside the piece: "The two buffers differ in which transitions share a minibatch and how old they are", which the newest-64 paragraph says where it is used. "The highest sit a little above what any policy can earn", which repeated the peak figure and carried the undiscounted bound. Problem 2's closing van Hasselt sentence, which repeated the body. "Sutton and Barto describe DQN as using this semi-gradient form", which the equation caption already attributes.

Cut for length, each a whole idea a reader can explain the lesson without: the Why card's list of later methods, and the Atari ablation sentence. Extended Data Table 3 stays in Go deeper.

From the briefing: the Why card's third part reworded the commission's "derives the DQN loss ... and shows what each of the two parts changes". It also used the "you will <verb>" opening of the last two lessons' cards. I rewrote it in the lesson's own terms, as what a reader can do with two gradients and the frozen target.

From the recent record: the dek ended on a condition ("unless DQN takes its targets from a copy refreshed every 250 updates"). Four of the last five deks close the same way, on "until", "only when", "wherever" or "while". The new dek leads with the stripped target network and ends on the figure. The headings are four different forms and none begin "Without". They stay.

Lifted: "A target that holds still loses 21% of the error" had the target losing the error. "k says which case a method is in" stated no case. It is now the paragraph's main point: k decides whether the target holds still, follows the estimate or outruns it. The two density warnings fire on the TeX inside the δ_after and L_i `gathered` blocks, which the checker reads as sentences, so no prose sentence needs splitting. The draft was not running flatter than the guide. The worked transition and the k scale are in the register the guide asks for.

## The experience

Prose on the rendered page, counted by the identity's rule (cards, captions, legends, summaries, problems and takeaway, without equations, code, output, SVG text, reading bands or sources): 2,226 words as received, 2,235 now, about 2,270 with headings. The new removal row added about 70 words, and the cuts above took back most of them. The lesson sits at the 2,200 ceiling, not past it.

Fig. 3 gained a fifth line, semi-gradient Q-learning, which stays under 100 while the full buffer without a target network runs past 1,000. The interaction the lesson argues is now on the chart. I checked all three figures and the equations at 390 px and 1,280 px, light and dark. Nothing overflows horizontally and no labels collide. The removals output is 84 columns wide and scrolls inside its own block on a phone.

What the piece gives beyond its sources: a one-ratio rule for how far a step drags its own target, which puts a table, the deadly-triad fragment and a CartPole network on one scale. It checks the rule on one transition and then shows on CartPole that the blow-up needs both replay's reuse and a moving target. No primary measures this on a small environment. The handoff's original-work sentence says the same less the reuse finding, and both survive.

## Edits

- Headline, `<title>` and nb-meta title: "raises" became "moves".
- Dek, both copies: rewritten to "Stripped of its target network, DQN on CartPole pushes its estimate of the start state past 1,000, ten times the most any policy can earn at a discount of 0.99."
- Why this matters: first sentence reworded ("computed by hand" was wrong), third part rewritten, later-methods sentence cut.
- Fig. 1 caption: "neither run changes" became "neither run moves by more than 0.02 after update 20".
- Target-drift paragraphs: "rises" became "changes", the 21% sentences recast, k paragraph given a main point and the CartPole condition, table case narrowed to (s′, b′) ≠ (s, a), "this reason" now names the one-step effect, Nature locator moved to PDF p. 7.
- Loss section: S&B sentence cut, "The two parts arrived separately" cut, gradient and recovery locators moved to PDF p. 7, install sentence narrowed to torch plus GPU libraries.
- `removals.py`: fifth version (1, 1, 1) added, versions written as literals (a caps run tripped W-PLACEHOLDER), batch column printed, run passes the batch. Rerun exactly as printed, and the output block was replaced with the new output.
- Removals prose: "five versions", fifth version explained, duplicate buffer sentence cut, run time 6½ min for 25 trainings, results paragraph split, semi-gradient result now cited to the printed row (102 to 111), bound sentence cut, Atari sentence corrected then cut.
- Fig. 3: semi-gradient line and legend entry added, bound legend reads "100, the ceiling at γ = 0.99", text alternative corrected and the discount stated, caption names buffer 1 and the discounted bound.
- Deadly-triad paragraph: the Tsitsiklis and Van Roy example is named as the w → 2w example, with locator "Section 2 and Figure 1a, p. 2; Section 3, Hypothesis 2, p. 4".
- Problem 2 answer: "by a factor of 1 − α", and the repeated van Hasselt sentence cut.
- Takeaway: k's condition added, the parts restated more briefly, the reuse finding and the return finding stated.
- Go deeper Mnih link moved to #page=7.
- Source s3: href changed to the MIT Press page, kind set to secondary, note rewritten.
- `nb stamp` run, and the proof run (see Decision).

## Decision

approve. The argument holds. Every break was a scope, label, locator or checkability fault that I fixed from the record, the cited sources and reruns, so nothing needs a different argument.
