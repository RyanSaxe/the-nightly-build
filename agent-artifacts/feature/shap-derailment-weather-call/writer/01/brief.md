# writer brief: feature/shap-derailment-weather-call (01)

Inputs:
- agent-artifacts/feature/shap-derailment-weather-call/commission.md — read the "Re-angle after research" section; it supersedes the working claim above it
- agent-artifacts/feature/shap-derailment-weather-call/editorial-direction.md
- agent-artifacts/feature/shap-derailment-weather-call/writing-coach/01/voice-guide.md
- agent-artifacts/feature/shap-derailment-weather-call/researcher/01/evidence.md — the complete claim set
- library/feature/shap-derailment-weather-call.html — the initialized article
Output: agent-artifacts/feature/shap-derailment-weather-call/writer/01/draft-handoff.md
Proof:  /home/user/the-nightly-build/nb check /home/user/the-nightly-build/.nb-work/feature/shap-derailment-weather-call/library/feature/shap-derailment-weather-call.html --series feature --repo /home/user/the-nightly-build

(All paths relative to /home/user/the-nightly-build/.nb-work/feature/shap-derailment-weather-call/.)

Work from these inputs. Do not tour the repository, the Git history or the
archive for background. Where something you need is missing, ask me.

The voice guide was written before the re-angle; its register advice holds,
and its emphasis on the sensors gives way to the commission's new claim.
Build each section around a visual (timeline from the 2 November call to
impact; the slope, drain and sensor layout; the decision-tool score). Network
Rail-credited figures (figs 6, 9) are third-party: redraw them as inline SVG
rather than capturing. RAIB's own figures may be captured with `nb asset`.
Check every visual rendered at phone and desktop width in light and dark
(`nb preview` plus Playwright; Chromium is preinstalled, require('playwright')
works). Strict 600–1,200 words.
