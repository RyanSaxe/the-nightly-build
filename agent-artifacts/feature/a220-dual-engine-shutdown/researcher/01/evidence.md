# Evidence: feature/a220-dual-engine-shutdown (researcher 01)

The TSB report supports the core of the commissioned angle: two engines with separate controllers ran identical FADEC software, one missing requirement in the thrust-control-malfunction (TCM) detector made both controllers misread a normal high-altitude spool-down as a fault, the fault was latched until shutdown, and the engines shut down together when weight-on-wheels was reached. The TSB states the common-cause finding itself (A21F0092 sections 2.5.1, 3.1). The angle needs four corrections. (1) "Without telling the crew" is wrong as written: the right engine did raise a caution message, which stayed on after the condition ended. The left engine was silent because only its standby channel detected the fault, and only the active channel can annunciate. The message text was shared with a different fault and the manuals never said it could mean an automatic shutdown. (2) The shutdown was not 3-of-3 or 2-of-2: 3 of the 4 channels (right active, right standby, left standby) detected, and each channel decided alone. (3) The detector had been unable to fire at all in the first software version (V2.9) because noise in its deceleration signal always confirmed "decelerating". Filtering the noise in V2.11.10 exposed the missing altitude requirement. A fault that sat dormant until an unrelated-looking cleanup is a stronger mechanism than "latent condition" and the report documents it. (4) Certification did consider the engines as a common-mode risk, but only at hardware and input level: Transport Canada (TC) judged that separate inputs per engine were enough and that software need not be analysed for common mode. The TSB's finding is that standards did not require identical software to be treated as a common-cause contributor. The piece may say standards did not require it. It may not say nobody looked at common mode. The evidence is thin on three things: the report publishes no numeric deceleration threshold, persistence time or altitude of detection (the figures are labelled schematic or "not to scale"); no EASA-issued directive exists that I could find (EASA lists the FAA directive); and neither Pratt & Whitney nor Airbus has a public statement on the final report that I could find. Their positions appear only inside the TSB report.

## Sources

### 1. TSB final report A21F0092 (primary)

```text
URL:         https://www.tsb.gc.ca/eng/rapports-reports/aviation/2021/a21f0092/a21f0092.html
             PDF: https://www.tsb.gc.ca/sites/default/files/2026-12/A21F0092-ENG.pdf (120 pages)
Kind:        primary. The Transportation Safety Board of Canada authored the findings, and it is the investigating body (not the aircraft designer, engine maker, operator or regulator whose conduct it reviews). It says it does not assign fault (cover note).
Establishes: everything under "Numbers" and "Contradictions" below, firsthand, except where a section quotes another party's email or document (marked below).
Paraphrase:  see below
Locators:    HTML section numbers; PDF page numbers are PDF page index (page 6 = Executive summary). HTML returned 200 to curl with a browser User-Agent. Released 16 December 2026, authorised by the Board 19 August 2026 (closing paragraph of section 4.3.1, PDF p.111).
```

Event facts. Executive summary and 1.1 (PDF pp.6, 12 to 13). Air Baltic Corporation AS, C Series Aircraft Limited Partnership BD-500-1A11 (A220-300), registration YL-AAQ, serial 55052, flight 1P9 (BTI1P9), Riga International (EVRA) to København/Kastrup (EKCH), Copenhagen, Denmark, 11 July 2021. Departed EVRA 1530 UTC, planned flight level 400, planned duration 1 h 09 min. Captain left seat (pilot monitoring), first officer right seat (pilot flying). 5 crew, 86 passengers, no injuries, no damage (1.2, 1.3). Total airframe time 4,300.5 hours, engines two Pratt & Whitney PW1521G-3 (Table 2, 1.6.1). Weather VMC, bare and dry runway 04L, 3,600 m (1.7, 1.10).

Why a Canadian board investigated. Section 1.0 (PDF p.12) and Executive summary: Accident Investigation Board Denmark delegated the investigation to the TSB under ICAO Annex 13 "because Canada is the aircraft's State of Design and State of Manufacture". The report does not describe the operator's nationality. Its only Latvia reference is the departure airport.

Timeline (all UTC, section 1.1, PDF pp.12 to 13):
- 1611: descent started, autothrottle active, autopilot engaged, target Mach 0.76. Through 39,320 ft the target altitude was set to 24,000 ft and target speed to Mach 0.75. Autothrottle idled the thrust. Speed settled at Mach 0.755 then fell toward Mach 0.74 (the report attributes this to a headwind fluctuating from 20 to 10 knots).
- First officer raised target speed to Mach 0.76. Autothrottle commanded maximum thrust. Crew selected Mach 0.72, saw speed keep rising, and the first officer moved both thrust levers to IDLE quickly, which disengaged the autothrottle. No overspeed warning sounded.
- 1612:44: R THROTTLE FAIL (Caution) on the multi-function display, master CAUTION. Mach had reached 0.784. First officer extended speed brakes.
- 1615:42: crew began the R THROTTLE FAIL non-normal procedure, advanced both thrust levers together to check response, both responded normally, crew judged the message possibly false.
- 1617:47: landing distance computed with operational landing distance (OLD) factor 1.20.
- 1639:40: non-normal procedure completed. 1639:59: touchdown. 1640:00: "with both main landing gears compressed" the FADEC shut down both engines. 1640:05: master WARNING and CAUTION. About 3 s later the captain announced dual-engine failure. 4 s after that he took over, because only the left-side display units work on emergency power. Differential braking kept the aircraft on the centreline, it left the runway by the high-speed taxiway, and stopped on the taxiway at 1641:29.
- The report does not give the aircraft's altitude at 1612:44 or the moment the detector tripped. The first indication is the message time.

