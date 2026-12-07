# editor brief: feature/el-nino-record-by-index (01)

Inputs:
- editorial-direction.md (../../editorial-direction.md): the exact standing directions
- commission.md (../../commission.md): topic, decisions, recent-pattern notes
- writing-coach/01/voice-guide.md: voice
- researcher/01/evidence.md: the claim set
- writer/01/brief.md: the exact writer brief
- writer/01/draft-handoff.md: the writer's handoff
Article: /home/user/the-nightly-build/.nb-work/feature/el-nino-record-by-index/library/feature/el-nino-record-by-index.html (chart scripts and PNGs beside it in el-nino-record-by-index/)
Output: editor/01/editorial-review.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/feature/el-nino-record-by-index/library/feature/el-nino-record-by-index.html --series feature --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

Recent-pattern notes: recent feature headlines lean on "Organization says/averages/offers + finding"; recent deks open with an attribution frame ("In X's preprint", "On X's estimates", "By X's own count") or stack a contrasting second figure with "and"; several recent pieces close on a dated next-release sentence. This edition's other pieces are a daily brief (Schumer, F-16, Eisenkot, OpenAI/Anthropic cryptography, YouTube AI payouts; no ENSO) and an RL lesson on REINFORCE baselines.

Points to judge: the headline calls the event "the record El Niño" while its claim is that it is not a record on the official index; make sure the headline is defensible as written. The dek is long for the one-lean-sentence standard. The writer reports chart text is small at phone width because the PNGs export at 1200 px; judge legibility on the rendered page and rebuild with `nb chart` if needed. The writer added arithmetic beyond the evidence record's Numbers block (December 2.82°C, Dec-Jan 2.56°C); recompute it. Strict ceiling 1,200 words, draft at 1,180. After any edit, run `nb stamp` then the proof until BLOCK: 0. Do not commit, push or open a PR.
