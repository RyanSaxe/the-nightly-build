# Voice guide: feature/ons-excess-deaths-method (01)

## How this piece should sound

This is a statistician explaining a method change to engineers who fit models for a living. The register is plain and exact, close to Rob Hyndman's post on the ABS seasonal adjustment fix: name the model, write down what goes into it, say which term changed, and state what that did to the published number. The audience knows what a regression, a baseline and a residual are. It does not know how the ONS builds expected deaths, so define the ONS's own terms (expected deaths, the baseline, the holiday adjustment) once where they first appear, then use them unchanged.

Where the method can be written as an equation or drawn, do that and let the prose read the drawing, as Hyndman does with his RegARIMA lines and Evan Miller does with his four-scenario table. Miller's piece shows the order that serves a five-minute feature: the claim, the smallest example that makes it visible, then how big the effect is in figures. If the researcher's central finding is a size (a period, a country, a holiday week), the piece may give it the way Miller gives his 26.1%, after the reader has been told what figure they would have guessed.

Harford's essay shows how to be fair to a position before qualifying it: he lists the four claims in the words of the people who make them, and only then tests them. Where the article reaches the earlier ONS methods or the OSR's and other statisticians' critiques, state each method or critique as its owner put it before saying where the new baseline agrees or departs. Quote the ONS's own wording where its wording is the evidence, as Hyndman quotes the ABS release.

A writer's judgment may be dry and short where the evidence supports it, as with Hyndman's one-line note that the fix was proposed years earlier. Keep such remarks tied to a dated fact. COVID-era excess is background, so it gets a clause, not a section.

## Rob J Hyndman, "ABS seasonal adjustment update"

Source: https://robjhyndman.com/hyndsight/abs-seasonal-adjustment-3/

> "The seasonal adjustment problems observed in published ABS Labour Force statistics over the last few months are a result of not adequately taking account of the non-sampling errors in the LFS, especially the effect of changes in supplementary surveys."

Checked: https://robjhyndman.com/hyndsight/abs-seasonal-adjustment-3/ (raw HTML), retrieved 2026-12-17
One sentence names the series, the period and the cause, in the agency's own vocabulary. Hyndman worked with the ABS on the fix and does not soften the diagnosis for that reason; his position shows in how flatly he states it.

> "In the new seasonal adjustment method, the same modelling framework will be used, but some additional regressors are to be included in (1). These are all indicator variables relating to the introduction or modification of supplementary surveys. In this way, any biases associated with changes to supplementary surveys will be explicitly removed from the data prior to the seasonal adjustment process."

Checked: https://robjhyndman.com/hyndsight/abs-seasonal-adjustment-3/ (raw HTML), retrieved 2026-12-17
He points back to a numbered equation and says exactly which term is new and what kind of variable it is. A technical reader can see the old and new models side by side without being told they differ.

> "If you poke around the ABS website, you might discover that this change was proposed 12 years ago but had never been implemented until this week."

Checked: https://robjhyndman.com/hyndsight/abs-seasonal-adjustment-3/ (raw HTML), retrieved 2026-12-17
The closing remark is a dated, checkable fact carrying a mild judgment. "Poke around" is the one informal phrase in the post, and it is where the writer's own view appears.

## Evan Miller, "How Not To Run an A/B Test"

Source: https://www.evanmiller.org/how-not-to-run-an-ab-test.html

> "However, the significance calculation makes a critical assumption that you have probably violated without even realizing it: that the sample size was fixed in advance. If instead of deciding ahead of time, “this experiment will collect exactly 1,000 observations,” you say, “we’ll run it until we see a significant difference,” all the reported significance levels become meaningless."

Checked: https://www.evanmiller.org/how-not-to-run-an-ab-test.html (raw HTML), retrieved 2026-12-17
The hidden assumption is named after the colon, then shown as the two sentences a practitioner would actually say. The reader recognizes their own practice before the argument starts.

> "Try 26.1% – more than five times what you probably thought the significance level was. This is sort of a worst-case scenario, since we’re running a significance test after every observation, but it’s not unheard-of."

Checked: https://www.evanmiller.org/how-not-to-run-an-ab-test.html (raw HTML), retrieved 2026-12-17
The figure comes right after the reader has been led to guess five or six percent, and its scale is given against that guess. He then states the condition under which it is a worst case, so the number is not oversold.

> "Repeated significance testing always increases the rate of false positives, that is, you’ll think many insignificant results are significant (but not the other way around)."

Checked: https://www.evanmiller.org/how-not-to-run-an-ab-test.html (raw HTML), retrieved 2026-12-17
He states the direction of the bias and rules out the other direction in the same sentence. The parenthesis answers the question an engineer would ask next.

## Tim Harford, "Big Data: Are we making a big mistake?"

Source: https://timharford.com/2014/04/big-data-are-we-making-a-big-mistake/

> "Cheerleaders for big data have made four exciting claims, each one reflected in the success of Google Flu Trends: that data analysis produces uncannily accurate results; that every single data point can be captured, making old statistical sampling techniques obsolete; that it is passé to fret about what causes what, because statistical correlation tells us what we need to know; and that scientific or statistical models aren’t needed because, to quote “The End of Theory”, a provocative essay published in Wired in 2008, “with enough data, the numbers speak for themselves”."

Checked: https://timharford.com/2014/04/big-data-are-we-making-a-big-mistake/ (raw HTML), retrieved 2026-12-17
Harford sets out the opposing position in full, with a sourced quotation, before he tests any of it. "Cheerleaders" is the only place his scepticism shows, and the claims themselves are stated fairly.

> "Sampling error is when a randomly chosen sample doesn’t reflect the underlying population purely by chance; sampling bias is when the sample isn’t randomly chosen at all. George Gallup took pains to find an unbiased sample because he knew that was far more important than finding a big one."

Checked: https://timharford.com/2014/04/big-data-are-we-making-a-big-mistake/ (raw HTML), retrieved 2026-12-17
Two terms are defined in parallel so the difference between them is the content, then a named person's choice shows why it matters. The definitions are exact enough for a statistician and readable by anyone.

> "Street Bump offers us “N = All” in the sense that every bump from every enabled phone can be recorded. That is not the same thing as recording every pothole."

Checked: https://timharford.com/2014/04/big-data-are-we-making-a-big-mistake/ (raw HTML), retrieved 2026-12-17
He grants the claim in its strongest form and then names, in concrete nouns, what it does not cover. The second sentence is short and depends entirely on the example's own words.
