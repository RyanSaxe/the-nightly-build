# writer brief: feature/east-asia-offshore-turbine-count (01)

Inputs:
- `editorial-direction.md` (artifact root): standing directions, template identity, series prompt
- `commission.md` (artifact root): the assignment and the post-research angle decision at its end
- `writing-coach/01/voice-guide.md`: how it should sound
- `researcher/01/evidence.md`: the complete claim set; its scripts and outputs in `researcher/01/` hold the verified series for charts

Output: `writer/01/draft-handoff.md` in the artifact root, and the article at
`/home/user/the-nightly-build/.nb-work/feature/east-asia-offshore-turbine-count/library/feature/east-asia-offshore-turbine-count.html`

Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/feature/east-asia-offshore-turbine-count/library/feature/east-asia-offshore-turbine-count.html --series feature --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

Recent patterns to break are in the commission. Recent feature section headings ("Two tables posted on 3 December", "What each index subtracts", "What December would need") lean on "What X ..." constructions; avoid them. Build each chart from the researcher's verified series with `nb chart` (committed chart-N.py beside the article per `spec/charts.md`), and look at every visual in the rendered preview at phone and desktop width, light and dark. Harness for nb-meta: Claude Code; writer model: the model you run as.
