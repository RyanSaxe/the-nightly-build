# Evidence record: feature/colgate-penstock-rupture (researcher 01)

The Independent Forensic Team (IFT) report backs the commissioned angle closely, and the
report itself splits the failure into two stages that the article can use. Stage one is
initiation. Under normal pressure alone (about 203 psi at the rupture point), the finite
element (FE) model puts the shell beyond the steel's flow strength (60.9 ksi) to a depth of
about 0.040 in. at the gap between the lifting-lug weld and the Vent Stack C collar weld.
With the welding residual stress added, that depth becomes about 0.125 in. The tear found
on the fracture surface was 0.89 in. wide and 0.08 in. deep. Stage two is instability. The
report's failure assessment diagrams (FADs) show that tear going unstable only when the
residual stress of the un-heat-treated lug weld is added to the pressure stress and set
against the A212 Grade B steel's low toughness (4 ft-lb Charpy at 45°F, 43.7 ksi√in.
lower-bound static toughness at 40°F). The report states that heat treating the lug weld
would have left "ample margin" even with the poor steel, and that typical modern penstock
steel would have kept the tear stable even without heat treatment. That gives the "no one
factor was enough" logic from the report's own counterfactuals, for two of the three
factors. The evidence is thin in four places. (1) The modern-steel counterfactual is stated
but not plotted or quantified: the report gives no FAD and no assumed toughness value for
it. (2) The lug-spacing counterfactual is qualitative: the stress plots show the
concentration falling, and the report says only "potentially reducing or preventing" the
tear. (3) Several numbers the article may want (the 94 ksi and roughly 108 ksi peak
stresses, the FAD coordinates) can only be read off figure legends and charts, not prose.
(4) No Charpy test was run below 65°F, so the 45°F value comes from the report's fitted
curve. On return to service, Yuba Water says it does not know when Colgate will generate
again. It has published no date.

Page convention: "p. N" is the report's printed page number. "PDF p." is the one-based page
in the 337-page PDF, which is what `nb asset pdf --page` expects. For body pages, PDF page =
printed page + 22. Front matter: exec summary printed ii–viii = PDF 2–8.

## Sources

### 1. IFT report to FERC (the anchor document)

```text
URL:         https://www.yubawater.org/DocumentCenter/View/8986/Colgate-Penstock-Incident-IFT-Panel-Report-PDF
             (fetched 2026-12-23, HTTP 200, application/pdf, 337 pages, 14.3 MB; PDF metadata
             created 2026-12-16)
Kind:        primary. Authored by the Independent Forensic Team that FERC required and approved;
             it owns the cause findings, test data and analyses. Prepared for David Capka,
             Director, Division of Dam Safety & Inspections, FERC. Team: Robert S. Vecchio,
             Ph.D., P.E. (Team Lead; Metallurgical & Root Cause Analysis); Adam Jones, P.E.
             (Penstocks & Structural); Nicholas Sitar, Ph.D., P.Eng. (Geotechnical); Tony
             Meyers, P.E. (Operations); Dale Horner (Construction) (cover, PDF p. 1; p. 3).
             Dated December 15, 2026. Hosted by Yuba Water (the owner, an interested party),
             but authored by the IFT; the report states YCWA "did not have any input into
             this report" (p. 4).
Establishes: incident facts, physical rupture mechanism, materials test results, residual
             stress measurements and models, FE and fracture-mechanics results, root cause and
             contributing factors, eliminated causes.
Locators:    below, by finding.
```

**Incident and setting**

- Rupture on February 13, 2026, at about 2:51 PM PST, between the Colgate Penstock Shutoff
  Valve (CPSV) and Anchor Block No. 1 (AB1). It happened during rewatering of the tunnel and
  penstock after Phase I of the Colgate Tunnel and Penstock Outage (CTPO) project. About
  400 acre-ft of water was released and about 265,000 cubic yards of soil and rock eroded.
  All personnel were evacuated, and one injury required hospital treatment (Exec. Summary,
  p. ii; §1.1 p. 2; §3.1 p. 10).
- Rewatering of the penstock began February 9, 2026 (§5.3 p. 46). The vent/vacuum-break
  valves seated around February 10, about 3 to 3.5 days before the rupture (§6.5.5 p. 180;
  Fig. 6-104 p. 181).
- The ruptured piece was a spool piece re-used from the original roll-out section: 14 ft
  outside diameter, 1-3/16 in. thick, cut from about 20 ft to about 9 ft 11 in. long (§5.1
  pp. 37–38). Maximum normal static head on the roll-out section is 220 psi (§5.1 p. 37).
- Pressure at the roll-out section at rupture: 202.2 to 206 psi depending on which
  powerhouse record is used, or 203.7 psi from reservoir elevation 1,918.5 ft. The analyses
  use 203 psi (§3.1 p. 12 and footnote 1). The reservoir was 37.5 ft below its normal
  maximum of 1,956 ft (p. 12).
- Surveillance video shows a fine spray, a small solid jet at 6 s, a massive jet 1 s later,
  and complete rupture about 9 s after the first spray (§3.1 p. 10). It also shows the
  fracture starting at 12 o'clock nearer the Dresser coupling and pausing about a second
  before running on (§6.4.2.2 pp. 104–105).
- The tunnel drained (about 400 acre-ft) in roughly 90 minutes (§5.3 p. 45).
- The CTPO began October 2025. Dewatering ran October 13–17, 2025, and the modified
  roll-out section was swung into place on January 20, 2026 (§5.3.4 p. 59). It was rotated
  90° from fabrication orientation on January 2, 2026 (p. 56).

**Material history**

- The shell is ASTM A212 Grade B "firebox steel": specified minimum yield 38 ksi, ultimate
  70–85 ksi. The report says the ASTM standard was withdrawn in 1967 "due to several pressure
  vessel failures, primarily low temperature railroad tank cars". It says the grade got its
  strength from carbon and silicon "at the expense of more difficult welding and reduced
  toughness". A212 carried no toughness requirements (§5.3.1 p. 47). The withdrawal history
  is the report's statement. I did not open an ASTM document to check it.
