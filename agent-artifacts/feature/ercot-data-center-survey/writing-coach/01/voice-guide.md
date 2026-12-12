# Voice guide: feature/ercot-data-center-survey (01)

## How this piece should sound

This is a short explainer about a grid operator's survey, written for readers who are comfortable with units, distributions and the difference between a measured quantity and a reported one. The register is an analyst walking a colleague through a filing. It is calm and exact, and the person writing is visible through the choices they make about which measure to trust and what each one leaves out. It is not advocacy for or against data centers, and it does not borrow the alarm or the boosterism of coverage about them.

The piece turns on a few measures that sound alike: requested grid demand, gross peak, on-site nameplate capacity, firm versus backup generation. Brian Potter's handling of locational marginal prices shows how to do this. He states what a measure can tell you and what it cannot before using it, and he names the trap in a summary statistic in the same sentence that introduces it. Where the survey's measures differ, the writer may need to define each one where it first appears and then keep exactly that term, so that "requested demand" never quietly turns into "load" or "consumption" a paragraph later. Max Roser's LCOE passage shows the other half: one measure explained from the position of a person who would use it, in a single question.

The readers learn by looking, and the charts will carry most of the figures. Roser's chart prose is the model. He tells the reader what is on each axis, why the scale is what it is, and where this chart's coverage differs from the previous one. Prose next to a chart can do that work and then say what the chart cannot. Where a figure in the survey has no intuitive scale, Roser's watt-to-panel passage shows how to convert it into one the reader already holds, in plain arithmetic.

GridStatus's ERCOT posts show the operator's own vocabulary used without apology: GW, net load, day-ahead forecast, MW of discharge, times of day to the minute. That is the right lexicon for an ERCOT document. They also report a forecast as a forecast and give its miss in the same breath, which suits a survey of what developers say they will draw. Potter's admission of what he does not understand about reliability products shows that a precise writer can say plainly where his knowledge stops. The survey's self-reported figures may call for that kind of sentence about what the filing does not establish.

At five minutes, there is room for a handful of measures and the reasoning that separates them, not for a tour of Texas energy policy.

## Brian Potter, "What's Happening to Wholesale Electricity Prices?"

Source: https://www.construction-physics.com/p/whats-happening-to-wholesale-electricity

> "Looking at wholesale prices won't tell us what's happening with consumer electricity prices directly, since those prices include additional costs like insurance or building more distribution infrastructure. But wholesale prices can let us see trends in the costs of generating and transmitting bulk electricity."

Checked: https://www.construction-physics.com/p/whats-happening-to-wholesale-electricity, retrieved 2026-12-12
He sets the boundary of his measure before using it: what it excludes, then what it is still good for. The reader knows from the start which question the data can answer. The person is visible in the choice to say "won't tell us" outright rather than leave the limit for the reader to discover.

> "Looking at the congestion portion of LMP can be tricky: because prices can be either positive or negative, you have to be careful with your summary statistics (averages, for instance, might stay the same even as maximum and minimum prices are changing significantly)."

Checked: https://www.construction-physics.com/p/whats-happening-to-wholesale-electricity, retrieved 2026-12-12
This explains why he plots quantiles before he plots them, and the reason is a property of the data, not a stylistic preference. It assumes a reader who knows what an average hides and only needs to be told when it does. The term "LMP" is used as practitioners use it, already defined earlier in the piece.

> "(Things like the different ways ISOs/RTOs incentivize reliability by way of reliability products, and other market quirks, might also cause geographic price variation, though I don't understand electricity markets well enough to say for sure.)"

Checked: https://www.construction-physics.com/p/whats-happening-to-wholesale-electricity, retrieved 2026-12-12
He names a possible confound and then states the limit of his own knowledge in first person. It is placed in parentheses because it qualifies the main line without stopping it. The admission is specific, about one mechanism, not a general hedge over the whole argument.

## Max Roser, "Why did renewables become so cheap so fast?"

Source: https://ourworldindata.org/cheap-renewables-growth

> "You can think of LCOE from the perspective of someone who is considering building a power plant. If you are in that situation, then the LCOE is the answer to the following question: What would be the minimum price that my customers would need to pay so that the power plant would break even over its lifetime?"

Checked: https://ourworldindata.org/cheap-renewables-growth, retrieved 2026-12-12
A technical metric is defined as the answer to one question a specific person would ask. The reader can then reason with the metric, not only recognise its name. Roser is present in the direct address, putting the reader in the builder's seat.

> "One watt isn't much. Today, one single solar panel of the type homeowners put on their roofs produces around 320 watts of power. This means that at the price of 1956, one of today's solar modules would cost $596,800."

Checked: https://ourworldindata.org/cheap-renewables-growth, retrieved 2026-12-12 (footnote markers 11 and 12 omitted from the running text)
A per-unit figure nobody can picture is multiplied out to an object everyone can. The first sentence is four words and admits the problem with the unit. The arithmetic is visible, so the reader can check it.

> "As in the solar module chart, both variables are plotted on logarithmic scales so that the line on the charts represents the learning rate for these technologies. But note that this data does not cover the 15-year span of the previous charts, but only the decade from 2010 to 2019."

Checked: https://ourworldindata.org/cheap-renewables-growth, retrieved 2026-12-12
This is prose written to sit next to a chart. It says why the axes are scaled as they are and warns about a coverage difference a reader comparing charts would otherwise miss. The care is the writer's: he anticipates the wrong comparison before the reader makes it.

## Connor Waldoch and Tim Ennis (GridStatus), "ERCOT is on a hot streak during a cold winter"

Source: https://blog.gridstatus.io/ercot-hot-streak-cold-winter/

> "Cold temperatures were widespread across Texas, reaching the low teens in Dallas and below freezing in Houston and Austin. Electric heating helped drive a robust demand ramp, although it ended up several GWs below ERCOT's day-ahead forecast."

Checked: https://blog.gridstatus.io/ercot-hot-streak-cold-winter/, retrieved 2026-12-12
Cause, effect and the forecast comparison arrive in two sentences, in the operator's units. The record is not left to stand alone: it is set against what ERCOT expected. The figures here are from February 2025 and are shown for the writing, not as material.

> "The day-ahead forecast did anticipate higher demand by several GWs, but this came after a substantial under forecast miss on the previous day."

Checked: https://blog.gridstatus.io/ercot-hot-streak-cold-winter/, retrieved 2026-12-12
The writers read the forecast in context, noting that one day's over-forecast followed the previous day's miss. It treats a forecast as a number with a track record. The judgment is the authors' own, stated flatly without hedging.
