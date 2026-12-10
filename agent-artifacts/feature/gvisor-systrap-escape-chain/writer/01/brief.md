# writer brief: feature/gvisor-systrap-escape-chain (01)

Inputs:
- /home/user/the-nightly-build/.nb-work/feature/gvisor-systrap-escape-chain/agent-artifacts/feature/gvisor-systrap-escape-chain/editorial-direction.md — standing directions, including the feature series prompt
- /home/user/the-nightly-build/.nb-work/feature/gvisor-systrap-escape-chain/agent-artifacts/feature/gvisor-systrap-escape-chain/commission.md — topic, angle, decisions log (it corrects the topic paragraph's dates)
- /home/user/the-nightly-build/.nb-work/feature/gvisor-systrap-escape-chain/agent-artifacts/feature/gvisor-systrap-escape-chain/writing-coach/01/voice-guide.md — how this piece sounds
- /home/user/the-nightly-build/.nb-work/feature/gvisor-systrap-escape-chain/agent-artifacts/feature/gvisor-systrap-escape-chain/researcher/01/evidence.md — the complete claim set
Output: /home/user/the-nightly-build/.nb-work/feature/gvisor-systrap-escape-chain/agent-artifacts/feature/gvisor-systrap-escape-chain/writer/01/draft-handoff.md; the article is
/home/user/the-nightly-build/.nb-work/feature/gvisor-systrap-escape-chain/library/feature/gvisor-systrap-escape-chain.html
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/feature/gvisor-systrap-escape-chain/library/feature/gvisor-systrap-escape-chain.html --series feature --repo /home/user/the-nightly-build

Work from these inputs. Do not tour the repository, the Git history or the archive for
background. Where something you need is missing, ask me.

Recent headline, dek and heading shapes to break are in the commission's recent-pattern
notes. Strict mode: 600-1200 words and 2-4 flex sections are hard limits. The main visual is
an inline SVG of the chain drawn against gVisor's architecture, per press/editorial.md's
inline-SVG rules (theme variables, aria-label, ~400-unit viewBox). Look at every visual at
phone and desktop width in light and dark themes: `nb preview` plus Python Playwright with
chromium.launch(executable_path='/opt/pw-browsers/chromium'); do not run playwright install.
Harness for nb-meta: Claude Code; writer model: claude-opus-5-5.
