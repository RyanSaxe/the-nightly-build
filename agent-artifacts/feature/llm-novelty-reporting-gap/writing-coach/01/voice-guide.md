# Voice guide: feature/llm-novelty-reporting-gap (01)

## How this piece should sound

This is a five-minute feature for readers who build and evaluate ML systems for a living. They know what a judge model is, what a search-augmented pipeline does and why a single-author preprint needs a second look. The voice is that of a colleague who has read the paper closely and is telling you what it shows, in the vocabulary you would use at a whiteboard. It states the finding at the outset and then lets the reader check it against the figures.

The strongest model for this is Nicholas Carlini's "Why I attack". He argues about method in plain sentences and writes as a practitioner who has done the work. The paragraph about the Telebears system shows how a first-person admission or a short sentence ("Very old.") can carry a point without commentary. This article's author has no experience to claim. What carries over is the plainness, and the willingness to say what the evidence lets you say. The "no single benchmark" passage is the model for how to talk about what a study's design does and does not control for: it names the specific thing the evaluation cannot see and says why. Where the paper's design leaves a gap, such as who labelled the answers or which condition a figure belongs to, say it in that register, with the gap named.

Dan Luu is the model for reporting a number and its condition together. In the passage on link rot he gives the rate, the time window and the scope in one sentence, and he says what he does not know in the same breath. Where this piece needs a figure, give the condition it was measured under (live search or shared papers) in the sentence that carries it. His cache passages also show a way to explain a mechanism by saying what it is made of and what it is sensitive to, which suits the three answer types the piece has to separate. Keep sentences long only where the mechanism needs the clauses.

Simon Willison is the model for defining a term on first use and for stating a conclusion at full strength when the reporting supports it. He quotes the claim he disagrees with in its own numbers ("95% of attacks") and then says why that number fails, which is what the house standard asks for when the paper's own claims or a rival reading need a fair statement. His second-person address works in a piece about how to build things. Use it sparingly here, because the series is not a how-to and no reader should be told what to do before the evidence is in.

From the brief rather than the exemplars: name every system exactly as the paper writes it, and let a table's figure appear with its denominator. A few short sentences between longer ones are welcome. A joke is fine where it depends on the paper's own nouns. Headings and the dek should read like different people wrote them, so build each from the claim it covers and do not repeat a mold.

## Nicholas Carlini, "Why I attack"

Source: https://nicholas.carlini.com/writing/2024/why-i-attack.html

> "This means that everyone who built it had long since left the university, and there was no one who could fix it. So what did I do? I sat on the vulnerability. For four years I didn't go public with it."

Checked: https://nicholas.carlini.com/writing/2024/why-i-attack.html, retrieved 2026-11-30
The question is asked once and answered in two short sentences with a number in the second. The writer is visible as someone who made a decision and says so without defending it.

> "But the most important thing to notice with this defense is that it's unpatchable in the same way that a break on AES would be unpatchable. Once someone has published their adversarially noised images, they've lost control of them---they can't update them after that."

Checked: https://nicholas.carlini.com/writing/2024/why-i-attack.html, retrieved 2026-11-30
He ties a new case to a familiar one (AES) that his readers already hold, then states the consequence in a sentence of ordinary words. The person shows in the verdict "the most important thing to notice", which he commits to.

> "There is no single benchmark for security. You can't just evaluate your defense on “the attack benchmark” and call it a day. Because the only attack that matters is the one that's designed to break your specific defense."

Checked: https://nicholas.carlini.com/writing/2024/why-i-attack.html, retrieved 2026-11-30
A claim about evaluation design, stated flatly and followed by the reason. The sentence beginning with "Because" is a fragment on purpose, and it sounds like speech from someone who has been through the argument before.

## Dan Luu and Yao Yue, "A decade of major cache incidents at Twitter"

Source: https://danluu.com/cache-incidents/

> "And even when making a genuine attempt to try to understand what happened, it turns out that knowledge is lost fairly quickly. For this and other incident analysis projects we've done, links to documents and tickets from the past few years tend to work (90%+ chance), but older links are less likely to work, with the rate getting pretty close to 0% by the time we're looking at things from 2012."

Checked: https://danluu.com/cache-incidents/, retrieved 2026-11-30
A general claim is followed at once by the rate, the period and the cases it covers. The authors say what they did ("projects we've done") and the figure is given as an approximate range with a year attached.

> "Because of the simplicity of everything outside of the RPC stack, cache can be thought of as an approximation of nearly pure RPC workloads, which are frequently important in heavily service-oriented architectures."

Checked: https://danluu.com/cache-incidents/, retrieved 2026-11-30
The sentence uses the field's own terms (RPC stack, service-oriented) without defining them for an audience that knows them. It reduces a system to what it is made of before explaining why it fails.

> "Cache failure modes are also interesting because, when cache is used to serve a significant fraction of requests or fraction of data, cache outages or even degradation can easily cause a total outage because an architecture designed with cache performance in mind will not (and should not) have backing DB store performance that's sufficient to keep the site up."

Checked: https://danluu.com/cache-incidents/, retrieved 2026-11-30
One long sentence that holds a chain of cause and effect in order, with a parenthetical that states the authors' own view ("and should not"). It is long because each clause is a step in the chain.

## Simon Willison, "The lethal trifecta for AI agents: private data, untrusted content, and external communication"

Source: https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/

> "LLMs follow instructions in content. This is what makes them so useful: we can feed them instructions written in human language and they will follow those instructions and do our bidding."

Checked: https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/, retrieved 2026-11-30
The claim is a short declarative, and the next sentence says why it matters in plain words. The "we" places the writer among the people who use these systems.

> "I said “very good chance” because these systems are non-deterministic—which means they don’t do exactly the same thing every time."

Checked: https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/, retrieved 2026-11-30
He quotes his own hedge and explains why he chose it, so the reader sees what the qualification is based on. The term "non-deterministic" is glossed once, in the same sentence.

> "If you look closely they’ll almost always carry confident claims that they capture “95% of attacks” or similar... but in web application security 95% is very much a failing grade."

Checked: https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/, retrieved 2026-11-30
The vendors' claim appears in its own figure before he answers it, and the answer is a comparison to the standard in his own field. His opinion is plain ("very much a failing grade") and is attached to a number.
