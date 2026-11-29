# Voice guide: feature/unaids-hiv-data-gaps (01)

## How this piece should sound

This is a short data feature for readers who build models for a living, about a
report whose figures are partly measured and partly modelled. It should sound
like an analyst reading the methods annex out loud to colleagues: level, exact,
and willing to say which number they trust and why. These readers know what
imputation, a reporting denominator and a held-out validation are. Use those
words where they fit and spend no sentences explaining them. Spend the
explanation on what is specific to HIV programme data: which indicator comes
from which kind of record, and who in a country produces it.

Josh You walks through an estimate one assumption at a time and says, at each
step, which direction the assumption leans ("somewhat pessimistic", with the
published figure that shows it). Where the annex gives a method, a coverage
share or a country count, the piece can carry the same kind of step: what UNAIDS
did, what it assumed, and which way that assumption pushes the headline number.
When the piece takes UNAIDS's account of its own imputation, give it the way You
gives de Vries's estimate: the inputs it used, stated plainly, before saying
where yours differ.

Max Roser tests his own data with an independent line of evidence (births
against population growth) and then reports, through the researchers who
compiled it, which way the data are biased and why. If the annex or the tables
allow a check of that kind on a headline trend, the piece is stronger for it,
and the reasons a record goes missing can be stated as concretely as his
("death records were often not produced for children").

Hannah Ritchie separates what she knows from what she would bet on, in the
first person, and says plainly who holds the number she cannot see. Where the
reporting stops, the piece may say so in one sentence and name what would
settle it, without a paragraph of caveats. A figure on its own means little to
this audience too: put an imputed share beside the count of countries or the
measured share it replaces.

Five minutes and one visual per section leave room for short prose that tells
the reader how to read each chart and what follows from it. Keep the judgment in
the sentences that report the evidence, not in a closing moral.

## Josh You, "How much energy does ChatGPT use?" (Epoch AI, Gradient Updates)

Source: https://epoch.ai/gradient-updates/how-much-energy-does-chatgpt-use

> "I assume that a typical number of output tokens per query is 500 tokens (~400 words, or roughly a full page of typed text). This is somewhat pessimistic—for example, Chiang et al. found an average response length of 261 tokens in a dataset of chatbot conversations."

Checked: https://epoch.ai/gradient-updates/how-much-energy-does-chatgpt-use (raw HTML via curl), retrieved 2026-11-29
Each assumption arrives with a unit a reader can picture and the direction it
biases the result, backed by a named measurement. The writer is visible in
"somewhat pessimistic": he tells you which way he chose to err.

> "However, GPUs can’t actually achieve their max FLOP/second output in practice. I use 10% as a rough estimate of typical utilization rates for inference clusters. This increases the number of GPUs needed to process queries by 10x, so roughly one second of H100-time is required to process a ChatGPT query."

Checked: same URL, retrieved 2026-11-29
The practitioner's vocabulary (FLOP/second, utilization, H100-time) is used
without apology, and the consequence of the assumption is computed in the next
sentence. "Rough estimate" is a qualification about one input, not a display of
caution about the whole.

> "The most important reason our estimate differs is that we use a more realistic assumption for the number of output tokens in typical chatbot usage."

Checked: same URL, retrieved 2026-11-29
When disagreeing with a widely cited figure, he names the single input that
accounts for most of the gap before listing the smaller ones. The rival estimate
is described by its own assumptions in the paragraph that follows.

## Max Roser, "Mortality in the past: every second child died" (Our World in Data)

Source: https://ourworldindata.org/child-mortality-in-the-past

> "There is another piece of evidence to consider that suggests the mortality of children was, in fact, very high: birth rates were high, but population growth was close to zero."

Checked: https://ourworldindata.org/child-mortality-in-the-past (raw HTML via curl), retrieved 2026-11-29
He checks a patchy dataset against a second quantity that was measured
independently. The sentence states the check and its result in one breath, and
"in fact" is the only emphasis he allows himself.

> "If anything, the mortality rates shown in the chart above probably underestimate the true mortality of children. Volk and Atkinson, the two researchers who gathered most of these studies, caution that these historical mortality rates “should be viewed as conservative estimates that generally err toward underestimating actual historic rates”."

Checked: same URL, retrieved 2026-11-29
The direction of the bias is stated first in his voice, then attributed to the
named compilers in their exact words. He refers to "the chart above", so the
prose tells the reader how to read the visual.

> "The first reason is that death records were often not produced for children, especially if children died soon after birth."

Checked: same URL, retrieved 2026-11-29
The reason data are missing is given as a concrete fact about how records were
made, not as an abstract "data limitation". The sentence is plain enough to
check.

## Hannah Ritchie, "What's the carbon footprint of using ChatGPT?" (Sustainability by Numbers)

Source: https://www.sustainabilitybynumbers.com/p/carbon-footprint-chatgpt

> "On its own, that number is meaningless. So let’s give it some perspective."

Checked: https://www.sustainabilitybynumbers.com/api/v1/posts/carbon-footprint-chatgpt (raw post body), retrieved 2026-11-29
Two short sentences, then a comparison figure the reader already holds. She is
visible in the bluntness about her own headline number.

> "I cannot say for certain that 0.3 Wh is the best “updated” number. But I’d bet that the real number is closer to 0.3 than to 3 Wh."

Checked: same URL, retrieved 2026-11-29
Uncertainty and judgment sit in separate sentences, each in the first person.
The bet is stated as a comparison anyone could later check.

> "I mentioned this in my previous article, but let me say again how crazy I think it is that we’re left debating the order-of-magnitude energy use of LLMs. We’re not just talking about whether it’s 3, 3.5 or 4 Wh. We’re talking about whether our current calculations are ten times too high. Of course, tech companies do know what the right number is; it’s just that a lack of transparency means the rest of us are left bumbling around, wasting time."

Checked: same URL, retrieved 2026-11-29
The complaint is about the size of the uncertainty, made concrete with the
figures, and it names who holds the missing data. The opinion is hers and
labelled as hers ("how crazy I think it is"). This is a newsletter register;
the feature can take the specificity without the exclamation.
