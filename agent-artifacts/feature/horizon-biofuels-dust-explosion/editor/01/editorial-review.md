# Editorial review: feature/horizon-biofuels-dust-explosion (editor/01)

## Correct

Thesis, from the draft alone: the CSB's Finding 7 attributes the collapse that
killed all three people to inadequate deflagration venting, and its Appendix F
puts the tower's requirement at 40 to 84 m² against 16 m² of roof panels. After
the findings, though, venting is never named in the probable cause, the nine
recommendations, the six lessons or the news release. Beneath that are three
claims: (a) the shortfall figures and their corrections; (b) years of dust
above ⅛ inch, under two different tests; (c) of the safeguards the record
covers, building venting alone does not reach the probable cause.

(a) Held. I re-derived Appendix F from the equations printed on pp. 118–121
(the L/D equation, read at 200 dpi, uses exp(−0.95·Pred²)). Av0 comes to 42.70
and 22.22 m². With L/D 2.2 as printed, Av1 is 49.7 and 23.8 and Av2 is 84.6
and 40.4. With the unrounded H/Dhe of about 2.18, the results bracket the CSB's
49.3/23.7 and 83.8/40.2. The table reproduces the CSB's printed figures. "19%"
is 16/84 and is labelled as this paper's. "About 25 m² at 2 bar" is 24.7 from
the same script. The inputs, the 1973 build, the 2008 conversion under NFPA 664
(2002), "believed" (p. 47), "no deflagration venting devices" (p. 49), the
unknown panel lift (p. 47 fn b) and the refused Fig. 44 reduction (p. 117) all
match the report.

(b) Held. 2012 "foot in depth" (p. 66), footprints in February 2025 (p. 83),
14 July 2025 photographs "greater than ⅛ inch" (pp. 32–33, Figs. 15–16), the
NFPA 660 average over upward-facing surfaces (p. 32), NFPA 664 at 5% of area
with ref [77] = 2012 edition (p. 65), and the OSHA citation wording (p. 69
fn c) all check.

(c) Held only in a narrower form. This is the brief's focus item 1. I read R1 on
p. 99 myself. It asks OSHA for a standard "based on the requirements of NFPA
660" with 13 elements, (f) "Building Design" among them. R2 asks Nebraska to
adopt NFPA 660. The CSB's own Table 4 (p. 51) summarises NFPA 660's equipment
protection clause 9.8.2, which references NFPA 68, as relieving deflagration
pressure "to prevent the rupture of equipment and building compartments." So
venting reaches the recommendations by reference, though no recommendation
names it. The draft read stronger than that: "the report drops venting", the
heading "goes no further", Fig. 4's "its row alone ends at the findings", and
the closer "stays in Appendix F." The dek's wording ("names venting in none of
its nine recommendations") is literally true, so I kept it. I narrowed the
body to match the record: "stops naming venting"; the vent row "stops short of
the probable cause" (which is what Fig. 4 actually plots); and a stated
reference route through NFPA 660, quoted from Table 4. That route also gave a
comparison the draft had set up and never used. The 2006 recommendation listed
"building design" and "explosion protection" as separate elements (CSB
recommendation page; report p. 89). R1's 13 elements keep Building Design and
drop explosion protection. The article now says so. The narrowing is an edit:
the record supports the narrower claim, and the reporting is not thin.

Other breaks and fixes:
- Fig. 4 gave bucket elevator protection as Finding 6. Finding 5 is the one
  that names bucket elevator safeguards, and Finding 6 is the 2008 NFPA 664
  conversion. Changed to "5–6".
- "Motorists Insurance Group" did not match the report, which spells it
  "Motorist Insurance Group (now Encova)" (p. 56). "Called dust controls
  'considered effective'" also misread the quotation. Changed to "The
  insurer's December 2020 survey … judged dust collection and housekeeping
  'effective in controlling this exposure'", which is verbatim from p. 56.
- Heading "Dust rose through two shafts" asserted what the CSB puts
  conditionally ("would have allowed", p. 36). Changed to "Two shafts gave the
  dust a path to the roof."

Fig. 3 (focus item 2). The curve is the CSB's equations and inputs run to other
values of Pred. It used to start at 0.1 bar, below the CSB's assumed range, and
nobody had checked NFPA 68's applicability limits anywhere on it. The figure
stays, because it carries the one robustness check the table cannot show: a
tower stronger than the CSB assumed still needs more than 16 m². I cut the
curve to start at the CSB's weakest case (0.3 bar), so it extends only toward
stronger towers and stops at 2 bar. The caption now says the CSB computed the
two marked points, the curve is this paper's calculation from its inputs and
equations, and NFPA 68's limits above 1 bar were not checked. The script's
docstring records the L/D rounding difference.

