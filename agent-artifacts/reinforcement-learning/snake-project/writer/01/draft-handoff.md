# Draft handoff: reinforcement-learning/snake-project (writer 01)

## Main idea (29 words)

Once bugs are ruled out and a known-good learner is held fixed, each training
surprise is a question about the environment's design, answered by changing one
choice across seeds.

## Original work

The article builds a Snake out of the published versions' disagreements, then
turns its first agents' surprise (greedy snakes circling beside visible food
until the time limit) into one-change experiments and a removal test. Together
they separate the rule that let the laps last (nothing punishes hunger), the
input that caused them (where the food sits relative to the head) and the planes
that carry most of the score (walls, head and body relative to the head). No
source measures any of this.

## Proof

Exact brief command, after `nb stamp`: `BLOCK: 0`, `WARN: 2`, links checked.

- `W-CITE-DENSITY` on `loops` and `moves-per-food`, left on purpose. Both
  sections are made of the lesson's own printed runs and one derivation (why a
  greedy policy repeats a state forever between meals). The series prompt says
  such sections need no citation.

Length: `nb stamp` counts 5,994 words against the 6,000 ceiling, so there is no
room to add without cutting. By the identity's definition (cards, body,
captions, table cells, problems; no code, output, bands or sources) the prose is
about 2,400 words, over the ~2,200 guide. It carries three measured results
(hunger rule, head view, the fixed-food removal test), the baselines and the
learned-play comparison, which the commission allows for a project. If the
editor cuts, the cheapest whole unit is Table 1 (about 150 words), whose
alternatives the prose could name in two sentences.

## Code and outputs

Everything is in `.nb-work/reinforcement-learning/snake-project/code/`.
`build_article.py` fills `article_src.html` with the listings, their printed
outputs and the SVGs in `figs/`, then writes the article. After any edit to the
template or the code, rerun it and then `nb stamp`, since a rebuild overwrites
the stamped fields. `figures.py` redraws the three SVGs from `runs/` and the
printed outputs.

- `printf 'a s s a a a a' | uv run snake.py play`: check_env on all four designs,
  then play by hand. Output on the page.
- `uv run baselines.py`: the three baselines. Output on the page.
- `uv run project.py`: the 40 runs on the page. Every number in the body comes
  from these three outputs or rounds one. Moves per food is a printed row's
  moves divided by its food. Final length is food + 3.
- Rerun: `code/rerun/` holds a clean second run of `project.py` from copies of
  the final files. Its output is byte-identical to the page's `out_project.txt`,
  and the seeds 8 to 15 rows match too. Wall time was 37 min 42 s the first time
  and 30 min 26 s the second. The page says "30 to 38 minutes in two runs" on
  the 4-vCPU cloud container and names it as not a laptop. `explore/` holds an
  earlier run of board, hunger and head on seeds 0 to 7, in an older column
  format, whose numbers match the final run exactly.

## Seed and removal checks (rerun from `code/`)

1. New seeds for every comparison: `uv run project.py 8-15 hunger head
   fixed-food`, saved in `out_project_8-15.txt`. Compare against board seeds 8
   to 15 (7.4) in the main output. hunger 8.2 (+0.8, inside the 1.9 split), head
   23.4 (+16.0), fixed-food 17.0 (+9.6). Centring the food adds 6.4 on these
   seeds against 2.7 on seeds 0 to 7. The conclusions hold. On these seeds the
   food plane's share of the head view's gain is larger but still the smaller
   part. The page says this without the numbers. fixed-food's loops come back
   on these seeds too: the limit ends 8 to 62 games per agent, and eats-beside
   is 0.13 to 0.47.
2. Removal test, on the page: `fixed-food` (`food_view="board"`). The first
   explanation (food beside the head is a pair of inputs in the board view)
   predicted that the head view's gain would vanish. It didn't: 11.9 of 14.6
   survived. So the page credits the pair of inputs with the laps and the
   smaller part of the score only, and says the rest is unexplained.
3. The case that explanation fits worst, for the remaining gain: might centring
   walls and body help by avoiding crashes into the next cell? `uv run
   checks/avoid.py board,hunger,head,fixed-food 0 8` says no. Every design avoids
   an available crash on 0.985 to 1.000 of such moves (board 0.997 to 1.000,
   fixed-food 0.997 to 1.000). The page says so without numbers.
4. Loops: `uv run checks/loopcheck.py board 0 16`. All 876 board-view games cut by
   the limit had returned to an earlier state (876 of 876), as the page says.
5. Cells: `uv run checks/percell.py board,head 0 8` (slow, about 10 minutes).
   Counting each distinct state once, the board view eats food one move away on
   about 0.68 of chances (0.53 to 0.80 at non-corner head cells), and the head
   view on about 0.90 (0.71 to 0.95). The board view's misses are spread over
   every cell, not bunched where the head rarely goes. So the page argues from
   the relation between two planes, not from cells the agent rarely visits. The
   printed eats-beside shares count every lap's repeated miss, which the scatter
   caption allows for.
6. Hunger and the baselines: under `hunger=36` the three baselines score 0.26,
   12.36 and 33.0, the same as on the board design. `cycle`'s longest gap between
   meals is 33 moves over its 100 games. These were run inline with
   `evaluate(name, {"view": "board", "hunger": 36})` from `baselines.py` and not
   saved as scripts.
7. Fig. 1's game: `figures.py` prints that seed 3's game 4 enters its loop at
   move 5, with period 6, the food at (1, 0), the head beside it once a lap, and
   165.8 laps.

## Visuals

Three inline SVGs drawn with theme variables (loop, two views, every-run
scatter). Each was checked through `nb preview` and Playwright at 390 px and
1,200 px, light and dark. No page overflow. Table 1 scrolls sideways on a phone,
as the runtime intends.

## Open questions

- None on evidence. The page cites each commissioned source (Jones, the SB3
  tips, Jumanji, PufferLib, Wei et al., AlphaSnake, Hungry Geese, Gymnasium) only
  for what that source says. Every design conclusion rests on the lesson's runs.
- Larger board: the page gives Jumanji's 12 x 12 budget, 256 million steps per
  seed, as 1,280 times one run here. The 256 million is the evidence record's
  arithmetic from the Jumanji config and paper. The page also says Jumanji
  trained a different learner. It doesn't time a larger board on this machine.
  An 8 x 8 problem (window 15 x 15, 900 inputs, hunger limit 64) was cut for
  length.
