# Commission: reinforcement-learning/one-change-at-a-time

Run date: 2026-11-29. Scheduled duty, open section, no commissions supplied.

## Place in the course

Stages 1 and 2 are published in full. Stage 3 has published lessons on observation
scale, frame stacking and the Markov property, time awareness, action
discretization, action frequency, factored action spaces, action masking (Q-learning
and MaskablePPO), specification gaming, reward scale, potential-based shaping,
held-out levels and domain randomization. The stage 3 item left is the small
project that changes one design choice at a time and measures each change across
seeds. This lesson is that project, and it closes stage 3. Stage 4 begins next.

Action removal (taking an action out of the action set, as distinct from masking
it per state) has had no lesson. The project may include removal as one of its
changes and teach it in a short section, because it fits here and needs no
foundation the course lacks.

## Topic and one idea

Topic: a design project on one new environment, changing one design choice at a
time from a fixed baseline and measuring each change across seeds.

One idea (revised after research, decided by the orchestrator): a design change
has a measured effect only when the gap between its runs and the baseline's runs
is larger than the gap that seed variation alone produces between two groups of
runs of the same design. Each change is therefore measured against the same
baseline, over the same seeds, with every seed's result shown, and the
same-design split (as in Henderson et al.'s 5/5 split of ten seeds) is the
yardstick on the page. The course already taught that a mean's error falls as
sigma over root n; the lesson may use that, and must not say that a gap smaller
than the raw seed spread can never be real.

Where two changes interact, the gain credited to each depends on the order they
are added, so each is measured alone from the baseline before any are combined.
No source shows this in RL; Andrychowicz et al. warn that one-at-a-time study
"may be misleading" when choices interact. The lesson's own runs must show the
interaction, or the lesson drops the claim.

Stage 4 teaches interval estimates and the seed counts a claim needs. This lesson
shows every seed's result and the spread, and does not teach confidence intervals
or bootstrap methods. A sentence and a pointer forward is the most it gives them.

## Case to start from

A new environment, Key and Door: a small grid where the agent must pick up a key,
then pass a locked door, then reach the exit, under a time limit. The baseline is
built with stage 3 faults the course has already taught, for example an
observation that omits whether the key is held, no moves-left feature under the
time limit, a sparse reward, and an action set that includes an action that is
never useful. The writer chooses the exact layout, baseline, which changes to make
(at least three, drawn from stage 3 lessons), and the learner. Tabular Q-learning
with epsilon-greedy exploration is the default because it runs many seeds in
minutes on a laptop CPU. An off-the-shelf agent from the course's earlier lesson
is allowed only if the full set of runs still finishes in a few minutes.

Link the earlier lesson behind each design choice the project changes, and the
lesson that introduced the agent.

## Boundaries

- A project lesson may report more than two results. Every reported result
  still passes the seed, cell, removal and worst-case checks in the series prompt.
- Show what the agent learned, not only a curve: for example the greedy route
  drawn on the grid with and without a change.
- Code as uv inline-script Python, every listing run as printed, experiment
  scripts under about 100 lines with labelled columns.
- Required production policy: researcher, writer and editor run at the
  orchestrator's model and xhigh effort; voice guide is pinned.

## Neighbouring articles in this edition

- feature (topic to be recorded when chosen); it will not be an RL-for-LLM topic.
  The previous feature, 2026-11-28, covered the MLPerf GRPO benchmark.
- daily-brief/2026-11-29, a six-item news brief.

## Recent pattern notes

Recent lesson headlines are a single declarative sentence naming the
environment's concrete object and a number or a surprising behaviour ("A cart
that can't see its load brakes for the heaviest one", "Cell 5's best move points
away from the goal when one move is left", "A courier paid for every move never
delivers"). Three of the last eight open on a named environment object as
subject. Break that mould in the headline. Deks often begin with the method name
as subject ("Domain randomization over Dock's load...", "Summing one table per
component..."). Several recent lessons have a section heading of the form
"Only the runs that ..." or "With N ... the ...". Do not reuse those shapes.

## Decision recorded during the run

The feature is feature/unaids-hiv-data-gaps: the UNAIDS Global AIDS Update 2026
(released 24 November) and how much of its 2025 data is imputed. No other piece
in this edition covers HIV or UNAIDS.
