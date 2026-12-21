# Editorial review: feature/a220-dual-engine-shutdown (editor/01)

## Correct

Thesis, from the draft alone: a noise filter in FADEC software V2.11.10 switched on a
thrust-control-malfunction detector whose deceleration test had no altitude term, and
because every controller channel on both engines ran that code, one normal high-altitude
spool-down set both engines to shut down at touchdown. The claims under it:

1. The detector latched a spurious detection in flight and acted on it at weight-on-wheels,
   with no way to release the latch (TSB 1.6.11.4, 1.6.11.7, 2.6). Held.
2. The detector had never been able to fire in V2.9, and filtering the noise in V2.11.10
   exposed an incomplete design requirement, a fix that reached the fleet through an AD
   issued for compressor failures (1.6.11.5, 2.1.1, 2.1.2; FAA AD 2021-14-06). Held. I
   checked the AD text for "V2.11.10.4 or later", the 12 August 2021 effective date and the
   120 days.
3. Three of four channels detected independently, and the shared requirement defeated the
   redundancy that certification assumed (1.6.8, 1.17.2.4.9, 2.5.1, finding 1). Held, but
   the certification paragraph under it broke. Details below.

Breaks, with the source and the fix:

- **Certification "disputed".** The draft said whether anyone weighed detection on both
  engines at once "is disputed", then set Transport Canada's undocumented claim against
  Airbus Canada's email. TSB 1.17.5.2 (PDF p. 65) says in the Board's own voice that the
  certification safety analysis considered simultaneous spurious detection on both engines
  as a potential cause of total loss of thrust. It then explains why that changed nothing:
  under ARP 4761 the probability of a software error cannot be quantified, so the numbers
  covered only the sensing hardware, and the assurance level "only accounted for coding
  errors" (p. 66). I replaced the dispute with that mechanism. I also added the
  authorized footnote 45 to 1.6.11.8 (PDF p. 34): the stability and control evaluations
  left out a dual-engine UHT "given the extreme unlikelihood" of one. I opened the
  passage and confirmed the wording. Working assumption, since I could not ask: the TSB
  sentence counts as the primary governing over the record's TC-versus-Airbus framing.
  It does not contradict the record, it reads further into the same section. The piece
  still never says nobody looked. To pay for the words I dropped TC's undocumented claim
  and the Airbus quote. If the orchestrator wants the Airbus line back, it costs about 16
  words.
- **Wrong report title.** The source entry called the report "dual-engine shutdown on
  landing". The cover title is "Uncommanded dual-engine shutdown on touchdown". The
  commission's reuse condition for the two TSB figures needs the full title, the TSB as
  author and the URL, so I corrected the title to "Air transportation safety
  investigation report A21F0092: Uncommanded dual-engine shutdown on touchdown".
- **"No term for altitude" overstated.** The dek and the orientation said the detector's
  requirement had no altitude term. TSB 2.1.1 (p. 90) says the abnormally-high-N1
  threshold does vary with altitude through IDLE. Only the deceleration parameter and
  persistence time were fixed. Both lines now say "deceleration test".
- **"In flight its only effect is a caution message."** A standby-channel detection
  raises no message (1.6.8, p. 24), which is the whole story of the left engine. It now
  reads "leaves the engine running and can raise a caution message".
- **"After the right engine answered both levers."** This garbled 1.1 (p. 13), where the
  crew advanced both levers and both engines responded normally. Fixed.
- **"Judged … a low risk and issued no directive."** Airbus Canada cannot issue an
  airworthiness directive. Now "judged that condition a low risk to the fleet, and no
  directive mandated the fix" (1.6.11.5, p. 31).
- **Sample timing.** The draft said the report "gives no reason beyond sample timing" for
  the left active channel. The report states the general sample-timing point (1.6.8) and
  does not apply it to that channel. Narrowed to "the report does not analyse why". That
  narrowing matches what the record supports. It hides no gap in the reporting.
- **"Finds no universal altitude threshold, so the figures here are schematic."** The
  footnote (1.6.9, p. 25) says no universal threshold separates high altitude from low.
  The figures are schematic because the TSB drew them that way, not because of the
  footnote. I split the two: the prose keeps the threshold sentence and the captions now
  say "schematic". CF-2022-11 is labelled interim, because its 16,000 ft figure is a crew
  procedure trigger written before the final report.
- **Locators.** Section 1.6.8 is on PDF pp. 23–24, not p. 21. I corrected it in three
  places. 1.17.2.8's manuals sentence is on p. 60 and the 2.3 finding on p. 94. The
  closing sentence now cites 2.5.1 and 2.5.2 (pp. 95–96).

Every printed href opened with curl and a browser User-Agent: TSB report HTML (200, title
"Air transportation safety investigation report A21F0092"), FAA AD 2021-14-06 and
2022-27-04 PDFs on govinfo (200), the TC CF-2022-11 copy on EASA (200), and the EASA
listing for US-2022-27-04 (200, fields match the caption). WebFetch gets a 403 from the
TSB host, but a browser gets the page. Kinds: all five are primary for what they are cited
for. EASA is cited only for the fact that it lists the FAA directive. Headline, dek and
subheads: registration, flight, date, engine model, times, version numbers and the
three-of-four count all match the report.

## Reads well

What went:
- "The TSB says that 'from a certification standpoint' the software 'performed as
  designed with respect to its coding.'" Cut for words once the certification paragraph
  carried "only accounted for coding errors", which makes the same point with the
  mechanism attached.
