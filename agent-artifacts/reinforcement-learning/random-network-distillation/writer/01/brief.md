# writer brief: reinforcement-learning/random-network-distillation (01)

Inputs:
- ../../editorial-direction.md — layered direction, including the series prompt (read in full)
- ../../commission.md — topic, the re-decided one idea (read the last section), case, boundaries, shapes to break
- ../../writing-coach/01/voice-guide.md — the series' pinned voice
- ../../researcher/01/evidence.md — the claim set; its Limits and Contradictions matter
Output: writer/01/draft-handoff.md (beside this brief); the article is
/home/user/the-nightly-build/.nb-work/reinforcement-learning/random-network-distillation/library/reinforcement-learning/random-network-distillation.html
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/random-network-distillation/library/reinforcement-learning/random-network-distillation.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive for
background. Where something you need is missing, ask me.

You may read the two previous lessons for what the course taught and code you can reuse
(not for form): `/home/user/the-nightly-build/nb history --show reinforcement-learning/count-based-exploration-bonuses`
and `.../ucb-and-regret`; for any other earlier lesson you link, `--show` it to confirm
what it taught. Run `nb` from /home/user/the-nightly-build with
`export UV_SYSTEM_CERTS=1; unset UV_NATIVE_TLS`. Put your scripts and run outputs in
/home/user/the-nightly-build/.nb-work/reinforcement-learning/random-network-distillation/work/
and run each listing exactly as printed with `uv run file.py` (torch 2.15.0, numpy,
gymnasium 1.4.0 as the course pins; CPU only; minutes per run). List every seed/cell/
removal check in draft-handoff.md so the editor can rerun it.

To look at the rendered page, build with `nb preview` and capture with Playwright via
`uv run python` and `chromium.launch(executable_path='/opt/pw-browsers/chromium')`
(do not run `playwright install`). Check phone and desktop widths and both themes.
Do not commit or push. Record in nb-meta: harness Claude Code; writer model Claude
(Opus family).
