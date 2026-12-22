# Voice guide: feature/mouse-brain-single-neuron-map (01)

## How this piece should sound

This is a five-minute visual explainer of a whole-brain single-neuron circuit map, written for people who train and ship models but have never sat through a neuroanatomy lecture. The register is that of a researcher walking a colleague from a neighbouring field through their figures: first person plural is fine, the tone is level, and the prose stays close to the image. Olah, Mordvintsev and Schubert show the model. They say what a panel shows, what one might wrongly read into it, and what the second panel corrects ("Looking at it in isolation one might infer..."). Where the material allows, a caption or paragraph can do the same with a projection map or a connectivity matrix: what a first glance suggests, then what the other view changes.

The reader knows linear algebra, graphs and sparse matrices and does not know what a cortical layer, a projection neuron or an axon arbor is. Ciechanowski's handling of jargon is the model here. He tells the reader the vocabulary is heavy, gives the names anyway, and ties each one to a colour on the figure so nothing has to be memorised. Anatomical names (region acronyms, cell classes, tracing methods) can be introduced the same way, once, anchored to where they sit in the drawing. Do not translate them into ML metaphors. The exact terms are what the reader will meet in the paper. Where a computational frame really fits, such as a connectivity matrix as a weighted directed graph, the Distill authors' habit of stating a precise definition ("A 'circuit' is a computational subgraph...") is the way to bring it in.

Numbers should do the work Ciechanowski makes them do with his 343:1 gear ratio. He sets a target, does the arithmetic in the open, and then says plainly that the result is absurd. Scale figures from this paper (neuron counts, axon lengths, imaging volume) can be given that way where a reader could not judge them alone, set beside a quantity they already hold and followed by what the size means for how the map was made or read.

Say what the authors do not know, in the Distill authors' flat manner ("we have almost no clue how to select meaningful directions"), and separate it from what the data show. The Zoom In passage on Schwann's third claim shows how a team marks a claim as deliberately strong and possibly wrong without hedging every sentence around it. If the paper or its critics mark limits (sampling bias, which cell types were traced, what anatomy cannot say about function), they belong in the same plain register. In five minutes there is room for this once or twice, near the figure it qualifies.

Keep the person on the page modest: an occasional "we", an occasional dry verdict like "these proportions are ridiculous" where something really is, and no performed wonder at the brain.

## Chris Olah, Alexander Mordvintsev and Ludwig Schubert, "Feature Visualization"

Source: https://distill.pub/2017/feature-visualization/

> "Looking at it in isolation one might infer that this neuron activates on the top of dog heads, as the optimization shows both eyes and only downward curved edges. Looking at the optimization with diversity however, we see optimization results which don't include eyes, and also one which includes upward curved edges. We thus have to broaden our expectation of what this neuron activates on to be mostly about the fur texture. Checking this hypothesis against dataset examples shows that is broadly correct. Note the spoon with a texture and color similar enough to dog fur for the neuron to activate."

Checked: https://distill.pub/2017/feature-visualization/ (raw HTML, tags stripped), retrieved 2026-12-22
The paragraph reads three figures in order and lets each revise the reading of the last, ending on a check against data. The spoon is a detail the authors could have left out. Keeping it shows people who looked at the examples closely and found the odd one amusing.

> "Unfortunately, the easiest way to increase the probability softmax gives to a class is often to make the alternatives unlikely rather than to make the class of interest likely. From our experience, optimizing pre-softmax logits produces images of better visual quality."

Checked: https://distill.pub/2017/feature-visualization/ (raw HTML, tags stripped), retrieved 2026-12-22
A technical failure stated in one sentence, then a practical judgement credited to the authors' own experience rather than presented as law. "Unfortunately" and "from our experience" are the only signs of the writers, and they are enough.

> "This is only starting to scratch the surface of how neurons interact. The truth is that we have almost no clue how to select meaningful directions, or whether there even exist particularly meaningful directions."

Checked: https://distill.pub/2017/feature-visualization/ (raw HTML, tags stripped), retrieved 2026-12-22
An admission of ignorance in ordinary words, with the open question named exactly. The authors do not soften it with a promise about future work.

## Bartosz Ciechanowski, "Mechanical Watch"

Source: https://ciechanow.ski/mechanical-watch/

> "The world of watchmaking is jargon-heavy, so many of the components may have unfamiliar names, but you shouldn't feel pressured to remember them – the names and parts will be color-coded for easy reference."

Checked: https://ciechanow.ski/mechanical-watch/ (raw HTML, tags stripped), retrieved 2026-12-22
He admits the field's vocabulary is a burden and tells the reader how the figures will carry it. The writer is visible as someone who has thought about what the reader will find hard.

> "The barrel can rotate close to 7 times on a single wind, but we want the second hand to complete around 2400 revolutions in the same time. We need the ratio of teeth, or the ratio of radii, to be around 343:1. ... As you can see, these proportions are ridiculous – to make the red gear fit in any reasonably sized watch, the yellow gear would have to be absolutely tiny, and both gears would have to have very fragile, microscopic teeth."

Checked: https://ciechanow.ski/mechanical-watch/ (raw HTML, tags stripped), retrieved 2026-12-22
The numbers come with their derivation, and the conclusion is drawn from the figure the reader is looking at. "Ridiculous" is a personal verdict, and the next clause shows why it is right.

> "We clearly have some work to do – the hand spins way too fast, and it only does a few rotations before the mainspring inside the barrel runs out of the stored energy."

Checked: https://ciechanow.ski/mechanical-watch/ (raw HTML, tags stripped), retrieved 2026-12-22
A failed first version is described in concrete physical terms. The dry opening clause is the only sign of the writer's attitude.

## Chris Olah, Nick Cammarata, Ludwig Schubert, Gabriel Goh, Michael Petrov and Shan Carter, "Zoom In: An Introduction to Circuits"

Source: https://distill.pub/2020/circuits/zoom-in/

> "The first two of these claims are likely familiar, persisting in modern cellular theory. The third is likely not familiar, since it turned out to be horribly wrong. We believe there's a lot of value in articulating a strong version of something one may believe to be true, even if it might be false like Schwann's third claim."

Checked: https://distill.pub/2020/circuits/zoom-in/ (raw HTML, tags stripped), retrieved 2026-12-22
The authors use a historical error to set up how strongly they hold their own claims. "Horribly wrong" is blunt and a little funny, and it tells the reader how to weigh what follows.

> "These units responded to curved lines and boundaries with a radius of around 60 pixels. They are also slightly additionally excited by perpendicular lines along the boundary of the curve, and prefer the two sides of the curve to be different colors."

Checked: https://distill.pub/2020/circuits/zoom-in/ (raw HTML, tags stripped), retrieved 2026-12-22
A description of one unit's response with a measured size and two secondary preferences, each specific enough to test. The writers show they looked hard at a single unit and report what they saw without inflating it.
