# researcher brief: reinforcement-learning/prioritized-replay (01)

Inputs:
- `agent-artifacts/reinforcement-learning/prioritized-replay/editorial-direction.md` — series prompt and governing layers
- `agent-artifacts/reinforcement-learning/prioritized-replay/commission.md` — topic, idea, case, and scope
Output: `agent-artifacts/reinforcement-learning/prioritized-replay/researcher/01/evidence.md`

All paths are relative to `/home/user/the-nightly-build/.nb-work/reinforcement-learning/prioritized-replay/`. Published lessons, if you need to confirm what the course already taught, are in `/home/user/the-nightly-build/.nb-work/library/library/reinforcement-learning/`.

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

The page cites little. I need only what it will use:
1. Schaul, Quan, Antonoglou, Silver, "Prioritized Experience Replay" (ICLR 2016, arXiv 1511.05952): the Blind Cliffwalk setup exactly (states, actions, rewards, the learner they used, what they measured, the figure), the proportional and rank-based definitions, the α and β definitions and the values they used, the IS weight formula and its max-normalization, and how they set new transitions' priority. Exact sections and figure numbers.
2. Hessel et al., "Rainbow" (AAAI 2018, arXiv 1710.02298): the ablation — which figure/table, the metric (median human-normalized score), what each removal did, the authors' own wording on which mattered most and least, and the caveats they state. Record the hyperparameters for prioritization they used.
3. Whether any later paper challenged the ablation's ranking in a way that changes what the lesson should say (e.g. Obando-Ceron & Castro 2021 "Revisiting Rainbow"); one entry if relevant.
4. Confirm the current names and APIs the code may use (gymnasium, numpy, torch on CPU) still work as of December 2026 if you cite any.
Do not research dueling, distributional or noisy nets beyond one pointer each.
