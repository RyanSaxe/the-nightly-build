# Editorial review: reinforcement-learning/ppo-clipped-objective (editor/01)

## Correct

Thesis, stated from the draft alone: PPO's clipped objective takes away a move's reward once its ratio passes the band edge its advantage favours, while every loss still counts, so L^CLIP ≤ L and several epochs can reuse one batch without a KL limit. It does not hold ratios in the band, and in a PPO matched to Stable-Baselines3 they leave it after almost every update.

The claims under it, and how each held:

1. The case analysis. The minimum picks the clipped term only past the favoured edge, where the gradient is zero, so L^CLIP ≤ L at every θ. I rederived the three cases and checked them against PPO's equation 7 and the paragraph after it (p. 3, PDF opened) and against Wang et al.'s equations 6 and 7 (pp. 4–5). Both quotations from the PPO paper are exact: "a lower bound (i.e., a pessimistic bound) on the unclipped objective" (§3, p. 3) and "a pessimistic estimate (i.e., lower bound) of the performance of the policy" (§1, p. 1). Held.
2. On the corridor, L^CLIP equals L for p′ from 0.4 to 0.6, peaks at 0.6 where J gains 0.33 of the available 0.34, and sits under J only for p′ from 0.622 to 0.833. I recomputed the slopes by hand (32 below 0.4, −24 above 0.6), and the Table 1 sum gives −1.6 at p′ = 0.7. A throwaway check confirmed that the "under J" set is a single interval, so the printed min and max describe all of it. The earlier lesson's KL-0.01 stop does land at a gain of 0.33 (its one_batch.py output, step 7). Problem 1's flat value of 5.6 rechecks, and so does the claim that an unswitched corridor at p = 0.5 has advantages +1, +3 and +5 with the same visits. Held.
3. ppo.py reproduces SB3 2.9.2's update. Part 1 lands within 1.5e-7 after SB3 moves weights by up to 0.136, and Part 2's eight-seed ranges overlap at every stretch. All four SB3 locators match the v2.9.2 source line for line, fetched from raw.githubusercontent.com at the tag, whose commit is 0cdcd200 by git ls-remote: defaults L84–100, advantage normalization L215–219, Adam eps L468–472, init gains L612–631, timeout bootstrap L234–246 and DummyVecEnv L56–73. Held.
4. Ratios leave the band. For seed 0, 0.5% to 20% of each batch ends outside, 57% of them past the favoured edge, and the KL stays under 0.012. Removing the clip gives a first-update KL of 1.16 and a later fall in return. I reran ratio_seeds.py for seeds 1 to 7. With the clip, 96–100% of updates leave some ratio outside and every seed ends at 500. Without it, every first-update KL is above 1.2 and five of seven seeds end below 500. The page's two seed conclusions hold.

Every listing was copied from the page into a fresh folder with the earlier lessons' printed files and run with uv run. clip_corridor.py, ppo.py, ppo.py --eps inf and compare.py (1 min 49 s on 4 cores) all reprinted their page outputs byte for byte. Every number on the page appears in, or rounds, one of those outputs.

Breaks, and the fix for each:

- Engstrom et al. do not say PPO without clipping "matched" PPO's reward. Table 3 and the text on p. 8 say PPO-NoClip "often matches", and on Walker2d its interval (2867 [2701, 3024]) sits below PPO's (3292 [3157, 3426]). I narrowed the sentence to "often matched". That brings the claim into line with the record, and it hides no gap in the reporting.
- The sentence citing Algorithm 1 said PPO reshuffles the batch for each epoch. Algorithm 1 (p. 5) says K epochs with minibatch size M and nothing about shuffling. I took the clause out of the cited sentence. The fresh shuffle per epoch now sits in the description of update, where the code shows it.
- "Clipped term" meant two things. In the heading, the legend and the orientation's P3 it meant clip(r)Â. In Table 1, the orientation's P4, Fig. 1's labels, clip_corridor.py's docstring and column header, and Problem 2's answer it meant min(rÂ, clip(r)Â). It now means clip(r)Â everywhere. The minimum appears as "min" in the table, as "the six minima" in prose, as "min(r A, clip(r) A)" in Fig. 1, and as "its term in L^CLIP" in Problem 2. clip_corridor.py's docstring and Part 1 header changed to match, and I reran it.
- "L^CLIP lies below L" became "at or below", since the two are equal inside the band.
- The causal sentence after the removal test now says it holds with SB3's other settings fixed, which is all the removal test shows. The commission rules out the stronger reading, that the clip alone keeps the KL small.