Findings as to causes and contributing factors (3.1, PDF p.98). There are nine unnumbered findings, in this order:
1. At type certification, standards did not require identical software controlling each engine to be considered a contributor to common cause failure conditions if development errors produce identical faults. Same TCM algorithm on both engines "negated" the redundancy normally associated with independent systems.
2. Design requirements of the TCM algorithm were incomplete: same deceleration-rate parameter and persistence time at all altitudes, so a normal deceleration at high altitude could meet the UHT criteria.
3. Autothrottle-commanded acceleration followed quickly by pilot-commanded idle, plus slower engine deceleration at high altitude, caused both TCM systems to detect UHT spuriously.
4. Right engine detected on active and standby channels, left on standby only, so only the R THROTTLE FAIL message showed.
5. Designer, in agreement with TC, treated TCM as fully automated, so the function was not described to operator or crew.
6. Crew judged the R message possibly false because the engine responded normally, and continued unaware.
7. No L message appeared, so crew had no cue about the left engine.
8. Neither the message nor the procedure indicated a shutdown on landing, so crew did not prepare for an all-engines-out landing.
9. "For undetermined reasons" the TCM was designed to latch the detection until the engine is shut down manually in flight or automatically at weight-on-wheels.

Findings as to risk (3.2): V&V models not required to use real-world operational data may miss unintended functions. Safety features later found not to work, with a fix not made mandatory, leave intended safety unmet. A fault detected but not displayed leaves crews unable to assess. No mitigation required for algorithm errors in software-controlled systems raises in-flight failure risk.

Recommendation and concerns (4.2, 4.3.1; PDF pp.102 to 108 and 111; ASC26-01 on p.105, ASC26-02 on p.107, A26-01 on pp.11 and 111): Recommendation A26-01 to the Department of Transport: develop guidance, with international authorities and industry, for systematically assessing aircraft-level effects of fully automated system faults, including assumptions about crew response and what information crews need. Safety concern ASC26-01 (insufficient guidance on common-mode software error assessment and error-tolerance strategies). Safety concern ASC26-02 (limited guidance on exhaustive algorithm validation and writing complete product design requirements). The Board "will monitor" both concerns.

Detector logic (1.6.11.4, PDF p.29). The detector declares UHT when all of the following hold for longer than the persistence time: thrust lever angle in the low-thrust range (at or below mid-thrust, 23°); abnormally high N1 (report uses 75% as a representation, and says the real value is "a complex calculation that is nominally 50% above engine IDLE" that varies with altitude and temperature); engine not decelerating at a prescribed rate (measured by N1_dot and N2_dot). If N1 falls below 75% during the persistence time, detection is suspended. When deceleration is confirmed, monitoring is suspended for a "suspension period". Once detected, the algorithm latches. On the ground, with no reverse thrust, a detected UHT shuts the engine within 1 second once the thrust lever is below mid-thrust (1.6.11.3). In the air the TCM only triggers the caution, and the engine shuts down on weight-on-wheels. Weight-on-wheels is true if 3 of 4 main-gear sensors are ON, or at least one on each main gear with the others invalid, or any 2 main plus both nose sensors (1.6.2, PDF p.15).

Why high altitude and a fast lever move together trip it (1.6.9, 1.6.10, 2.1.1, 2.2, PDF pp.24 to 25, 89, 91). Engine deceleration is slower at high altitude. The FADEC limits N2 deceleration regardless of how fast the lever moves. The persistence time starts when the lever passes mid-thrust, so a faster lever movement starts the clock sooner while the engine is still rate-limited. The deceleration parameter and persistence time are the same at every altitude. "No such treatment" (altitude adjustment) is applied to the deceleration rate although it is applied to the abnormally-high-N1 threshold, so "mixed levels of detail are used" (2.1.1). The report calls this an incomplete design requirement, not a coding error (2.1.1, 1.17.2.4.3 "the error in the algorithm concerning the deceleration criteria was not detected").

Dormant-then-exposed history (1.6.11.5, 2.1.2; PDF pp.30, 90). V2.9 was the first in-service version. Its UHT logic was the same as later versions, but noise on N2_dot always exceeded the prescribed rate, so deceleration was always "confirmed" and UHT could never be detected. Airbus Canada found this when it reviewed in-service data. V2.11.10 filtered the noise. That version was on the occurrence aircraft. TC and Airbus Canada assessed the older condition as "a low risk to the fleet" and issued no airworthiness directive. FAA AD 2021-14-06, issued for a different reason (low-pressure compressor rotor 1 failures in NTSB incidents ENG19IA029, ENG19IA034, ENG20LA001, ENG20LA015, which correspond to TSB A19F0198, A19F0242, A19F0259, A20F0035), mandated V2.11.10.4. It took effect 12 August 2021 with 120 days to comply, so the detector fix "was indirectly mandated into the fleet." The TSB finding as to risk at 2.1.2: although it was known shortly after entry into service that the detector could not detect UHT, the fix was not made mandatory.

