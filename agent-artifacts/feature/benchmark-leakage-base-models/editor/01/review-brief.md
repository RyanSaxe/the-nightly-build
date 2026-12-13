# editor brief: feature/benchmark-leakage-base-models (01)

Inputs:
- ../../editorial-direction.md — standing directions
- ../../commission.md — angle, boundaries, recent patterns (note: its scouted figures were superseded by the evidence)
- ../../writer/01/brief.md — the exact writer brief, with post-evidence decisions
- ../../writing-coach/01/voice-guide.md — voice
- ../../researcher/01/evidence.md — claim set (open when a concern calls for it)
- ../../writer/01/draft-handoff.md — open the original-work sentence last
- The article: /home/user/the-nightly-build/.nb-work/feature/benchmark-leakage-base-models/library/feature/benchmark-leakage-base-models.html (chart-1.py/png beside it)

Output: editor/01/editorial-review.md (beside this brief)
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/feature/benchmark-leakage-base-models/library/feature/benchmark-leakage-base-models.html --series feature --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

Recent-pattern notes from the feature series: long number-stacked headlines; deks stacking figures with commas and "and" or closing on a peer-review caveat; headings opening with a count or a model name; LLM-evaluation pieces (6 Dec, 30 Nov) built a "remove X and the effect remains" section. The draft's dek leads with a ranking reversal; check it is not the stacked mold.

Points to test hardest: the writer's own arithmetic (five of 80 cells over 20%; 14.1 of ERNIE's 16.6 points from four benchmarks; averages without WinoGrande/DROP zeroed) against Table 4 and Table 9 in the evidence; the headline "Most of the benchmark leakage in four base models comes from one" against the denominator that makes it true; every statement about a named vendor (no intent claimed; no response published); the inline-SVG grid values against Table 4. Word count is 1,192 against a hard 1,200. After edits run `nb stamp`, then the proof with links to BLOCK: 0, and look at the rendered figures at phone and desktop, light and dark (Playwright: executablePath '/opt/pw-browsers/chromium' if needed). Do not commit or push.