The kinds are right. All eight sources are primary for what they are cited for. The four SB3 files share an author, and the page never treats them as independent of one another.

Citation hrefs: every arXiv abstract and PDF page link, the Gymnasium page with its #episode-end anchor and the ICLR blog post returned 200. Every internal link and anchor exists in the published lessons. The github.com blob pages returned a proxy 403 in this session, because the session's proxy serves github.com pages only for attached repositories. I checked the same paths at the same tag through raw.githubusercontent.com instead. The proof's link check passed.

## Reads well

What went:

- "repeat the PPO paper's MuJoCo settings", with its list of six settings and the Table 3 citation. It is true, but it does not teach the clip, and ppo.py's constants already show the values.
- SB3's target_kl docstring quotation. The derivation and the removal test had already shown the clip does not bound the update, so a third source saying so added nothing.
- "the right sign at about four times the true loss". It added a number the paragraph did not need.
- The orthogonal-initialization gains. The code prints them, and the bullet now names the detail in one sentence, as the commission asks.
- The corridor section's closing line, "The clipped objective bounds no ratio and only stops paying a ratio for moving further". It repeated the section's first sentence. The paragraph now ends on Engstrom's first-step point.
- The cross-reference "as the vector-environment lesson's first problem required". It described an earlier lesson, which the template asks the page not to do. The link moved onto "restarting flags".
- "The lesson on the surrogate objective used its exact advantages and visits to predict…" also described an earlier lesson. It is now one sentence about the surrogate itself, and the switched corridor carries its own link on first mention in the body.
- The duplicate statement that rollout leaves out reset rows. The autoreset paragraph keeps it once.

What came from the briefing: the old dek's "without solving for a KL limit" is the commission's wording, taken whole. The dek was rewritten.

What repeated the recent record: the why card's third part, "You will compute it…, build…, and measure…", had the same opener and three-verb shape as the generalized-advantage-estimation card ("You will compute it by hand…, write…, and predict…"). I replaced it with one sentence in this lesson's terms about what a reader can now say from a move's advantage and ratio. The opener, the takeaway's ending and the headings do not follow the patterns the brief lists. The first section does not open with "We start on", the takeaway ends on the CartPole result rather than a corridor figure or a KL, and "the surrogate's error grows with the square" does not appear.

Headline and dek. The old headline ran 17 words and said "at the band's edge" where the reward stops only at the edge the advantage favours. It also left the lesson's finding, that ratios leave the band anyway, to the dek. The new headline, "PPO's clip removes the reward for leaving the band, and ratios leave it anyway", puts the subject and verb first and ends on the finding, in 14 words with no number. The new dek does not restate it. It gives the setting and the detail no other piece has: on CartPole-v1, a PPO built from the course's code takes ten epochs of minibatch steps per batch without a KL limit and lands within float32 rounding of SB3's update.

The three proof warnings stand on purpose. W-SENTENCE-DENSITY flags the TeX source of the cases equation. I fed the proof's own sentence splitter the page and it returned only that block. The two W-CITE-DENSITY sections hold only the lesson's own derivation and runs, which the series prompt exempts.

Little needed lifting. The draft already ran close to the voice guide: one step per sentence, the purpose before the step, and the agent as the subject.

## The experience