Latching (1.6.11.7, 2.6; PDF pp.33, 96). "At the time of the occurrence, there was no option to release the latch." "The investigation was unable to determine the rationale for the indefinite latching." Pratt & Whitney's standard practice is to release the latch after twice the persistence time (2.6).

Four channels, one code path (1.6.8, 1.17.2.4.9; PDF pp.21, 55). Each engine has its own FADEC with a dual-channel electronic engine control (EEC). The two channels per engine are "electrically redundant, run identical software, receive data from redundant sensors". For UHT, sensor data go independently to both channels. Either the active or the standby channel "can independently detect a fault and command an accommodation (e.g., engine shutdown), but only a detection by the active channel results in an annunciation." Small differences in sample timing can produce different outcomes. At certification, guidance did not address whether a standby-channel detection would command without annunciation (1.6.8). Section 1.17.2.4.9: all four channels received similar input (engine N1 and N2 acceleration, thrust lever positions), processed by identical V2.11.10 software, and "Of the 4 independent channels, 3 channels detected a condition that met the FADEC logic criteria for a UHT condition."

What certification assumed (1.17.2.4.7, 1.17.2.4.9, 1.17.5.2, 2.5.1, 2.5.2, 4.2.1; PDF pp.52 to 55, 65 to 66, 95 to 96, 102 to 105):
- TC and FAA consider each engine and its software "independent and isolated from the other engine". The report notes this is inconsistent with the FAA advisory circular's own statement that electronic engine control "entails ... an increased risk of failures affecting more than one engine" (AC 33.28-3, section 1-5), and that the position fits the ARP 4761 definition of independence but not the ARP 4754A one (footnote at 1.17.2.4.7).
- Section 1.17.2.4.9: "TC examined total loss of thrust as a common mode failure to determine if mitigation was required." TC found that different inputs feeding each engine was sufficient, "even though either channel on each engine may activate TCMA based on the same software algorithm." TC's interpretation: software is assessed by development assurance level, "therefore, they are not required to be considered for common mode analysis."
- 1.17.5.2: quantitative safety analysis covered only the hardware that sensed the monitored parameters. Software error probability cannot be quantified (ARP 4761), so software is handled through development assurance level, which "only accounted for coding errors." TC told the TSB simultaneous spurious detection on both engines was considered but "the investigation did not receive formal documentation from TC related to this."
- 1.17.5.3: algorithms are system requirements, not software, so DO-178B does not cover validating them. "From a certification standpoint, the software performed as designed with respect to its coding."
- 1.18.10.2.1: on 8 May 2025 the Certification Management Team (Brazil ANAC, EASA, FAA, Transport Canada) approved a harmonised interpretation on common mode errors that says existing 25.1309 requirements "do not sufficiently account for failure conditions that manifest from common errors in development". The TSB welcomes it and says (4.2.1) it is unclear how it applies to powerplant installations and it lacks acceptable means of compliance detail.
- 1.18.10.2.3: TC issued Advisory Circular 525-022 on 24 July 2026 (aircraft-level integration testing, including common mode errors). The TSB says it addresses the concerns in the original TC worklist item (4.2.2).

Certification testing and the missing altitude coverage (1.17.5.1, 2.1.2; PDF pp.64, 90). Testing used bench simulation (NPSS), a test rig and flight tests. NPSS has no signal noise or wear. Pratt & Whitney found the model "was conservative with respect to general engine operation but was more liberal when it came to UHT detection". Certification flights "did not spuriously detect any UHT conditions" but "did not fully evaluate the engine deceleration rate at higher altitude." In flight test a UHT could not be induced, so crew procedures were validated without one (1.17.6), and the flight-test pilots were TC personnel who knew the system (1.17.6).

Crew information (1.6.3.4, 1.17.2.7, 1.17.2.8; PDF pp.18 to 20, 58 to 60). The R and L THROTTLE FAIL messages are triggered by either an unrecognised throttle position or a TCM UHT detection. Only the UHT case causes a shutdown on landing. The FCOM at the time said the messages indicated only that the lever position was not recognised. The non-normal procedure (Figure 4, 1.6.3.5) tells crews to select the autothrottle off, set the lever to IDLE and confirm the engine goes to idle. It does not mention shutdown on landing. Designer and TC agreed TCM was "fully automated", outside human-factors requirements, and TC reasoned an automatic shutdown on landing equals an engine failure crews are trained for (1.17.2.8). The message stayed displayed after the condition ended (1.17.2.9), which the report links to a flight-crew-alert rule (525.1322(a)(3)) that certification had treated as not applicable.

