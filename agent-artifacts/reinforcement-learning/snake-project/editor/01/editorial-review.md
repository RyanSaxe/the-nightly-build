# Editorial review: reinforcement-learning/snake-project (editor/01)

## Correct

Thesis, from the page alone: once Snake passes check_env, play by hand and
three scripted baselines, and MaskablePPO stays at its defaults, the first
agents' surprise (greedy snakes circling beside visible food) is a question
about Snake's design, and changing one rule at a time across seeds answers it.

The claims under it:

1. A greedy board-view agent that returns to a state since its last meal
   repeats it until the 1,000-move limit. The limit cuts 876 of 1,600 greedy
   games, and every one of them had looped.
2. A 36-move hunger rule ends the laps and leaves the score where it was (9.4
   against 9.3, inside the 1.9 same-design split). The laps were a symptom of
   the missed food.
3. Centring the window on the head lifts the score from 9.3 to 23.9. The
   fixed-food removal test puts most of that (9.3 to 21.2) on the walls, head
   and body planes. Centring the food adds the last 2.7 and stops the laps.
   Seeds 8 to 15 repeat all three comparisons.
4. The head-view agents spend 6.5 to 7.8 moves per food against toward_food's
   5.0 and end about 27 cells long against 15.

All four held. I recomputed every number in the body, the captions and the
problems against `out_project.txt`, `out_baselines.txt` and
`out_project_8-15.txt`: ranges, means, the 876 and 7 limit counts, the 1.9
split, 14.6 / 1.9 for "nearly eight times", the moves-per-food quotients and
food + 3 for final length. I reran board seed 0 and head seed 0 alone, then
board seeds 0 to 3 and head seeds 0 to 3 four at a time with the subset command
the page now prints. All ten rows match the page's output digit for digit. The
writer's `rerun/` output is byte-identical to the page's, for both files.

Problem 1's answer predicts a crash-masked random policy. A throwaway run (100
evaluation games, `baselines.evaluate`) gave 4.6 foods and 147 moves a game
against 0.3 and 9, with toward_food unchanged at 12.36. The answer holds, but
its last sentence said random play "sits much closer to scripted play", and
4.6 against 12.4 is closer, not much closer. I replaced it with what that
baseline measures.

Causal sentences against fixed-food and the checks: "the pair of inputs
explains the laps and the smaller part of the score" stays inside fixed-food
(laps return on every seed, eats-beside falls to 0.13 to 0.55, score stays at
21.2). The split of the gain depends on the order the planes are centred, and
the reverse order was never run, so "In that order" became "Taken in that
order". "It isn't crashes into the next cell" rests on `checks/avoid.py`,
logged in the handoff. "The laps follow from how a greedy policy plays"
claimed more than its derivation shows: determinism explains why a lap lasts
once it starts, not why the agent enters one. I narrowed it to that. The
hunger section then opened with "What lets a lap last?", the same question in
other words, while asking a different one (why training does not punish a
lap). Reworded to say so. One weak point I left as written: the food plane's
2.7 on seeds 0 to 7 is only about 1.4 times the split. The page leans on seeds
8 to 15 (6.4) and on the lap and eats-beside differences, which are clear on
every seed, and does not claim the 2.7 alone as measured.

Breaks, with the fix:

- "MaskablePPO is sb3-contrib's PPO with action masking added." The Maskable
  PPO page (s1) says it is SB3's core PPO with masking added. Now
  "MaskablePPO, from sb3-contrib, is Stable-Baselines3's PPO …".
- Fig. 1's prose said the head "turns up instead of left". In the figure the
  head reaches the food's row moving up from (2, 1) and goes on to (0, 1), so
  it keeps going up. Fixed.
- Why this matters said earlier lessons "built a test for each" of bugs,
  settings and design. Holding settings fixed is a control, not a test. Now
  "showed how to tell the three apart".
- The takeaway said check_env, play by hand and the baselines "ruled out"
  Snake's bugs. Checks find bugs and cannot prove there are none. Now "finding
  no bug in Snake".
- The heading "snake.py makes six choices" counted choices the section does
  not list as six (board, start, mask, reward, ending, food, observation).
  Retitled to the step the section establishes.
- "No baseline scores differently" did not say under what. Now "under the
  rule".

