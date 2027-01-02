# Voice guide: daily-brief/2027-01-02

## How this piece should sound

A brief read in three minutes by engineers who build machine learning systems. The register is a well-informed colleague passing on what happened: plain declaratives, exact nouns, the figure itself, and no warm-up. Each item has two or three sentences, so there is no room for a framing sentence. The first sentence of a news or technology item can be the event, with the actor named, and the last can be what follows from it, if the reporting shows something follows. Where nothing does, stop after the event.

Willison's DeepSeek note shows how a technology item can earn its second sentence: it gives the one number that matters and puts it next to a number the audience already holds. A release, model or paper this week may have such a comparison in its own record. Where it does not, the bare figure is enough. His laptop passage shows that a first-person reaction ("This remains astonishing to me") is acceptable when it is attached to a stated expectation that the fact overturned. This brief is not a personal blog, so take the attachment to a checkable expectation and leave the "I".

For the Word of the Day, Quinion is the model. He tells the story in the order the record gives it (a false lead, then the borrowing, then the dated citation; or the first recorded use, then a famous diarist using it in a bad week), and he quotes the record itself at length. The commission asks for the same: follow the order this word's own sources give, let a dated quotation carry the story, and allow one dry remark where the word's history invites it. He explains a term by the thing it names, without a dictionary gloss.

Evans shows how to be brief with technical readers without getting vague: the exact config line, the exact failure time, and an admission of what she has not checked herself. In a news item, that means attributing what is only claimed, and saying so in the sentence. It also means trusting the reader with the domain's vocabulary and not defining terms this audience already uses.

## Michael Quinion, "Humdudgeon" (World Wide Words)

Source: https://www.worldwidewords.org/weirdwords/ww-hum1.htm

> "Seemingly a blend of humbug and dudgeon, it is first recorded here:"

Checked: https://www.worldwidewords.org/weirdwords/ww-hum1.htm (raw HTML), retrieved 2027-01-02
One hedged word ("Seemingly") carries the etymology, and then he hands straight over to the dated record. He does not claim more than the record supports, and he does not say anything about the claim itself.

> "The word has been so long obsolete that it has dropped out of most dictionaries except Chambers, whose Edinburgh antecedents cause it to retain many Scotticisms."

Checked: https://www.worldwidewords.org/weirdwords/ww-hum1.htm (raw HTML), retrieved 2027-01-02
A fact about lexicography gets an explanation a reader can check. The explanation sounds like him: a lexicographer who knows why one dictionary keeps what the others drop.

## Michael Quinion, "Griffonage" (World Wide Words)

Source: https://www.worldwidewords.org/weirdwords/ww-gri1.htm

> "Or might it perhaps refer to the vulture with that cognomen or breeds of dog similarly named, both of which derive from an older English spelling of griffin? Alas, no. It’s more prosaic than that."

Checked: https://www.worldwidewords.org/weirdwords/ww-gri1.htm (raw HTML), retrieved 2027-01-02
He raises the wrong etymology a reader would guess and dismisses it in two short sentences. The "Alas" is the only joke, and it is about the word.

> "The verb is recorded in French from the sixteenth century, but it arrived in English only in the early years of the nineteenth, clearly as a direct borrowing."

Checked: https://www.worldwidewords.org/weirdwords/ww-gri1.htm (raw HTML), retrieved 2027-01-02
Two dates, two languages and one judgment ("clearly") fit into one sentence. The dating is only as exact as the record allows.

## Simon Willison, "DeepSeek_V3.pdf" (link post, 26 December 2024)

Source: https://simonwillison.net/2024/Dec/26/deepseek-v3/

> "By far the most interesting detail though is how much the training cost. DeepSeek v3 trained on 2,788,000 H800 GPU hours at an estimated cost of $5,576,000. For comparison, Meta AI's Llama 3.1 405B (smaller than DeepSeek v3's 685B parameters) trained on 11x that - 30,840,000 GPU hours, also on 15 trillion tokens."

Checked: https://simonwillison.net/2024/Dec/26/deepseek-v3/ (raw HTML), retrieved 2027-01-02
He picks one detail out of a long paper and says why he picked it. The comparison uses a model his readers know, with the confounder (parameter count) named in parentheses.

> "Claude 3.5 Sonnet is currently $3/million for input and $15/million for output, so if the models are indeed of equivalent quality this is a dramatic new twist in the ongoing LLM pricing wars."

Checked: https://simonwillison.net/2024/Dec/26/deepseek-v3/ (raw HTML), retrieved 2027-01-02
The consequence depends on a condition ("if the models are indeed of equivalent quality") that he states instead of assuming.

## Simon Willison, "Things we learned about LLMs in 2024"

Source: https://simonwillison.net/2024/Dec/31/llms-in-2024/

> "This remains astonishing to me. I thought a model with the capabilities and output quality of GPT-4 needed a datacenter class server with one or more $40,000+ GPUs."

Checked: https://simonwillison.net/2024/Dec/31/llms-in-2024/ (raw HTML), retrieved 2027-01-02
The reaction comes with the specific belief it overturned, including a price. This is where the person shows: someone who held a wrong expectation and says so.

> "These models take up enough of my 64GB of RAM that I don’t run them often—they don’t leave much room for anything else."

Checked: https://simonwillison.net/2024/Dec/31/llms-in-2024/ (raw HTML), retrieved 2027-01-02
He limits his own good news right away, in concrete terms (the RAM figure, how often he actually runs them).

## Julia Evans, "Some ways DNS can break"

Source: https://jvns.ca/blog/2022/01/15/some-ways-dns-can-break/

> "then nginx will resolve some.domain.com once on startup and never again. This is especially dangerous if the IP address for some.domain.com changes infrequently, because it might keep happily working for months and then suddenly break at 2am one day."

Checked: https://jvns.ca/blog/2022/01/15/some-ways-dns-can-break/ (raw HTML), retrieved 2027-01-02
She states the mechanism exactly, then gives the consequence as a failure an operator would recognize. "2am" is the one specific detail that makes it a real incident.

> "A couple of people mentioned network requests that were taking 2+ seconds or 30 seconds because of DNS queries that were timing out. This is sort of the same as “slow requests”, but it’s worse because queries can take several seconds to time out."

Checked: https://jvns.ca/blog/2022/01/15/some-ways-dns-can-break/ (raw HTML), retrieved 2027-01-02
She attributes the report to the people who made it ("A couple of people mentioned") and keeps their figures. Her informal "sort of" reads as someone thinking aloud, and the distinction she draws is still exact.
