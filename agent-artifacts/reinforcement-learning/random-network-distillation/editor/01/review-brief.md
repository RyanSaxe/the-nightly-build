# editor review-brief: reinforcement-learning/random-network-distillation (01)

Inputs:
- ../../editorial-direction.md — layered direction, including the series prompt
- ../../commission.md — the assignment, the re-decided one idea, and later decisions
- ../../writer/01/brief.md — the exact writer brief
- ../../writing-coach/01/voice-guide.md — the pinned voice; read first
- ../../researcher/01/evidence.md — open when a concern calls for it
- ../../writer/01/draft-handoff.md — open only at the end, except its list of checks
Output: editor/01/editorial-review.md (beside this brief)
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/random-network-distillation/library/reinforcement-learning/random-network-distillation.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive for
background. Where something you need is missing, ask me.

The writer's scripts and outputs are in
/home/user/the-nightly-build/.nb-work/reinforcement-learning/random-network-distillation/work/.
Rerun every listing exactly as printed (`uv run file.py`) and the checks the handoff
lists; a number a rerun prints is evidence. One known soft spot: the 4-channel TV case
read 48% late in the run on the reported seeds and 20% on new seeds. Apply the series
rule on seeds to that and to every reported result.

Recent-pattern notes: the last two lessons opened on a failure of the previous method,
had a Hoeffding-derivation section, closed the body on a theorem-attribution section
("The guarantees belong to..."), and put a scaling law with a count in the headline.
The headline here is long (about 20 words); test it against spec/headlines.md. The
writer estimates the prose at about 2,250 words against the template's "about 2,200";
the handoff names the next whole cut.

Run `nb` from /home/user/the-nightly-build with `export UV_SYSTEM_CERTS=1; unset
UV_NATIVE_TLS`. View the page with `nb preview` and Playwright via `uv run python`,
chromium.launch(executable_path='/opt/pw-browsers/chromium'), at phone and desktop
widths in both themes. After any edit run `nb stamp` and the proof to BLOCK: 0. Do not
commit or push.