- Stress relief (post-weld heat treatment, PWHT) was specified for all sections at original
  fabrication (1966–1970), and no welding was allowed after it (p. 47). The 2008 CPSV work
  added two 18-in. vent nozzles (later Vents C and D) with welded reinforcing collars, and
  that roll-out section was PWHT'd (about 1,150°F for 1 or 2 hours) (§5.3.3 pp. 50, 53).
  The report calls both earlier rounds of PWHT "mitigating factors" (pp. 47, 53–54).
- For 2025–2026, the specification said only: "If performed, submit a suitable PWHT
  procedure…". PWHT "was not required and construction records show that it was not
  performed" (§5.3.4 p. 58).
- The 2024 specifications required new pipe steel to average 25 ft-lb at 20°F or lower.
  Weld procedures needed 25 ft-lb average at 32°F or lower, with no single value under
  16 ft-lb. No toughness requirement or testing was set for the existing A212B plate or for
  welds to it (p. 58).
- Shop drawing Submittal 092 described the roll-out shell as ASTM A572 Grade 50, 1-1/2 in.
  thick, and was returned "No Exceptions Taken". The report reads this as "a lack of
  awareness" that the shell was A212B (p. 59; Fig. 5-13).
- Weld procedure WPS TCB 109.2 was qualified on SA516/SA572/SA36 plate, not A212B, "though
  a scrap piece of penstock from which a coupon could have been cut was available" (p. 60).
  The lug mount was AISI 4140 steel with no P-number, so a separate lug-weld WPS was
  required. The report found "no evidence that one was created or followed" (p. 57).

**The lifting lugs**

- RFI 48 (submitted by TCB Contractors November 25, 2025; returned by Delve Underground
  December 8, 2025) asked to use two pre-engineered hoist rings, each rated 24,000 lb. They
  were to sit on each side of the center vent stack reinforcing collar, attached with ½ in.
  fillet welds, to lift and rotate the roll-out section into position (p. 63). The section
  weighed 42,824 lb (p. 63).
- Comment 2 on the returned RFI required the hoist rings to "provide sufficient clearance
  from the circumferential edges of the vent pipe reinforcing plates such that welding does
  not interfere with or overlap the vent pipe reinforcing plates" (p. 64).
- As built, the lug weld toe between Vents C and D was "either touching, or within a
  fraction of an inch of touching" the collar plate. The rule of thumb is to offset welds by
  3–5 times plate thickness, which is a minimum of about 3.5 in. here (p. 64; Fig. 5-16
  p. 65).
- Metallography: the collar and lug weld heat-affected zones (HAZs) intersected, and the
  toe-to-toe distance was "only about 0.13 in." (§6.4.2.4 p. 112; Fig. 6-37 p. 113).
- The report does not call the lugs "temporary". It says the lug "had been installed and
  utilized during recent re-installation of this penstock section" (p. 95). The hoist-ring
  hardware was still on the pipe and was recovered and tested (Fig. 6-47, Table 10, p. 121).

**Fractography (§6.4.2, pp. 94–114)**

- Chevron marks on the mating fracture surfaces of Sections 1 and 5 point back to a
  discontinuity at the lifting-lug fillet weld toe beside the Vent Stack C collar weld
  (pp. 95–99; Figs. 6-14 to 6-18).
- Origin discontinuity: about 0.89 in. wide along the surface, maximum depth about 0.08 in.
  (p. 101; Fig. 6-21).
- Scanning electron microscopy (SEM) of the origin shows microvoid coalescence (dimples),
  which marks a ductile tear. The report concludes the discontinuity "was not pre-existing
  but was instead created by local stresses exceeding the material's flow strength". It
  calls this a "pop-in" crack (p. 106; Fig. 6-28). Just beyond it the surface is
  transgranular cleavage, "characteristic of rapid, low energy brittle fracture" (pp.
  106–107; Fig. 6-29).
- The pop-in sits in the HAZ at the lug weld toe. Right at the toe is fine-grained tempered
  martensite, which can be tough and fits a ductile tear. Beyond it are larger grains of
  mixed microstructure that "typically exhibit low fracture toughness" (pp. 110–112;
  Figs. 6-34 to 6-36).
- The base metal is ferrite and pearlite with Widmanstätten ferrite, which "exhibits low
  fracture toughness, which is why the penstock shell material… fractured in a low energy,
  brittle manner" (p. 113; Fig. 6-38).
- Secondary origin: about 0.38 in. wide and 0.05 in. deep at the instrument mounting pad
  weld toe. The first fracture paused there momentarily, then re-initiated toward the flange
  and back toward the first origin (pp. 102–105; Figs. 6-23 to 6-27).
- No pre-existing material discontinuity contributed to the pop-in (Exec. Summary p. iii).
  Weld quality was "generally good", with one small incomplete-fusion spot away from the
  fracture that played no part (§6.4.3 p. 114; Fig. 6-42).

**Materials testing (§6.4.4, pp. 118–130)**

