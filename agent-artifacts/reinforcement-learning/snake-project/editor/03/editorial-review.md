# Editorial review: reinforcement-learning/snake-project (editor/03)

## Correct

The handoff's main-idea sentence: "Once bugs are ruled out and a known-good
learner is held fixed, each training surprise is a question about the
environment's design, answered by changing one choice across seeds."

The second reader's restatement has the premise and the procedure. Bugs are
ruled out, the learner's settings are held fixed, and design changes are tested
one at a time against the same-design split. It also has every finding the page
reports. That matches the sentence, so the page did not need to change for the
restatement, and the sentence stands.

The claims under it after this round:

1. A greedy board-view agent that returns to a state it held since its last meal
   repeats it until the limit. The limit cuts 876 of 1,600 greedy games. I reran
   `checks/loopcheck.py board 0 16` on the saved agents, and every one of the 876
   has a repeated state (`code/checks/out_loopcheck_0-15.txt`). The sampled
   policy reaches the limit in 7 games, and no sampled board-view agent beats
   `toward_food`. The best scores 11.8 against `toward_food`'s 12.4.
2. A 36-move hunger rule ends the laps and leaves the score where it was (9.4
   against 9.3). Its agents still take food beside the head on only 0.60 to 0.72
   of their chances.
3. Centring the window on the head lifts the score to 23.9 and nearly ends the
   laps (3 games of 800). With the food plane left fixed to the board, some of the
   laps return and most of the score stays (21.2). On seeds 0 to 7 the food
   plane's share, 2.7, is too close to the split to count. On seeds 8 to 15 it is
   6.4 against the other planes' 9.6.

Breaks this round, each with its fix:

