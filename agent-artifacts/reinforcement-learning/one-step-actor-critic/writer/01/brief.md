# writer brief: reinforcement-learning/one-step-actor-critic (01)

Inputs:
- `editorial-direction.md` (artifact root): standing directions, lesson template identity, series prompt (curriculum and "Each lesson" rules for code, runs and checks)
- `commission.md` (artifact root): topic, one idea, the case to start from, and the post-research decisions at its end, which govern
- `writing-coach/01/voice-guide.md`: the series' pinned voice
- `researcher/01/evidence.md`: the sources and the bias derivation to check against

Output: `writer/01/draft-handoff.md` in the artifact root, the lesson at
`/home/user/the-nightly-build/.nb-work/reinforcement-learning/one-step-actor-critic/library/reinforcement-learning/one-step-actor-critic.html`,
and the lesson's code files (keep the runnable scripts under `writer/01/code/` in the artifact root; the page prints every listing in full).

Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/reinforcement-learning/one-step-actor-critic/library/reinforcement-learning/one-step-actor-critic.html --series reinforcement-learning --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

You may read the published lessons the commission names (`reinforce-and-the-policy-gradient`, `baselines-for-reinforce`, and `n-step-returns`/`semi-gradient-td` if you reuse their pieces) with `./nb history --show reinforcement-learning/<slug>` to learn what the course taught and which printed files it can import. Do not copy their form. Recent patterns to break are in the commission. Every listing must run exactly as printed with `uv run file.py` on a laptop CPU in a few minutes; run them, check seeds and the removal test per the series prompt, and list those checks in the handoff. Charts of the lesson's own runs are inline SVG. Harness for nb-meta: Claude Code; writer model: the model you run as.
