# writer brief: reinforcement-learning/minimax-in-zero-sum-games (01)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/minimax-in-zero-sum-games/agent-artifacts/reinforcement-learning/minimax-in-zero-sum-games/editorial-direction.md: the generated editorial direction
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/minimax-in-zero-sum-games/agent-artifacts/reinforcement-learning/minimax-in-zero-sum-games/commission.md: the assignment and the decisions after research
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/minimax-in-zero-sum-games/agent-artifacts/reinforcement-learning/minimax-in-zero-sum-games/writing-coach/01/voice-guide.md: the series' pinned voice guide
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/minimax-in-zero-sum-games/agent-artifacts/reinforcement-learning/minimax-in-zero-sum-games/researcher/01/evidence.md: the evidence record
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/minimax-in-zero-sum-games/.nb-context/: template contract and furniture catalogs
- Published lessons the page builds on and links (read for what they taught, not for form), in /home/user/the-nightly-build/.nb-work/library/library/reinforcement-learning/: ucb-and-regret, environments-and-the-rl-problem, finding-optimal-policies
Article: /home/user/the-nightly-build/.nb-work/reinforcement-learning/minimax-in-zero-sum-games/library/reinforcement-learning/minimax-in-zero-sum-games.html
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/minimax-in-zero-sum-games/agent-artifacts/reinforcement-learning/minimax-in-zero-sum-games/writer/01/draft-handoff.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/minimax-in-zero-sum-games/library/reinforcement-learning/minimax-in-zero-sum-games.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive beyond the lessons listed. Where something you need is missing, ask me.

Recent shapes to break:
- Headlines name a method or agent and state a mechanism or measured effect: "UCB1 holds each bad arm to logarithmically many pulls"; "A NumPy CartPole steps 4,096 copies in less time than SyncVectorEnv needs for 64"; "A trained snake circles beside its food until its view shows the food relative to its head".
- Deks pack a measured before-and-after and close on a clause after a comma or "and" ("…, and without its staleness term about four levels in five were never replayed").
- Section headings are mostly full-sentence measured findings ("The closest arm carries most of UCB1's regret", "Each extra copy costs SyncVectorEnv a whole step").
- "Why this matters" bands open on what earlier lessons showed. Takeaways restate a run.
- Recurring phrases: "the course's code", "a copy of the course's PPO", "built from the course's code", "at every setting".

Run environment: 4-vCPU Linux cloud container; uv is installed and package registries are reachable. Keep the code and its outputs under /home/user/the-nightly-build/.nb-work/reinforcement-learning/minimax-in-zero-sum-games/code/. Draw charts of the lesson's own computations as inline SVG with theme variables, and check every visual with nb preview and Playwright at phone and desktop width, light and dark. Playwright's Chromium is at executable_path='/opt/pw-browsers/chromium' (do not run playwright install). Every listing runs exactly as printed with uv run. In nb-meta set "harness": "Claude Code" and "model": "Claude", with no specific model name or version anywhere in the article. Run nb stamp before the final proof. The nb executable is /home/user/the-nightly-build/nb.
