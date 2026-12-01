# Editorial review: reinforcement-learning/double-q-learning (editor/01)

## Correct

Thesis, from the draft alone: Q-learning's target takes the largest of several noisy estimates, which averages above the best action's value. A second set of estimates that picks nothing, and learned from samples the first never saw, values the picked action without that upward bias. Claims under it:

1. E[max] ≥ max E, strict when noise can reorder the estimates. The page derives it in one line. Held. One sentence was wrong as written: "any spread among their estimates puts the largest above −0.1" is false for a single draw (spread estimates can all sit below −0.1). Rewritten as an average.
2. The double estimator averages at most the best value when the valuing set is independent of the pick, and can average below it where values differ. Held against van Hasselt 2010, Section 2.2 and Lemma 1 (p. 3-4), read in the PDF.
3. In Example 6.7 Q-learning goes left in 93% of runs at its peak, Double Q-learning does not, and two tables fed the same samples match Q-learning. Held. I copied every listing out of the page into /tmp/claude-0/rl-editor/run/ (dqn.py from the published previous lesson, checked token for token against `nb history --show`). `uv run double_q.py` printed output identical to the page's, byte for byte (40 s on 4 cores). Every number in the prose matches that output. Fig. 1 and Fig. 2's dots and Fig. 3's lines sit within 0.12 px of the printed values. One plotting fault: Fig. 3's right panel put each "after the last episode" estimate at the window's midpoint, 4.5 episodes early. Moved to the window's end.
4. Double DQN uses the target network as a second set that is not independent, so the derivation promises nothing for it; on Atari it brought the estimates much closer to the returns; on CartPole the comparison did not settle. Held. `uv run double_dqn.py` runs as printed (52 s for 50,000 steps on one core), and `--target dqn --seed 0` reproduces `dqn.py --seed 0`'s estimate column exactly. I checked Fig. 4's caption ("medians over six seeds", flat lines from visited states) and the Go deeper claim about the lower rows against the AAAI Figure 3 caption and text (p. 2098). The page states no CartPole number, as the commission requires.

The long runs. I reran the writer's check on unseen seeds (10,000-11,999, 3,000 episodes). Mean Q(A, left) at 300/1,000/2,000/3,000 episodes: Double Q-learning −0.039/−0.117/−0.186/−0.231, Q-learning −0.029/−0.064/−0.090/−0.099. The page's wording did not cover this. It says the double estimator averages below the best value only where values differ, and that at B every action is a best action. A reader who raised EPISODES would see Double Q-learning settle further from −0.1 than Q-learning, at a state where the page predicts no bias. As a throwaway check I made both A's and B's actions uniformly random. Double Q-learning then sits at −0.103 after 3,000 episodes and Q-learning at +0.254. So the drift goes away when the agent no longer chooses which estimates get updated. That cause stays off the page, because the series rule needs a removal test on the page for a causal claim, and adding one would be a third result. The page now says, without numbers, that Double Q-learning falls well below −0.1 over a few thousand episodes, that the derived downward bias can't cause the drift, and that the lesson doesn't test what does. This adds a stated limit. It does not narrow any claim. (Van Hasselt 2010, Section 4.2, p. 7, describes the same selection effect for Q-learning under ε-greedy exploration. I did not cite it, because the page makes no causal claim.)

Citations. I opened every printed address. The source list's Source 2, https://incompleteideas.net/book/code/code2nd.html, fails TLS with a self-signed certificate (curl and Chromium both refuse it). No https copy of the authors' code page is reachable from here: www. fails the same way, and web.archive.org is blocked. The proof requires https, so no address could both pass the proof and land. I removed Source 2, along with the clause it supported ("as the authors' code does"). The page now says only that the book leaves the count open and the lesson uses 10. Nothing else rested on it. Sources renumber from five to four. The published n-step-returns lesson cites the same host over https. If the owner accepts that precedent, the orchestrator can restore the clause and the entry from the writer's draft. Source 1's MIT Press page returns 403 to curl, headless Chromium and WebFetch (bot blocking). It is the href every earlier lesson in the course uses, and I could not open it in an ordinary browser from here. The http cited-passage links to the book PDF and every other source address returned the document. In-page anchors #update-rules, #floor and #loss exist in the linked lessons.

Kinds: all four sources are marked primary, and each is the authors' own document for what it is cited for. Sutton and Barto are cited for their example, figure, naming and equation 6.10, not for owning double learning. Thrun and Schwartz are cited as the first statement for Q-learning, as the commission allows.

