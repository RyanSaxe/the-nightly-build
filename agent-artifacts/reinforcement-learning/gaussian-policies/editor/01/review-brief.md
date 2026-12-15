# editor brief: reinforcement-learning/gaussian-policies (01)

Inputs:
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/gaussian-policies/agent-artifacts/reinforcement-learning/gaussian-policies/editorial-direction.md — the standing directions (incl. the series prompt's per-lesson rules)
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/gaussian-policies/agent-artifacts/reinforcement-learning/gaussian-policies/commission.md — topic, one idea, decisions after research, recent-pattern notes
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/gaussian-policies/agent-artifacts/reinforcement-learning/gaussian-policies/writer/01/brief.md — the exact writer brief
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/gaussian-policies/agent-artifacts/reinforcement-learning/gaussian-policies/writing-coach/01/voice-guide.md — the series' pinned voice guide
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/gaussian-policies/agent-artifacts/reinforcement-learning/gaussian-policies/researcher/01/evidence.md — evidence record (open when a concern calls for it)
- /home/user/the-nightly-build/.nb-work/reinforcement-learning/gaussian-policies/agent-artifacts/reinforcement-learning/gaussian-policies/writer/01/draft-handoff.md — writer's handoff, with the seed/cell/removal checks and rerun commands
- Article: /home/user/the-nightly-build/.nb-work/reinforcement-learning/gaussian-policies/library/reinforcement-learning/gaussian-policies.html
- Code: /home/user/the-nightly-build/.nb-work/reinforcement-learning/gaussian-policies/code/ (listings and code/checks/)
Output: /home/user/the-nightly-build/.nb-work/reinforcement-learning/gaussian-policies/agent-artifacts/reinforcement-learning/gaussian-policies/editor/01/editorial-review.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/gaussian-policies/library/reinforcement-learning/gaussian-policies.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive for
background. Where something you need is missing, ask me.

Recent-pattern notes are in commission.md. Rerun every listing exactly as printed with
`uv run` and check each number on the page and in each SVG chart against printed output;
rerun at least one of the writer's seed checks and the removal test (--cost 0.001). Test
the derivation of both score components line by line, and the treatment of Chou et al.
against the paper itself (fair statement in their terms). The writer left 4 warnings
(3 W-SENTENCE-DENSITY on TeX display equations, 1 W-CITE-DENSITY on a run-only section);
confirm or fix. Prose runs about 2,400 words against the identity's 2,200 guide; the
writer lists the cheapest cuts. Look at the figures rendered (nb preview; Playwright
Chromium at executable_path='/opt/pw-browsers/chromium'). If you approve after direct
edits, rerun `nb stamp` and the proof yourself.
