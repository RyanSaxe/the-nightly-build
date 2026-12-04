# editor brief: feature/trainium3sr-decode-split (01)

Inputs:
- /home/user/the-nightly-build/.nb-work/feature/trainium3sr-decode-split/agent-artifacts/feature/trainium3sr-decode-split/editorial-direction.md — standing directions
- /home/user/the-nightly-build/.nb-work/feature/trainium3sr-decode-split/agent-artifacts/feature/trainium3sr-decode-split/commission.md — the commission, including "Decisions after research" (which replaced the original finding) and recent-pattern notes
- /home/user/the-nightly-build/.nb-work/feature/trainium3sr-decode-split/agent-artifacts/feature/trainium3sr-decode-split/writer/01/brief.md — the exact writer brief
- /home/user/the-nightly-build/.nb-work/feature/trainium3sr-decode-split/agent-artifacts/feature/trainium3sr-decode-split/writing-coach/01/voice-guide.md
- /home/user/the-nightly-build/.nb-work/feature/trainium3sr-decode-split/agent-artifacts/feature/trainium3sr-decode-split/researcher/01/evidence.md
- /home/user/the-nightly-build/.nb-work/feature/trainium3sr-decode-split/agent-artifacts/feature/trainium3sr-decode-split/writer/01/draft-handoff.md
- Article: /home/user/the-nightly-build/.nb-work/feature/trainium3sr-decode-split/library/feature/trainium3sr-decode-split.html
Output: /home/user/the-nightly-build/.nb-work/feature/trainium3sr-decode-split/agent-artifacts/feature/trainium3sr-decode-split/editor/01/editorial-review.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/feature/trainium3sr-decode-split/library/feature/trainium3sr-decode-split.html --series feature --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

Recent feature headlines/deks for pattern comparison: "Gaia DR4 publishes the individual position measurements of 2.8 billion sources" / "DPAC's orbit searches took in about 118 million of them, and the time series of the other 2.7 billion are open for anyone to fit."; "Sweden's AI-guided MRI trial randomised the scan, not the AI" / "Among the 1,315 women an AI flagged…"; "Epoch averages GB300 leads of 8× to 217× over the H100 into 25×" / "Jason Li, who built Epoch's inference index, has matched it…". Recent headings: short declaratives with a number ("One record per transit, 129.6 billion in all", "The orbit fits reached about 4 percent of the sources").
Priorities: recompute every derived figure the writer flagged (16/22/33% shares, 124 tok/s, "under a tenth", "at least 40 stages") and the chip counts; check that every Trn3SR figure is attributed as a SemiAnalysis estimate including in the headline and dek; verify the Nvidia "large memory capacity" fragment against the Nvidia post; check the attention/FFN description against the commission's decision. The word band is strict (600-1200) and the draft is at 1,185. The orchestrator set nb-meta model to "Claude" on purpose; leave it. Look at the rendered page (`nb preview` + Playwright) at phone and desktop width in both themes. After edits run `nb stamp` then the proof until BLOCK: 0. Do not commit or push.
