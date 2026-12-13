# writer brief: reinforcement-learning/ppo-implementation-details (01)

Inputs:
- ../../editorial-direction.md — standing directions, including the series prompt's rules for code, experiments and checks
- ../../commission.md — topic, idea, case, boundaries, recent patterns to break
- ../../writing-coach/01/voice-guide.md — the pinned series voice guide
- ../../researcher/01/evidence.md — the claim set; note its limits section

Output: writer/01/draft-handoff.md (beside this brief); the article is /home/user/the-nightly-build/.nb-work/reinforcement-learning/ppo-implementation-details/library/reinforcement-learning/ppo-implementation-details.html
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/ppo-implementation-details/library/reinforcement-learning/ppo-implementation-details.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

Decisions after the evidence came in:
- No source measures any of the four details on CartPole or any discrete-action task, and the published studies suggest three of the four matter little on MuJoCo, with initialization mattering through the policy's last-layer scale (0.01) rather than orthogonality. So every CartPole claim comes from the lesson's own runs, and "most of these details do not change the outcome here" is an acceptable, reportable finding.
- You may split "orthogonal initialization" into orthogonality and the last layer's 0.01 gain if the runs warrant it; say why on the page from the evidence (Andrychowicz's finding) and your run.
- For the mechanism result, pick the detail the sweep shows matters, or, if none does on CartPole, the condition under which one does (the evidence notes CartPole's built-in `sutton_barto_reward=True` variant as one way to change the reward's units). Derive the mechanism where it can be derived (for example Adam's scale invariance, per-minibatch advantage normalization and the step size, or the initial policy's entropy under the last-layer gain), and put its removal test on the page.
- Source code: copy the prior lesson's `ppo.py` from the published HTML, /home/user/the-nightly-build/.nb-work/library/library/reinforcement-learning/ppo-clipped-objective.html (the `nb history` text strips indentation). Its baseline 8-seed series is in the evidence. You may import it from a linked earlier lesson or reprint; listings must run exactly as printed with `uv run`.
- Budget: each experiment a few minutes on CPU. At most two results. Seed and cell checks listed in draft-handoff.md for the editor to rerun.

Recent openers, closers and shapes to break: the commission's list. In addition, the last several lessons open the body with a small hand-computed corridor or hallway case; this lesson's small case can come from a real run (one update, one seed) instead, if that shows the idea more plainly. Recent takeaway cards restate the mechanism in a long single paragraph closing on what the method does not bound; close on this lesson's own conclusion.

Run environment: uv is available; `uv run file.py` resolves the pinned deps (the PyTorch CPU index is reachable). `nb preview` and Playwright are set up in the repo venv (`cd /home/user/the-nightly-build && UV_SYSTEM_CERTS=1 uv run ...`); launch Chromium with executablePath '/opt/pw-browsers/chromium' if the bundled one is missing; do not run `playwright install`. Look at every figure at phone and desktop widths, light and dark. Do not commit or push anything.