- Tensile tests (Table 6, p. 118): yield 36.0–41.8 ksi (spec 38 min; one value, T7 at
  36.0 ksi, is below the minimum but the report says the material "met the tensile
  requirements"). Ultimate 77.1–83.5 ksi; elongation 26.6–30.4%.
- Chemistry (Table 7, p. 119): C 0.30 (max 0.33), Mn 0.83 (max 0.90), P 0.025, S 0.014,
  Si 0.26 (0.13–0.33). Conforms to A212-64 Grade B.
- Charpy V-notch (CVN) testing: 91 standard specimens from Sections 1 and 5 in T-L and T-S
  notch orientations, 65–300°F (Tables 13–16, pp. 127–129; Fig. 6-51 p. 126). Report
  statement: "a 15 - 20 ft-lb transition temperature of about 125°F (or 4 ft-lb at 45°F) –
  this is considered very low toughness for structural steel and, therefore, was a primary
  causal factor" (p. 125).
- CVN energies were converted to fracture toughness by API 579-1/ASME FFS-1 Level 2 (§9F.4)
  master curves, using 5th-percentile lower bounds (p. 129). Assessment temperature was
  40°F, based on water near 44°F and overnight air as low as 39°F (pp. 129–130). Static
  K1c = 43.7, dynamic K1d = 36.3, arrest K1r = 33.7 ksi√in. Assuming 50°F would add only
  1–2 ksi√in. (p. 130; Fig. 6-52).
- A notched tensile specimen of the shell steel reproduced the mechanism. Plasticity began
  at about 15–16 kips, a small ductile tear formed, and the specimen then failed brittle at
  19 kips. The fracture surface showed dimples surrounded by cleavage (§6.6.2 pp. 200–201;
  Figs. 6-128 to 6-130). A broken CVN specimen showed the same dimples-then-cleavage pattern
  (Fig. 6-127 p. 199).
- Wall thickness averaged 1.243–1.275 in. across seven areas against 1.1875 in. nominal.
  The report treats this as close agreement and not a factor (Table 17, p. 133).
- Magnetic particle testing found no surface cracks on the inspected welds (§6.4.5.1
  p. 130).

**Residual stress (§6.4.6 pp. 139–141; §6.5.4 pp. 175–179)**

- Blind-hole drilling (ASTM E837) on Section 1, measured after the rupture: maximum tensile
  surface residual stress 39 ksi at Rosette G, about 0.188 in. from a weld toe. Other
  rosettes ranged from −37 to +11 ksi (Table 22, p. 140). The text does not say which weld
  Rosette G sits beside (lug or collar). Fig. 6-63 shows the layout.
- The report notes that post-rupture measurements "will always be less than those present
  prior to rupture" because opening the shell released constraint (p. 141; repeated p. 176).
- A thermal-structural welding FE model compared two cases, both including the original
  collar welds and their PWHT. Without lug-weld PWHT, residual tensile stress exceeded about
  55 ksi at the outside surface and fell sharply into the wall. The report calls the
  missing PWHT "a primary causal factor" (p. 175). With PWHT, the surface became slightly
  compressive and the peak dropped to 12 ksi, deeper in the wall: "roughly a 75–80%
  reduction" (p. 175; Figs. 6-101 to 6-103).
- The FE peak without PWHT was about 40% higher than both the measurements and the codified
  API 579 tee-joint distribution (p. 176).

**Stress analysis under normal pressure (§6.5.1 pp. 143–163)**

- Original 1966 configuration: maximum hoop stress in the roll-out section was about
  13.8 ksi at 12 o'clock under 203 psi, against an allowable of 19 ksi (p. 144).
- 2008 configuration (vents, no lugs): stress near the collars "approaches the yield
  strength", with the configuration "sufficient to withstand a 203 psi pressure head"
  (p. 147).
- 2025 configuration: between collar and lug welds, von Mises stress "significantly exceeds
  the yield strength under normal hydrostatic loading". Maximum principal stress is higher
  still and runs in the hoop direction, which opens a longitudinal crack. The report names
  this adjacency "a primary causal factor" (p. 151).
- The report argues that yield exceedance at weld toes is common and usually harmless, so it
  compares stress to flow strength. Flow strength "is exceeded at the very location
  identified as the fracture origin… in the presence of internal pressure alone" (p. 151).
- Depth beyond flow strength: about 0.040 in. under pressure alone (Fig. 6-79 p. 155) and
  about 0.125 in. with lug-weld residual stress and no PWHT (Fig. 6-80 p. 156).
- Constraint (triaxiality) between the welds is about 1.2 under pressure, where above 1 is
  "high". It stays similar with residual stress and no PWHT, and is "greatly reduced" with
  PWHT. The report names high constraint without PWHT "a primary contributory factor"
  (p. 159; Fig. 6-83 p. 160).
- Moving the lugs so the lug weld is more than 3 in. from the collar toe reduced the
  concentration. The report says this was a comparison only, not a proposed lifting
  configuration (pp. 161–163; Figs. 6-84 to 6-86).
- Lifting loads produced a concentration "significantly less than for the internal
  hydrostatic pressure case", and the report rules lifting out as a factor (§6.5.2 pp.
  164–170; Fig. 6-91; §7.2.1 p. 222).

**Fracture mechanics (§6.6 pp. 191–209)**

- Method: API 579-1/ASME FFS-1 failure assessment diagram. Toughness ratio Kr =
  (K1P + K1S)/Kmat. Load ratio Lr = σref/σys. Primary stress intensity K1P comes from
  load-controlled stress (pressure). Secondary K1S comes from displacement-controlled stress
  (weld residual stress) (pp. 191–192).
- K1P was computed by embedding the 0.89 × 0.08 in. crack in the FE model (J-integral). It
  peaks at about 25 ksi√in. at the deepest point at 203 psi (p. 193; Fig. 6-122 p. 194).
- K1S was computed by weight function from the Fig. 6-103 residual profiles. With lug-weld
  PWHT, "there would be no K1S component" because the surface stress is compressive (p. 195).
- The report's conclusions (p. 195, repeated §7.2.2 p. 223 and Exec. Summary p. iv):
  - "As the hydrostatic pressure from rewatering approached or slightly exceeded 200 psi, a
    pop-in crack developed and then became unstable due to the low fracture toughness and
    lack of PWHT."
  - "If PWHT had been performed on the lug welds, there would have been ample margin to
    prevent unstable fracture of the pop-in crack, even with the poor fracture toughness."
  - "If the penstock steel had better fracture toughness (in-line with typical penstock
    steel), the pop-in crack would have remained stable, even without PWHT of the lugs."
  - "If the FE-identified stress concentrations were less severe, the ductile tear would
    likely have been smaller (or non-existent)."
