# editor brief: reinforcement-learning/one-change-at-a-time (01)

Inputs:
- .nb-work/reinforcement-learning/one-change-at-a-time/agent-artifacts/reinforcement-learning/one-change-at-a-time/editorial-direction.md: standing direction
- .nb-work/reinforcement-learning/one-change-at-a-time/agent-artifacts/reinforcement-learning/one-change-at-a-time/commission.md: topic, revised one idea, case, boundaries, recent-pattern notes
- .nb-work/reinforcement-learning/one-change-at-a-time/agent-artifacts/reinforcement-learning/one-change-at-a-time/writer/01/brief.md: the exact writer brief (its "Recent shapes to break" are pattern notes too)
- .nb-work/reinforcement-learning/one-change-at-a-time/agent-artifacts/reinforcement-learning/one-change-at-a-time/writing-coach/01/voice-guide.md: pinned voice guide
- .nb-work/reinforcement-learning/one-change-at-a-time/agent-artifacts/reinforcement-learning/one-change-at-a-time/researcher/01/evidence.md: evidence record
- .nb-work/reinforcement-learning/one-change-at-a-time/agent-artifacts/reinforcement-learning/one-change-at-a-time/writer/01/draft-handoff.md: writer's handoff, with the seed and cell checks to rerun
- .nb-work/reinforcement-learning/one-change-at-a-time/library/reinforcement-learning/one-change-at-a-time.html: the draft
Output: .nb-work/reinforcement-learning/one-change-at-a-time/agent-artifacts/reinforcement-learning/one-change-at-a-time/editor/01/editorial-review.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/one-change-at-a-time/library/reinforcement-learning/one-change-at-a-time.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me.

Decisions already taken, which you may check but need not reopen: the writer
used eight groups of ten baseline seeds as the yardstick, not one 5/5 split, and
dropped a moves-left change because the time limit is a truncation. Both are
within the commission.

The writer reports prose at about 2,240 words against the template identity's
2,200 cap; cut to the cap. Copy every listing into an empty directory and run it
with `uv run`, comparing the output to the page. Rerun at least one of the
handoff's seed checks. Check that the headline's claim matches the page's own
numbers, and that the takeaway and why bookends break the recent shapes noted.
Keep scratch work in
/tmp/claude-0/-home-user-the-nightly-build/a4d0b6a1-bef6-576a-a8cc-9d1fa0a535c5/scratchpad/rl-edit/.
Rendered checks: `./nb preview` and Playwright via
`uv run --group figure-capture python` with
chromium.launch(executable_path='/opt/pw-browsers/chromium'); do not install browsers.
Rerun `./nb stamp` and the proof after edits.