Safety action (4.1; PDF pp.100 to 101). Airbus Canada: All Operators Message CS-AOM-72-00-0010 on 14 July 2021. Flight Operation Note CS-FON-72-00-004 Rev NC on 16 July 2021 (start the APU, OLD factors 1.40 dry or wet and 2.00 contaminated). FCOM Vol. 1 revised 4 February 2022 to explain the TCM protection. AFM non-normal procedure later told crews of the possible shutdown but "after the introduction of FADEC system software version V2.11.14 (SB BD500-732013), the AFM non-normal procedure was updated to remove the information related to potential automatic engine shutdown." Transport Canada: AD CF-2021-44 and Global AMOC AARDG-2021/A54, superseded by AD CF-2022-11. Pratt & Whitney with Airbus Canada: new FADEC software released in the 4th quarter of 2022, correcting the condition and the latching (latch releases and the message clears "after a certain amount of time if the system determines that a UHT condition no longer exists"). Pratt & Whitney amended its development process "for more comprehensive test condition coverage during the validation of system requirements" and reviewed other FADEC logics, finding none "more liberal". FAA: AD 2022-27-04 on 27 December 2022, requiring V2.11.14.1 or later.

Other events and precedents the report cites (1.18.5 to 1.18.8, 4.2.1, 4.2.2; PDF from p.74, and pp.102 to 107): China Airlines A330-302 B-18302, 14 June 2020, three flight control primary computers failed quasi-simultaneously at touchdown (TTSB-AOR-21-09-001); Boeing 787 localizer capture reports by Hong Kong AAIA (March 2023); Qantas A330-303 VH-QPA, 7 October 2008, a flight control algorithm limitation (ATSB AO-2008-070); Boeing 777-300ER GE90-115B FADEC thrust rollback, FAA Emergency AD 2006-20-51; Lion Air 737 MAX report KNKT.18.10.35.04 (information about an automatic system left out of manuals). The report cites no other occurrence of a spurious UHT detection on an A220.

Quote:
"Even though the 2 engines were designed and certified as independent and redundant systems, the fact that both engines shut down following the spurious detection of a UHT condition illustrates how identical software operating under similar conditions can generate faults that lead to near-simultaneous system-level failures." (4.2, PDF p.101)
"The aircraft systems functioned in accordance with their type design in this occurrence" (1.6.1) and "functioned as designed, but not as intended because of an error in the algorithm" (2.0 opening).

### 2. TSB investigation page and news release (primary)

```text
URL:         https://www.tsb.gc.ca/eng/enquetes-investigations/aviation/2021/a21f0092/a21f0092.html (returned 403 to a plain client, 200 with a browser User-Agent and with ?wbdisable=true)
             https://www.tsb.gc.ca/eng/medias-media/communiques/aviation/2026/a21f0092-20261216.html
Kind:        primary (the investigating body's own summary), secondary in the sense that it restates the report.
Establishes: the TSB's own plain statement of the findings. Nothing beyond the report, except the Chair's quote and one divergence noted under Contradictions.
Paraphrase:  The news release is dated 16 December 2026 and headed "Software error highlights risk of leaving pilots out of the loop." It says certification standards "treat each engine, including its associated software, as independent systems" and "did not adequately assess how a single software error could affect multiple engines at the same time." It also says industry software certification "do[es] not fully evaluate whether the underlying requirements and algorithms are complete or free of errors."
Locators:    news release paragraphs 3 to 5 and the Quote block.
Quote:       "This software error manifested at a critical moment in flight and could have had serious consequences..." attributed in the release to Yoan Marier, Chair of the Transportation Safety Board of Canada.
```

### 3. FAA AD 2022-27-04 (primary)

```text
URL:         https://www.govinfo.gov/content/pkg/FR-2022-12-27/pdf/2022-28091.pdf (87 FR 79235-79236, FR Doc 2022-28091, Amendment 39-22289, Docket FAA-2022-1306)
Kind:        primary for the FAA's mandate, dates, scope and cost. The technical description is the FAA's summary of what "a subsequent investigation determined", not an independent finding.
Establishes: effective 31 January 2023. Applies to Pratt & Whitney PW1519G, PW1521G, PW1521G-3, PW1521GA, PW1524G, PW1524G-3, PW1525G and PW1525G-3. Required action (paragraph (g)): for engines with EEC FADEC software earlier than V2.11.14.1, "within 12 months after the effective date" remove it and install an eligible version (V2.11.14.1 or later, paragraph (h)). Estimates 147 engines on US-registered airplanes, 2 work-hours at $85, $170 per product, $24,990 total. One comment received, from the Air Line Pilots Association, International, supporting the NPRM without change. Service information: Pratt & Whitney SB PW1000G-A-73-00-0054-00A-930A-D, Issue No. 002, 20 June 2022, which "specifies procedures for replacing or modifying the EEC to incorporate FADEC software version V2.11.14."
Paraphrase:  "the sequence of the auto-throttle increasing throttle to maintain Mach number, immediately followed by pilot command to decrease throttle to idle, caused a transient disagreement between actual and commanded thrust. This disagreement triggered the thrust control malfunction (TCM) detection logic and resulted in dual engine shutdown once the weight on wheels signal was activated upon landing. The installed EEC FADEC software version latches the fault and allows the engine to continue operation as commanded but shuts down the engine upon landing." The update "makes corrective improvements to the TCM logic, including revised criteria for triggering the TCM logic and establishing criteria that permit the TCM logic to unlatch during flight."
Locators:    Background (column 3), Related Service Information, Costs, paragraphs (a), (c), (e), (g), (h).
```