- The dynamic LS-DYNA model used damage initiation at flow strength 60.9 ksi and growth by
  fracture toughness, with pressure ramped to about 203 psi. It reproduced the tear at the
  lug, the pause at the instrument pad, re-initiation, unpeeling along the upstream flange,
  slip-out from the Dresser coupling, and a final shape matching Section 5 (§6.6.3 pp.
  203–209; Figs. 6-134 to 6-140).

**Root cause and what was ruled out**

- Three primary causal factors: low fracture toughness of the A212 Grade B shell, the lug
  location immediately beside the Vent Stack C collar weld, and no PWHT after lug
  installation (Exec. Summary p. iv; §7.2.2 pp. 222–223).
- Additional contributing factors: the decision to reuse the A212B section; "apparent lack
  of recognition" of its toughness; no weld procedure qualifications on representative A212B
  with toughness testing; "insufficient consideration of appropriate risk reduction
  measures" (p. iv; p. 58; p. 222).
- §7.2.2 (p. 223) states the root cause and primary contributing factors as follows: the
  lug location, which "induced very high local stresses"; high residual stresses from
  welding the collar and lug close together without PWHT; "the lack of awareness of the low
  fracture toughness"; and "the lack of appropriate risk reduction measures, such as
  replacing the remaining roll out section… with pressure vessel quality steel".
- "Abnormal operating pressures or hydraulic transient events were not necessary to produce
  the rupture and no evidence of such was identified" (p. v).
- Ruled out (§7.2.1 pp. 220–222): foundation and AB1 movement, seismic or tectonic loading,
  valve location, flame-cut edge, flange notches and flatness, corrosion, bypass vibration,
  the ASCE Manual 79 stress basis, fit-up, preheat "in and of itself", laminations, weld
  quality, wall thickness, rewatering procedure, transients and water hammer, vent-valve
  malfunction, turbine surge, lifting loads, hoist-ring capacity, rockfall and vehicle
  impact.
- Operations: the IFT found the rupture "not attributable to any act, omission,
  negligence, or operational deficiency on the part of YCWA" (§6.1.4 p. 76). It found no
  deficiencies in "operational planning, outage execution, staffing, training,
  decision-making, safety practices, or rewatering activities" (p. vi).
- Routine dam-safety inspections "would not reasonably have been expected to identify" the
  mechanism (p. vi). The Emergency Action Plan (EAP) in effect, last updated November 17,
  2025, did not address a Colgate penstock rupture or include inundation mapping for one
  (§8.5.1 p. 224; p. vi).

### 2. FERC letter of February 17, 2026

```text
URL:         https://www.friendsoftheriver.org/wp-content/uploads/2026/03/20260217-3073_P-2246-Colgate-Penstock-Incident-Letter.pdf
             (third-party mirror; fetched HTTP 200). The FERC eLibrary original is accession
             number 20260217-3073 in docket P-2246. I could not resolve a stable direct
             eLibrary document URL (eLibrary is a JavaScript app; the API rejects GET).
Kind:        primary. Authored and digitally signed by David E. Capka, PE, Director, Division
             of Dam Safety and Inspections, FERC Office of Energy Projects, to Willie
             Whittlesey, General Manager, Yuba County Water Agency. The mirror is a hosting
             route, not the author; the text is FERC's.
Establishes: FERC's requirements after the failure, and what YCWA told FERC in the first days.
Paraphrase:  YCWA notified the San Francisco Regional Engineer by phone on February 13, 2026,
             at 5:06 PM. The rupture happened "during the first filling of the newly
             remediated Colgate Penstock" and released a nearly full tunnel of water reaching
             about 5 miles back to New Bullards Bar Dam. Personnel were rescued by helicopter
             from the powerhouse and a PG&E facility because the access road was cut. One
             person, initially unaccounted for, "suffered serious injuries" and was
             hospitalized. FERC sent an engineer to the site February 16. The event caused
             "loss of generation and loss of primary low-level reservoir discharge capacity".
             FERC listed five requirements: (1) a plan to operate New Bullards Bar Dam
             without the penstock, including spillway gates and low-level releases; (2) a
             forensic root-cause analysis by "a fully independent third party of engineers
             with no previous involvement"; (3) an Independent Board of Consultants (BOC) to
             oversee design and reconstruction of the penstock, tunnel and powerhouse,
             remaining "in effect through the design and repair", with a final meeting one
             year after construction ends; (4) a combined 18 CFR 12.10(a)/(b) incident
             report; (5) a description of environmental effects. Items 1, 2, 4 and 5 were due
             within 10 days.
Locators:    p. 1 (incident, notification); p. 2 (requirements 1–3); pp. 3–4 (BOC process,
             incident report, environmental effects, 10-day deadline).
Quote:       "You are required to perform a forensic analysis aimed at determining the root
             cause of the penstock failure." (item 2, p. 2)
```

Return to service in this letter: FERC does not set a return date or approve a return. It
ties reconstruction to BOC oversight "to restore the project to full operation and licensed
generation capacity" (item 3.a.v), with the BOC in place through design and repair and
reviewing the project one year after construction (items 3.f, 3.g). The IFT report adds
that FERC approved the IFT on March 25, 2026, and repeated the requirement in a March 25
letter (§1.1 pp. 2–3). I did not open the March 25 letter.

### 3. Yuba Water news release, December 16, 2026

