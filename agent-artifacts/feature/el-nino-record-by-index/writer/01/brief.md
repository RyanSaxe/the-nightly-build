# writer brief: feature/el-nino-record-by-index (01)

Inputs:
- editorial-direction.md (../../editorial-direction.md): the exact standing directions
- commission.md (../../commission.md): topic, decisions, patterns to break
- writing-coach/01/voice-guide.md: voice
- researcher/01/evidence.md: the complete claim set
Article: /home/user/the-nightly-build/.nb-work/feature/el-nino-record-by-index/library/feature/el-nino-record-by-index.html (initialized by nb start-article; contract and furniture catalogs under /home/user/the-nightly-build/.nb-work/feature/el-nino-record-by-index/.nb-context/)
Output: writer/01/draft-handoff.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/feature/el-nino-record-by-index/library/feature/el-nino-record-by-index.html --series feature --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

Recent shapes to break (from the last fifteen features):
- Openers: recent pieces open on the source's own claim then pivot to the paper's correction ("Their abstract's 'one-fifth' divides by..."; "Microsoft's final report blames..."). The WMO release invites the same move; if you open there, open on the numbers, not on a "but" reversal.
- Deks: avoid the attribution frame opener ("In X's preprint, ...", "On X's estimates, ...", "By X's own count, ...") and the figure-and-contrasting-figure "and" stack.
- Headlines: avoid "Organization says/averages/offers + finding".
- Closers: several recent pieces end on a dated next-release sentence ("...publishes again in January"). Do not end on CPC's next update date as the closing beat.

Run environment: Python charts via `nb chart` need the charts dependency group (`uv sync --group figure-capture --group charts` in /home/user/the-nightly-build if missing). Inline SVG diagrams per press/editorial.md. Check the rendered page at phone and desktop width in light and dark with `nb preview` and Playwright (Chromium is preinstalled; require('playwright') works). Writer model: record the harness as Claude Code and your model as your actual model id in nb-meta. Do not commit, push or open a PR.
