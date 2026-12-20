# Voice guide: feature/litellm-parser-differential (01)

## How this piece should sound

This is a security feature for engineers who run model gateways and already know HTTP and auth middleware. It should sound like a colleague who opened the advisories, the fixing commits and the code, and is reporting what those documents say and what they do not. The three exemplars below are not security-advisory writing. They are writers who tell a technical reader how something works while keeping track of what they know and how they know it.

Name things exactly. Kettle writes "Transfer-Encoding" and "front-end" and "back-end" where a looser writer would say "a header" and "the servers", and Luu writes "20 hours and 40 minutes" and "a particular BIOS version" where a looser writer would say "periodically". In this piece the subject's own words are the advisory IDs, the field and header names, version numbers, and the names of the two code paths. Use one word for each of them and keep it. Where the material is an account of what happened to a request, tell it in the order it happened, as Luu does with the ticket history, so a reader can follow the mechanism without a glossary.

Let the limits of the evidence show in the sentence that has them. Luu says a fix "was never widely rolled out for reasons that are unclear" and moves on. Evans says "I really do not know the answer to this at all" and then lists what she did read. Neither makes a display of caution. A sentence of this kind can say that an advisory states a step, or that the step is ours to infer from two documents, and then go on. If the advisories state the whole chain, say so plainly and give no hedge.

Treat the reader as someone who will check. Kettle explains why the obvious test fails before he gives the better one, and he gives the reason in terms of what goes wrong on a live site. That is the register for explaining a parser differential here: one request, two readings of its body, taught only as far as the argument needs, with the consequence stated in the system's terms. Dry is fine. A short wry sentence is available where the material is itself odd, as in Evans comparing a terminal's reported name to a browser's user-agent string. A joke at the reader's expense is not.

This is a five-minute feature built around visuals, so the prose around a diagram or table can be short and can state what to look at in it. The guide gives no persona. Evans writes in first person as a learner and Kettle as a researcher with tooling to sell. Neither stance carries over. The paper's voice reports what the documents support.

## Julia Evans, "Standards for ANSI escape codes"

Source: https://jvns.ca/blog/2025/03/07/escape-code-standards/

> "For a long time I was vaguely aware of ANSI escape codes (“that’s how you make text red in the terminal and stuff”) but I had no real understanding of where they were supposed to be defined or whether or not there were standards for them. I just had a kind of vague “there be dragons” feeling around them."

Checked: https://jvns.ca/blog/2025/03/07/escape-code-standards/ (raw HTML via curl, text extracted), retrieved 2026-12-20
She says exactly what she knew and what she did not, in ordinary words, with the common phrase for it in quotation marks. The person is visible in the admission. In this article the same plainness fits stating what the reader likely assumes about a gateway's key handling before saying what the documents show.

> "It also seems like it’s had some of the same results – the way iTerm2 reports itself as being “xterm-256color” feels similar to how Safari’s user agent is “Mozilla/5.0 (Macintosh; Intel Mac OS X 14_7_4) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.3 Safari/605.1.15”. In both cases the terminal emulator / browser ends up changing its user agent to get around user agent detection that isn’t working well."

Checked: https://jvns.ca/blog/2025/03/07/escape-code-standards/ (raw HTML via curl, text extracted), retrieved 2026-12-20
She sets two literal strings side by side and says in one sentence what they have in common. The comparison does the work and the exact strings are quoted in full. The mild humor comes from the strings themselves.

> "Obviously standardizing ANSI escape codes is not easy (ECMA-48 was first published almost 50 years ago and we’re still not there!). I don’t even know what all of the challenges are."

Checked: https://jvns.ca/blog/2025/03/07/escape-code-standards/ (raw HTML via curl, text extracted), retrieved 2026-12-20
A claim, a dated fact that supports it, and then a plain statement of what she has not worked out. The uncertainty is specific and brief, and it is placed where the reader would otherwise have assumed she knew.

