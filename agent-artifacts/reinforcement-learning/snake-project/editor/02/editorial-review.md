# Editorial review: reinforcement-learning/snake-project (editor/02)

## Correct

The handoff's main-idea sentence: "Once bugs are ruled out and a known-good
learner is held fixed, each training surprise is a question about the
environment's design, answered by changing one choice across seeds."

The reader's restatement has the procedure (rule out bugs, then change one
design choice at a time against the 1.9 split) and every finding. It leaves out
the premise that makes the procedure work: the learner is known to work, so
with its settings fixed a gap between designs is evidence about the design. The
reader names Why this matters' "Andy Jones calls this working from a reference
implementation" as muddled (place 6), and that sentence is where the page named
the premise. That is a mismatch, so the page changed there. Why this matters now
says that starting from a learner known to work and changing one thing at a
time is what Jones's guide calls working from a reference implementation, and
that a change beyond the split is then evidence about the design. The
main-idea sentence itself still describes the page, so it stands.

The claims under it after this round:

1. A greedy board-view agent that returns to a state it held since its last
   meal repeats it until the limit. The limit cuts 876 of 1,600 greedy games,
   every one of which had looped, and the sampled policy reaches it in 7.
2. A 36-move hunger rule ends the laps and leaves both the score (9.4 against
   9.3) and the missed food where they were.
3. Centring the window on the head lifts the score to 23.9 and nearly ends the
   laps (3 games of 800). Putting the food plane alone back on the board brings
   back the laps and the misses and keeps most of the score (21.2).

Breaks this round, each with its fix:

- "The rule ended the laps without teaching the agents to take that food, so
  the laps were a symptom of the misses" (reader place 3). It drew a cause from
  a correlation, and the board-view rate it relied on was not on the page. The
  printed eats-beside shares cannot supply that rate: for the board view and
  fixed-food they count each lap's miss once per lap. I reran the writer's
  `checks/percell.py` on the saved models, which also counts each distinct
  state once. Seeds 0 to 7: board 0.68, hunger 0.66, fixed-food 0.70, head 0.90.
  Seeds 8 to 15: 0.65, 0.63, 0.67, 0.90. The board and head figures match the
  writer's logged check. The outputs are in
  `code/checks/out_percell_0-7.txt` and `code/checks/out_percell_8-15.txt`. The
  hunger rule left the per-state rate where the board view has it, so the
  section now ends "The rule ended the laps and left the misses", with the
  comparison given without its numbers, as the series asks for checks.
- fixed-food's "food beside the head is eaten on only 0.13 to 0.55 of chances"
  is what `project.py` prints, but lap repeats dominate it, so it counted the
  laps reported in the same sentence a second time. I replaced it with the
  per-state result: about as often as the board view, less often than the head
  view. The removal test now covers the misses as well as the laps.
- "Centring the food too adds the other 2.7" was credited without comment,
  though 2.7 is 1.4 times the 1.9 split (reader place 5; editor/01 named this
  and left it). The page now says 2.7 is too close to the split on seeds 0 to 7,
  and that on seeds 8 to 15 the food plane's share clears the split and is
  still the smaller part (6.4 against the other planes' 9.6, from
  `out_project_8-15.txt`; the page gives the conclusion only). This narrows the
  claim to what the runs support, and the page says where the reporting is
  thin.
- The reverse order, centring only the food, was never run, and the course has
  taught that interacting changes need both orders. The page now says it was
  not run and links the one-change lesson's section on interaction. The
  takeaway's "Most of that came from centring the walls, head and body" gave an
  order-dependent credit as fact. It now states the measured score: "With the
  food plane left fixed to the board, centring the other planes reached 21."
- "Circling costs only the discount on the next meal" (reader place 1)
  implied that the wait was too weak a signal to learn from, and no run shows
  that. The hunger section now says only what the design does: a move that
  neither eats nor crashes pays 0, the cut adds the critic's discounted value of
  the last state and so costs nothing, and passing the food costs only the wait
  for the next meal. The hunger rule then tests whether a charge changes
  anything. That narrows the claim to the design's arithmetic.
- "It isn't crashes into the next cell, which agents of every design avoid on
  almost every move that offers a safe one" went (reader place 4). The main
  idea does not use it and the reader could not check it. `checks/avoid.py`
  and its result stay in the handoff.

