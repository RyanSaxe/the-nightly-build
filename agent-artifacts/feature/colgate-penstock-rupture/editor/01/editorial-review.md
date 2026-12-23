# Editorial review: feature/colgate-penstock-rupture (editor/01)

## Correct

Thesis, taken from the draft alone: a normal refill pressure tore a 0.08 in. pocket of steel
between two welds, and the tear ran because the 1960s A212 plate was brittle and the lug weld
was never heat treated. Of the report's three primary causal factors, only the heat-treatment
fix comes with a calculation. The claims under it:

1. The pressure was ordinary. It held. Report p. 12 gives 202.2 to 206 psi, analysed at 203;
   p. 37 gives the 220 psi normal maximum; p. 144 gives the 13.8 ksi hoop stress and says the
   original design was adequate at 203 psi. The rewatering rate, lawsuit and 100 ft/h guide are
   stated as the report and CapRadio give them (pp. 12–13; CapRadio, reopened). "No pressure
   transient in any record" went further than p. 12, which reports no significant transient "at
   least as monitored in the powerhouse". Narrowed to "found no pressure transient". This brings
   the claim in line with the record. It does not hide a gap.
2. Geometry and residual stress started the tear. It held. 0.13 in. toe gap (p. 112), 3.5 in. rule
   of thumb (p. 64), 0.040 in. and 0.125 in. flow-strength depths (Figs. 6-79 and 6-80, pp.
   155–156), 0.89 × 0.08 in. tear (p. 101), dimples and "pop-in" (p. 106). I checked the Fig. 2
   SVG geometry: gap, both depths and the tear share one scale (800 units/in.), as the caption
   says.
3. The plate is brittle at service temperature. It held. 4 ft-lb at 45°F and "very low toughness"
   (p. 125), no toughness requirement (p. 47), 25 ft-lb at 20°F for new steel (p. 58), 43.7
   ksi√in. at 40°F (p. 130). All 91 Charpy values in chart-1.py match Tables 13–16 as the record
   gives them. The draft already says the low-temperature values come from the fit.