### 4. FAA NPRM for the same AD (primary)

```text
URL:         https://public-inspection.federalregister.gov/2022-22761.pdf (published 25 October 2022, 87 FR 64397-64399, FR Doc 2022-22761)
Kind:        primary (the FAA's proposed rule).
Establishes: same technical description as the final rule. The final rule says it was "adopted as proposed" apart from minor editorial changes. The NPRM adds that, if not addressed, the condition "could result in runway excursion".
Locators:    Background, Costs of Compliance (147 engines, same estimate).
```

### 5. Transport Canada AD CF-2022-11 (primary)

```text
URL:         https://ad.easa.europa.eu/blob/CF-2022-11-E.pdf/AD_CF-2022-11_1 (copy of the TC directive hosted on EASA's Safety Publications Tool; the TC original is on tc.canada.ca, not opened)
Kind:        primary for TC's directive and its dates, preliminary for the cause (written during the investigation).
Establishes: issued 17 March 2022, effective 31 March 2022, supersedes CF-2021-44 (issued 2 December 2021, effective 9 December 2021). Applies to Airbus Canada BD-500-1A10 from serial 50001 and BD-500-1A11 from serial 55001. Background says: "There has been one in-service event where a BD-500-1A11 aeroplane experienced a dual engine automatic shutdown upon landing." Preliminary findings said erroneous UHT detection "can occur above 16,000 feet when the thrust lever is manually and abruptly moved towards the idle position" and would shut down the engine on landing "with or without indications or crew alerting system (CAS) messages displayed before landing." The AD defines "abrupt throttle movement" as "when N1 is above 80% N1, a sudden change of thrust lever position from MAX to IDLE in less than 2 seconds." Interim procedures: start and use the APU, longest runway with minimal crosswind, autobrake, spoilers FULL at touchdown, OLD factors 1.25 / 1.40 (APU generator on) and 1.40 / 1.60 (off) for dry-or-wet / contaminated.
Paraphrase:  The 16,000 ft and 80% N1 / 2 s numbers are the AFM trigger definition for crews. They are not the detector thresholds. The final report says there is "no universal threshold to distinguish between higher and lower altitudes" (1.6.9 footnote).
Locators:    Background; Corrective Actions A, B and D; Figure 1 definition.
```

### 6. FAA AD 2022-16-08 (primary)

```text
URL:         https://www.govinfo.gov/content/pkg/FR-2022-08-17/html/2022-17789.htm (87 FR 50560-50563, effective 1 September 2022)
Kind:        primary for the FAA's mandate of the Transport Canada AFM procedures for A220 airplanes.
Establishes: the FAA adopted the AFM procedure change for BD-500-1A10 and -1A11 airplanes, "prompted by a dual-engine automatic shutdown on landing", and said loss of braking, loss of control and runway excursion could result.
Locators:    Summary, Background.
```

### 7. FAA AD 2021-14-06 (primary)

```text
URL:         https://www.govinfo.gov/content/pkg/FR-2021-07-08/pdf/2021-13873.pdf (86 FR 36061)
Kind:        primary.
Establishes: effective 12 August 2021. For the listed PW1500G models the FADEC software earlier than V2.11.10.4 had to be removed within 120 days of the effective date. The unsafe condition addressed is low-pressure compressor rotor 1 failure, not the throttle logic. This is the AD the TSB says "indirectly mandated" the version that exposed the detector flaw (TSB 1.6.11.5).
Locators:    DATES; paragraphs (a), (g), (h).
```

### 8. EASA Safety Publications Tool listing (primary for what EASA publishes, not an EASA decision)

```text
URL:         https://ad.easa.europa.eu/ad/US-2022-27-04 (document: https://ad.easa.europa.eu/blob/2022-27-04.pdf/AD_US-2022-27-04_1). EASA's listing of Transport Canada AD CF-2022-11: https://ad.easa.europa.eu/ad/CF-2022-11
Kind:        primary for the fact of EASA's publication.
Establishes: EASA lists the FAA directive as "US-2022-27-04", "Issued by United States of America", issue date 2023-01-03, effective 2023-01-31, EASA approval number blank, supersedure none, for Pratt & Whitney PW1500G models. It reproduces the FAA text. I found no AD issued by EASA itself on this subject.
Paraphrase:  The TSB explains the mechanism (1.17.2.3.5): under Commission Regulation (EU) No. 748/2012, EASA interprets State of Design ADs as valid in Europe "unless EASA has issued a different decision." So "EASA adopted the AD" is not supportable as an EASA action. "EASA publishes the FAA AD, and treats State of Design ADs as applicable" is.
Locators:    listing fields above.
```

### 9. Trade coverage (secondary, context only)

