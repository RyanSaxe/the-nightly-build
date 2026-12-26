# writer brief: reinforcement-learning/snake-project (01)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/editorial-direction.md: the generated editorial direction
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/commission.md: the assignment and the decisions after research
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/writing-coach/01/voice-guide.md: the series' pinned voice guide
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/researcher/01/evidence.md: the evidence record
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/.nb-context/: template contract and furniture catalogs
- Published lessons the page builds on and links (read for what they taught and what code is reusable, not for form), in /home/user/the-nightly-build/.nb-work/library/library/reinforcement-learning/: checking-a-custom-environment, training-an-off-the-shelf-agent, action-masking-in-maskable-ppo, reporting-results-across-seeds, one-change-at-a-time, held-out-levels, termination-and-truncation, time-awareness, reward-scale, specification-gaming, observation-scale, prioritized-level-replay
Article: /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/library/reinforcement-learning/snake-project.html
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/agent-artifacts/reinforcement-learning/snake-project/writer/01/draft-handoff.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/snake-project/library/reinforcement-learning/snake-project.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive beyond the lessons listed. Where something you need is missing, ask me.

Recent shapes to break:
- Headlines name a method and a mechanism: "Masking keeps REINFORCE unbiased because the masked softmax is itself a policy"; "PPO trains an LSTM policy by replaying …"; "Prioritized Level Replay as tuned for Procgen gives nine replays in ten to one level". Headline what this project found about Snake's design.
- Deks often open "On <environment>, …" or close on an empirical clause after a comma ("…, and without its staleness term about four levels in five were never replayed").
- "Why this matters" bands recently close on "From two short derivations you can predict…", "You can then time your own environment…", "…lets you read off which policy's gradient…". Takeaways close by restating a run ("as 200,000 Hanoi episodes confirmed"; "On 200 LevelGrid barrier levels, removing it left…").
- Recurring phrases: "the course's code", "a copy of the course's PPO", "built from the course's code".

Run environment: 4-vCPU Linux cloud container; uv is installed and package registries are reachable. Run independent seeds in parallel processes to fit the budget. Draw charts of the lesson's own runs as inline SVG with theme variables, and check every visual with nb preview and Playwright at phone and desktop width, light and dark (install with /home/user/the-nightly-build/scripts/install-figure-capture.sh if needed). Every listing runs exactly as printed with uv run. In nb-meta set "harness": "Claude Code" and "model": "Claude" (no specific model name or version anywhere in the article). Run nb stamp before the final proof. The nb executable is /home/user/the-nightly-build/nb.