I viewed the page with nb preview and Playwright at 390 px and 1280 px in light and dark. Neither width scrolls sideways. I checked each SVG against the printed outputs. Fig. 2's L^CLIP label sat on its own line and moved clear of it. The text after the superscript in "L^CLIP under the true gain" was rendering raised and now sits on the baseline. Fig. 1's label in panel A crossed the line and moved below it. Table 1's headers were uppercased by the theme, which turned the ratio r into "R", the course's symbol for reward. The r and r A headers now keep their case. Fig. 4's caption now says panel B uses a logarithmic scale.

The ratios section stacked two 27-line output blocks before its chart. Fig. 4 now follows the paragraph it illustrates, and both outputs sit in one details element below the removal-test paragraph. The numbers stay in the prose and the chart.

Prose words on the rendered page, counted by the identity's rules: 2,232 with the six section headings, 2,161 without them, down from 2,283. I cut no further whole idea. What remains is the corridor case, the derivation, the SB3 reference run, the ratio measurement and its removal test, the commissioned bound and fairness paragraphs, and two problems, and the commission or the series prompt requires each of them.

What the page gives beyond its sources: it computes the clipped objective move by move on a case small enough to check by hand, shows that it peaks at the band edge next to the best policy and is not a lower bound on the true return there, and measures, in a PPO that reproduces SB3's update, how many ratios each update leaves outside the band with and without the clip. No source measures this on a discrete-action task. That matches the draft handoff's original-work sentence.

## Edits

- Headline, `<title>` and meta title rewritten: "PPO's clip removes the reward for leaving the band, and ratios leave it anyway".
- Dek rewritten in the page and the meta.
- Why this matters: the third part rewritten so it no longer copies the GAE card's shape.
- Orientation P1: the description of the earlier lesson folded into one sentence about the surrogate, and the link moved onto "switched corridor".
- Table 1: the caption names the minimum column, the header reads "min", and the r and r A headers keep their case.
- Orientation P4: "improvement" became "gain", "clipped terms" became "six minima", and the four-times clause was cut.
- Fig. 1: both curve labels now read min(r A, clip(r) A), panel A's label moved off the line, and the aria-labels were updated.
- Corridor: "below L" became "at or below L", the J-bound paragraph's first two sentences merged, and "Section 3's bound" became "the paper's bound on the unclipped objective".
- Corridor: "need no KL to stop" became "need no KL limit to stop".
- Fig. 2: the L^CLIP label moved clear of its line, the tspan baseline was fixed, and the caption was shortened.
- Corridor: the closing restatement was cut.
- PPO section: "reshuffling for each epoch" removed from the sentence citing Algorithm 1, and update's description now gives the fresh shuffle per epoch, split into two sentences.
- PPO section: the cross-reference to the vector-environment lesson's problem became a link on "restarting flags", and the duplicate reset-row sentence was cut.
- PPO section: the MuJoCo-settings sentence and its Table 3 citation were cut, and the defaults citation moved to "Every setting in ppo.py is a default of Stable-Baselines3's PPO", which now links the off-the-shelf lesson.
- PPO section: the orthogonal-initialization bullet shortened, and the reset-row sentence now reads "so its batch too holds only real moves".
- SB3 match: "moves some weight by 0.136" became "moves weights by up to 0.136".
- Ratios: Fig. 4 moved after the first paragraph, both ppo.py outputs moved into one details element, and the caption gained a log-scale note and now points to the outputs below.
- Ratios: the causal sentence now holds SB3's other settings fixed, the Engstrom sentence was narrowed to "often matched", and the SB3 docstring sentence was cut.
- Problem 2's answer: "Its clipped term" became "Its term in L^CLIP".
- Takeaway: the "so" chain rewritten so the KL-free reuse follows from the lost reward, "bounds L" became "is a lower bound on L, not on the return", and the ratio clause became its own sentence.
- clip_corridor.py: the terms() docstring and Part 1's last column header ("min") changed, the script was rerun and the printed listing and output replaced. The file was also copied into the writer's code folder.
- nb stamp run. Proof with links: BLOCK 0, WARN 3, PUBLISHABLE.

## Decision

approve: the argument holds, every figure reruns from the printed listings, and the remaining warnings are the two exempt citation sections and a TeX false positive.