- Seeds 8 to 15 (reader place 1, the brief's top priority). The page said that
  `project.py` trains the later designs only on seeds 0 to 7, and then that
  seeds 8 to 15 "repeat all three comparisons". Both statements are true, but the
  page left out the run that reconciles them. `out_project_8-15.txt` comes from a
  second command, `uv run project.py 8-15 hunger head fixed-food`, which trained
  hunger, head and fixed-food on seeds 8 to 15. The opening sentence about
  `project.py` now begins "Run with no arguments". The seeds 8 to 15 sentence now
  names the second command and gives the board view's 7.4 on those seeds. It also
  gives the two shares the verdict rests on: 9.6 for centring the walls, head and
  body, and 6.4 for centring the food too. Those are 17.0 − 7.4 and 23.4 − 17.0,
  from the printed means in `out_project_8-15.txt` and `out_project.txt`. That
  output is not on the page, because it would put the page over the 6,000-word
  ceiling. The command is on the page, and the `project.py` listing's docstring
  shows that form of the command, so a reader can rerun it.
- The per-state rates (reader place 2). Editor/02 added "Counted once per
  state" from the off-page `checks/percell.py`. The page never defined the
  measure or gave its numbers, and the series asks that a claim about a cause be
  checkable from printed output on the page. Neither listing prints this rate. I
  cut both sentences. "The pair of inputs explains the laps and the missed food"
  is now "explains the laps". This is a narrowing, and the reporting behind it
  is not thin: the check exists (board 0.68, fixed-food 0.70, head 0.90 on seeds
  0 to 7, with the outputs saved in `code/checks/`). It cannot be read from the
  page, though, so the page no longer claims that the food plane decides the
  misses.
- "The rule ended the laps and left the misses." "Left" meant unchanged against
  the board view, which only the per-state rate showed. It now reads "ended the
  laps but not the misses". The hunger agents' printed 0.60 to 0.72 supports
  that on its own.
- "The circling returns" (fixed-food). The circling comes back only in part:
  fixed-food's 9 to 40 limit games per agent sit between the board view's 27 to
  88 and the head view's 0 to 3 (seeds 0 to 7, `out_project.txt`). The sentence
  now says "Some of the circling returns" and gives both comparisons.
- The headline (reader place 4, and the brief). "Until the window it sees moves
  with its head" credited the whole moving window. The removal test shows the
  laps coming back while three of the four planes move with the head, so the
  laps depend on the food plane. The headline now reads "A trained snake circles
  beside its food until its view shows the food relative to its head". That holds
  on both seed sets: fixed-food reaches the limit 8 to 62 times per agent on
  seeds 8 to 15, and the head view 0 to 6 times. The headline no longer touches
  the score. Why this matters' last clause now traces the circling "to whether
  the agent's view shows the food relative to its head" to match. The dek is
  unchanged. Its 9 to 24 is the measured board-to-head change, and it credits
  that change to recentring the whole view, which is what was changed.
- The takeaway's "centring the other planes reached 21" now ends "for reasons
  these runs leave open". The page body already says this. The takeaway had left
  it out, and the reader came away unsure what causes the gain.
- My own first wording of the eats-beside comparison said the hunger agents
  "don't lap". They do begin laps, and starvation ends them within 36 moves. The
  sentence now says starvation cuts their laps short. The per-state check
  supports "about once": the hunger agents' rate over every chance (0.65) and over
  distinct states (0.66) barely differ.

I checked every number I moved or added against the printed outputs: 7.4, 9.6,
6.4 and "more than three times the split" (6.4 / 1.9 = 3.4); 27 to 88 and at
most 3; 876 of 876 from the rerun; the sampled board-view maximum of 11.8 against
12.4. No `href` changed, so editor/01's check of every printed address still
holds. Cutting the Gymnasium 1.4.0 sentence left the release notes uncited, so
that source came off the list, and sources 14 to 17 became 13 to 16 in
first-citation order. Every `data-nb-kind` is unchanged, all primary.

## Reads well

What I did with each place in reader check 2:

1. Seeds 8 to 15 for designs trained only on seeds 0 to 7. Corrected, as
   described under Correct. The page now names the second run and gives the
   numbers the verdict rests on.
2. "Counted once per state." Cut in both places, with the claim it supported
   narrowed.
3. Mismatched comparisons for "eats beside". The board view's own rate is now
   gone from the prose, along with the per-state sentence. The head-view
   paragraph now says why the hunger agents are the comparison. They see the
   board view, and starvation cuts their laps short, so their share counts each
   miss about once, which the board-view agents' share does not.
4. The mechanism that covers the laps but not the score. The page's account is
   now consistent from the headline to the takeaway. The food plane's place
   explains the laps and the smaller part of the score, and the runs leave the
   rest unexplained. The headline was narrowed and the takeaway now carries the
   open question. No explanation was added that the runs cannot support.
5. The split from two groups. Corrected. "Which a change has to beat clearly"
   named a standard the page never stated. The sentence now says that two groups
   give only one gap, that more groups could only widen the range, and so that a
   change counts here only when it beats 1.9 several times over. That is the rule
   the page was already applying: 0.1 inside, 2.7 too close, 6.4 and above
   measured. It is now written down, so no new standard came in.
6. "Every game the limit cut had done this." Corrected to say how it was found:
   replaying the saved agents finds a return in every one of the 876 cut games.
   I reran the check to confirm it.
7. "Egocentric". Replaced with plain words: Suarez "advises measuring positions
   from the agent where possible". The evidence record gives this as a
   paraphrase, not a quotation, and the citation still points to the same
   advice.
8. Baseline columns. The sentence that defines eats beside and closer now also
   says that food and moves are means per game and that sd is food's standard
   deviation.

Sections the reader could skip:

- The paragraph after Fig. 1. I cut its one sentence that restated Why this
  matters ("So the project rules out bugs first...") and folded its condition
  into the next sentence. The rest stays. It carries the citations the
  commission requires for MaskablePPO's construction, Jones on reference
  implementations and on hyperparameters, and the SB3 caution about defaults. It
  also keeps the caveat that a failure every design shares could still come from
  the defaults.
- snake.py. I cut the Gymnasium 1.4.0 sentence, which the reader could not
  place. Its point is in `observe`'s docstring in the listing. The rest stays.
  The commission requires the design reasons and the play-by-hand check, and the
  series requires the listing because `baselines.py` and `project.py` import it.
- The baselines. Kept. The commission requires baselines measured before
  training. `random_move` and `toward_food` appear in Fig. 3 and Problem 1, and
  `cycle` sets the limit and is the automaton bug check.
- The hunger section. Kept. It is the plainest instance of the main idea: a
  design explanation (nothing charges hunger) tested by one change and found not
  to move the score.

Results without meaning:

- The sampled policy. Its 7 limit games are the removal test for the greedy
  derivation. The sentence now adds that no sampled board-view agent beats
  `toward_food`, so leaving the laps does not fix the play. That is the hunger
  result again, from another direction. I added nothing on how to read greedy
  scores, since the page scores the greedy policy throughout, as the lesson that
  introduced it does.
- Starvation in 1 to 49 games. Cut. The argument uses only the fact that
  starvation replaced the limit, and the page still says that.
- Fixed-food's 9 to 40. Now set against the board view's and the head view's
  counts.
- Seeds 8 to 15 without numbers. Now numbered.
- The per-state results. Cut.
- The Gymnasium 1.4.0 test. Cut.

I read the first and last sentence of every changed paragraph out of order and
ran the placeholder test on each new sentence. "The rule ended the laps but not
the misses", "for reasons these runs leave open" and "Some of the circling
returns" all depend on their nouns, and each states something the runs show.
No new sentence takes clause order from a briefing file or a quoted passage. The
new headline keeps the old one's subject and verb. Recent headlines name a
method and state a mechanism, and this one states what the project found about
Snake's design, as the commission asks.

## The experience

I built the page with `nb preview` and captured the three changed sections with
Playwright, at 390 px in light and at 1,200 px in dark. Neither width overflows.
The new inline command in the removal-test paragraph wraps on a phone. No figure
changed.

The page gained an account the reader can check line by line. It now says which
run produced the seeds 8 to 15 result and what that result is, how strictly the
split is applied and why, and how much of the circling comes back without the
centred food. It lost two unchecked per-state sentences, the starvation range and
the checker sentence.

Length. `nb stamp` counts 5,996 of 6,000, up from 5,972. By the identity's
definition (cards, body, captions, problems and their answers; no headings, code,
output, drawings, bands or sources), the prose is about 2,330 words. Counted the
same way, the page was 2,305 before this round. The page stays about 6 percent
over the guide. The words added this round are the explanations the reader asked
for at places 1, 3, 5 and 6, and the identity says not to shorten an explanation
that stays. To pay for them I cut the passages the reader could not use.

What the page gives beyond its sources: on a Snake checked for bugs, with
MaskablePPO held at its defaults, one-change runs and a removal test show three
things. The first agents' laps come from drawing the food on the fixed board. A
hunger rule ends the laps without lifting the score. Most of the head view's gain
comes with the walls, head and body centred, for reasons the runs leave open. The
handoff's original-work sentence names the same three separations. I had already
read the handoff for its commands, so the comparison was not blind.

The headline, reread last as the page's largest claim, now says only what the
removal test shows on both seed sets.

Did this response change the central explanation or rewrite a whole section? No
section was rewritten. The central explanation narrowed: the food plane's place
is now credited with the laps and no longer with the misses. Everything else is
sentence-level correction or cutting.

Proof after `nb stamp`, with the exact brief command: BLOCK 0, WARN 1. The
warning is W-CITE-DENSITY on `loops`, which is made of runs and a derivation, as
the series allows.

## Edits

- Headline (title element, nb-meta title, h1): "…until the window it sees moves with its head" → "…until its view shows the food relative to its head".
- Why this matters: "to where the agent's view of the board is centred" → "to whether the agent's view shows the food relative to its head".
- Orientation, paragraph after Fig. 1: cut "So the project rules out bugs first, then changes one design choice at a time with the settings fixed."; next sentence now opens "With bugs ruled out and the settings fixed, a gap between two designs belongs to the designs…".
- snake.py section: cut "Version 1.4.0 added a test that reset and step return new observation and info objects every time, which a Snake that edits one board array in place would fail." with its citation.
- Baselines paragraph: added "food and moves are means per game, sd is food's standard deviation," before the definition of eats beside.
- Loops, first paragraph: "project.py trains" → "Run with no arguments, project.py trains".
- Loops: "That gap of 1.9 is the same-design split, which a change has to beat clearly to count as measured." → "That gap of 1.9 is the same-design split. Two groups give only one such gap, and more groups could only widen the range, so here a change counts as measured only when it beats 1.9 several times over."
- Loops: "Every game the limit cut had done this." → "Replaying the saved agents finds such a return in every one of the 876 games the limit cut."
- Loops: the sampled-policy sentence split; now ends "Only 7 of its 1,600 games reach the limit, yet no board-view agent beats toward_food while sampling."
- Hunger: cut ", and starvation ends 1 to 49 of each agent's 100 games".
- Hunger: cut "Counted once per state, so that a lap's repeated misses count as one, the board-view agents take it about as often."
- Hunger: "The rule ended the laps and left the misses." → "The rule ended the laps but not the misses."
- Head view: "advises keeping positions egocentric where possible" → "advises measuring positions from the agent where possible".
- Head view: "against the hunger agents' 0.60 to 0.72." → "against 0.60 to 0.72 for the hunger agents. Those agents see the board view, but starvation cuts their laps short, so unlike the board-view agents' share, theirs counts each miss about once."
- Removal test: "The circling returns: the limit ends 9 to 40 of each agent's games." → "Some of the circling returns: the limit ends 9 to 40 of each agent's 100 games, against 27 to 88 for the board view and at most 3 for the head view."
- Removal test: cut "Counted once per state, these agents take food beside the head about as often as the board-view agents, and less often than the head-view agents."
- Removal test: "explains the laps and the missed food, and only the smaller part" → "explains the laps, and only the smaller part".
- Removal test: "Seeds 8 to 15 repeat all three comparisons, and there the food plane's share clears the split and is still the smaller one." → "A second run, uv run project.py 8-15 hunger head fixed-food, trains the three later designs on seeds 8 to 15, where the board view averages 7.4. There centring the walls, head and body adds 9.6, and centring the food too adds 6.4, more than three times the split."
- Takeaway: "centring the other planes reached 21." → "centring the other planes reached 21, for reasons these runs leave open."
- Sources: removed the Gymnasium 1.4.0 release notes (formerly 13); renumbered 14–17 as 13–16 in text and list.
- Saved the loop-check rerun as `code/checks/out_loopcheck_0-15.txt`.
- Rebuilt with `build_article.py`, reran `nb stamp`, then the exact proof command (BLOCK 0).

## Decision

approve. The argument stands, the seed contradiction and the headline are
corrected, and every place in the second reader check is now cut or corrected
from the existing runs.