Headline, dek and headings against their documents: the headline now names no number. The dek's 93% is the printed 93.2 for episodes 21-30. "Ten" matches double_q.py. "Sutton and Barto's Example 6.7" matches the book, p. 134.

Smaller corrections: Fig. 4's alt text said Double DQN's estimate ends "slightly above" its line in Zaxxon. In the asset it ends near 3 against a line near 1.2, so the text now says above it, by far less than DQN's gap. In Go deeper, Theorem 1 also requires all true action values to be equal, and van Hasselt's Section 4.2 shows Double Q-learning's estimate, not "the double estimator". The nb-meta model field now reads "Claude Opus".

## Reads well

The old headline, "The largest of several noisy estimates overstates the best action's value on average", stated Jensen-level statistics this audience already holds. It named neither Q-learning nor the fix, and it ended on a qualifier. Under spec/headlines.md it gave a scope where the lesson has a finding. The new headline states the lesson's finding and the condition its removal test establishes: "A second table removes Q-learning's upward bias only if it learns from other samples." It avoids the recent molds: no numeric comparison, and not the "A <noun> <participle> <verb>" shape of the courier and progress-reward headlines. The old dek's job, Double Q-learning's mechanism, now sits in the headline. The new dek gives the case and its size, "The largest of ten noisy estimates sends Q-learning's agent to the worse move in up to 93% of runs of Sutton and Barto's Example 6.7." It opens with none of the recent dek molds ("Stripped of", "Changed one at a time on", "On <env>").

Very little prose had to go. I ran the placeholder test on every first and last sentence of each paragraph, section, card and caption. They carry their nouns. The takeaway had a bare "this" ("In Example 6.7 this sent"), now "the high target". The article's last sentence, "Double DQN's second set, the target network, is a recent copy of the first", left the reader to draw its conclusion. It now ends on the consequence: the target network is only partly independent of the online network. I found no borrowed clause from the voice guide's passages and no sentence lifted from the commission or briefs. The section headings are built differently from each other and from the recent record's numeric sentence-headings. Skimming the headings alone gives the argument's order. The draft's register sits close to the guide: purpose before step, short sentences, "we" for the shared run.

## The experience

I built the page with nb preview and captured it with Playwright at 390 px and 1280 px, in light and dark. Nothing scrolls sideways, and every equation and SVG fits at 390 px. In Fig. 3's right panel, the "Q(A, right) = 0" label sat on the line where Double Q-learning's curve runs along it, and the curve touched the text. The label moved to the right end, and that panel's legend moved up 8 units to make room. Fig. 4 is legible at desktop width. At phone width its axis numbers and Zaxxon legend are very small, but the caption names the colors, and the page needs only the gap between each curve and its flat line. I left it. At 390 px the new headline breaks at the hyphen in "Q-learning". That is cosmetic and I left it.

Prose on the rendered page by my count (cards, captions, legends, problems and summaries; no equations, code, output, SVG text, bands or sources) is about 2,080 words, under the 2,200 cut line.

What the piece gives beyond its sources: Sutton and Barto report Example 6.7 only as a share of left moves. The lesson opens one run's tables to show the max picking a lucky estimate and the second table revaluing it. It then adds a control neither source runs, two tables fed the same samples, which reproduces Q-learning's bias exactly. That matches the original-work sentence in the handoff. The lesson now also marks the one place its derivation stops matching the runs.

## Edits

- Headline (title tag, nb-meta title, h1) rewritten.
- Dek (nb-meta, dekline) rewritten.
- nb-meta model "claude-opus-5-5" changed to "Claude Opus".
- Largest-estimate section: "any spread among their estimates puts the largest above −0.1" became "any noise in their estimates puts the largest above −0.1 on average".
- Same-samples section: added two sentences on Double Q-learning's long-run fall below −0.1 and the lesson not testing its cause.
- Orientation section: removed "as the authors' code does" and its citation.
- Sources: removed Source 2 (Sutton's code page, self-signed https); renumbered citations 3-5 to 2-4.
- Fig. 3 right panel: points moved to the end of each ten-episode window; "Q(A, right) = 0" label moved to the right end; legend raised 8 units.
- Fig. 4 alt text: Zaxxon description corrected.
- Takeaway: "this sent" became "the high target sent"; last sentence rewritten to state that the target network is only partly independent.
- Go deeper 01: "the double estimator settling" became "Double Q-learning's estimate settling".
- Go deeper 02: Theorem 1's equal-true-values condition added.
- Ran nb stamp (words 4,379, sources 4, 19 min).

## Decision

approve: the argument holds, every listing reruns to its printed output, and the remaining faults were edits I could make from the record and the reruns.