I recomputed every number I moved or added against `out_project.txt` and
`out_project_8-15.txt`: the 3 limit games in 800 (all head seed 2), starvation
in 1 to 49 games of 100, fixed-food's 9 to 40 limit games, 21.2 against 23.9,
9.3 to 21.2 and the remaining 2.7, 6.4 and 9.6 on seeds 8 to 15, 876 and 7. The
head-view minimum, 21.0, beats `toward_food`'s 12.4. Board seeds 1 and 3 (12.0,
12.1) fall below it and seed 13 (12.5) above, so "all but seed 13's lose to
`toward_food`" holds.

Code. `baselines.py` printed "eats beside" as one header over one column (reader
place 10). It now prints "eats" over "beside", as `project.py` does. I reran
`uv run baselines.py`, and its numbers came back identical. `out_baselines.txt`
holds the new output. `figures.py` redraws all three SVGs byte for byte as
before.

Citations. No `href` changed, so editor/01's check of every printed address
still holds. The sb3-contrib `ppo_mask.py` citation (collect_rollouts, lines
249–258) moved from the snake.py section to the hunger section, cited for the
same bootstrap. The cut passages were the only uses of Jumanji's `snake.yaml`,
`env.py` lines 44–45 and 292, and the Jumanji paper's Appendix C.1, so those
locators came off the source list. The sources are renumbered by first
citation, and the Jumanji paper is now 17. Every `data-nb-kind` is unchanged,
all primary.

Headline, dek and headings. The headline and dek are unchanged and still hold.
The two new headings match the output. "Every agent beats toward_food once the
window moves with the head" rests on the head-view minimum of 21.0. "The laps
return when the food plane alone stays fixed to the board" rests on fixed-food's
9 to 40 limit games per agent against the head view's 0 to 3.

## Reads well

What I did with each place in the reader check:

1. Bootstrapping, in the snake.py and hunger sections (the worst place). I cut
   it from the snake.py section, where the truncation link to the
   termination lesson remains. In the hunger section I added a link and a
   clause. "Critic" links to one-step actor-critic and is defined as the
   network MaskablePPO trains beside its policy to estimate each state's value.
   The cut's bootstrap links to the generalized advantage estimation lesson's
   section showing Stable-Baselines3's PPO doing it. "Circling costs only the
   discount" was replaced as described under Correct. Both lessons join the
   Background band.
2. "Critic" in Problem 2. The hunger section now defines and links it, so the
   problem stands as written.
3. "So the laps were a symptom of the misses." Replaced with the per-state
   comparison and "The rule ended the laps and left the misses."
4. The unexplained larger gain and the crash claim. I cut the crash clause. One
   sentence still says the runs don't explain the gain, which the series
   allows. The old heading put this unexplained part first. The section is now
   split, and its two headings lead with the head view's score and the removal
   test's finding.
5. One order measured, seeds 8 to 15 without meaning, 2.7 against the split.
   All three are now stated on the page, as described under Correct.
6. "Andy Jones calls this working from a reference implementation." Rewritten
   to say what Jones calls it, and who he is: the author of a guide to
   debugging reinforcement learning.
7. Fig. 3's "a printed row's moves" and the sampled policy. The caption now
   defines moves per food in its own words. The paragraph that introduces
   `project.py` now says each run's sampled policy is scored too, and what that
   policy is.
8. "The planes leave out the body's order, which Jumanji keeps as a fifth
   plane." Cut. The reader could not say why it was there, and nothing used it.
9. The reward range. "Reward scale" now links to the section of the PPO
   implementation-details lesson where rewards 100 times larger cost PPO's
   defaults most of their return. I added no sentence, because the main idea
   does not need the reason.
10. The baselines header and the two shares. The header was fixed as described
    under Correct. The prose now defines both shares and says that `cycle`
    never looks at the food, so its shares come from its route alone.

Sections and passages the reader could skip:

- The moves-per-food section. I cut it with its results: 6.5 to 7.8 moves per
  food, three moves in four closer, 27 cells long. Fig. 3 stays and moved into
  the removal-test section. There it shows the removal test: fixed-food runs
  score almost as high as the head view's and sit farther right, where their
  laps add moves. It is also the page's only chart of every run.
- Jumanji's 256-million-step budget and AlphaSnake's 1,200-step limit. Both
  cut. The 1,000-move limit's reason now rests on `cycle`'s 298 moves alone.
  The page no longer mentions a larger board, so it owes no cost for one.
- The snake.py listing and the play output. Kept. The series requires every
  file that a listing imports to be printed in full, and `baselines.py` and
  `project.py` import `snake.py`. The play output is the by-hand check the
  commission requires.
