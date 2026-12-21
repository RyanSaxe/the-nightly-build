# Voice guide: feature/a220-dual-engine-shutdown (01)

## How this piece should sound

This is an engineer explaining to other engineers how a failure got past its defenses. The register is that of a good post-mortem: first person plural or a plain third person, no ceremony, no drama about the aircraft. The reader runs replicated production systems. Treat them as someone who already knows what a watchdog, a latch and a common-mode fault are, and who is waiting to see the mechanism drawn and the assumption it broke named. The Pathfinder passage shows that tone: it gives the three priorities and the one interrupt that mattered in the order a reader needs to build the picture, with the parenthetical priority labels doing the work a diagram would.

Use the subject's own vocabulary where a practitioner would: FADEC, weight-on-wheels, spool-down, latch, thrust-control malfunction, and whatever the board's report calls its own findings. Define each once, where it first matters, in the same plain way the Pathfinder writer defines the mutex and priority inheritance, and then keep using the same word. The exact terms are part of why these writers sound like people who were in the room.

Where the report shows that several conditions had to line up, say so as the Cloudflare writer does: list the conditions as conditions, and let the sentence about "a single root cause" be as modest as the evidence. Cook is the model for stating a general point at the level the evidence supports, in short declarative sentences, and then stopping. Take the general claim only as far as the report's own findings reach. The Cloudflare and Cook passages both separate what happened from what it shows, and both say flatly where the defenses worked as designed.

Where the report records something that ran correctly, such as a process that was followed or a certification step that passed, the Cloudflare passage on "done correctly" shows how to say it without softening the finding. Where nobody knows something, a plain sentence saying so reads better than a hedge. Humor is not needed. A person is visible in these writers through what they choose to be exact about and through the occasional first-person statement of what they did or learned, and the same restraint suits an unsigned feature. Keep the prose short, because the drawings carry the mechanism and the sentences under them say how to read each one and what follows.

Do not copy any writer's persona. The Cloudflare writer's apology and first-person history, and Cook's list-of-axioms format, belong to those pieces.

The exemplars are about a regex outage, a Mars spacecraft reset, and complex systems in general. Nothing in them is about this incident, and nothing here should be read as a finding.

## John Graham-Cumming, "Details of the Cloudflare outage on July 2, 2019"

Source: https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/

> "Although the regular expression itself is of interest to many people (and is discussed more below), the real story of how the Cloudflare service went down for 27 minutes is much more complex than “a regular expression went bad”."

Checked: https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/ (raw HTML via curl), retrieved 2026-12-21
The writer names the tempting one-line explanation, quotes it, and says why it is incomplete. The duration is given as a figure, and the pointer to the appendix tells a reader who wants the detail where it is.

> "As noted, we deploy dozens of new rules to the WAF every week, and we have numerous systems in place to prevent any negative impact of that deployment. So when things do go wrong, it’s generally the unlikely convergence of multiple causes. Getting to a single root cause, while satisfying, may obscure the reality."

Checked: https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/ (raw HTML via curl), retrieved 2026-12-21
The defenses are stated before the failure, as fact and with a rate. The claim about causes is made once, in plain words, with the admission that the single-cause story is the more satisfying one.

> "What it didn’t do was test for runaway CPU utilization by the WAF and examining the log files from previous WAF builds shows that no increase in test suite run time was observed with the rule that would ultimately cause CPU exhaustion on our edge."

Checked: https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/ (raw HTML via curl), retrieved 2026-12-21
This is a gap in a defense, described by what the test suite did and did not measure, with the evidence (the old build logs) in the same sentence. The sentence carries a long run of technical terms and stays readable because each clause adds one fact.

## Mike Jones (relaying David Wilner's keynote), "What really happened on Mars Rover Pathfinder"

Source: https://www.cs.cornell.edu/courses/cs614/1999sp/papers/pathfinder.html

> "Most of the time this combination worked fine. However, very infrequently it was possible for an interrupt to occur that caused the (medium priority) communications task to be scheduled during the short interval while the (high priority) information bus thread was blocked waiting for the (low priority) meteorological data thread."

Checked: https://www.cs.cornell.edu/courses/cs614/1999sp/papers/pathfinder.html (raw HTML via curl), retrieved 2026-12-21
It states the normal case first and then the rare interleaving, with the roles labelled inline so no diagram is needed to follow it. The sentence is long but each clause is one step in the sequence.

> "The mutex in question had been initialized with the parameter off; had it been on, the low-priority meteorological thread would have inherited the priority of the high-priority data bus thread blocked on it while it held the mutex, causing it be scheduled with higher priority than the medium-priority communications task, thus preventing the priority inversion."

Checked: https://www.cs.cornell.edu/courses/cs614/1999sp/papers/pathfinder.html (raw HTML via curl), retrieved 2026-12-21
The latent condition is a single parameter value, and the sentence says what it was, what it would have been, and what difference that makes. It is a counterfactual stated as a mechanism and not as blame.

> "First and foremost, diagnosing this problem as a black box would have been impossible. Only detailed traces of actual system behavior enabled the faulty execution sequence to be captured and identified."

Checked: https://www.cs.cornell.edu/courses/cs614/1999sp/papers/pathfinder.html (raw HTML via curl), retrieved 2026-12-21
The lessons section is two flat sentences that say what the investigation depended on. The author is visible as someone who reports another person's talk and says he wanted to share it.

## Richard I. Cook, "How Complex Systems Fail"

Source: https://how.complexsystems.fail/

> "Overt catastrophic failure occurs when small, apparently innocuous failures join to create opportunity for a systemic accident. Each of these small failures is necessary to cause catastrophe but only the combination is sufficient to permit failure."

Checked: https://how.complexsystems.fail/ (raw HTML via curl), retrieved 2026-12-21
Two sentences give a general claim and its necessary-versus-sufficient structure. The vocabulary is exact, and nothing is added after the second sentence.

> "The complexity of these systems makes it impossible for them to run without multiple flaws being present. Because these are individually insufficient to cause failure they are regarded as minor factors during operations."

Checked: https://how.complexsystems.fail/ (raw HTML via curl), retrieved 2026-12-21
This is the latent-fault idea stated as a consequence of how the flaw is judged in operation. The reasoning runs from "individually insufficient" to "regarded as minor", so the reader can see why the flaw survived.

> "After accidents, the overt failure often appears to have been inevitable and the practitioner’s actions as blunders or deliberate willful disregard of certain impending failure. But all practitioner actions are actually gambles, that is, acts that take place in the face of uncertain outcomes."

Checked: https://how.complexsystems.fail/ (raw HTML via curl), retrieved 2026-12-21
A hindsight bias is described by what it makes people see, and then corrected with a definition of the word "gamble". The writer is visible as someone with a settled view who states it without raising the voice.