```text
URL:         https://www.yubawater.org/m/newsflash/Home/Detail/434
             ("Independent Forensic Team releases report on February penstock pipe rupture in
             Yuba County", posted December 16, 2026)
Kind:        primary for Yuba Water's own statements and position; not an independent source
             on cause (Yuba Water is the owner and an interested party in the contractor
             dispute).
Establishes: the agency's response and framing, and confirms public release on December 16.
Paraphrase:  The release quotes the report's three primary causal factors and its finding of
             no YCWA operational fault (p. 76, p. vi). It names Drill Tech-Obayashi Joint
             Venture as prime contractor and Black & Veatch as engineer of record/design
             reviewer. It says FERC directed the forensic analysis on February 17, 2026.
             General Manager Willie Whittlesey: "This report provides critical input we
             needed to finalize the design for the penstock repair." No return-to-service
             date is given.
Locators:    body paragraphs 2–6; "Additional background".
Quote:       "We will continue to review the report and incorporate the findings into safely
             rebuilding," said Yuba Water General Manager Willie Whittlesey.
```

### 4. Yuba Water quarterly newsletter, September 29, 2026

```text
URL:         https://content.govdelivery.com/accounts/CAYUBAWATER/bulletins/42d0f2c
             (Yuba Water Agency's own GovDelivery bulletin, "Yuba Water fall news", sent
             09/29/2026)
Kind:        primary: the agency's general manager speaking for the agency.
Establishes: the agency's most recent statement on return to service that I found.
Paraphrase:  The GM says the powerhouse is being restored so it can come back online once the
             penstock is rebuilt. The repair design is under way and will be "married up"
             with the forensic results. On timing, the agency does not know. In-water
             sediment removal is complete. A $13.9 million hillside stabilization contract
             went to Hat Creek Construction & Materials. The New Bullards Bar spillway is
             "fully operational".
Locators:    "A message from Yuba Water General Manager Willie Whittlesey", paragraphs 1–2.
Quote:       "As far as when we can repair the penstock and return to generating hydropower
             at Colgate, we still don't know."
```

### 5. Yuba Water quarterly newsletter, June 10, 2026

```text
URL:         https://content.govdelivery.com/accounts/CAYUBAWATER/bulletins/41b396a
Kind:        primary: agency statement.
Establishes: rebuild contracting and the agency's own report of reduced hydropower revenue.
Paraphrase:  GFT Inc. received an initial $1.4 million contract for a condition assessment and
             alternatives analysis, with about $6 million more estimated for detailed design
             and construction support. Total cost and schedule depend on the condition
             assessment and the forensic investigation. The GM says hydropower revenue "is
             currently significantly reduced", and that the dam, spillway and levees were
             not affected.
Locators:    GM message paragraphs 1–3; "GFT awarded contract…" item.
```

Note: GFT Inc. also served as YCWA's technical consultant during the investigation's
kick-off (IFT report §2.1 p. 4). The report says YCWA and GFT were not part of the IFT
investigation.

### 6. International Water Power & Dam Construction, December 17, 2026

```text
URL:         https://www.waterpowermagazine.com/news/independent-forensic-report-identifies-cause-of-new-colgate-penstock-rupture/
Kind:        secondary: trade press reporting the report and Yuba Water's release; no stake.
Establishes: repeats only. The release date (16 December) and the GM quotes match sources 1
             and 3. It converts volumes to metric (about 493,000 m³ water, about 203,000 m³
             soil). Gives no return-to-service date.
Locators:    whole article (short).
```

### 7. International Water Power & Dam Construction, April 16, 2026

```text
URL:         https://www.waterpowermagazine.com/news/new-colgate-powerhouse-restoration-advances-as-penstock-failure-investigation-continues/
Kind:        secondary.
Establishes: repeats that no return timeline was set. Also states, unattributed, that the
             plant "is expected to be offline for several years". I found no Yuba Water
             primary using "several years"; do not use that phrase as an agency statement.
```

### 8. CapRadio, July 9, 2026: contractor lawsuit

```text
URL:         https://www.capradio.org/217983
             ("Contractor files civil lawsuit over investigation into Yuba County powerhouse
             disaster")
Kind:        secondary: reports on a court filing by Drill Tech-Obayashi JV (DTOJV), which
             has a stake. I did not open the complaint (filed June 24, 2026, Yuba County
             Superior Court).
Establishes: that DTOJV made these claims, not that they are true.
Paraphrase:  DTOJV alleges Yuba Water ran the refill and excluded the contractor from its
             planning. It alleges operational errors, including pushing a "high volume" of
             water too quickly and not filling in segments. It says the failed segment was
             one Yuba Water chose not to replace, and that its welds showed no sign of
             failure when inspected in May 2026. It also challenged the scope of the testing
             plan of SOCOTEC, the lab working for the IFT team lead. It seeks declaratory
             relief, not damages. Yuba Water denies the claims.
```

## Contradictions

- **Contractor lawsuit versus the report on rewatering.** DTOJV alleged the refill went too
  fast (source 8). The IFT found rewatering "generally in accordance with the planned
  rates": a planned 40 psi/h in the penstock, with a maximum observed 50.7 psi (117 ft) per
  hour (§3.1 p. 12). It concluded that "rewatering was conducted appropriately" (p. 13).
  Nuance an editor should know: the report cites a published guide of 100 vertical ft/hr for
  steel penstocks and says that figure applies to later rewatering, not the initial one
  (pp. 12–13). The observed maximum of 117 ft/hr exceeds 100. The report treats excursions
  as expected and finds no pressure transient in any record (pp. 12–13, 180).
- **Contractor lawsuit versus the report on welds.** Both say the welds themselves were
  sound (source 8; report §6.4.3 p. 116). There is no conflict on weld quality. The report
  puts the origin in the HAZ at the weld toe, driven by stress, not in a weld defect
  (pp. 106, 110–112).
- **Who decided to reuse the A212B section.** The report calls the reuse decision a
  contributing factor but does not name who made it. It says early design discussions of
  re-using or replacing the roll-out section "were not documented, if they were held"
  (p. 55). The lawsuit says Yuba Water chose not to replace that segment (source 8). The
  report does not resolve this, so the article should not attribute the decision.
