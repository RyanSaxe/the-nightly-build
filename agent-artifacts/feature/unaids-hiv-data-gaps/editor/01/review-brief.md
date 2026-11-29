# editor brief: feature/unaids-hiv-data-gaps (01)

Inputs:
- .nb-work/feature/unaids-hiv-data-gaps/agent-artifacts/feature/unaids-hiv-data-gaps/editorial-direction.md: standing direction
- .nb-work/feature/unaids-hiv-data-gaps/agent-artifacts/feature/unaids-hiv-data-gaps/commission.md: subject, the decisions after research and during drafting, recent-pattern notes
- .nb-work/feature/unaids-hiv-data-gaps/agent-artifacts/feature/unaids-hiv-data-gaps/writer/01/brief.md: the exact writer brief
- .nb-work/feature/unaids-hiv-data-gaps/agent-artifacts/feature/unaids-hiv-data-gaps/writing-coach/01/voice-guide.md: voice guide
- .nb-work/feature/unaids-hiv-data-gaps/agent-artifacts/feature/unaids-hiv-data-gaps/researcher/01/evidence.md: evidence record
- .nb-work/feature/unaids-hiv-data-gaps/agent-artifacts/feature/unaids-hiv-data-gaps/writer/01/draft-handoff.md: writer's handoff
- .nb-work/feature/unaids-hiv-data-gaps/library/feature/unaids-hiv-data-gaps.html: the draft, with its chart files beside it
Output: .nb-work/feature/unaids-hiv-data-gaps/agent-artifacts/feature/unaids-hiv-data-gaps/editor/01/editorial-review.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/feature/unaids-hiv-data-gaps/library/feature/unaids-hiv-data-gaps.html --series feature --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me.

Strict: 1194 of 1200 words; an addition needs an equal cut. Recompute the
regional decomposition from the Table A1.3 values in the record. Verify the
preprint's disclosure sentence against the medRxiv text. The headline names a
region as subject; check that it states the finding a link-arrival can follow,
and that "imputed" is defined in the article before it is relied on. Rerun
`./nb stamp` and the proof after edits. Rendered checks: `./nb preview` and
Playwright via `uv run --group figure-capture python` with
chromium.launch(executable_path='/opt/pw-browsers/chromium'); do not install browsers.