- "And the engine was at altitude, where it slows more slowly anyway." It repeated the
  previous paragraph's altitude sentence.
- The "disputed" sentence and its two attributions, replaced as above.

What I lifted: "the early mid-thrust crossing started the persistence clock" now says how
a quick lever move starts the clock at mid-thrust while the engine is rate-limited, which
is the TSB's 1.6.10 mechanism in plain order. "Engines slow more slowly" now reads
"decelerates more slowly". The orientation's "The detector's requirement" pointed back to
a detector the opening had not introduced, so it now reads "The requirement behind that
detection". The closing sentence says what the piece built: certification credited
independence to sensors and controllers, and the standards verified the code against one
requirement without validating it. That is a conclusion, not a recommendation or a
settle-it step.

Recent record. The opener starts on the event rather than on a named document's finding.
The close is a conclusion. No heading uses a clock range or a quoted score. I rebuilt the
dek, which leaned on a figure plus a "so" clause close to the recent figure-plus-"which/and"
mold, as a causal sentence: "Because every engine-control channel … ran the same
deceleration test, fixed for every altitude, one quick pull to idle in July 2021 set both
engines to shut down at touchdown." I kept the headline. Its subject is a thing, not a
named actor or document, and it puts the surprise first: the fix exposed the flaw. The last
heading changed from "Three of four channels detected, each on its own" to "Four
independent channels ran one requirement". The section ends on the certification argument,
and someone reading only the headings now reaches the thesis.

No borrowed exemplar phrasing found. The register matches the guide: short declaratives,
the subject's own terms defined once (FADEC, TCM, UHT, weight-on-wheels, persistence time).

## The experience

I rendered with `nb preview` and Playwright at 390 px and 1280 px, light and dark. There is
no horizontal scroll at either width. All three SVGs read in both themes, with no
overlapping labels and no arrows that stop short. The crossed-out release path in Fig. 2 is
clear. I checked Fig. 1's scale against the times: 1615:42, 1639:40 and 1641:29 fall where
the subtraction puts them. The TSB figures keep their white ground in dark mode, which is
right for captured source images. The captions are labels with the TSB figure number,
"schematic" and the version. Each states what the trace does in one clause, as the TSB's
own caption does.

What the piece gives beyond its sources: it pulls the TSB's 120 pages into one mechanism.
A cleanup that made a detector work exposed a requirement gap, and four channels running
that requirement turned "independent engines" into one decision. The certification
arithmetic shows why nobody saw it: the hardware got probabilities, and the shared software
was credited through an assurance level that only covered coding. This agrees with the
writer's original-work sentence. Mine adds the certification arithmetic, which the draft
had cut.

## Edits

- Dek (header and nb-meta): rebuilt as a causal sentence about the shared deceleration test.
- Orientation: "State of Design and State of Manufacture" to "State of Design and Manufacture"; "released on" to "released".
- Orientation: "The detector's requirement had no term for altitude" to "The requirement behind that detection had no altitude term in its deceleration test".
- Latch paragraph: "In flight its only effect is a caution message …" to "In flight it leaves the engine running and can raise a caution message. When weight-on-wheels … turns true, the engine shuts down."
- Caution paragraph: "after the right engine answered both levers" to "because both engines answered the levers normally"; locator pages to 18-20, 60, 94.
- Dormant section: "a low risk and issued no directive" to "a low risk to the fleet, and no directive mandated the fix".
- Dormant section: "Engines slow more slowly" to "An engine decelerates more slowly".
- Dormant section: the persistence-clock sentence was rewritten around a quick lever move.
- Dormant section: the redundant "at altitude … slows more slowly anyway" sentence was cut.
- Dormant section: "directive CF-2022-11 said erroneous detection can occur" to "interim directive CF-2022-11 put erroneous detection"; the threshold sentence no longer claims it explains the schematic figures.
- Fig. 2 caption shortened to "The detector's logic as the report describes it."
- Fig. 3 and Fig. 4 captions relabelled with "schematic" and tightened.
- Heading "Three of four channels detected, each on its own" to "Four independent channels ran one requirement".
- Channels paragraph: "gives no reason beyond sample timing" to "does not analyse why".
- Certification paragraph: the "disputed" sentences were replaced with the safety-analysis mechanism (1.17.5.2, pp. 65-66) and footnote 45 (1.6.11.8, p. 34); the finding now quotes "the redundancy normally associated with independent systems was negated."
- Fix paragraph: recast as "FAA AD 2022-27-04 requires the correction, V2.11.14.1 or later, which …"; "EASA publishes the directive as" to "EASA lists it as".
- Close: the 1.17.5.3 quote was cut; "Certification credited independence to sensors and controllers." now leads; the locator is 2.5.1 and 2.5.2, pp. 95-96.
- Locators for 1.6.8 corrected from p. 21 to pp. 23-24 / p. 24 in three places.
- Source 1: corrected to the report's full title, and its locator summary was widened to the sections now cited.
- `nb stamp`: 1,199 words, 5 sources, 5 min.

Proof after edits: `nb check … --series feature`: BLOCK 0, WARN 0, PUBLISHABLE.

## Decision

approve: the argument holds against the report, the certification paragraph now states
what the TSB found rather than a dispute it resolves itself, and nothing that blocks
publication remains.