- The run times. Moved inside the `project.py` details element and tightened.
  They stay on the page, as the commission requires.

Results the reader found without meaning:

- Moves per food, closer moves and final length: cut with their section.
- Seeds 8 to 15: the page now says what they change.
- "The limit cuts 3 of their 800 games": now ends "so the laps are nearly
  gone". Seed 2's 70 full boards went, because the argument never used them.
- Starvation in 1 to 49 games: now follows "A lap without food now ends in
  starvation within 36 moves", which says what the deaths replaced.
- fixed-food's 0.13 to 0.55: replaced with the per-state comparison.
- The board view's 2.0 to 12.5 and seed 13: `toward_food` is now glossed as a
  rule that does no more than step toward the food, and the 876 cut games are
  tied to seed 3's laps.

I read every new sentence's first and last words out of order and ran the
placeholder test on the new section endings. "The rule ended the laps and left
the misses" depends on its nouns. No new sentence repeats a briefing file or a
quoted passage. The new headings avoid the recent record's comma-and form and
differ from each other and from the hunger heading. The takeaway's last
sentence is unchanged.

## The experience

I built the page with `nb preview` and captured it with Playwright at 390 px and
1,200 px in light and dark. Neither width overflows. Fig. 3 now follows the
removal test's first paragraph, and its labels and legend read in both themes.
Figs. 1 and 2 are unchanged.

The page gained what the reader lacked: a definition of the critic and the
cut's bootstrap, a like-for-like measure showing that the food plane decides
the misses as well as the laps, and plain statements of what the 2.7 and the
untested order cannot show. It lost the moves-per-food section and the context
sentences the reader could skip.

Length. `nb stamp` counts 5,972 of 6,000, up from 5,839. By the identity's
definition (cards, body, captions, problems and their answers; no headings,
code, output, drawings, bands or sources), the prose is about 2,310 words. The
run-time note now folded inside the listing accounts for 55 of them. Editor/01
counted about 2,290 the same way. That leaves the page about 5 percent over the
guide. I cut one whole result, the moves-per-food comparison, and the context
passages the reader named. What remains over the guide is the explanation the
reader needed at the critic, the bootstrap, the per-state comparison and the
order, and the identity says not to shorten an explanation that stays.

What the page gives beyond its sources: on a Snake checked for bugs, with
MaskablePPO at its defaults, one-change runs and a removal test show three
things. The first agents' laps and missed food beside visible food come from
drawing the food plane on the fixed board. A hunger rule ends the laps without
touching the misses. Centring the other planes carries most of the score, for
reasons these runs leave open. The handoff's original-work sentence names the
same three findings, except that the misses are now part of what the food plane
explains. I had read the handoff for its commands before writing this, so the
comparison was not blind.

Proof after `nb stamp`, with the exact brief command: BLOCK 0, WARN 1. The
warning is W-CITE-DENSITY on `loops`, which is made of runs and a derivation, as
the series allows.

Did this response change the central explanation or rewrite a whole section?
The central explanation did not change. The page still explains the laps by
where the food plane is drawn relative to the head, tests that with the same
removal test, and leaves most of the score unexplained. Beneath it, the misses
are now part of what the food plane explains, and the hunger section no longer
draws a causal conclusion. No section was rewritten from scratch, but some of
the text is new and no reader has seen it:

- One section was cut: moves per food.
- The head-view section was split under two new headings. The second section
  holds the old removal-test paragraphs. In its first paragraph, one sentence
  was replaced and two were added. Its closing paragraph was mostly rewritten.
  Fig. 3 and the Problems moved in.
- In the hunger section, the first and third of its three paragraphs were
  rewritten. That includes the critic and bootstrap explanation at the
  reader's worst place.
- One sentence of Why this matters was rewritten, along with the clauses
  around it.

## Edits