Citations. I opened every href as printed. The report PDF returns 200 and its
pages match the printed pages. The CSB release, the CSB recommendation page
(2006-1-H-1 text present) and reginfo (ANPRM 10/21/2009, withdrawn 03/30/2017,
"resource constraints and other priorities") return 200. Nebraska Public Media
returns 200 with the contest sentence. OSHA's release returns 403 to a bare
curl agent and 200 with the release text to a browser agent. Kinds are sound:
five primaries are each the owning body's own document, and NPM is a secondary.
The locators I spot-checked match: Findings 7–8 p. 93, 13–14 p. 94, 16–17
p. 95, 29–30 p. 96, R1 p. 99, Table 4 p. 51.

## Reads well

What went:
- "Not every record read as a warning at the time." This came from the
  briefing. It is the voice guide's outcome-knowledge caution, reworded into
  the article's mouth. The insurer sentence after it stands without it.
- "The arithmetic behind 40 to 84 m² stays in Appendix F." The closer went for
  two reasons: once venting's reference route through NFPA 660 is in the
  piece, the line overstates, and the paragraph now ends on its sharpest
  checkable point, the explosion protection element that R1 omits.
- "Run across other strengths, the equations stay above 16 m²: …" became one
  sentence giving the 2 bar figure. The chart shows the rest.
- Heading "Only the vent stops at the findings" repeated the recent record: the
  Colgate feature had "Only one of the three fixes comes with numbers" and the
  mouse-brain feature "Only 4,107 of the 25,000 span the brain." It is now
  "The probable cause leaves out the vent," which is also what Fig. 4 plots.

The headline is a number comparison and not the Colgate causal chain. The dek
opens neither "By X's calculation" nor "X's document argues" and has no
counterfactual. Both stand. The draft was not running flat. The equation
section already reads in the register the guide asks for, so I lifted nothing
for tone.

## The experience

At 390 and 1280 px, in light and dark, no visual overflows and every arrow
reaches its target. In Fig. 3 the "Required area" label sat on the curve and
the x and y zero ticks collided. Both are fixed. Restarting the curve at 0.3
bar and capping the y-axis at 100 also widened the visible gap between the
curve and the 16 m² line. The PNG stays white in dark mode, which is
`nb chart`'s normal output.

What the piece gives beyond its sources: it lays the CSB's appendix arithmetic
beside the CSB's own conclusions and recommendations, and shows that venting is
the one safeguard tied to all three deaths that the report afterwards reaches
only by reference. Its other contribution is a check of the CSB's sizing
against a stronger tower than the CSB assumed. Measured against this, the
writer's original-work sentence was right on the arithmetic and overstated "the
only one that never reaches … a recommendation". The edits close that gap.

## Edits

- h2 "Venting reaches Finding 7 and goes no further" → "Finding 7 ties all three deaths to the vent"
- "After that, the report drops venting." → "After the findings, the report stops naming venting."
- h2 "Dust rose through two shafts to the roof" → "Two shafts gave the dust a path to the roof"
- Fig. 3 lead-in sentence rewritten to the 2 bar figure only ("about 25 m²")
- Fig. 3 alt text updated to the 0.3–2 bar range
- Fig. 3 caption rewritten: the CSB's two points, this paper's curve, NFPA 68 limits above 1 bar unchecked
- chart-1.py: curve and panel line start at 0.3 bar; x-axis 0.18–2.05, ticks every 0.25; y-axis 0–100; "Required area" label moved off the curve; docstring notes the range and the L/D rounding; PNG re-rendered with nb chart
- h2 "Only the vent stops at the findings" → "The probable cause leaves out the vent"
- Cut "Not every record read as a warning at the time."
- Insurer sentence: drop the misspelled name; verbatim p. 56 quotation
- Fig. 4: bucket elevator protection finding "6" → "5–6"
- Final paragraph: "its row alone ends at the findings" → "stops short of the probable cause"; added the NFPA 660 reference route (Table 4, p. 51) and R1's omission of the 2006 "explosion protection" element; locator adds "Table 4, p. 51"
- Cut the closer "The arithmetic behind 40 to 84 m² stays in Appendix F."
- nb stamp: 1,195 words (ceiling 1,200); nb-meta model left as "Claude"

## Decision

approve. With venting's reference route through NFPA 660 stated, the argument
holds, and every remaining issue was one I could fix in place.