```text
URL:         https://www.flightglobal.com/safety/revised-software-to-curb-risk-of-a220-dual-engine-shutdown-on-landing/151516.article (4 January 2023, David Kaminski-Morrow)
Kind:        secondary. Restates the FAA's directive text. No Pratt & Whitney, Airbus, EASA or airBaltic statement.
Establishes: nothing beyond sources 3 and 4.
```

```text
URL:         https://aviationweek.com/air-transport/safety-ops-regulation/faa-directive-targets-a220-engine-software-linked-shutdowns (30 March 2020, Sean Broderick)
Kind:        secondary, and about a different problem.
Establishes: context only. The PW1500G FADEC software was already being revised in 2020 to fix compressor resonance (LPC R1 failures, including an Air Baltic A220 shutdown on 12 February 2020). That is the line of software updates that later carried V2.11.10 into the fleet. The article is not about the throttle logic.
```

## Contradictions

1. Commission: the fault was latched "without telling the crew". Report: the right engine's detection reached the active channel and produced the R THROTTLE FAIL caution at 1612:44 (1.1, 1.6.8). Left engine: standby channel only, no message (2.2, finding 4). The caution message was shared with the "throttle position not recognised" fault, the FCOM and the non-normal procedure did not mention shutdown on landing, and the crew reasonably judged it false (2.4). The missing information is what the message meant and the left-engine detection, not a fully silent latch. The message also stayed on after the condition ended (1.17.2.9).
2. Commission: "independent hardware". Report: hardware is independent per engine, with two EEC channels each running identical software, and all four channels receive near-identical inputs because both levers were moved together at the same altitude (1.17.2.4.9). Three of four channels detected. The report says sample-timing differences between channels can change outcomes (1.6.8). So the shared code path is established, and "both engines at once" came from shared inputs and shared code together.
3. Commission: certification did not account for common-mode software faults, "or certification did in fact account" (to be tested). Mixed. Common-mode analysis was done for total loss of thrust (TC, 1.17.2.4.9). TC held that distinct inputs per engine were adequate and software is exempt from common-mode analysis via development assurance levels. The hardware-only quantitative analysis is stated at 1.17.5.2. TC says it considered simultaneous spurious detection but gave the TSB no formal documentation (1.17.5.2). Airbus Canada told the TSB (email 9 September 2021) that it "did not evaluate the effect of a spurious UHT indication" and that "it was not envisaged that both engines on the same flight could have a spurious UHT indication." TC and Airbus Canada positions conflict on this point and the TSB records both. The TSB's finding is about what standards required (finding 1), not about what no person considered.
4. FAA AD / NPRM: "compromised braking capability due to the loss of engine power and hydraulic systems" and a "transient disagreement between actual and commanded thrust". TSB: engines responded normally throughout, no UHT existed (2.2), directional control was kept by rudder on accumulator pressure and by differential braking on battery power (1.6.4 to 1.6.6, 2.7, Other finding). The FAA text describes what the logic concluded and what the loss of engine-driven systems would risk. Use the TSB for what happened to the aircraft.
5. TSB news release: the crew stopped "off the runway". Report 1.1: exited by the high-speed taxiway and stopped on the taxiway at 1641:29.
6. TC AD CF-2022-11 (March 2022, preliminary): erroneous detection above 16,000 ft, abrupt movement defined as N1 above 80% and MAX to IDLE in under 2 s. Final report: no altitude threshold, no stated lever-rate threshold, and the cause is a requirement lacking altitude dependence plus the FADEC deceleration limit. Do not present 16,000 ft or 2 s as detector thresholds.
7. Software version labelling: Pratt & Whitney SB (via the FAA) incorporates V2.11.14. The AD requires V2.11.14.1 or later. The TSB writes V2.11.14 for the AFM change (4.1.1) and V2.11.14.1 for the AD (4.1.4). Use V2.11.14.1 for the mandated minimum. The TSB says the corrected software was released in the 4th quarter of 2022, while the service bulletin Issue 002 is dated 20 June 2022. I could not reconcile these two dates and did not try to.
8. Safety-action regress (4.1.1): the AFM warning about automatic shutdown was removed after V2.11.14 introduced the fix. A crew flying an unfixed engine on a current manual would not have it. The report records this and does not comment further.

## Numbers