- **Yuba Water framing versus the report's root-cause sentence.** The release names the
  contractor and engineer of record and quotes the report's finding of no YCWA operational
  fault (source 3). The report's p. 76 finding covers operations: planning, outage
  execution, rewatering, staff. Its root-cause statement also includes "lack of awareness"
  of the steel's toughness and "lack of appropriate risk reduction measures, such as
  replacing the remaining roll out section" (p. 223), attributed to no party. Keep the
  report's party-neutral wording.
- **Pipe diameter.** FERC's letter says "15-foot diameter penstock" (source 2, p. 1). The
  report gives 14 ft outside diameter for the penstock at the portal and for the roll-out
  section (§5.1 p. 37). It uses 15 ft only for the separate 300-ft penstock at the dam.
  Submittal 092 showed 14'-0 5/8" OD. Use 14 ft for the ruptured section, per the report.
- **Injury description.** The report says "one injury required hospital treatment" (p. ii)
  and calls personnel "rescued" (p. 10). FERC records helicopter rescues and "serious
  injuries" to one person who remained hospitalized (source 2, p. 1).
- **Commission's "temporary" lug.** The report never calls the lug temporary. It was
  installed for lifting and was still attached at rupture (p. 95; Fig. 6-47).
- **Internal report inconsistencies (minor):**
  - The CPSV is given as 166 in. (pp. 44, 49) and 168 in. (pp. 37, 44).
  - The magnetic particle testing paragraph says it covered "the reinforcing collar fillet
    weld of vent stack S-D at the rupture origin" (p. 130). Everywhere else the origin is
    beside the Vent Stack C collar (pp. ii, 95, 223), with the lug between Vents C and D
    (p. 64).
  - The FAD charts are titled with a "0.075 in. deep" flaw (Figs. 6-123 to 6-126). The text
    says 0.08 in. (p. 101).
  - Table 6 shows one yield value (36.0 ksi) under the 38 ksi minimum, while the text says
    the tensile requirements were met (p. 118).
- **Where the commission's angle needs care.** The scout said the plate had low toughness
  "at operating temperature". The report supports this, but its 45°F Charpy value comes
  from the fitted curve, not a test (see Limits).

## Numbers

```text
Figure: rupture 2026-02-13 ~2:51 PM PST; FERC notified by phone 5:06 PM
Owner:  IFT report p. ii, p. 2; FERC letter p. 1
Scope:  single event

Figure: ~400 acre-ft released; ~265,000 cubic yards eroded; tunnel drained in ~90 minutes
Owner:  IFT report p. ii, p. 10, p. 45
Scope:  whole event, including the downstream breach between AB2 and AB3

Figure: pressure at rupture location ≈203 psi (records give 202.2–206 psi)
Owner:  IFT report §3.1 p. 12, fn. 1
Scope:  roll-out section centerline, El. 1,448.6 ft, at rupture

Figure: maximum normal static pressure on roll-out section 220 psi
Owner:  IFT report §5.1 p. 37
Scope:  reservoir at normal maximum 1,956 ft (rupture occurred at 1,918.5 ft)

Figure: nominal hoop stress ~13.8 ksi at 203 psi (allowable 19 ksi; spec minimum yield 38 ksi)
Owner:  IFT report §6.5.1.1 p. 144; p. 47
Scope:  1966 configuration, roll-out section, 12 o'clock, away from attachments

Figure: shell 14 ft OD, 1-3/16 in. (1.1875 in.) thick; spool piece ~9 ft 11 in. long
Owner:  IFT report §5.1 pp. 37–38

Figure: weld-toe gap between collar and lug welds ~0.13 in. (rule-of-thumb minimum ~3.5 in.)
Owner:  IFT report p. 112 (Fig. 6-37); p. 64
Scope:  primary origin cross-section

Figure: pop-in tear 0.89 in. wide × 0.08 in. deep (FAD charts label 0.075 in.)
Owner:  IFT report p. 101
Scope:  primary origin. Secondary: 0.38 in. × 0.05 in. (p. 102)

Figure: yield strength 36.0–41.8 ksi; UTS 77.1–83.5 ksi
Owner:  IFT report Table 6 p. 118
Scope:  6 specimens, Section 5, L and T

Figure: yield 40,400 psi and flow strength 60,900 psi (FE material values)
Owner:  IFT report Fig. 6-79 legend p. 155; flow strength 60.9 ksi stated in text p. 203

Figure: CVN 15–20 ft-lb transition ≈125°F; ≈4 ft-lb at 45°F (from fit)
Owner:  IFT report p. 125, Fig. 6-51 p. 126
Scope:  91 specimens, Sections 1 and 5, T-L and T-S, 65–300°F

Figure: lower-bound toughness at 40°F: K1c 43.7, K1d 36.3, K1r 33.7 ksi√in.
Owner:  IFT report p. 130, Fig. 6-52
Scope:  API 579 Level 2 conversion, 5th percentile; 50°F adds 1–2 ksi√in.

Figure: assumed steel temperature 40°F (water ~44°F; overnight air ≥39°F)
Owner:  IFT report pp. 129–130

Figure: 2024 spec toughness for new pipe steel 25 ft-lb avg at ≤20°F; weld procedures 25 ft-lb
        avg at ≤32°F, no value <16 ft-lb
Owner:  IFT report §5.3.4 p. 58 (quoting Specification 15206 and its requirements)
Scope:  new steel only; none for the reused A212B plate

Figure: measured residual stress max +39 ksi (Rosette G, ~0.188 in. from a weld toe); range
        −37 to +39 ksi
Owner:  IFT report Table 22 p. 140
Scope:  post-rupture, surface, Section 1; lower than pre-rupture by the report's account

Figure: modelled residual stress at lug weld toe: >~55 ksi surface without PWHT; peak 12 ksi
        (sub-surface) with PWHT; 75–80% reduction
Owner:  IFT report §6.5.4 p. 175, Fig. 6-103 p. 179
Scope:  FE welding simulation; ~40% above measurement and codified profile (p. 176)

Figure: depth of shell above flow strength: ~0.040 in. (pressure only); ~0.125 in. (pressure +
        residual, no PWHT)
Owner:  IFT report Fig. 6-79 p. 155; Fig. 6-80 p. 156
Scope:  section through fracture origin, 203 psi

Figure: peak local maximum principal stress ≈94,374 psi (pressure only); ≈1.08×10^5 psi
        (with residual, no PWHT)
Owner:  IFT report Fig. 6-79 legend "Max: 94374" (legible); Fig. 6-80 legend "Max: 1.0789e5"
        (partly blurred, read at 300 dpi)
Scope:  FE local peaks at the weld toe; legend values only, not in prose; mesh-dependent
        singular-region values. Use with that caveat or not at all.

Figure: triaxiality ≈1.2 between welds (>1 = high)
Owner:  IFT report p. 159, Fig. 6-83 p. 160

Figure: K1P (pressure only) ≈25 ksi√in. at deepest point, 203 psi
Owner:  IFT report p. 193, Fig. 6-122 p. 194
Derived (mine, not stated by report): K1P/K1c ≈ 25/43.7 ≈ 0.57, matching the with-PWHT FAD
        deepest point (~0.59), where K1S = 0.

Figure: FAD assessment points at 203 psi (read off charts; approximate)
Owner:  IFT report Figs. 6-123 to 6-126, pp. 196–197
Scope:  pop-in flaw; pressure steps 40/80/120/160/203 psi (unlabelled points between)
        - Static K1c, no PWHT (6-123): deepest Kr ≈1.05 at Lr ≈0.64, above failure curve;
          surface Kr ≈0.91, on the curve. Deepest-point series crosses between 160 and 203 psi.
        - Static K1c, with PWHT (6-124): deepest ≈0.59, surface ≈0.53. Inside.
        - Arrest K1r, no PWHT (6-125): surface ≈1.18 at 203 psi; deepest-point series crosses
          the curve near the 120–160 psi points and runs off the top of the scale.
        - Arrest K1r, with PWHT (6-126): deepest ≈0.76, surface ≈0.69. Inside.

Figure: rewatering rates: plan 40 psi/h (penstock); max observed 50.7 psi (117 ft)/h;
        tunnel 2.33 psi/h plan, 4.64 psi/h max
Owner:  IFT report §3.1 p. 12

Figure: rewatering timeline: began 2026-02-09; vents seated ~2026-02-10 (~390 psi at
        powerhouse); rupture at ~584 psi powerhouse reading
Owner:  IFT report p. 46; Fig. 6-104 p. 181
```

