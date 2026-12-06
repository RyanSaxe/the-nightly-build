# Voice guide: feature/debate-versus-sampling (01)

## How this piece should sound

The reader has run self-consistency and trained models in production, so the piece can use the field's own words (majority vote, equal-call sampling, private revision, parser, chat template, seed) without glossing them. What it must still do is show the mechanism. Chris Olah's "Visual Information Theory" is the closest model for how prose sits beside a drawing. He states what the picture shows in a sentence or two, names the property to look for, and moves on, and the text never repeats what the diagram already says. Where a figure carries the point, a caption-sized paragraph that says how to read it and what follows is enough. The independence passage below is the pattern: a plain description of what independence looks like on the page, then what it means for the probability.

Evan Miller's "How Not To Run an A/B Test" is the model for explaining why a procedure that looks sound gives wrong answers. He states the assumption that was violated, builds the smallest case that shows the problem, and then gives the figure from that case. The reader can follow the reasoning and check it. For the correlated-answers mechanism, this suggests making the contrast between a vote over independent answers and a vote over answers that have pulled together concrete enough to count. Where a number is the surprise, give it with its comparison, as Miller does with 26.1% against five percent.

For the measurement-error section, Andrej Karpathy's "A Recipe for Training Neural Networks" shows how to write about faults that do not announce themselves. He names the specific bug, in the practitioner's own terms, and says what the system does when it has the bug. He does not describe the category. Name each parser, seed and chat-template error with the pipeline it touched, and say what the result looked like before and after, because a reader who has debugged a silent failure will recognize it from the specifics. Karpathy's first-person asides ("One time I discovered...") show a person who did the checking. This piece's person is whoever did the checking in the sources, so attribute the finding to the author who ran it, and keep the writer's own voice to short plain statements of what follows.

The register is direct and a little dry. A short sentence carries the verdict where the evidence supports one. Where the preprint is single-author and unreviewed, say that once, flatly, in the place a reader would ask. When the debate papers' claims are stated, use their words and their numbers and let the corrected results be set beside them without commentary on the original authors. A reader with this background is persuaded by a number placed next to the number it replaces.

Two directions come from the brief and not from the exemplars. The piece is short, so each section can hold one visual and the few sentences needed to read it. The audience is technical but has not read the preprint, so terms from it get defined at first use in a clause, and the numbers keep the paper's own model names.

## Evan Miller, "How Not To Run an A/B Test"

Source: https://www.evanmiller.org/how-not-to-run-an-ab-test.html

> "However, the significance calculation makes a critical assumption that you have probably violated without even realizing it: that the sample size was fixed in advance. If instead of deciding ahead of time, “this experiment will collect exactly 1,000 observations,” you say, “we’ll run it until we see a significant difference,” all the reported significance levels become meaningless."

Checked: https://www.evanmiller.org/how-not-to-run-an-ab-test.html (raw page fetched with curl), retrieved 2026-12-06
He names the assumption, says it is probably violated, and gives the two versions of the experiment side by side in quoted speech. A reader can tell at once which one they run. The writer speaks to the reader as a colleague who has likely made this mistake.

> "Assuming treatments A and B are the same and the significance level is 5%, then at the end of the experiment, we’ll have a significant result 5% of the time. But suppose we stop the experiment as soon as there is a significant result."

Checked: https://www.evanmiller.org/how-not-to-run-an-ab-test.html (raw page fetched with curl), retrieved 2026-12-06
The setup states the fair case first, with its number, and then changes one thing. The change is one short sentence. The reader sees what differs between the two cases without being told.

> "Now suppose your new logo actually does nothing. What percent of the time will your experiment wrongly find a significant result? No more than five percent, right? Maybe six percent, in light of the preceding analysis? Try 26.1% – more than five times what you probably thought the significance level was."

Checked: https://www.evanmiller.org/how-not-to-run-an-ab-test.html (raw page fetched with curl), retrieved 2026-12-06
The questions voice the reader's own guess, including the hedged second guess, and the answer comes as a figure with its comparison attached. The questions are there because the number that follows answers them.

## Andrej Karpathy, "A Recipe for Training Neural Networks"

Source: https://karpathy.github.io/2019/04/25/recipe/

> "For example, perhaps you forgot to flip your labels when you left-right flipped the image during data augmentation. Your net can still (shockingly) work pretty well because your network can internally learn to detect flipped images and then it left-right flips its predictions. Or maybe your autoregressive model accidentally takes the thing it’s trying to predict as an input due to an off-by-one bug."

Checked: https://karpathy.github.io/2019/04/25/recipe/ (raw page fetched with curl), retrieved 2026-12-06
Each failure is a specific bug in the practitioner's vocabulary, followed by what the model does because of it. The parenthetical "(shockingly)" is the writer reacting once, in passing.

> "Always use a fixed random seed to guarantee that when you run the code twice you will get the same outcome. This removes a factor of variation and will help keep you sane."

Checked: https://karpathy.github.io/2019/04/25/recipe/ (raw page fetched with curl), retrieved 2026-12-06
An instruction, its reason, and the plain admission that the reason is partly about the person doing the work. The register is a colleague's note, with no formal register put on top of it.

> "The first step to training a neural net is to not touch any neural net code at all and instead begin by thoroughly inspecting your data. This step is critical. I like to spend copious amount of time (measured in units of hours) scanning through thousands of examples, understanding their distribution and looking for patterns. Luckily, your brain is pretty good at this. One time I discovered that the data contained duplicate examples. Another time I found corrupted images / labels."

Checked: https://karpathy.github.io/2019/04/25/recipe/ (raw page fetched with curl), retrieved 2026-12-06
He says how long he spends, in hours, and lists two things he actually found. The first person appears only where something was done or seen, and the sentences stay short.

## Chris Olah, "Visual Information Theory"

Source: https://colah.github.io/posts/2015-09-Visual-Information/

> "Unfortunately, information theory can seem kind of intimidating. I don’t think there’s any reason it should be. In fact, many core ideas can be explained completely visually!"

Checked: https://colah.github.io/posts/2015-09-Visual-Information/ (raw page fetched with curl), retrieved 2026-12-06
Three short sentences state why a drawing is the method. The writer gives his own view in the first person and does not argue for it.

> "Notice the straight vertical and horizontal lines going all the way through. That’s what independence looks like! … The probability I’m wearing a coat doesn’t change in response to the fact that it will be raining in a week."

Checked: https://colah.github.io/posts/2015-09-Visual-Information/ (raw page fetched with curl; the ellipsis omits a footnote marker), retrieved 2026-12-06
The prose tells the reader what to look at in the picture and names the property it shows. The example is small and personal, a coat and the weather, and it is stated as a probability in the next sentence.

> "Perhaps we could be very clever and make a variable-length code where codewords for common words are made especially short. The challenge is that there’s competition between codewords – making some shorter forces us to make others longer."

Checked: https://colah.github.io/posts/2015-09-Visual-Information/ (raw page fetched with curl), retrieved 2026-12-06
A trade-off is stated in one sentence, with the cost on the other side in the same sentence. It reads as one person thinking through the constraint with the reader.