4. Residual stress decides stability, and only heat treatment has numbers. It held. The K_r
   formula matches p. 192, "no K1S component" with PWHT is from p. 195, and >55 ksi without it is
   from p. 175. I read the FAD readings off the two figures myself: deepest point ≈1.05 at 203
   psi without PWHT, crossing after the 160 psi point, and ≈0.59 with PWHT. The four p. 195
   conclusions are quoted exactly. Exec. summary p. iv and p. 47 ("most likely could have
   prevented the rupture") back the closing contrast, and p. 58 gives the specification's "If
   performed" wording. The table's "Initiation" for the lug factor follows the factor as p. iv
   names it. p. 195 adds that a smaller tear would also sit lower on the FAD, so this narrows
   the factor rather than misstating it.

Headline, dek and subheads: 14 ft, 203 psi, 1960s plate, 0.08 in., 40°F and the lug/collar
labels each match the report page that owns them. The lug is never called temporary. The reuse
decision is attributed to no one. Return to service appears only as the dated 29 September
statement.

Fig. 1 pressure gap, per the orchestrator's decision: the report states the reason. Report p. 12
puts the powerhouse transducer at El. 577.0 ft and the rupture-location centerline at 1,448.6 ft,
and converts the 583.9 psi reading to 206 psi there by elevation head (footnote 1). I added that
to the caption, cited to p. 12. "About 870 ft" is 1,448.6 − 577.0.

Links: all five printed hrefs return 200 and land on the document (report PDF, FERC letter copy,
CapRadio article, GovDelivery bulletin, Yuba Water release). I reopened each non-report source
for the cited passage. Kinds: the report, FERC letter and both Yuba Water items are primary for
what their authors say. CapRadio is secondary, and the piece uses it only for what the contractor
alleges and Yuba Water's denial. The piece does not claim any independent corroboration it lacks.

No breaks in the argument.

## Reads well

What went:
- "Only the first row rests on a calculation. The second gives no number, and the third reaches
  only 'likely'." These sentences said nothing the table did not already show. By that point the
  "only one fix has numbers" point had appeared in the orientation, the heading, the table and the
  closer, so five statements became four.
- The dek repeated the recent record. "<event>, and <body> calculates ..." has the same build as
  the LiteLLM (12-20) and E. coli (12-16) deks. It also opened on the burst pressure, which the
  orientation gives in its second sentence. The new dek states the counterfactual, the one fact
  the headline leaves out: "By the forensic team's calculation, heat treating one lifting-lug
  weld would have left Yuba Water's 14-foot penstock 'ample margin' against fracture, even in
  steel this brittle." It opens with neither "Because" nor "<Body> finds".

What I lifted or fixed:
- "The water stood at about 203 psi" became "the pressure was about 203 psi". Water does not
  stand at a pressure.
- The PWHT sentence ran a participle and an appositive into each other. It now says "a hold near
  1,150°F that relaxes residual stress", with the definition kept. "For the 2025 reinstallation
  lifting lugs" became "In 2025, lifting lugs for the reinstallation". The section went back in
  January 2026 (p. 59), so the year now belongs to the welding and not to the reinstallation.
- "A ductile 'pop-in'" left the term undefined. It now reads "a ductile tear, which the report
  calls a 'pop-in'", the one-line definition the voice guide asks for.
- 43.7 ksi√in. appeared with no link to the Charpy energies before it. It now reads "the Charpy
  data convert to a lower-bound fracture toughness of 43.7 ksi√in." (p. 129 method).

Checked and kept: the first and last sentence of every paragraph and section. The closer ("The
one fix the report backs with a calculation was the step the specification left optional.")
passes the placeholder test, because the specification's wording and the p. 195 result carry it.
No sentence lifts wording from the voice guide's exemplars. The headings make a readable argument
on their own and do not follow the recent features' build. The headline is 16 words and its verb
comes late, but its compound subject is the report's own two-factor instability finding (p. 195).
It is present tense, has no colon or question, and avoids the "<agent> <past verb> ... that/after"
mold, so it stays.

## The experience

I looked at every visual in nb preview at 390 px and 1280 px, light and dark. No labels overlap,
and the leader lines in Fig. 2 reach their zones in both themes. The Charpy chart and the FAD
captures are legible on a phone. The table scrolls sideways on a phone as the house table does,
so only the factor column shows at first. On a desktop all four columns fit. The Fig. 1 caption
now answers the obvious question about why the two traces differ by about 380 psi.

The piece sorts the report's three causal factors by the stage each acts on, initiation or
instability, using the report's own depths and FAD points. It then shows that only the
heat-treatment counterfactual has a calculation behind it. The report states all three
counterfactuals in parallel bullets and never weighs them against each other, so this is work the
source does not do. It matches the writer's original-work sentence.

## Edits

- Dek (nb-meta and header): rewritten as above.
- Orientation ¶1: "the water stood at about 203 psi" changed to "the pressure was about 203 psi".
- Fig. 1 caption: added "The powerhouse gauge sits about 870 ft below the rupture point, so it
  reads higher." and "elevations, p. 12".
- Contractor ¶: "found no pressure transient in any record," changed to "found no pressure
  transient,".
- Tearing ¶1: PWHT sentence recast ("a hold near 1,150°F that relaxes residual stress"); "In
  2025, lifting lugs for the reinstallation were welded ...".
- Tearing ¶2: "marks a ductile 'pop-in', which the report says formed" changed to "marks a ductile
  tear, which the report calls a 'pop-in' and says formed".
- Brittle-plate ¶: "the lower-bound fracture toughness is 43.7" changed to "the Charpy data
  convert to a lower-bound fracture toughness of 43.7".
- Fig. 3 alt text: the 4 ft-lb marker now says it sits at 45°F.
- Three-fixes ¶1: cut the two sentences restating the table.
- Restamped (1191 words, 5 sources, 5 min). Proof: BLOCK: 0, WARN: 0, PUBLISHABLE.

## Decision

approve. The argument holds against the report page by page, and the remaining problems were
edits I could make from the record.
