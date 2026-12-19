# Voice guide: feature/solar-polarity-detector-ageing (01)

## How this piece should sound

The reader builds machine learning systems and knows what a shortcut is. They do not know the Sun, so the piece sounds like a colleague who has just read an unfamiliar field's paper and is walking you through the one picture that makes it click. The register is plain and a little warm. Sentences are short, the nouns are the instruments' and the physicists' own (filtergram, magnetogram, polarity, cycle, channel), and each new term gets one clause of definition at the point of use and then stays fixed.

Goh shows how to hold a reader's attention on a result without hype. He states the usual story in its own words, says it is not wrong, then says what it fails to explain. Where the paper's authors offer an explanation and the controls only partly bear it out, the same move is available: state the authors' reading fairly, then say what the numbers do and do not show. A short dry remark is welcome where the material earns it (Goh's "It is gradient descent which is the hack"). Keep it to the places a remark of that size fits.

Ciechanowski shows how to write around a figure. The sentence next to a figure says what to look at and what changed between two states, in concrete terms such as "5 W to 10 W", and then moves on. The figures carry the argument and the prose reads them aloud. Take that division of labour. Where a figure compares conditions, name the conditions and the figures the way he names the slider positions.

Olah shows how to introduce an unfamiliar object to people who already know the surrounding machinery. He says briefly why the detour is needed, uses ordinary verbs for what a component does, and ties each definition to something the reader already holds. Here that means setting the physics beside things a production ML reader already knows well. A reader who knows what a feature, a label and a train/test split are can be given the Sun's labels in those terms.

Direction from the brief rather than the exemplars: the piece is about five minutes, so each section can afford one idea and one figure. The opening gives the finding in two or three sentences, in plain terms, before any physics. The reader is an equal who has not seen this case. Do not explain shortcut learning in general, and do not tell the reader what to think of the result. Where the paper's evidence reaches a conclusion, say it flatly. Where it does not, say what was not measured.

## Gabriel Goh, "Why Momentum Really Works"

Source: https://distill.pub/2017/momentum/

> "Here’s a popular story about momentum [1, 2, 3] : gradient descent is a man walking down a hill. He follows the steepest path downwards; his progress is slow, but steady. Momentum is a heavy ball rolling down the same hill. [...] This standard story isn’t wrong, but it fails to explain many important behaviors of momentum. In fact, momentum can be understood far more precisely if we study it on the right model."

Checked: https://distill.pub/2017/momentum/ (raw HTML, text extracted), retrieved 2026-12-19. The ellipsis omits one sentence on how inertia dampens oscillations and carries the ball through narrow valleys.
He gives the common account in its strongest, most concrete form before disagreeing with it, and the disagreement is two short sentences. The author is visible in "isn't wrong, but", a plain judgement that credits the story and then limits it.

> "The change is innocent, and costs almost nothing."

Checked: same page, retrieved 2026-12-19.
A seven-word sentence after a formula. It tells the reader how to feel about the equation just shown, in everyday words, and the person who has just looked at it is visible in the choice of "innocent".

> "But the truth, if anything, is the other way round. It is gradient descent which is the hack. First, momentum gives up to a quadratic speedup on many functions. [...] When the universe gives you quadratic speedups, you should start to pay attention."

Checked: same page, retrieved 2026-12-19. The ellipsis omits the next sentences, which compare the speedup to the Fast Fourier Transform, Quicksort and Grover's Algorithm, and a footnote marker.
A reversal stated as a claim, then backed straight away by a specific, checkable property. The last sentence is a joke whose weight comes from the surrounding nouns, and it is the sort of remark that suits an expert talking to experts. It would not suit a passage where the finding was uncertain.

## Bartosz Ciechanowski, "Lights and Shadows"

Source: https://ciechanow.ski/lights-and-shadows/

> "Notice that relative change in the perceived brightness strongly depends on the position of the slider. A change from 5 W to 10 W is much more perceptible than a change from 85 W to 90 W ."

Checked: https://ciechanow.ski/lights-and-shadows/ (raw HTML, text extracted), retrieved 2026-12-19.
The sentence points at a figure's control and then states the observation with two concrete pairs of values. Nothing is said about how interesting it is. The writer is visible in the choice to give the reader two specific comparisons to hold side by side.

> "If you’ve ever looked at a car that was driving away you’ve likely noticed that it seemed smaller as it moved away. [...] As the car moves away the angle it subtends in that field of view, as shown by the yellow arc, gets smaller and for this reason the car appears smaller."

Checked: same page, retrieved 2026-12-19. The ellipsis omits the sentence introducing the demonstration, and the two passages sit a few lines apart in the "Angles" section.
An everyday case first, then the technical vocabulary ("subtends", "field of view") attached to the same case, pointing at a coloured arc in the figure. The exact term appears once the reader has seen the thing.

> "The closer the black tile is to the gray plane the more light it obscures and the darker the shadow is. [...] Shadows are simply the absence of light."

Checked: same page, retrieved 2026-12-19. The ellipsis omits two sentences on the hemisphere model.
A figure's finding stated in one sentence with named parts, followed near the end by a plain definition of the thing the whole page has been about. The person is visible in how little he adds once the point is made.

## Christopher Olah, "Understanding Convolutions"

Source: https://colah.github.io/posts/2014-07-Understanding-Convolutions/

> "If we just wanted to understand convolutional neural networks, it might suffice to roughly understand convolutions. But the aim of this series is to bring us to the frontier of convolutional neural networks and explore new options. To do that, we’re going to need to understand convolutions very deeply. Thankfully, with a few examples, convolution becomes quite a straightforward idea."

Checked: https://colah.github.io/posts/2014-07-Understanding-Convolutions/ (raw HTML, text extracted), retrieved 2026-12-19.
He says why the reader has to learn the next thing, how much of it, and promises it is easier than it sounds, in four short sentences with no throat-clearing. The writer is visible in "Thankfully", a mild personal aside that costs three syllables.

> "A negative weight means that an input inhibits the neuron from firing, while a positive weight encourages it to. The weights are the heart of the neuron, controlling its behavior."

Checked: same page, retrieved 2026-12-19.
Definitions in ordinary verbs ("inhibits", "encourages") that a practitioner would use at a whiteboard, followed by one plain sentence on why the object matters. Where the person shows is in the choice to explain by what a thing does to its neighbours.

> "Saying that multiple neurons are identical is the same thing as saying that the weights are the same."

Checked: same page, retrieved 2026-12-19.
A reduction of one idea to another the reader already holds, in one sentence. The sentence is built so the reader can verify it for themselves.
