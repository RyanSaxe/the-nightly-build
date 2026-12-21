# Commission: feature/a220-dual-engine-shutdown

Authorized by `nb duty` for Monday 21 December 2026 (UTC), open section. Template:
article. Strict word band 600–1,200, 2–4 flexible sections, at least five sources.
Writer runs at high effort; editor at the orchestrator's model, high effort.

## Topic and angle

The Transportation Safety Board of Canada's final investigation report A21F0092,
published 16 December 2026, on the airBaltic Airbus A220-300 whose two Pratt & Whitney
PW1500G engines both shut down on landing in 2021.

Working angle, to be tested and narrowed by the evidence: the two engines were
independent hardware running the same FADEC software, and one latent condition in it
(a thrust-control-malfunction detector that took a slow high-altitude spool-down for a
fault, latched the fault without telling the crew, and acted on it at weight-on-wheels)
reached both engines at once. The reason to read it now is the final report; the
original work is drawing the mechanism and the redundancy assumption it defeated, for a
reader who builds replicated production systems.

The angle is the researcher's to break. If the TSB attributes the event differently,
or certification did in fact account for common-mode software faults, the piece
follows the report, and I will re-decide the angle.

## Decisions

- Primary documents govern: the TSB report (exact findings as to causes and risk,
  recommendation or safety-action IDs, timings), FAA AD 2022-27-04 and its NPRM, EASA's
  adoption, Pratt & Whitney / Airbus statements where they own a claim. Secondary
  coverage gives context only.
- Visuals carry each section (series prompt): candidates are the detector's latch
  logic as a state diagram with the weight-on-wheels gate; the event timeline from
  cruise to both engines off; the redundancy picture (two channels, one code path);
  before and after the software fix. Inline SVG per `press/editorial.md`.
- Name the aircraft registration, flight, date and place exactly as the TSB states
  them. Explain why a Canadian board investigated a Latvian operator's aircraft only
  if the report says so.
- The generalization to replicated software systems is allowed only as far as the
  report's own findings support it; no invented software-industry statistics.
- No speculation about events outside the report.

## Recent display patterns to break

Recent feature headlines put a named actor or document first followed by a past-tense
finding ("LiteLLM's proxy checked...", "Debris lay at Shap for 90 minutes...",
"Counting bank holidays adds..."). Recent deks lean on one precise figure plus a
"which"/"and" second clause. The Shap piece (18 Dec) was also a safety-board report
with a timeline section ("From 04:40 to 06:09:30") and a section quoting a risk
score in its heading; do not repeat a clock-range heading or a heading built on a
quoted score.

## Neighbouring articles tonight

- daily-brief/2026-12-21 (news digest; no aviation item expected)
- reinforcement-learning/random-network-distillation (lesson; no overlap)

## Angle as re-decided after researcher/01

The evidence corrects the working angle in four places, and the piece follows the
report:
- The crew was told: R THROTTLE FAIL appeared at 1612:44 and stayed. The gap is that
  the caution was shared with another fault, and neither the FCOM nor the procedure said
  it could mean shutdown on landing. The left engine gave no message because only its
  standby channel detected.
- Three of four channels detected, each on its own.
- The detector had been dormant: in V2.9 signal noise kept it from ever firing; the
  V2.11.10 filtering exposed the missing altitude dependence in its requirement, which
  the TSB calls an incomplete design requirement, not a coding error.
- Certification did consider common-mode loss of thrust. Standards treated software
  through development assurance rather than common-cause analysis; Transport Canada
  says it considered simultaneous spurious detection but supplied no documents, and
  Airbus Canada says it did not evaluate it. Say what the standards required; do not
  say nobody looked.

Decided angle: a fix that removed noise from a detector that had never fired exposed a
requirement with no altitude term, and because all four FADEC channels ran the same
software, the one latent condition reached both engines and acted at touchdown.
Visuals carry the mechanism without inventing thresholds: the report publishes no
numeric deceleration threshold, persistence time or detection altitude, so diagrams
stay schematic and say so. The TSB's Figures 6–9 (V2.9 versus V2.11.10, real fault
versus normal slow deceleration) are the preferred source asset if captured with
`nb asset` and attributed; otherwise redraw them schematically.

## Decisions after writer/01

- TSB figures: the paper is non-commercial, and the TSB permits non-commercial
  reproduction with the full title, author and URL. Keep the two captured figures; their
  captions or the cited source entry must carry the report title, the TSB as author,
  and the report URL.
- TSB §1.6.11.8 footnote (PDF p. 34) saying a dual-engine condition "was not evaluated"
  in the stability-and-control work: authorized as evidence for the editor to use if
  the editor opens the passage and confirms the wording, since it bears on what
  certification examined. Record the locator if used.
- Figure 9 locator: PDF p. 33 (the writer's correction of the record).
