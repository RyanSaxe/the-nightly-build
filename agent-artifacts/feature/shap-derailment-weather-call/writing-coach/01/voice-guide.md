# Voice guide: feature/shap-landslip-sensors (01)

## How this piece should sound

This is an accident explainer for engineers who run production monitoring, read in about five minutes, built around a timeline and a drawing of the cutting. The register is a senior engineer walking colleagues through somebody else's incident: plain, exact, unhurried, without alarm in the prose. RAIB's report owns the facts, so the voice belongs in the ordering and the choice of detail, not in adjectives about the derailment. The human cost is stated once, in RAIB's figures, in the same flat register as everything else.

Where the sequence carries the story, let clock times and plain verbs carry it, as John Graham-Cumming does in his second passage: an event, the time, what it generated, then the next event "three minutes later". The timeline of last train, sensor last-report times and impact can be told the same way, with the figure doing the comparison and the prose saying how to read it. If the report shows that each step before the accident was done as designed, say so in the report's terms, and then say precisely what the design did not check for, the way his third passage names the one thing the test suite did not measure.

These readers already know what a missing heartbeat is. Assume that, as Julia Evans assumes her readers can program, and spend the explanation on what they do not know: how a tilt sensor in a cutting samples and reports, what a drain failure does to a slope, which parts of the system nobody on duty could see. Her list of "things you don't see" shows how to name hidden parts of a system one at a time. Keep any comparison to software monitoring to a single sentence, and only where the report's own facts make it.

Dan Luu shows that a precise, unglamorous detail, stated exactly, can make the point without commentary. Where the report contains a detail like that (what a configuration actually did, as against what people assumed it did), give it in the report's own words and let it stand. Keep RAIB's causal, contributory and underlying findings visibly separate from the article's own judgment, and if the material says the sensors were not the deciding factor, the voice should follow the material there without strain.

## John Graham-Cumming, "Details of the Cloudflare outage on July 2, 2019"

Source: https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/

> "Although the regular expression itself is of interest to many people (and is discussed more below), the real story of how the Cloudflare service went down for 27 minutes is much more complex than “a regular expression went bad”. We’ve taken the time to write out the series of events that led to the outage and kept us from responding quickly."

Checked: https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/ (raw HTML, tags stripped), retrieved 2026-12-18
He names the detail every reader will want to stare at, promises it later, and moves attention to the sequence. The figure, 27 minutes, sits inside the sentence without emphasis. The person is visible in "we've taken the time", a writer who owns the account and says what he chose to explain.

> "At 13:42 an engineer working on the firewall team deployed a minor change to the rules for XSS detection via an automatic process. This generated a Change Request ticket. We use Jira to manage these tickets and a screenshot is below. Three minutes later the first PagerDuty page went out indicating a fault with the WAF."

Checked: same raw page, retrieved 2026-12-18
Each sentence is one event with a timestamp or an interval, and the verbs are plain: deployed, generated, went out. "Minor change" is the only judgment, and the rest of the post bears it out. He does not dramatize the three minutes; the reader does the arithmetic.

> "These HTTP requests are designed to test requests that should be blocked by the WAF (to make sure it catches attacks) and those that should be let through (to make sure it isn’t over-blocking and creating false positives). What it didn’t do was test for runaway CPU utilization by the WAF and examining the log files from previous WAF builds shows that no increase in test suite run time was observed with the rule that would ultimately cause CPU exhaustion on our edge."

Checked: same raw page, retrieved 2026-12-18
He describes what the safeguard did, fairly and in its own terms, before naming the one thing it did not measure. The gap is stated as a fact about the test suite, backed by the logs he went and looked at. That checking is where the engineer is visible.

## Dan Luu, "Normalization of deviance"

Source: https://danluu.com/wat/

> "When I asked multiple co-workers and former co-workers from three different companies what they thought this did, they all guessed that it re-runs the test multiple times and reports a failure if any of the runs fail. Close, but not quite. It's technically possible to use @flaky for that, but in practice it's used to re-run the test multiple times and reports a pass if any of the runs pass."

Checked: https://danluu.com/wat/ (raw HTML, tags stripped), retrieved 2026-12-18
He sets out what people assumed a tool did, then what it does, in nearly identical sentences so the one inverted word carries the difference. "Close, but not quite" is the only commentary. The person is visible in the asking: he went to colleagues at three companies before writing it down.

> "If you look at the codebase, you'll see that various services have names ending in z, as do a curiously large number of variables. I'm told that's because, once upon a time, someone wanted to add monitoring. It wouldn't really be secure to have google.com/somename expose monitoring data, so they added a z. google.com/somenamez. For security."

Checked: same raw page, retrieved 2026-12-18
A small concrete artifact, a letter at the end of a name, carries the claim. The short fragments at the end are dry rather than mocking, and "I'm told" marks honestly where his knowledge comes from. His voice is in "curiously", a single word of reaction in otherwise level reporting.

## Julia Evans, "Why is DNS still hard to learn?"

Source: https://jvns.ca/blog/2023/07/28/why-is-dns-still-hard-to-learn/

> "When I finally learned how to troubleshoot DNS problems, my reaction was “what, that was it???? that’s not that hard!”. I felt a little bit cheated! I could explain to you everything that I found confusing about DNS in a few hours."

Checked: https://jvns.ca/blog/2023/07/28/why-is-dns-still-hard-to-learn/ (raw HTML, tags stripped), retrieved 2026-12-18
She treats experienced programmers as people who can follow anything once the hidden part is named, and says outright that the mechanism is small. The person is in the plain admission of her own reaction. The register is more personal than this article should be, but the respect for the reader carries over.

> "When you make a DNS request on your computer, the basic story is:
> your computer makes a request to a server called resolver
> the resolver checks its cache, and makes requests to some other servers called authoritative nameservers
> Here are some things you don’t see:
> the resolver’s cache. What’s in there?"

Checked: same raw page, retrieved 2026-12-18 (list items in the source; line breaks here stand for list items)
She gives the minimum working model in two steps, then lists the parts of the system that are invisible to the person using it, one at a time. Each term is defined by where it sits in the flow. Her voice is in the short question, "What's in there?", asked as a practitioner who has wanted that answer.
