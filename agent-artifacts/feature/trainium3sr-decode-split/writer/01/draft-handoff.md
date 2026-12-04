# Draft handoff: feature/trainium3sr-decode-split (writer 01)

## Original work

The article takes Ergo's published config and dtype counts and works out bytes per token, the bandwidth one user needs at 2,200 tok/s, and the chips needed to hold 626 GB. It sets those figures against each design's SRAM capacity and bandwidth. The result: one Trn3SR's estimated bandwidth covers a single user three times over, so capacity sets the chip count (about 157, two racks), and per-token time goes to stage hops and batching rather than weight reads.

## Proof

`nb stamp` then `nb check ... --series feature --repo /home/user/the-nightly-build` (links checked): BLOCK 0, WARN 0, PUBLISHABLE. 1,185 words (band 600-1200, counted over all rendered text including SVG labels, tables and sources), 13 sources, 3 flex sections. No warning left on purpose.

Visuals inspected with `nb preview` + Playwright at 390 px and 1280 px, light and dark. No console errors, no page-level horizontal scroll. Both tables scroll sideways inside the runtime wrapper on a phone.

## Writer arithmetic and judgment calls for the editor

- These numbers are my own division of figures in the record. None is in the Numbers section as written:
  - share of one Trn3SR: 16 / 22 / 33% (64.0, 87.0, 132.2 TB/s ÷ 400 TB/s)
  - Trainium3 middle row: 124 tok/s (4.9 TB/s ÷ 39.6 GB)
  - "under a tenth" (38 µs of 455 µs)
  - "at least 40 stages" (157 chips ÷ 4 chips per stage)
- The 40-stage figure assumes every stage is four chips wide, as in Amazon's illustrative mapping. The prose says so ("At four chips a stage").
- The chips-versus-bandwidth step in "Capacity sets the chip count" is written as unattributed reasoning, per the orchestrator. Only the related SemiAnalysis point (more SRAM, fewer stages, lower latency) is cited.
- The Nvidia fragment "large memory capacity" comes from the Nvidia passage quoted in evidence Contradiction 2, not from the source's Quote field. It is worth a check against the post.
- Source list labels for the AWS/Amazon pages are descriptive ("Trainium3SR announcement"), because the record gives no page titles.
- Headline: "rack of Trainium3SR" uses AWS's system name, because Trn3SR is not introduced until the body. Under AWS's naming the system also includes Trainium3, which the orientation states.
- I cut the following for the word band: Cerebras's 981 tok/s Kimi K2.6 measurement, Splitwise Insight VII (A100/H100), the CPTC note, and SemiAnalysis's agentic-workload caveat. I can restore any of them if the editor trades words.
- nb-meta `model` is "Claude", per the orchestrator's decision. `harness` is "Claude Code".

## Open questions

None blocking.
