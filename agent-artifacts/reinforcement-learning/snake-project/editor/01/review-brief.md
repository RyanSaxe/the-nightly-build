# editor brief: reinforcement-learning/snake-project (01)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/editorial-direction.md: the generated editorial direction
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/commission.md: the assignment and the decisions after research
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/writer/01/brief.md: the exact writer brief, which carries my recent-pattern notes
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/writing-coach/01/voice-guide.md: the series' pinned voice guide
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/researcher/01/evidence.md: the evidence record
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/writer/01/draft-handoff.md: the writer's handoff, with every seed and removal check and its command
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/code/: the lesson's code and outputs. The article is generated from code/article_src.html by code/build_article.py. Rebuild after an edit, then rerun nb stamp.
Article: /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/library/reinforcement-learning/snake-project.html
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/editor/01/editorial-review.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/library/reinforcement-learning/snake-project.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs and the published lessons the article links. Where something you need is missing, ask me.

Orchestrator notes:
- 5,994 of 6,000 words, with prose over the template's guide. Cutting is expected. The writer offers Table 1 as the cheapest unit, but you decide what to cut.
- The series asks each experiment to finish within a few minutes on a laptop CPU. project.py takes 30 to 38 minutes end to end on the 4-vCPU container, as several runs of about 200,000 steps each. Judge whether the page presents this honestly: each run's own time, and how to run a subset. Fix it if it does not.
- The removal test explains only part of the head-view gain, and the page says the rest is unexplained. Check that every causal sentence stays within what fixed-food and the checks show.
- Two W-CITE-DENSITY warnings remain on sections built from the lesson's own runs, which the series allows.
- Rerun any number you doubt. Each 200,000-step run takes about 3 minutes, and seeds can run in parallel. The nb-meta "model" value stays "Claude".