Headline, dek and headings against their owners: 9 to 24 foods (9.3 to 23.9,
seeds 0 to 7), the 6 × 6 board and the 36-move rule all match the output. The
headline says the snake circles "until the window it sees moves with its
head". Fixed-food circles with every plane but the food centred, so the
headline holds only for the whole window, which is the head design it names. I
kept it.

Citations. I opened every `href` as printed. Twelve land on the cited page:
Jones, the two arXiv abstracts, the four Gymnasium 1.4.0 pages, the Jumanji
documentation, both puffer.ai pages, and the v2.9.2 SB3 and sb3-contrib pages.
The Wei et al. DOI resolves to its IEEE Xplore record, which is gated, as the
source note says. This session's proxy refuses the four github.com addresses
with its own 403. I confirmed each path at its ref through
raw.githubusercontent.com: Hungry Geese on master, PufferLib 5.0 `snake.h`,
sb3-contrib v2.9.2 `ppo_mask.py`, and Jumanji v1.1.2 `env.py` and
`snake.yaml`. The Jumanji `href` is a tree URL for the package, and its
locators name the files inside it.

I read past each quoted passage: Jones's "Work from a reference
implementation" (use it out of the box, then one small change at a time) and
"Performance is noisy" (hyperparameters, architecture or the environment);
Suarez's section 7 ("position data … egocentric when possible"); the Gymnasium
1.4.0 note on distinct observation and info objects; the time-limits
tutorial's Termination section; the SB3 tips on defaults; Jumanji's 12 × 12
and 4,000-step registration; the third-party list, which has no Snake;
`snake.yaml`, where 200 × 500 × 20 × 128 is 256 million; PufferLib's 11 × 11
crop and its neck redirect. Each supports what the page cites it for.

`data-nb-kind`: all 17 are primary, and each is the owner's own document:
maintainers' documentation and source, papers describing their own
environments, and Jones's and Suarez's own advice. Nothing secondary is
counted as independent.

## Reads well

Went:

- Table 1 (about 140 words). The prose ran about 2,440 words against the
  template's guide of about 2,200, and the table surveyed published rules that
  the main idea does not use. The comparison survives as one cited sentence
  and in each place the page sets its own choice against a published one:
  Jumanji's board and budget, Wei's start, Jumanji's body-order plane,
  AlphaSnake's step limit, Hungry Geese and Wei on hunger, PufferLib's crop.
  Jumanji's wider mask moved into Problem 1, whose question already worked
  through it. The body sentence repeated the problem.
- "The moves are numbered clockwise from up, as on earlier lessons' grids."
  The code comment says the same, and the claim about earlier lessons was
  unchecked.
- "These runs don't show how they avoid the pockets that box toward_food in."
  A paragraph's closing sentence guessing at a mechanism the runs do not
  measure. It was also the second "These runs don't show" in two sections.
- "against about 15", "Other Snakes punish hunger" and "This lesson runs it on
  Snake": each repeated or announced the sentence beside it.

Rewritten where the point was the article's own:

- "With the learner fixed, seed 3's laps are a question about Snake that the
  laps alone can't settle" said two opposite things in one sentence. It now
  says the laps alone don't show that the design is at fault.
- The moves-per-food paragraph opened by narrating Fig. 3. It now opens with
  its finding.
- "so the laps were a symptom" now names what they were a symptom of.
- The head-view heading stated a fact about the design ("food beside the head
  is a single input"). It now states the section's finding, so the headings
  read as the argument.
- The head-view result paragraph dropped its range of foods, keeping the mean
  and the gap against the split.

Briefing and voice guide: no leaked instruction found. "A 4-vCPU cloud
container and not a laptop" follows the commission's wording, but it is the
article's own fact, and the commission requires it on the page. No phrasing
from the quoted passages appears.

Recent record: the headline names no method. The dek does not open "On
<environment>" and ends without a comma clause. Why this matters closes on
tracing the circling, and the takeaway on the food plane's frame. None of the
listed recurring phrases appear. I kept the dek.

Register: the draft sits close to the voice guide. Where it ran flat it was
from density of numbers in the result paragraphs, not thin explanation.

## The experience

I built the page with `nb preview` and captured it with Playwright at 390 and
1,200 px, light and dark. There is no horizontal overflow at either width.
Fig. 1 matches the loop the handoff's `figures.py` check reports (enters at
move 5, period 6, food at (1, 0)). Fig. 2 matches `observe`. Fig. 3's 43
points match the printed rows and baselines, and its caption's note on laps
stretching board-view moves per food is a label, not an interpretation. Labels
read clearly in both themes. The legend has an uneven gap between "hunger" and
"head view", which is cosmetic.

