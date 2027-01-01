# writer brief: feature/ai-math-proofs-formal-gap (01)

Inputs:
- /home/user/the-nightly-build/.nb-work/feature/ai-math-proofs-formal-gap/agent-artifacts/feature/ai-math-proofs-formal-gap/editorial-direction.md: the generated editorial direction
- /home/user/the-nightly-build/.nb-work/feature/ai-math-proofs-formal-gap/agent-artifacts/feature/ai-math-proofs-formal-gap/commission.md: the assignment and the decisions after research (the angle changed; follow the decisions)
- /home/user/the-nightly-build/.nb-work/feature/ai-math-proofs-formal-gap/agent-artifacts/feature/ai-math-proofs-formal-gap/writing-coach/01/voice-guide.md: the voice guide
- /home/user/the-nightly-build/.nb-work/feature/ai-math-proofs-formal-gap/agent-artifacts/feature/ai-math-proofs-formal-gap/researcher/01/evidence.md: the evidence record and join method
- /home/user/the-nightly-build/.nb-work/feature/ai-math-proofs-formal-gap/data/: the joined data (rerun with python3 -I join.py); the chart data comes from here
- /home/user/the-nightly-build/.nb-work/feature/ai-math-proofs-formal-gap/.nb-context/: template contract and furniture catalogs
Article: /home/user/the-nightly-build/.nb-work/feature/ai-math-proofs-formal-gap/library/feature/ai-math-proofs-formal-gap.html
Output: /home/user/the-nightly-build/.nb-work/feature/ai-math-proofs-formal-gap/agent-artifacts/feature/ai-math-proofs-formal-gap/writer/01/draft-handoff.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/feature/ai-math-proofs-formal-gap/library/feature/ai-math-proofs-formal-gap.html --series feature --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

Recent shapes to break:
- Headlines: long and number-dense, e.g. "A Nebraska pellet tower had 16 m² of would-be vents where the CSB's sums call for 40 to 84", "One of seven KDD 2024 recommenders reliably beats tuned baselines". Write a shorter one.
- Deks: attribution frames ("By the forensic team's calculation", "The safety board ties…", "Their Nature summary argues…") and "For three of the other six…".
- Section headings: numeric findings and process nouns ("Rerunning KDD 2024's recommenders", "NFPA 68 asks for 40 to 84 m² of vent", "Only 4,107 of the 25,000 span the brain").
- Openers: a date and an agency. Open on the finding.

Visuals: at least one chart built from /home/user/the-nightly-build/.nb-work/feature/ai-math-proofs-formal-gap/data with nb chart (spec/charts.md; commit the chart-N.py beside the article) or inline SVG, plus the claim ladder drawn as inline SVG following press/editorial.md's SVG rules. Check every visual in nb preview with Playwright at phone and desktop width, light and dark. Playwright's Chromium is at executable_path='/opt/pw-browsers/chromium' (do not run playwright install). Run nb stamp before the final proof. In nb-meta set "harness": "Claude Code" and "model": "Claude", with no specific model name or version anywhere in the article. The nb executable is /home/user/the-nightly-build/nb.
