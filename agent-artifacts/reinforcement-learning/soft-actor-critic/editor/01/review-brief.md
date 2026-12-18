# editor brief: reinforcement-learning/soft-actor-critic (01)

Inputs:
- agent-artifacts/reinforcement-learning/soft-actor-critic/commission.md — including "Decisions after research" and the recent-pattern notes
- agent-artifacts/reinforcement-learning/soft-actor-critic/writer/01/brief.md — the exact writer brief
- agent-artifacts/reinforcement-learning/soft-actor-critic/editorial-direction.md
- agent-artifacts/reinforcement-learning/soft-actor-critic/writing-coach/01/voice-guide.md
- agent-artifacts/reinforcement-learning/soft-actor-critic/researcher/01/evidence.md
- agent-artifacts/reinforcement-learning/soft-actor-critic/writer/01/draft-handoff.md and writer/01/checks/
- library/reinforcement-learning/soft-actor-critic.html — the proved lesson (canonical copy; writer/01/article_src.html is a drafting helper, do not rebuild from it)
Output: agent-artifacts/reinforcement-learning/soft-actor-critic/editor/01/editorial-review.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/soft-actor-critic/library/reinforcement-learning/soft-actor-critic.html --series reinforcement-learning --repo /home/user/the-nightly-build

(All paths relative to /home/user/the-nightly-build/.nb-work/reinforcement-learning/soft-actor-critic/.)

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me.

Recent lessons for formula comparison: `/home/user/the-nightly-build/nb history --series reinforcement-learning --limit 8`,
and `--show reinforcement-learning/maximum-entropy-rl` for what the course established yesterday.

This round's focus:
- Three statements rest on the writer's own algebra (critic target short of
  the log-sum-exp backup by γα·KL; the factor 2 in the tanh log-density for
  ±2 torque; the 10¹² grid cost). Check each derivation.
- Rerun every printed listing as printed (`uv run`) and confirm each number on
  the page appears in or rounds from its output; spot-rerun the handoff's
  seed and removal checks. Runs take minutes on this 4-vCPU container.
- The page claims medians only for the actor's KL excess; confirm no sentence
  generalizes beyond that.
- Two W-SENTENCE-DENSITY warnings left on TeX source; decide whether they
  stand.
- Headline is a "Why..." line: confirm the lesson answers it (spec/headlines.md).