Full CVN series for a chart (absorbed energy, ft-lb; IFT report Tables 13–16, pp. 127–129):

```text
Section 5 T-L: 68F 4,5,5,5,4 | 100F 10,11,8,11,9 | 125F 14,16,14,16,14 | 150F 24,21,27,20,22 | 212F 46,46,53,53,52 | 300F 68,65,67,66,66
Section 5 T-S: 68F 5,4,4,5,5 | 100F 12,12,10,10,10 | 125F 19,14,17,15,16 | 150F 25,22,23,25,23 | 212F 52,58,59,58,61 | 300F 77,74,77,86,76
Section 1 T-L: 65F 6 | 75F 8,7,8 | 125F 17,14,19 | 175F 36,31,36 | 212F 46,50,51 | 300F 67,67,67
Section 1 T-S: 75F 8,9,9 | 125F 17,17,16 | 175F 36,37,33 | 212F 50,58,52 | 300F 94,79,81
```

Useful markers for that chart, all from the report: assumed service temperature 40°F and
water about 44°F (pp. 129–130). The report's own tanh fit is Fig. 6-51 (p. 126), but the
report does not publish the fit's coefficients. The 2024 spec level for new steel was
25 ft-lb at ≤20°F (p. 58).

## Limits

- **Modern-steel counterfactual unquantified.** The report states that steel with toughness
  "in-line with typical penstock steel" would have kept the tear stable (p. 195). It gives
  no FAD, toughness value or calculation for that case. Attribute it to the report as a
  finding; the report shows no numbers for it.
- **Lug spacing as a single fix.** Only stress plots are shown (Figs. 6-85, 6-86). There is
  no FAD for the moved lug. The report says spacing would have "potentially" reduced or
  prevented the tear (p. iv) and that the tear "would likely have been smaller (or
  non-existent)" (p. 195). The report does not establish that spacing alone would have
  prevented the rupture.
- **"No one factor was enough" read strictly.** The report's counterfactuals remove one
  factor at a time (PWHT added, or better steel). It does not test each factor in isolation
  (for example, low toughness plus PWHT with no lug). Indirect support for that case: the
  PWHT'd A212B section with vent collars served 2008–2026 without incident, and the 2008
  configuration was judged adequate at 203 psi (pp. 53–54, 147). Also, pressure alone,
  without residual stress, already exceeds flow strength to about 0.040 in. at the gap
  (Fig. 6-79). So geometry alone may have started a small tear. The report's FAD runs with
  PWHT still use the observed 0.08 in. tear and stay stable.
- **Charpy below 65°F.** No test was run below 65°F (Table 15). The 4 ft-lb at 45°F and the
  40°F toughness values come from the fitted curve and API 579 conversion. Measured values
  at 65–75°F were 4–9 ft-lb.
- **FE peak stresses and FAD coordinates** exist only as figure legends and chart points,
  not prose. Values above are my readings.
- **Which weld Rosette G (39 ksi) sits beside** is not stated in the text.
- **Return to service.** No primary document gives a date or schedule. FERC's February 17
  letter sets BOC oversight through design and repair but no date (source 2). Yuba Water
  said on September 29, 2026 that it does not know when it can return to generating at
  Colgate (source 4). On December 16 it said only that the report feeds the repair design
  (source 3). The agency recovery site (engage.yubawater.org) returned a Cloudflare 403
  challenge to both curl and WebFetch. It is gated, not dead, and its FAQ was not read.
