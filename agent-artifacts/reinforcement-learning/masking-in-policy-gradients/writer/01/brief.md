# writer brief: reinforcement-learning/masking-in-policy-gradients (01)

Inputs:
- agent-artifacts/reinforcement-learning/masking-in-policy-gradients/editorial-direction.md
- agent-artifacts/reinforcement-learning/masking-in-policy-gradients/commission.md (read "Decisions")
- agent-artifacts/reinforcement-learning/masking-in-policy-gradients/writing-coach/01/voice-guide.md
- agent-artifacts/reinforcement-learning/masking-in-policy-gradients/researcher/01/evidence.md
  and its checks/ scripts
- library/reinforcement-learning/masking-in-policy-gradients.html (the initialized lesson)
Output: agent-artifacts/reinforcement-learning/masking-in-policy-gradients/writer/01/draft-handoff.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/masking-in-policy-gradients/library/reinforcement-learning/masking-in-policy-gradients.html --series reinforcement-learning --repo /home/user/the-nightly-build
(paths relative to /home/user/the-nightly-build/.nb-work/reinforcement-learning/masking-in-policy-gradients)

Work from these inputs. Do not tour the repository, the Git history or the archive for background.
Where something you need is missing, ask me. To read an earlier lesson you link or whose code you
import, use `./nb history --show reinforcement-learning/<slug>` (that is in scope).

Recent shapes and phrasing to break (last four lessons: recurrent-policies,
random-network-distillation, count-based-exploration-bonuses, ucb-and-regret):
- Every recent "Why this matters" card ends with a "you will ..." / "On a T-maze you will ..."
  sentence listing the lesson's steps. Do not end the card that way.
- Headlines are long mechanism sentences with a specific number ("Optimistic Q-learning crosses an
  n-cell chain in n + 1 episodes, where ε-greedy needs at least 2ⁿ"); fine as a form, but do not
  use the "X ..., where Y ..." comparison mold again.
- Section headings recently follow "<Number/agent> <verb> ..." in nearly every section; vary.
- Problems recurring tail: "The lesson on X says what ..." / "The frame-stacking lesson noted ...".
- Takeaways restate the headline's number and then a three-step procedure; end on the conclusion
  instead.
- Background band entries of the form "<lesson headline>: <what it supplies>, which <file> imports".

Run environment: laptop-CPU scale; uv is installed; Playwright/Chromium preinstalled (do not run
`playwright install`). Draw charts of the lesson's runs as inline SVG. Fill nb-meta harness
"Claude Code" and your model. Run commands from /home/user/the-nightly-build with ./nb (export
UV_SYSTEM_CERTS=1). Do not commit, push or open PRs. List every seed/cell/removal check in
draft-handoff.md so the editor can rerun it.