```text
Figure: 3 of 4 EEC channels detected UHT (right active, right standby, left standby). The left active channel did not.
Owner:  TSB A21F0092 sections 1.17.2.4.9, 4.2 (PDF pp.55, 101 to 102).
Scope:  the occurrence flight only.

Figure: 1612:44 R THROTTLE FAIL appears. 1639:59 touchdown. 1640:00 FADEC shuts both engines. 1641:29 full stop on taxiway.
Owner:  TSB A21F0092 section 1.1 (PDF p.13).
Scope:  UTC, 11 July 2021. Derived by subtraction, not stated: 27 min 15 s from message to touchdown, 1 s from touchdown to shutdown, 89 s from shutdown to full stop.

Figure: 5 crew and 86 passengers on board, no injuries.
Owner:  TSB A21F0092 section 1.2.

Figure: thrust lever mid-thrust boundary 23° of travel from IDLE (about 50% thrust); full lever travel 67°.
Owner:  TSB A21F0092 section 1.6.3.2.

Figure: abnormally high N1 shown as 75% for explanation. The real value is nominally 50% above IDLE, depending on altitude and temperature.
Owner:  TSB A21F0092 section 1.6.11.4 and footnote.
Scope:  explanatory simplification by the TSB, not the software value.

Figure: on the ground, a detected UHT shuts the engine within 1 second once the lever is below mid-thrust.
Owner:  TSB A21F0092 section 1.6.11.3 (quoting an Airbus Canada email of 16 August 2021).

Figure: UHT industry rate before 31 December 2001: 3.6 x 10^-7 per flight hour all turbojet and turbofan transports, 5.2 x 10^-7 per flight hour for FADEC-equipped.
Owner:  AIA/AECMA report, 10 September 2002, section 6.2 (as quoted in TSB 1.6.11.1). I did not open the AIA/AECMA report.
Scope:  to 31 December 2001, commercial transports.

Figure: Mach 0.784 reached before the speed brakes were extended. Descent target Mach 0.76, then Mach 0.72. 39,320 ft when the target altitude was changed to 24,000 ft.
Owner:  TSB A21F0092 section 1.1.

Figure: Airframe 4,300.5 h, built 2019, certificate of airworthiness 26 April 2019, engines PW1521G-3.
Owner:  TSB A21F0092 Table 2.

Figure: AFM/OLD factors in Airbus Canada FON of 16 July 2021: 1.40 dry or wet, 2.00 contaminated. Non-normal procedure in force at the event: 1.20 and 1.30 (Figure 4).
Owner:  TSB A21F0092 section 4.1.1 and Figure 4. TC AD CF-2022-11 later: 1.25/1.40 with APU generator on, 1.40/1.60 off.

Figure: AD 2021-14-06 effective 12 August 2021, 120 days to comply, minimum V2.11.10.4.
Owner:  FAA, 86 FR 36061.

Figure: AD 2022-27-04 effective 31 January 2023, comply within 12 months of that date, minimum V2.11.14.1, 147 engines on US-registered airplanes, $170 per engine.
Owner:  FAA, 87 FR 79235.
Scope:  US-registered fleet estimate only. The report and the AD give no worldwide count.

Figure: dates in the chain. Event 11 July 2021. Airbus Canada AOM 14 July 2021. FON 16 July 2021. TC AD CF-2021-44 effective 9 December 2021. FCOM revision 4 February 2022. TC AD CF-2022-11 effective 31 March 2022. FAA AD 2022-16-08 effective 1 September 2022. FAA NPRM 25 October 2022. P&W software release 4th quarter 2022. FAA AD 2022-27-04 published 27 December 2022. Report released 16 December 2026 (about 5 years 5 months after the event).
Owner:  as cited above.
```

## Limits

- The report publishes no numeric deceleration threshold, persistence time or suspension period, and no altitude at which the detector tripped. Its Figures 5 to 9 are labelled schematic (Figure 5 "Not to scale"). A state diagram of the latch gate can be drawn from the logic described in 1.6.11.4, but any threshold value on it would be invented.
- The reason for indefinite latching is "undetermined" (1.6.11.7, 2.6, finding 9). The piece cannot say why it was designed that way.
- Which of four channels detected, and why the left active channel did not, rests on the report's statement that sample timing differences can change outcomes (1.6.8). The report gives no further analysis of why left-active passed.
- No other spurious-UHT shutdown on an A220 appears in the report. TC AD CF-2022-11 (March 2022) says "one in-service event." I found no later event of this kind in the sources opened. I cannot establish that there was none.
- No EASA-issued directive was found, and no EASA statement. EASA publishes the FAA directive and the TSB describes EASA's treatment of State of Design ADs. "EASA adoption" is not supportable beyond that.
- No public Pratt & Whitney or Airbus statement on the final report was found in the pages opened. Airbus Canada's positions appear only as emails reproduced in the TSB report (1.6.11.3, 1.17.5.2). Pratt & Whitney's appear only in the TSB's safety-action and 1.17.5.1 text. I did not read the Airbus Canada test report of 26 January 2022 (cited at 1.16.1) or the Pratt & Whitney service bulletin.
- Fleet exposure after the fix is not established. The FAA AD gives a deadline (about 31 January 2024) and the TSB says the FAA mandated the software. I did not check compliance. Any statement that the fleet is now fixed is the AD's requirement, not a verified outcome.
- Whether TC's AD CF-2021-44, CF-2022-11 or the Airbus Canada AFM text remain in force today was not checked. A later AD (CF-2026-49 and FAA AD 2026-24-08) concerns a thrust-lever-cam detachment, which is a separate defect and not part of this story.
- I read the TSB's description of the AIA/AECMA 2002 report, ARP 4754A and ARP 4761 as quoted in the report, not those documents.
- Reuse terms for the TSB figures were not checked. The report is a Government of Canada publication. Confirm the "Ownership and use of content" terms before `nb asset` capture.
- Nothing here establishes how the generalisation to replicated software systems outside aviation should be worded. The TSB generalises only within aircraft certification (ASC26-01, 4.2.1). The report itself cites formal methods and requirements-completeness literature (1.18.9) but states no software-industry statistics.

