# Voice guide: daily-brief/2026-12-17

## How this piece should sound

This is a three-minute read for engineers and mathematicians who build machine
learning systems. They are busy and they are not novices, so the brief should
sound like a well-informed colleague telling them what happened, in plain
declarative sentences, with no throat-clearing and no explanation of things
they already know. The register is the evening news wrap, not the op-ed. The
PBS News Hour passages show the target: each item opens on the event with its
actor and number, adds the one fact that tells you why it matters, and stops on
what happens next ("The government is expected to appeal."). A news item that
has a next step can end on it. One that does not can simply end.

Attribution carries the judgment in the news items. The News Hour lets the
officials, the company and the critics say the evaluative words, marked as
theirs, and keeps its own sentences to what happened. Where a claim is
unverified or contested, that is the model: name who says it, in their words.

The technology items can carry a little more of a person. Simon Willison's
note on the DeepSeek v3 paper picks out the one figure that matters to a
practitioner, sets it beside a figure the reader already knows, and states
plainly what follows from the comparison. For this audience, a release or a
paper is worth an item when it changes something they could build, buy or
measure, and the item can say what that is in the field's own words (weights,
tokens, benchmarks, context, latency) without glossing them.

The Word of the Day is the one place for a story. Michael Quinion's boycott
entry tells it as a sequence of dated events with named people and concrete
particulars (who refused what, how many soldiers, which newspaper, which year),
and the dryness is part of the pleasure. A small correction of a common belief,
where the documented record supplies one, belongs here. The series asks for
three or four sentences, so the story has to choose its one or two telling
details rather than give the whole chronology.

Within a 300 to 700 word ceiling across six items, every sentence has to carry
a fact. A number that a reader cannot scale alone can sit beside one they hold,
as Willison does with GPU hours. Leave out scene-setting, adjectives of
importance and any sentence that tells the reader how to feel.

## PBS News Hour, "News Wrap: Chaotic weather system delays U.S. travelers"

Source: https://www.pbs.org/newshour/show/news-wrap-chaotic-weather-system-delays-u-s-travelers

> "Also today, a federal judge in Massachusetts temporarily blocked federal health officials from overhauling the nation's vaccine policies. It's a major blow to the Trump administration's broader health agenda. The judge sided with major medical associations in finding that Health Secretary Robert F. Kennedy Jr. likely violated federal procedures in revamping an important vaccine advisory committee. He put on hold decisions made by that board, including which vaccines children get and when. The government is expected to appeal."

Checked: https://www.pbs.org/newshour/show/news-wrap-chaotic-weather-system-delays-u-s-travelers (raw HTML), retrieved 2026-12-17
The first sentence gives the court, the action and what was stopped. The rest supplies the legal basis, one concrete consequence a parent would recognize, and the next step, in four short declarative sentences. The writer's own voice shows only in the second sentence, a single plain judgment of how much the ruling matters.

> "In Cuba, officials are investigating a -- quote -- "complete disconnection" of the country's electrical system, leaving its 11 million residents without power. It's the country's second blackout this month, with officials blaming the ongoing U.S. energy blockade for adding pressure to Cuba's already strained energy sector."

Checked: https://www.pbs.org/newshour/show/news-wrap-chaotic-weather-system-delays-u-s-travelers (raw HTML), retrieved 2026-12-17
The officials' own phrase is quoted and marked as theirs, and so is the blame. The figure of 11 million tells the reader the scale, and "second blackout this month" turns one event into a running story in five words.

> "The Kennedy Center board voted today to close the Washington, D.C., art space for a two-year renovation project. The center's trustees, who were handpicked by President Trump, agreed that the work will begin after this year's July 4 celebrations. The renovation plan has drawn criticism from Democrats and has been contested in court."

Checked: https://www.pbs.org/newshour/show/news-wrap-chaotic-weather-system-delays-u-s-travelers (raw HTML), retrieved 2026-12-17
Three sentences: the decision, who made it and when it takes effect, and who objects. The relative clause about the trustees gives the context a reader needs without arguing it.

## Simon Willison, "DeepSeek_V3.pdf"

Source: https://simonwillison.net/2024/Dec/26/deepseek-v3/

> "By far the most interesting detail though is how much the training cost. DeepSeek v3 trained on 2,788,000 H800 GPU hours at an estimated cost of $5,576,000. For comparison, Meta AI's Llama 3.1 405B (smaller than DeepSeek v3's 685B parameters) trained on 11x that - 30,840,000 GPU hours, also on 15 trillion tokens."

Checked: https://simonwillison.net/2024/Dec/26/deepseek-v3/ (raw HTML), retrieved 2026-12-17
He says which detail matters and then gives the exact figure from the paper. The comparison uses a model his readers already know and controls for size and token count, so the ratio means something. The person is visible in "By far the most interesting detail", an opinion stated once and then backed with numbers.

> "Claude 3.5 Sonnet is currently $3/million for input and $15/million for output, so if the models are indeed of equivalent quality this is a dramatic new twist in the ongoing LLM pricing wars."

Checked: https://simonwillison.net/2024/Dec/26/deepseek-v3/ (raw HTML), retrieved 2026-12-17
One sentence carries the reference price, the condition the conclusion depends on ("if the models are indeed of equivalent quality"), and the conclusion. The hedge is a real condition and not a reflex, and it sits where a reader can test it.

## Michael Quinion, "Boycott" (World Wide Words)

Source: https://www.worldwidewords.org/qa/qa-boy1.htm

> "Wrong period and wrong country, I'm afraid. No one who organised a boycott at that time could have used the word, because it only appeared in the language in 1880. It's an excellent example of an eponym, a word based on a proper name, like wellington boots, garibaldi biscuits or the mackintosh."

Checked: https://www.worldwidewords.org/qa/qa-boy1.htm (raw HTML), retrieved 2026-12-17
He corrects a reader's mistake in the first four words, politely, and then gives the date that settles it. The technical term "eponym" is defined in the same sentence it appears, with three everyday examples.

> "In September 1880, protesting tenants demanded that Captain Boycott give them a substantial reduction in their rents. He refused."

Checked: https://www.worldwidewords.org/qa/qa-boy1.htm (raw HTML), retrieved 2026-12-17
A dated sentence with a named person and a specific demand, followed by a two-word sentence. The short second sentence is the turn of the story, and he lets it stand alone.

> "The events aroused so much passion that his name became an instant byword. It was first used — in our modern sense of collective and organised ostracism — in the Times of London in November 1880, even while his crops were still being belatedly harvested; within weeks it was everywhere."

Checked: https://www.worldwidewords.org/qa/qa-boy1.htm (raw HTML), retrieved 2026-12-17
The first attestation is given with the publication and the month, which is what makes a word story documented rather than told. The detail about the unharvested crops ties the word's birth to the events, and the dry "within weeks it was everywhere" is the writer's own voice.
