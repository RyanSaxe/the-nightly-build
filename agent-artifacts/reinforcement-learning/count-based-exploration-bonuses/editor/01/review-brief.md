# editor brief: reinforcement-learning/count-based-exploration-bonuses (01)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/count-based-exploration-bonuses/agent-artifacts/reinforcement-learning/count-based-exploration-bonuses/editorial-direction.md — standing directions and template contract (series prompt included)
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/count-based-exploration-bonuses/agent-artifacts/reinforcement-learning/count-based-exploration-bonuses/commission.md — the assignment and decisions after research 01
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/count-based-exploration-bonuses/agent-artifacts/reinforcement-learning/count-based-exploration-bonuses/writer/01/brief.md — the exact writer brief
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/count-based-exploration-bonuses/agent-artifacts/reinforcement-learning/count-based-exploration-bonuses/writing-coach/01/voice-guide.md — the pinned series voice
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/count-based-exploration-bonuses/agent-artifacts/reinforcement-learning/count-based-exploration-bonuses/researcher/01/evidence.md — the evidence record (open when a concern calls for it)
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/count-based-exploration-bonuses/agent-artifacts/reinforcement-learning/count-based-exploration-bonuses/writer/01/draft-handoff.md — the writer's handoff, with its checks under writer/01/checks
- The article: /home/user/the-nightly-build/.nb-work/reinforcement-learning/count-based-exploration-bonuses/library/reinforcement-learning/count-based-exploration-bonuses.html
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/count-based-exploration-bonuses/agent-artifacts/reinforcement-learning/count-based-exploration-bonuses/editor/01/editorial-review.md, with direct edits made in the article
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/count-based-exploration-bonuses/library/reinforcement-learning/count-based-exploration-bonuses.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

Recent-pattern notes (last three lessons):
- Headlines: "UCB1 holds each bad arm to logarithmically many pulls", "Why soft actor-critic never computes the Boltzmann policy's normalizer", "Paying for entropy turns the Bellman max into a log-sum-exp". This draft's "Optimism in Q-learning's target crosses an n-cell chain in n + 1 episodes" is a "[method] [verb]s X" claim with a count; judge it against these.
- Deks: "Each bad arm adds its gap…, so UCB1, which…, loses the most on…"; "On a ring with…, an agent…, and past α = … it…". Long two-clause deks chained by ", so" / ", and past".
- Recurring phrasing from ucb-and-regret not to carry over: "bad arm", "a failed bound", "carries most of … regret". Two of the last three lessons used a question heading near the end.
Specific checks: rerun both listings exactly as printed with uv run and compare against the printed output and every number in the prose and SVG charts; confirm the induction proof for n + 1 episodes; confirm the β > 0.1 + 0.01/n limit derivation. The writer supplied first names for Strehl, Littman, Koenig, Simmons, Jin and co-authors not in the evidence record; verify each against the paper you open. The writer reports the prose at about 2,290 words against the template identity's ~2,200 cut line; cut toward it where weight allows, and the β-floor material is the writer's proposed first cut. Two W-CITE-DENSITY warnings sit on sections made only of printed runs, which the series prompt exempts.