## Source assets

```text
Asset: Figure 5, "Graphic representation showing the start of the persistence time depending on how quickly the thrust levers are moved", in 1.6.10 (PDF p.25). Image: https://www.tsb.gc.ca/sites/default/files/2026-12/A21F0092-figure-05-ENG.jpg
Shows: engine speed rises, then falls, limited by the FADEC. Two thrust-lever traces (anticipated and faster) cross "mid-thrust" at different times. The persistence timer starts at that crossing, so a fast lever move starts the clock while the engine is still rate-limited.
Crop:  keep the legend, both lever traces, the mid-thrust line, the two circled starts of the persistence time, and the "Not to scale" note. The axes carry no numbers. Do not add any.
```

```text
Asset: Figures 6, 7, 8 and 9 in 1.6.11.5 and 1.6.11.6 (PDF pp.30 to 32). Same axes (engine speed rate of change as % of the prescribed deceleration rate, against time, persistence time bracketed). Images: https://www.tsb.gc.ca/sites/default/files/2026-12/A21F0092-figure-06-ENG.jpg, -07-, -08-, -09- (same path pattern).
Shows: four cases that form a two-by-two. Figure 6: V2.9, engine truly not decelerating, noise peaks cross 100% and keep "confirming" deceleration, so a real fault is missed. Figure 7: V2.11.10 with noise filtered, same real fault, no confirmation within persistence time, detected. Figure 8: V2.11.10, high altitude, engine decelerating normally but slowly, never reaches 100% in the persistence time, so it is "detected" (the occurrence flight). Figure 9: V2.9, same slow high-altitude deceleration, noise peaks confirm, nothing detected.
Crop:  keep the "Engine deceleration confirmed" shaded band, the 100% and -100% marks, the persistence-time bracket and, in Figures 6 and 9, the suspension-period brackets. These carry the argument.
```

```text
Asset: Figure 4, R THROTTLE FAIL (Caution) non-normal procedure, 1.6.3.5 (PDF p.20). Image: https://www.tsb.gc.ca/sites/default/files/2026-12/A21F0092-figure-04-ENG.jpg
Shows: what the crew's procedure says: autothrottle off, right thrust lever IDLE, confirm thrust at idle. If thrust is at idle go on with a landing at OLD factor 1.20 (dry or wet) or 1.30 (contaminated). No mention of shutdown on landing, and the same message covers an unrecognised throttle position. It is the document the crew followed.
Crop:  the whole two-box procedure, with the OLD factor table. It is a flight-manual page reproduced by the TSB (source: Airbus Canada FCOM Vol. 2 Issue 016D, 20 April 2021), so keep the TSB caption's source line.
```

```text
Asset: Figure 1, weight-on-wheels sensor locations (6 sensors: 4 main, 2 nose), 1.6.2 (PDF p.16). Image: https://www.tsb.gc.ca/sites/default/files/2026-12/A21F0092-figure-01-ENG.jpg
Shows: the gate that turns a latched detection into an engine shutdown. I did not open this image. The 3-of-4 main-gear rule is in the text at 1.6.2.
Crop:  only if it shows the sensor layout clearly. Otherwise draw from the text.
```

```text
Asset: Figure 11 in 1.17.2.4.3, ARP 4754A interaction between safety and development processes (PDF p.48). Image: https://www.tsb.gc.ca/sites/default/files/2026-12/A21F0092-figure-11-ENG.jpg
Shows: per the TSB caption, where common cause analysis and common mode analysis sit in the development "V". I downloaded it and did not view it. Its source is SAE International, so its reuse rights differ from a TSB-authored figure.
Crop:  not recommended. Draw the redundancy picture from 1.6.8 and 1.17.2.4.9 instead.
```

None found for the FAA and Transport Canada directives beyond tables of text. CF-2022-11 has two small procedure tables (OLD factors, definition of abrupt movement) that could be set as a table, not captured.

## Discarded

```text
https://aviationweek.com/air-transport/safety-ops-regulation/faa-directive-targets-a220-engine-software-linked-shutdowns: kept above only as context. About compressor resonance, not this event.
https://www.federalregister.gov/api/v1/documents.json (search for "PW1500G thrust control malfunction"): returned zero matches. Located the NPRM and AD by citation instead.
https://public-inspection.federalregister.gov/2026-24641.pdf (FAA AD 2026-24-08): about a throttle quadrant cam detachment on BD-500 airplanes. Different defect.
Flightglobal 140692 (20 October 2020, automated N1 exceedance reporting): LPC R1 compressor problem. No mention of the Copenhagen event.
Search-result summaries of aviacionline, airlinegeeks, nonrevtravelnews, aerocorner, mlq.ai, rswebsols, airdatanews, aerotelegraph, yahoo: second-hand retellings of the TSB report published within days. Not opened beyond the search summaries. They repeat one origin and add no figure. The "27 minutes" they give matches the TSB times (1612:44 to 1639:59).
Mentour Pilot and Aeroinside pages on the 2021 event: not opened. Written before the final report and not primary.
```