- **FERC's own reply to the IFT report** was not found. Neither was the BOC's composition,
  the March 25, 2026 FERC letter, or the YCWA February 27, 2026 incident letter (cited in
  the report as [3]). I did not search FERC eLibrary beyond the February 17 letter.
- **The DTOJV complaint** itself was not opened. Only CapRadio's account was read.
- **Cost of the incident** is not in any source read.

## Source assets

All from the IFT report (source 1). Pages are printed / PDF (one-based).

```text
Asset: Figure 6-16, cross-section schematic of reinforcing collar, lug, pipe and discontinuity
       at the lug weld toe — p. 97 / PDF p. 119 (lower figure)
Shows: exactly where the tear started relative to the two welds; a clean reference for the
       drawn mechanism diagram (the writer may prefer to redraw it)
Crop:  keep all labels and the red discontinuity mark; omit Figure 6-15 above it

Asset: Figure 6-15, 3D model view of collar weld, lug weld and discontinuity, with inch scale
       — p. 97 / PDF p. 119 (upper figure)
Shows: how narrow the gap between the two weld toes is, at true scale
Crop:  keep the scale bar and labels

Asset: Figure 6-37, etched macro of the collar weld toe (left) to lug weld toe, with 0.13 in.
       and 0.16 in. measurements — p. 113 / PDF p. 135 (upper figure)
Shows: the measured 0.13 in. toe-to-toe gap and the intersecting HAZs, in the metal itself
Crop:  keep both red dimension arrows, their labels and the 0.01 in. scale bar; omit Fig. 6-38

Asset: Figure 5-16, photograph looking down on the lug mounting plate against the Nozzle C
       collar — p. 65 / PDF p. 87
Shows: the as-built lug touching the collar weld, in a field photo
Crop:  keep the full plate, bolt and both collar edges; omit the text below

Asset: Figure 6-17, photo of Section 1 with chevron marks and green arrows converging on the
       origin, plus two close-ups — p. 98 / PDF p. 120
Shows: how investigators read the fracture direction back to the lug weld
Crop:  keep the overview with arrows and both close-up insets with the white chevron lines

Asset: Figure 6-51, CVN hyperbolic-tangent fit, energy versus temperature, −100 to 350°F —
       p. 126 / PDF p. 148
Shows: the transition curve; service temperature sits on the lower shelf
Crop:  keep axes, legend and caption. (A redrawn chart from the Tables 13–16 series above
       could add the 40°F marker and the 25 ft-lb spec line, which this figure lacks.)

Asset: Figure 6-52, lower-bound static, dynamic and arrest toughness versus temperature,
       with 43.7 / 36.3 / 33.7 ksi√in. marked at 40°F — p. 130 / PDF p. 152
Shows: the toughness values used in the FADs and how flat they are near 40–50°F
Crop:  keep the full plot and legend; omit surrounding text

Asset: Figures 6-79 and 6-80, section views of maximum principal stress at the origin, with
       flow-strength and yield bands and the ~0.040 in. / ~0.125 in. depth callouts —
       p. 155 / PDF p. 177 (lower panel) and p. 156 / PDF p. 178
Shows: the residual-stress effect on initiation, side by side. Pressure alone puts a thin
       skin above flow strength; adding the un-heat-treated weld stress triples its depth,
       bracketing the 0.08 in. tear
Crop:  keep the legend (60900 flow / 40400 yield labels), the depth callout and the "Fracture
       Location" arrow in each; omit the upper 3D panel of Fig. 6-79

Asset: Figure 6-103, through-thickness residual stress at the lug weld toe, with and without
       PWHT, plus codified curve — p. 179 / PDF p. 201
Shows: ~56 ksi surface peak without PWHT versus slight compression with PWHT
Crop:  keep the full plot and legend

Asset: Figures 6-123 and 6-124 (static toughness, without / with PWHT) — p. 196 / PDF p. 218;
       Figures 6-125 and 6-126 (arrest toughness, without / with PWHT) — p. 197 / PDF p. 219
Shows: the core counterfactual. Same tear, same pressure; the un-heat-treated case crosses
       the failure curve near 200 psi, the heat-treated case stays well inside
Crop:  keep the failure curve, pressure labels, legend and the toughness box; a pair (6-123
       with 6-124, or 6-125 with 6-126) carries the argument

Asset: Figure 6-26, Section 5 fracture with arrows showing first fracture, arrest at the
       instrument pad, and re-initiation — p. 105 / PDF p. 127 (upper figure)
Shows: the arrest-and-restart path on the recovered steel
Crop:  keep both panels, arrows and labels; omit Fig. 6-27

Asset: Figure 6-104, pressure versus time Feb 9–14 with vent-valve closure, rupture and
       ~203 psi rupture-location line — p. 181 / PDF p. 203
Shows: a smooth fill with no spike; supports "ordinary pressure"
Crop:  keep the axes, annotations and the rupture-location trace

Asset: Figure 6-86, maximum principal stress with lug moved >3 in. away versus original —
       p. 163 / PDF p. 185
Shows: the concentration falling when the welds are separated
Crop:  keep both close-up panels and the legend (legend text is small and low resolution)
```

FERC letter (source 2): None found (text-only letter).
Yuba Water releases (sources 3–5): None found.

## Discarded

```text
https://content.govdelivery.com/accounts/CAYUBAWATER/bulletins/4083828: Yuba Water's Feb 6, 2026 Lake Francis Road traffic notice; predates the rupture and says nothing about the penstock.
WebSearch result summaries (various): search-engine syntheses, not sources; every fact used was reopened in the document itself.
https://elibrary.ferc.gov/eLibrary/filelist?accession_number=20260217-3073: JavaScript shell page with no document text retrievable; used only to record the accession number.
```
