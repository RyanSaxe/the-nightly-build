# Voice guide: feature/anthropic-lattice-algorithms (01)

## How this piece should sound

The register is a cryptographer explaining a result to colleagues who did not have time to read it. The reader has the degrees and has built production systems, so nothing is explained twice and nothing is dressed up. Matthew Green opens his RC4 post by saying what people are getting wrong about a document and offering to help, in three plain sentences. This piece can open the same way on what the papers claim, in the papers' terms, before any weighing. Where Anthropic's or the Cryptography Incident Review Group's own sentences are in play, let them speak in their own words first, as Green does when he names the authors of the result before saying what he thinks of it.

Assumptions come before the number. Filippo Valsorda fixes a gate time and an attack duration, says they are conservative, and only then computes. He also says which terms in his formula can still move and which cannot, and by how many bits. A comparison of a stated exponent or cost against FIPS 203 and FIPS 204 parameters can be built the same way: what was assumed, what is a constant, what could still improve, and what nobody has measured. Say plainly what is not known, as Green does with "It’s not clear what impact these specific optimizations will have."

Show the case before the rule. Scott Aaronson writes out the powers of 2 mod 15 and mod 21 and lets the reader see the period before he states anything about periods. In a piece built around visuals, the prose can do what his does: point at the instance, say what to look at, then give the general statement and the technical term. Where a figure already shows the mechanism, the prose stays short and says how to read it and what follows. An analogy is worth its place where the mechanism cannot be drawn, and Aaronson shows the pattern: tell the analogy to the end, then say "that is the quantum Fourier transform" and give the exact definition, so the analogy does not replace the term.

The person on the page is a writer with a view who commits to it where the evidence allows. Valsorda says "AES-128 is safe against quantum computers" in the second paragraph and then spends the article on why. Green says a thing is a disaster and then says how far from practical it is. Short fragments are fine when they carry information ("Today."). Keep jokes anchored in the subject's own nouns, and keep them off the people holding the other view.

From the brief rather than the exemplars: five minutes means 600 to 1,200 words, so a section is a visual, a few sentences on reading it, and the consequence. Use the subject's vocabulary (modulus, dimension, security category, exponent, oracle, formalization) without glossing what this audience knows, and define only what is specific to these papers.

## Matthew Green, "Attack of the week: RC4 is kind of broken in TLS"

Source: https://blog.cryptographyengineering.com/2013/03/12/attack-of-week-rc4-is-kind-of-broken-in/

> Unfortunately, they contain a long presentation aimed at cryptographers, and nobody much seems to understand the real result that’s buried around slide 306 (!). I’d like to help.

Checked: https://blog.cryptographyengineering.com/2013/03/12/attack-of-week-rc4-is-kind-of-broken-in/, retrieved 2026-12-01
He says what readers are missing, where the result actually is, and that he will fetch it. The aside "(!)" and the short offer to help are where he is visible, and neither costs the reader anything.

> At first blush this doesn’t seem like a big deal. Cryptographically, however, it’s a disaster. If I encrypt the same message (plaintext) with many different RC4 keys, then I should get a bunch of totally random looking ciphertexts.

Checked: https://blog.cryptographyengineering.com/2013/03/12/attack-of-week-rc4-is-kind-of-broken-in/, retrieved 2026-12-01
He states the naive reaction, gives his verdict in a short sentence, and then sets up a concrete experiment a practitioner can picture. The technical terms are used as they are (plaintext, keys, ciphertexts) with a parenthetical only where a term might slip.

> It’s true that the current attack requires an enormous number of TLS connections — in the tens to hundreds of millions — which means that it’s not likely to bother you. Today. On the other hand, this is the naive version of the attack, without any special optimizations.

Checked: https://blog.cryptographyengineering.com/2013/03/12/attack-of-week-rc4-is-kind-of-broken-in/, retrieved 2026-12-01
He concedes the strongest point against his alarm, with the figure, in the objector's terms. The one-word sentence and the next sentence limit the concession to what the current attack needs.

## Filippo Valsorda, "Quantum Computers Are Not a Threat to 128-bit Symmetric Keys"

Source: https://words.filippo.io/128-bits/

> There’s a common misconception that quantum computers will “halve” the security of symmetric keys, requiring 256-bit keys for 128 bits of security. That is not an accurate interpretation of the speedup offered by quantum algorithms, it’s not reflected in any compliance mandate, and risks diverting energy and attention from actually necessary post-quantum transition work.

Checked: https://words.filippo.io/128-bits/, retrieved 2026-12-01
He names the claim in the form people repeat it, then says it is wrong and what it costs. The reader learns the position and its stakes in two sentences, and the argument follows.

> Note that unlike Shor’s algorithm instantiations (and quantum error correction) which have been getting drastically better over the years, there aren’t many terms in that formula that can improve. The only two that are open to optimization are the AES-128 Grover oracle depth (232) and width (724), but they contribute only 17 bits to the total cost, and there is probably little space left for improvement.

Checked: https://words.filippo.io/128-bits/, retrieved 2026-12-01
He sorts the terms of his own estimate into those that can move and those that cannot, and gives the bit count for the ones that can. The prior work is attached to figures (the numbers 232 and 724 come from a cited circuit), and the last clause marks a judgment as a judgment.

> Breaking AES-128 with Grover is 430,000,000,000,000,000,000,000 times more expensive than breaking 256-bit elliptic curves with Shor’s.

Checked: https://words.filippo.io/128-bits/, retrieved 2026-12-01
The ratio is written out in full so the reader sees its size, one comparison between two attacks the reader already knows. The sentence has no adjective in it.

## Scott Aaronson, "Shor, I’ll do it"

Source: https://scottaaronson.blog/?p=208

> Now let’s look at the powers of 2 “mod 15”: in other words, the remainder when 15 divides each power of 2.
> 2, 4, 8, 1, 2, 4, 8, 1, 2, 4, …
> As you can see, taking the powers of 2 mod 15 gives us a periodic sequence, whose period (i.e., how far you have to go before it starts repeating) is 4.

Checked: https://scottaaronson.blog/?p=208, retrieved 2026-12-01
He writes out the sequence and lets the reader see the repetition, then gives the term and its definition in a parenthesis. The abstract word arrives after the instance it names.

> Now, here’s my new question: by examining the thumbtacks in my room, is it possible to figure out what sort of schedule I’m keeping?
> I claim that it is possible.  As an example, suppose I was keeping a 26-hour day.  Then what would happen to the thumbtack below the 24-hour clock?  It’s not hard to see that it would undergo periodic motion: sure, it would drift around a bit, but after every 12 days it would return to the middle of the board where it had started.

Checked: https://scottaaronson.blog/?p=208, retrieved 2026-12-01
He builds a physical analogy for a step that cannot be shown with numbers, and walks one case through it with figures. His own sleep schedule is the example, which is where he appears, and he asks the reader's question before answering it.

> And that, basically, is the quantum Fourier transform.  Well, a little more precisely, the QFT is a linear transformation (indeed a unitary transformation) that maps one vector of complex numbers to another vector of complex numbers.

Checked: https://scottaaronson.blog/?p=208, retrieved 2026-12-01
After the analogy he names the real object and gives its exact definition in the vocabulary his readers use. The analogy is not left to stand in for the term.
