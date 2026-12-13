# writer brief: feature/benchmark-leakage-base-models (01)

Inputs:
- ../../editorial-direction.md — standing directions
- ../../commission.md — topic, angle, boundaries, recent patterns to break
- ../../writing-coach/01/voice-guide.md — how it sounds
- ../../researcher/01/evidence.md — the complete claim set, with Table 4 and the Original/Anti-Hack series

Output: writer/01/draft-handoff.md (beside this brief); the article is /home/user/the-nightly-build/.nb-work/feature/benchmark-leakage-base-models/library/feature/benchmark-leakage-base-models.html
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/feature/benchmark-leakage-base-models/library/feature/benchmark-leakage-base-models.html --series feature --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

Decisions after the evidence came in:
- The evidence corrects two scouted claims in the commission: 16.6 points is ERNIE's drop in the 20-benchmark average, not a per-benchmark maximum; and the Anti-Hack score is a conservative floor that still zeroes WinoGrande (and per the 3 Dec repo revision, DROP) matches the authors say are not leakage. Use the evidence record's figures, never the commission's scouted ones. Do not call Anti-Hack a "leak-corrected" score.
- The angle holds on unevenness. The detector's limits (no false-positive rate, no control, outputs unreleased, HumanEval+ strict/loose gap, web-exposure baseline of 8–19% for HumanEval) are part of the story and belong on the page where they change what a number means.
- R40 and MaxxBench test post-trained agents; use them at most in a sentence, or not at all.
- Name no vendor intent. The paper's "suggesting that it was trained on the test set directly" can be quoted with attribution; record that no vendor responded.

Recent shapes to break (feature series): headlines that stack numbers in one long sentence; deks that stack two or three figures joined by commas and "and"; deks closing on a peer-review caveat; section headings opening with a count or a model name; a "remove X and the effect remains" section. Recent openers lead with a single named document and a figure in the first clause; try a different first move if the material allows.

Run environment: Python deps for `nb chart` and Playwright are installed in the repo's uv venv (`cd /home/user/the-nightly-build && UV_SYSTEM_CERTS=1 uv run ...`). For Playwright screenshots, launch Chromium with executablePath '/opt/pw-browsers/chromium' if the bundled one is not found; do not run `playwright install`. Use `nb preview` to build the page and look at every visual at phone and desktop widths, light and dark. Do not commit or push anything; I prepare the PR.
