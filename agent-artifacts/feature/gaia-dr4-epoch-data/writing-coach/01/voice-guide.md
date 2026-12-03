# Voice guide: feature/gaia-dr4-epoch-data (01)

## How this piece should sound

The register is a working scientist showing a colleague from another field how a measurement is made. The reader builds and debugs systems and knows least squares, noise and sampling cold. What they lack is the instrument: what a scan is, what a transit record contains, why a position series becomes a parallax and a proper motion. The writing explains that and nothing below it. Hogg does not define a matrix inverse before using it, and Murphy does not define a photon. A term from the field gets one short clause where it first appears, the way Lakdawalla glosses "Time Delay Integration" as "a form of electronic image stabilization", and then it is used without further apology.

Numbers are handled as arithmetic the reader can follow. Lakdawalla works one case through (Io at 345,000 kilometers, 232 kilometers per pixel, about 16 pixels across) and the size of the limitation is understood from it. Murphy chains a spread in picoseconds to a distance in millimeters to a count of photons. For a piece built on diagrams, the prose can do the same job beside each figure: take one star or one record, state the quantities in the units a practitioner uses, and let the result follow from them. Use the release's own words for its tables and columns, and the field's words for the physics (epoch, scan, along-scan, residual, parallax, proper motion, orbit).

Judgments are stated at the strength the material supports. Hogg writes "This is unjustified." about a practice, gives the reason in the sentence before, and moves on. Where the evidence runs out he says that just as flatly ("The manifold reasons not to use PCA are beyond the scope of this document"). Both moves suit a section on what DR4 does not yet contain: the statement is a fact about the release, carries no apology, and is as short as the fact allows. A caveat belongs where it changes what the reader should do with a figure. Where nothing is uncertain, say nothing about uncertainty.

A person should be visible in the choices, not in announcements. Lakdawalla says what she thinks nobody could bear to leave out, and that one sentence tells the reader why the camera exists. Murphy's account of the lost reflector is told in dates, offsets and photon counts, and the satisfaction of the result is carried by the comparison with five years of earlier returns. Here that means preferring the specific comparison (what a record count was against what it is now, what a refit gives against what the catalogue row gives) to a sentence announcing that something is notable. First person fits only where the writer did something, such as refitting a source from its epoch rows. The reader should not be addressed, instructed to imagine, or led through a tour.

Length decides the rest. At 600 to 1200 words with a figure per section, every passage below holds one idea in two to four sentences before it moves on. Sentences stay plain and the longest ones carry a list of quantities and not a chain of clauses.

## David W. Hogg, "Data analysis recipes: Fitting a model to data"

Source: https://arxiv.org/abs/1008.4686

> "It is a miracle with which we hope everyone reading this is familiar that if you have a set of two-dimensional points (x, y) that depart from a perfect, narrow, straight line y = m x + b only by the addition of Gaussian-distributed noise of known amplitudes in the y direction only, then the maximum-likelihood or best-fit line for the points has a slope m and intercept b that can be obtained justifiably by a perfectly linear matrix-algebra operation known as "weighted linear least-square fitting". This miracle deserves contemplation."

Checked: https://arxiv.org/pdf/1008.4686 (raw PDF text, Section 1), retrieved 2026-12-03
The long sentence lists every assumption the result depends on, so the reader can see exactly where the miracle stops holding. The short sentence after it is the author's own reaction, and it is the only place his enthusiasm shows.

> "Once any of the input assumptions is violated (and note there are many input assumptions), all bets are off, and there are no consensus methods used by scientists across disciplines."

Checked: https://arxiv.org/pdf/1008.4686 (raw PDF text, Section 1), retrieved 2026-12-03
The parenthesis is a real aside: it flags that the count of assumptions is large, which matters for the claim. The sentence says what happens when the assumptions fail and what the field does about it, with no softening.

> "Another common method for finding the linear relationship in data when there are uncertainties in both directions is principal components analysis. The manifold reasons not to use PCA are beyond the scope of this document."