## Dan Luu and Yao Yue, "A decade of major cache incidents at Twitter"

Source: https://danluu.com/cache-incidents/

> "Between Nov 8th and early December, tens of these tickets were filed by support agents. Twitter didn't have the instrumentation to tell where things were going wrong, so the first two weeks of investigation was mostly getting metrics into the rails app to understand where the issue was coming from. Each change needed to be coordinated with the deploy team, which would take at least two hours."

Checked: https://danluu.com/cache-incidents/ (raw HTML via curl, text extracted), retrieved 2026-12-20
Dates, counts and durations carry the account, and each sentence adds one fact about why the investigation took as long as it did. The writers do not comment on how hard it was. They give the two-hour deploy coordination and let the reader do the arithmetic.

> "At this point, it's late December. Looking at other clusters, it was observed that some other clusters also had packet loss. Looking more closely, the packet loss was happening every 20 hours and 40 minutes on some specific machines. All machines that had this issue were a particular hardware SKU with a particular BIOS version (the latest version; machines from that SKU with earlier BIOS versions were fine)."

Checked: https://danluu.com/cache-incidents/ (raw HTML via curl, text extracted), retrieved 2026-12-20
A diagnosis told as a sequence of narrowing observations, with the control group (earlier BIOS versions) stated inside the parenthesis. A reader can see how the conclusion was reached and could object to a step. The sentences are short and flat, and the specific interval does the persuading.

> "However, this wasn't a complete fix since the host ejection behavior was still unchanged and any random issue that caused one or more clients but not all clients to eject a cache shard would still result in inconsistency. Fixing that required changing cache architectures, which couldn't be quickly done (that took about two years)."

Checked: https://danluu.com/cache-incidents/ (raw HTML via curl, text extracted), retrieved 2026-12-20
It states what a fix did not cover and then what the remaining fix cost, with the figure in a parenthesis at the end. The writer reports the gap between a mitigation and a repair without raising the tone.

## James Kettle, "HTTP Desync Attacks: Request Smuggling Reborn"

Source: https://portswigger.net/research/http-desync-attacks-request-smuggling-reborn

Kettle's piece is about a related class of bug. The passages below are chosen for how he explains and tests, not for what he found. Take nothing from them about request smuggling itself.

> "HTTP Request Smuggling was first documented back in 2005 by Watchfire, but a fearsome reputation for difficulty and collateral damage left it mostly ignored for years while the web's susceptibility grew."

Checked: https://portswigger.net/research/http-desync-attacks-request-smuggling-reborn (raw HTML via curl, text extracted), retrieved 2026-12-20
One sentence gives the date, the originator, and the reason the subject was neglected. The reasoning is in the sentence. The abstract around it is more flamboyant than this paper should be, and this is the plain sentence in it.

> "The theory behind request smuggling is straightforward, but the number of uncontrolled variables and our total lack of visibility into what's happening behind the front-end can cause complications."

Checked: https://portswigger.net/research/http-desync-attacks-request-smuggling-reborn (raw HTML via curl, text extracted), retrieved 2026-12-20
He names what makes the problem hard in the problem's own terms, front-end and visibility, and says "our" lack of visibility, so the limit belongs to the person testing and is stated as a fact about the setup.

> "The obvious approach to detecting request smuggling vulnerabilities is to issue an ambiguous request followed by a normal 'victim' request, then observe whether the latter gets an unexpected response. However, this is extremely prone to interference; if another user's request hits the poisoned socket before our victim request, they'll get the corrupted response and we won't spot the vulnerability."

Checked: https://portswigger.net/research/http-desync-attacks-request-smuggling-reborn (raw HTML via curl, text extracted), retrieved 2026-12-20
He gives the obvious method, then the specific way it fails, with a concrete sequence of who sends what. A reader who would have proposed the obvious method learns why it does not hold without being told they were wrong.
