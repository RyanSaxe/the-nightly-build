# writer brief: feature/debate-versus-sampling (01)

Inputs:
- `agent-artifacts/feature/debate-versus-sampling/editorial-direction.md`: governing layers and series prompt
- `agent-artifacts/feature/debate-versus-sampling/commission.md`: story, angle, and decisions after research (these govern)
- `agent-artifacts/feature/debate-versus-sampling/writing-coach/01/voice-guide.md`: voice
- `agent-artifacts/feature/debate-versus-sampling/researcher/01/evidence.md`: the evidence record
- `library/feature/debate-versus-sampling.html`: the initialized article to edit
- `.nb-context/`: template contract and furniture catalogs

Output: `agent-artifacts/feature/debate-versus-sampling/writer/01/draft-handoff.md`
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/feature/debate-versus-sampling/library/feature/debate-versus-sampling.html --series feature --repo /home/user/the-nightly-build

All relative paths are under `/home/user/the-nightly-build/.nb-work/feature/debate-versus-sampling/`. Run `nb` as `/home/user/the-nightly-build/nb`.

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

Run environment: for rendered checks, `nb preview` then capture with Playwright using the preinstalled Chromium (Node `require('playwright')` works; Python playwright needs `executablePath='/opt/pw-browsers/chromium'`). Do not run `playwright install`. `nb chart` needs `uv sync --group charts` in /home/user/the-nightly-build if it complains.

Recent shapes to break: feature headlines have been number-laden findings about a named document ("Gaia DR4 publishes...", "MLPerf's GRPO benchmark stops...", "A DeepMind preprint offers..."). Deks started "On <source>'s estimates", "In <person>'s preprint", "Among the..."; two of the last five used a "where the only X was Y" contrast. Headings were short declaratives with a figure, or "<noun phrase>, and <noun phrase>" pairs ("Who did the work, and who has checked it"). Openers stated the document and its date first. Build differently.