Checked: https://arxiv.org/pdf/1008.4686 (raw PDF text), retrieved 2026-12-03
He gives his verdict on a named method and says where the argument is not made. A reader who knows PCA learns the author's position without a paragraph defending it.

## T. W. Murphy, Jr., "Lunar Laser Ranging: The Millimeter Challenge"

Source: https://arxiv.org/abs/1309.6294

> "Even a one-arcsecond (5 µrad) beam—limited by atmospheric turbulence—spreads to 1.9 km at the lunar surface. This translates into a one-in-25-million chance of a photon launched from Earth finding the Apollo 11 reflector, for instance (discussed in Section 1.3)."

Checked: https://arxiv.org/pdf/1309.6294 (raw PDF text, Section 1.2), retrieved 2026-12-03
An instrument limit is given as a chain of quantities: beam angle, spot size, odds per photon. Each step has units, so the reader can redo the arithmetic. The interruption between dashes names the cause of the limit where it applies.

> "A typical case of 200 ps RMS corresponds to 30 mm of one-way distance, and thus requires 900 measurements (photons) in order to achieve a statistical uncertainty in the neighborhood of 1 mm."

Checked: https://arxiv.org/pdf/1309.6294 (raw PDF text, Section 1.3), retrieved 2026-12-03
A spread in time becomes a spread in distance, and then a count of measurements. The explanation of why averaging works is one sentence with the working in it, which suits a reader who knows the statistics and needs the instrument.

> "On 2010 April 22, APOLLO got a strong return from the Lunokhod 1 reflector, appearing 270 ns later than the time prediction based on the LRO-provided coordinates. Recording about 2000 photons in the initial 10,000 shot run, Lunokhod 1 had instantly outperformed the best photon yield APOLLO had seen over five years of observing the Lunokhod 2 reflector (in 44 prior measurements)."

Checked: https://arxiv.org/pdf/1309.6294 (raw PDF text, Section 4.1), retrieved 2026-12-03
The event is reported with a date, an offset and a count, and the weight of the result is carried by one comparison against five years of earlier data. The writer is plainly pleased and never says so.

## Emily Lakdawalla, "Junocam will get us great global shots down onto Jupiter's poles"

Source: https://www.planetary.org/articles/3133

> "Juno is a mission that will peer deeply into Jupiter's interior, and didn't really need to take a visible-light camera along in order to accomplish its scientific goals. But I think nobody could bear sending a spacecraft to Jupiter without getting pictures from up close. Especially considering the unusual orbit Juno will have, a polar one that sweeps very close to Jupiter's cloud tops."

Checked: https://www.planetary.org/articles/3133 (raw page HTML), retrieved 2026-12-03
She states why the instrument exists in plain terms and attaches an opinion to it, marked as hers with "I think". The last sentence is a fragment that names the one fact (the orbit) that makes the camera worth flying.

> "A very common question about Junocam is whether it will be able to image Jupiter's moons, especially volcanically active Io. In theory, Junocam can image them, but unless there is a serendipitously close approach, they will never be more than a few pixels across. For example, if Io were directly above Juno it would be at a distance of about 345,000 kilometers and resolution would be 232 kilometers per pixel, so the whole satellite would only be about 16 pixels across."

Checked: https://www.planetary.org/articles/3133 (raw page HTML), retrieved 2026-12-03
A reader's question is answered with a claim and then with one worked case. The numbers come with their units and the conclusion (16 pixels) is stated after them.

> "Some nitty gritty details: Junocam is a "pushframe imager" like MARCI on Mars Reconnaissance Orbiter, except that rather than using spacecraft orbital motion to build up coverage, it uses spacecraft spin. Juno spins at about 2 RPM, and Junocam has to use "Time Delay Integration" (a form of electronic image stabilization) to keep the images from being blurred."

Checked: https://www.planetary.org/articles/3133 (raw page HTML), retrieved 2026-12-03
The instrument's own term is used in quotation marks, then explained by comparison with a sibling instrument and a short gloss in parentheses. The announcement "Some nitty gritty details" tells the reader the register is about to get technical, in the author's own voice.