- Why this matters: opening sentence now "A learner that works on other environments can still fail on a new one, through a bug, its settings or the environment's design."
- Why this matters: "removes them from any comparison" → "keeps them out of every comparison"; "then belongs to the design" → "is then evidence about the design".
- Why this matters: "Andy Jones calls this working from a reference implementation" → "Starting from a learner known to work and changing one thing at a time is what Andy Jones's guide to debugging reinforcement learning calls working from a reference implementation".
- Background band: row 04 adds "and why changes that interact are measured in both orders"; new rows 07 (one-step actor-critic) and 08 (generalized advantage estimation).
- snake.py section: cut the Jumanji 256-million-step sentence and its two citations.
- snake.py section: "range" → "reward scale", linked to ppo-implementation-details.html#cents.
- snake.py section: cut "and MaskablePPO bootstraps through it from the last state's value"; its citation moved to the hunger section.
- snake.py section: cut "The planes leave out the body's order, which Jumanji keeps as a fifth plane."
- snake.py section: the two-shares sentence replaced by definitions of eats beside and closer, and "cycle never looks at the food, so its two shares come from its route alone."
- snake.py section: cut the AlphaSnake 1,200-step sentence; "Here the limit is more than three times what cycle needs" → "The 1,000-move limit is more than three times what cycle needs to fill the board."
- `baselines.py`: header prints "eats" over "beside"; reran, `out_baselines.txt` replaced, numbers identical.
- Loops: added "It scores each run's greedy policy on the 100 evaluation games, and then its sampled policy, which draws each move from the policy's probabilities as training does."
- Loops: run-time paragraph moved inside the `project.py` details element and tightened; summary now "project.py, complete, with its run time and output".
- Loops: "and only seed 13's beats toward_food" → "All but seed 13's lose to toward_food, a rule that does no more than step toward the food."
- Loops: "The limit ends 876 of their 1,600 greedy games" → "Laps like seed 3's are common: the limit ends 876 of the sixteen agents' 1,600 greedy games."
- Hunger: "Why doesn't training punish a lap? … costs only the discount on the next meal." replaced by the zero reward, the critic (linked, defined), the cut's bootstrap (GAE lesson linked, sb3-contrib source cited) and "So the cut costs nothing, and passing the food costs the agent only the wait for its next meal."
- Hunger: "No game reaches the limit, and 1 to 49 … end in starvation instead" → "No game reaches the limit. A lap without food now ends in starvation within 36 moves, and starvation ends 1 to 49 of each agent's 100 games."
- Hunger: "With the food beside the head, they eat it on 0.60 to 0.72 of those moves" → "On moves with the food beside the head, the agents eat it 0.60 to 0.72 of the time".
- Hunger: the symptom sentence replaced by the per-state comparison with the board view and "The rule ended the laps and left the misses."
- Head view: heading → "Every agent beats toward_food once the window moves with the head".
- Head view: cut "seed 2's agent fills the board in 70 of its 100"; "The limit cuts 3 of their 800 games" → "The limit cuts only 3 of their 800 games, so the laps are nearly gone"; added "against the hunger agents' 0.60 to 0.72".
- New section `food-plane`, "The laps return when the food plane alone stays fixed to the board", holding the removal test.
- Removal test: "and food beside the head is eaten on only 0.13 to 0.55 of chances" → the per-state comparison with the board and head views.
- Removal test: "at 21.2" → "at 21.2 against the head view's 23.9"; added the sentence that reads Fig. 3.
- Fig. 3 moved from the cut section into the removal-test section; caption's second sentence → "Moves per food is a run's mean moves per game over its mean food per game."
- Removal test: "Taken in that order, centring the walls, head and body raises" → "Centring the walls, head and body first raises"; cut "and stops the circling".
- Removal test: added "On these seeds 2.7 is too close to the split of 1.9 to count as measured."; seeds 8 to 15 sentence now says the food plane's share clears the split and is still the smaller one.
- Removal test: added "The reverse order, centring only the food, was not run, and a change's credit can depend on which goes first", linked to one-change-at-a-time.html#interaction.
- Removal test: cut "It isn't crashes into the next cell, which agents of every design avoid on almost every move that offers a safe one."
- Cut the moves-per-food section (heading and paragraph); the Problems moved to the end of the removal-test section unchanged.
- Takeaway: "Most of that came from centring the walls, head and body." → "With the food plane left fixed to the board, centring the other planes reached 21."
- Sources: dropped the Jumanji source's `env.py` lines 44–45 and 292 and its `snake.yaml` locator, and the Jumanji paper's Appendix C.1 locator; renumbered sources by first citation.
- Saved the per-state check outputs as `code/checks/out_percell_0-7.txt` and `code/checks/out_percell_8-15.txt`.
- Rebuilt with `build_article.py`, reran `nb stamp`, then the exact proof command (BLOCK 0).

## Decision

approve. The argument stands, and every place the reader lost the thread is now
cut or explained from the existing runs and the course's earlier lessons.
