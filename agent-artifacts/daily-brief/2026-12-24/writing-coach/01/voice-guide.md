# Voice guide: daily-brief/2026-12-24

## How this piece should sound

This is the paper's three-minute read for engineers and mathematicians who
build machine-learning systems. Hold the register of a well-informed colleague
passing on what happened, in short declarative sentences, with no warm-up and
no wind-down. Each item has two or three sentences to say what happened, who did
it or claims it, and what follows. That leaves room for one concrete detail per
item, not for commentary about it.

For the Word of the Day, Quinion's serendipity entry is the model of scale:
the coiner, the year, the document and the occasion arrive in one sentence,
and the next sentence corrects a common misreading of the source story using
what the source actually says. Where the word's story has a documented turn,
like a misreading or a later shift in meaning, it may be the better place to
end than the coiner's biography, which recent issues have leaned on. Give the
pronunciation in the notation the dictionary uses.

For the news items, attribute the way the brief's best recent items do: the
actor and the document first, a figure from the document, and a claim the
actor makes reported as theirs. Vary how items open and how headlines are
built. Recent issues lean on "X dies at N" and "Agency proposes" forms, and a
headline can instead carry the event's own verb and nouns.

For the two technology items, Willison shows how a practitioner reports a
capability: he names the mechanism (PEP 723, uv run) in the field's own terms,
gives one measured or observed consequence, and says plainly what surprised
him. This audience does not need a release explained in general terms. Where a
release, paper or benchmark has a specific number or a specific limit, that
belongs in the sentence in place of an adjective. Evans shows that admitting
what remains unknown can be stated flatly and briefly, which suits an item
whose claim comes only from the company making it.

## Michael Quinion, "Serendipity" (World Wide Words)

Source: https://www.worldwidewords.org/weirdwords/ww-ser1.htm

> "Horace Walpole coined it in a letter he wrote to his long-time diplomat friend Horace Mann in 1754. He told him that he invented it in reference to the title of an old Persian fairy story The Three Princes of Serendip, whose heroes regularly discovered pleasant things that they weren’t searching for."

Checked: https://www.worldwidewords.org/weirdwords/ww-ser1.htm (raw HTML), retrieved 2026-12-24
Two sentences hold who coined the word, when, in what document, to whom, and why. Quinion is visible in small, exact choices like "long-time diplomat friend", which give Mann a role without a digression.

> "If you read the story you will find that the princes were well educated and intelligent men and their good fortune (which was a bit slap-dash: they got thrown in jail as suspected camel thieves at one point) was based on careful deduction and sagacity, not chance."

Checked: https://www.worldwidewords.org/weirdwords/ww-ser1.htm (raw HTML), retrieved 2026-12-24
He has read the source and reports what it says against the popular sense of the word. The parenthesis about camel thieves is the one place his amusement shows, and it is a fact from the story, not a joke about it.

## Simon Willison, "Building Python tools with a one-shot prompt using uv run and Claude Projects"

Source: https://simonwillison.net/2024/Dec/19/one-shot-python-tools/

> "This is an example of inline script dependencies, a feature described in PEP 723 and implemented by uv run. Running the script causes uv to create a temporary virtual environment with those dependencies installed, a process that takes just a few milliseconds once the uv cache has been populated."

Checked: https://simonwillison.net/2024/Dec/19/one-shot-python-tools/ (raw HTML), retrieved 2026-12-24
He names the specification and the tool that implements it, then states what happens and how long it takes, with the condition under which that timing holds. Nothing is called fast or powerful; the milliseconds and the cache condition carry it.

> "I didn’t suggest that Claude use rich for the debug_s3_access.py script earlier but it decided to use it anyway! I’ve only recently started experimenting with this pattern but it seems to work really well."

Checked: https://simonwillison.net/2024/Dec/19/one-shot-python-tools/ (raw HTML), retrieved 2026-12-24
He reports an observed behaviour he did not expect, and then limits his own claim by saying how long he has tested it. The person is visible in the exclamation mark and in the plain admission of a short trial.

## Julia Evans, "Why is DNS still hard to learn?"

Source: https://jvns.ca/blog/2023/07/28/why-is-dns-still-hard-to-learn/

> "For example, take DNS. We’ve been using DNS since the 80s (for more than 35 years!). It’s used in every website on the internet. And it’s pretty stable – in a lot of ways, it works the exact same way it did 30 years ago."

Checked: https://jvns.ca/blog/2023/07/28/why-is-dns-still-hard-to-learn/ (raw HTML), retrieved 2026-12-24
Short sentences, each adding one fact, and the dates do the work of establishing how settled the technology is. Her voice is in the parenthetical exclamation, which is enthusiasm about a number rather than an adjective.

> "I don’t have as good answers here as I would like to, but knowledge about weird gotchas is extremely hard won (again, it took me years to figure out negative caching!) and it feels very silly to me that people have to rediscover them for themselves over and over and over again."

Checked: https://jvns.ca/blog/2023/07/28/why-is-dns-still-hard-to-learn/ (raw HTML), retrieved 2026-12-24
She says outright that her answer is incomplete, then backs the claim with a specific case from her own experience. The admission is one clause, not a display of caution.
