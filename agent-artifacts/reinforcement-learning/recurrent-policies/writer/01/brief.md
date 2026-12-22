# writer brief: reinforcement-learning/recurrent-policies (01)

Inputs:
- ../../commission.md: the assignment; "Decisions after research" overrides earlier wording
- ../../editorial-direction.md: the generated editorial direction for this article
- ../../writing-coach/01/voice-guide.md: the series' pinned voice guide
- ../../researcher/01/evidence.md: the cited claim set
Output: writer/01/draft-handoff.md (beside this brief); the article itself is
/home/user/the-nightly-build/.nb-work/reinforcement-learning/recurrent-policies/library/reinforcement-learning/recurrent-policies.html
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/recurrent-policies/library/reinforcement-learning/recurrent-policies.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me.

Exception for a running course: you may read the earlier lessons the commission
names (in .nb-work/library/library/reinforcement-learning/, or via
`nb history --show reinforcement-learning/<slug>`) for what they taught and for
the code you reuse (`ppo.py`, the vector/GAE code), never for form.

Recent patterns to break (from the last three lessons): "Why this matters"
bookends opening with "The last lesson's X needs…" or "An X agent does Y…";
headlines carrying a long measured contrast ("…where ε-greedy needs at least
2ⁿ", "…ignores X and parks at Y"); definition-first deks ("The bonus RND pays
is…", "A count bonus of…"); section headings all built as subject + present
verb; code first, figure second in most sections.

Experiments must run in a few minutes on CPU here; run every listing exactly as
printed. Render with `nb preview` and look at every figure at phone and desktop
width, light and dark (Playwright/Chromium preinstalled; do not run
`playwright install`). Harness for nb-meta: Claude Code. Writer model: report
the model you run as.
