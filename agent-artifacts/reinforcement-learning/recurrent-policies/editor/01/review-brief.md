# editor brief: reinforcement-learning/recurrent-policies (01)

Inputs:
- ../../commission.md: assignment, decisions after research and after the first draft, recent-pattern notes
- ../../writer/01/brief.md: the exact writer brief, with its recent-pattern notes
- ../../editorial-direction.md: the generated editorial direction for this article
- ../../writing-coach/01/voice-guide.md: the series' pinned voice guide
- ../../researcher/01/evidence.md: the cited claim set
- ../../writer/01/draft-handoff.md: the writer's handoff, listing every off-page check and how to rerun it
- Article: /home/user/the-nightly-build/.nb-work/reinforcement-learning/recurrent-policies/library/reinforcement-learning/recurrent-policies.html
Output: editor/01/editorial-review.md (beside this brief)
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/recurrent-policies/library/reinforcement-learning/recurrent-policies.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me. You may
read the earlier lessons the page links, for what they taught and the code it
imports.

Rerun every listing exactly as printed and check each number on the page and
in each figure against the printed output. Points to test: whether the
headline "PPO trains an LSTM policy by replaying each copy's rollout from the
state it began with" states the finding or the method, against spec/headlines.md
and the recent headlines in the writer brief; whether the dek's "a four-frame
stack is right only half the time once the corridor reaches four moves" is
built as the recent "X does A, where Y does B" contrast; whether the page's
gradient-window statement overreaches given the off-page runs in the handoff.
The writer left two W- warnings it calls false positives on KaTeX source;
confirm. Render with `nb preview` and capture with Playwright (preinstalled; do
not run `playwright install`). Where you approve after direct cuts or code
changes, say so; run `nb stamp` then the proof.