The page lost Table 1, which scrolled sideways on a phone. It gained a run-time
statement it can stand behind. The old sentence gave only the total, "30 to 38
minutes in two runs", using "runs" for two different things. The page now
gives each run's time as measured here: about 3 minutes alone on one core, and
3 to 4.5 minutes with four side by side. It keeps the 30 to 38 minute total,
names the machine, and prints `uv run project.py 0-3 head` as the way to run a
subset. I ran that command exactly as printed.

Length: about 2,290 words of prose on the rendered page by the identity's
definition, down from about 2,440. `nb stamp` counts 5,839 of 6,000 words, down
from 5,994. That is still about 4 percent over the guide. A project lesson may
carry three measured results, the baselines and a comparison of play, and the
remaining units are commissioned: Fig. 3 is the only chart of the runs and the
page's answer to "show what the agent learned".

What the piece gives beyond its sources: no source measures a Snake design
choice across seeds. This page shows, on a Snake that has been checked, that a
known-good learner's laps beside visible food come from where the food plane
is drawn relative to the head, that a hunger rule only hides them, and that
centring the other planes carries most of the score. The handoff's
original-work sentence says the same. I read the handoff at the start for its
rerun commands, so this comparison was not blind. I wrote my sentence from the
finished page.

Proof after `nb stamp`: BLOCK 0, WARN 1. The warning is W-CITE-DENSITY on
`loops`, a derivation plus the lesson's own runs, which the series allows. The
moves-per-food warning cleared once Problem 1 carried its citations.

## Edits

- Fig. 1 prose: "turns up instead of left" → "keeps going up instead of turning left".
- Orientation: "MaskablePPO is sb3-contrib's PPO" → "MaskablePPO, from sb3-contrib, is Stable-Baselines3's PPO".
- Orientation: replaced "With the learner fixed, seed 3's laps are a question about Snake that the laps alone can't settle" with "Even with the learner fixed, the laps alone don't show that Snake's design is at fault".
- Heading "snake.py makes six choices and passes its checks" → "snake.py passes its checks before any training".
- Cut Table 1 and its caption. Replaced its lead-in with a cited sentence on how published Snakes differ (s5 to s10, in first-citation order).
- Cut "The moves are numbered clockwise from up, as on earlier lessons' grids".
- Moved Jumanji's wider mask and random baseline from the snake.py section into Problem 1's question, with their s6 and s11 citations.
- Run-time paragraph: per-run time measured here, the total kept, and the subset command `uv run project.py 0-3 head`.
- Loops: "The laps follow from how a greedy policy plays" → "A greedy policy explains why a lap, once begun, lasts until the limit".
- Hunger: "What lets a lap last?" → "Why doesn't training punish a lap?"; folded "Other Snakes punish hunger" into the Hungry Geese sentence.
- Hunger: "no baseline scores differently" → "no baseline's score changes under the rule".
- Hunger: "so the laps were a symptom" → "so the laps were a symptom of the misses", with "agents" plural.
- Head-view heading → "The head view's gain comes mostly from centring the walls, head and body".
- Head-view results: dropped the 21.0 to 29.2 range, keeping the 23.9 mean.
- Removal test: "In that order" → "Taken in that order".
- Moves per food: paragraph now opens with its finding; cut the duplicate "against about 15" and the closing sentence on pockets.
- Problem 1 answer: last sentence now says what a crash-masked random baseline measures.
- Why this matters: "built a test for each" → "showed how to tell the three apart"; merged "This lesson runs it on Snake" into the next sentence.
- Takeaway: "With Snake's bugs ruled out by …" → "With check_env, play by hand and three baselines finding no bug in Snake, …".
- Rebuilt with `build_article.py`, reran `nb stamp`, then the exact proof command (BLOCK 0). No change to any script or output.

## Decision

approve. The argument holds, and every fault I found was one I could fix from
the record and the runs.
