# Voice guide: feature/rng-seeded-paper-data (01)

## How this piece should sound

This is a forensic explainer for readers who have called `np.random.seed(42)` themselves and know what a pseudo-random generator is. Write it in the register of a practitioner going through evidence with a colleague, the way Data Colada goes through a spreadsheet and Melissa O'Neill goes through `seed_seq`. Neither of them explains what a random number generator is. They name the exact object, such as the column, the font, the 624-word state or the 16-bit stand-in, and let the reader follow the reasoning on that object. Here the objects are a seed, a distribution call with its parameters, a rounding step, and a printed table. Use those words, keep using the same ones, and give a code string inline only where somebody could type it.

The reader is treated as somebody who will check. Data Colada answers the objection a careful reader would raise, in a footnote, without condescending ("Thanks for being so attentive"). O'Neill says how she got her histogram, admits she "cheated" with a smaller version, and then reports that she checked the full-size case. Where the article reproduces a seeded draw and estimates the chance of a coincidental match, it can say how in the same plain first person, including any shortcut it took and how that shortcut was checked. The arithmetic for why many matching values identify a generator call belongs on the page as reasoning the reader can rerun, not as a verdict to accept.

Weigh the evidence the way Bik weighs a look-alike layout. One shared feature is "not necessarily a problem", with the benign explanation named, and the case rests on that feature recurring where it should not. A matching table has benign explanations too: a disclosed simulation, synthetic data, a worked example in the methods. The material may support stating plainly what a match establishes and what it leaves open, and the boundary in the commission keeps "fraud" for journal notices only. Data Colada's verdicts are stronger than this piece is allowed. Take their order of reasoning, not their conclusions.

Calibrate as O'Neill does in her all-zeros paragraph. She states the risk and then says how much it matters, in ordinary words. Where the two hit rates for Nature Communications differ, say what each one counts and how much the difference matters, and stop there.

The feature has five minutes and is built around visuals. Data Colada's "It should not look like this:" is how prose hands the reader to a figure: one or two sentences saying what to look for, then the figure. Prose between the pipeline drawing and the counts comparison can be that short. Specific counts carry weight on their own, as Bik's department tallies do, so they need no adjectives on them.

## Uri Simonsohn, Joe Simmons and Leif Nelson, "[98] Evidence of Fraud in an Influential Field Experiment About Dishonesty"

Source: https://datacolada.org/98

This piece is about data generated with a random number function, which is close to this article's subject. The passages below were chosen for how they handle evidence and the reader. Do not take its findings or its fraud verdict into this article.

> "It is therefore hard to know what the distribution of miles driven should look like in those data. It is not hard, however, to know what it should not look like. It should not look like this:"

Checked: https://datacolada.org/98 (raw HTML via curl), retrieved 2026-12-14
The authors admit what they cannot know and then turn that into what they can rule out, in three short sentences that end on a figure. The repetition of "look like" is deliberate and keeps the contrast exact. The dry "It should not look like this" is a particular group of authors who have looked at many datasets.

> "Obviously, if this were the only pair of driving twins in a dataset of more than 13,000 observations, it would not be worth commenting on. But it is not the only pair. There are 22 four-car Calibri customers in the dataset [11]. All of them have a Cambria driving twin: a Cambria-fonted customer whose mileage for all four cars is greater than theirs by less than 1,000 miles."

Checked: https://datacolada.org/98 (raw HTML via curl), retrieved 2026-12-14
They grant the objection that one coincidence means nothing before they give the count that answers it. "Driving twins" is their own coined label, defined right after the colon and then used consistently. The jokey name sits next to exact figures (13,000, 22, 1,000), so it does not cost any precision.

> "You might be wondering, “Wait, how come you are now saying there are only 44 four-car customers in the dataset when just before this you showed that there are 327 observations for Car #4?” Thanks for being so attentive. It turns out that many customers have reported mileage for Car #4 without having four cars."

Checked: https://datacolada.org/98 (raw HTML via curl), footnote 11, retrieved 2026-12-14
This footnote anticipates the precise inconsistency an attentive reader would notice and settles it with a fact about the data. The authors credit the reader instead of apologising for themselves. The question is worded the way a colleague would ask it.

## M.E. O'Neill, "C++ Seeding Surprises"

Source: https://www.pcg-random.org/posts/cpp-seeding-surprises.html

> "It might seem odd to use just one 32-bit value to perform our initialization (the Mersenne Twister uses 624 32-bit integers to represent its internal state, plus a few more for housekeeping). If doing so seems wrong to you, you have good instincts! But as wrong as it is, it's nevertheless widely seen."

Checked: https://www.pcg-random.org/posts/cpp-seeding-surprises.html (raw HTML via curl), retrieved 2026-12-14
The technical fact that makes the practice look wrong goes in a parenthesis, with exact numbers. She then confirms the reader's suspicion and says plainly that the practice is common anyway. The exclamation mark and "good instincts" show a teacher who enjoys the subject and doesn't talk down.

> "You might wonder how I got the histogram above. After all, did I really generate all 2⁶⁴ (18 quintillion!) possible inputs and see what it outputs? No. Did I do crazy mathematics to figure it out? No. In fact, I cheated."

Checked: https://www.pcg-random.org/posts/cpp-seeding-surprises.html (raw HTML via curl; the source sets the exponent as 2<sup>64</sup>), retrieved 2026-12-14
She raises the methodological doubt herself and answers it in short sentences. She names the two obvious explanations, rules each out with "No.", and admits the shortcut. The informality ("crazy mathematics", "I cheated") is a person on the page, and every sentence still carries method.

> "“Ha!” you cry. “Maybe that's not a valid approach!”
>
> But I went on to check my work. With good evidence to suspect that the real 32-bit seed_seq isn't a bijection, I looked for collisions. And I found them."

Checked: https://www.pcg-random.org/posts/cpp-seeding-surprises.html (raw HTML via curl), retrieved 2026-12-14
She acts out the reader's objection and then reports the check that answers it, using the exact term ("bijection") the argument depends on. The last sentence is three words long and states a result.

> "So putting good random data though seed_seq may actually be increasing the chance of a pathological state rather than decreasing it.
>
> That said, even if we double the odds, it's still really unlikely and you probably shouldn't worry about it."

Checked: https://www.pcg-random.org/posts/cpp-seeding-surprises.html (raw HTML via curl; "though" is as printed), retrieved 2026-12-14
She reports a finding that sounds alarming and in the next sentence says how much it matters in practice. The calibration is in ordinary words ("really unlikely", "probably shouldn't worry"), and it comes from the same writer who showed the problem, so it reads as judgment and not as hedging.

## Elisabeth Bik, "The Tadpole Paper Mill"

Source: https://scienceintegritydigest.com/2020/02/21/the-tadpole-paper-mill/

> "But now, our small group of image forensics detectives has come across a large set of papers – over 400 as of today – from different authors and affiliations that all appear to have been generated by the same source. Based on the resemblance of the Western blot bands to tadpoles (the larval stage of an amphibian, such as a frog or a toad), we will call this the Tadpole Paper Mill."

Checked: https://scienceintegritydigest.com/2020/02/21/the-tadpole-paper-mill/ (raw HTML via curl), retrieved 2026-12-14
She dates her count ("as of today") and attributes the common source with "appear to have been", which is as far as the evidence went. She names the set after a visible feature of the data and defines "tadpoles" in a parenthesis for readers outside biology. The self-description "image forensics detectives" is a little playful without overstating anything.

> "The bar graphs in most of these papers also look very similar. They usually are in solid shades of grey, with the black bar on the left, and with double edged error bars. As with the titles, such layout similarities in figures are not necessarily a problem, and this might be e.g. the standard format for a popular graphing program. However, when the same layout is found in 100s of papers from different institutes, it is a red flag."

Checked: https://scienceintegritydigest.com/2020/02/21/the-tadpole-paper-mill/ (raw HTML via curl), retrieved 2026-12-14
She describes the feature concretely enough to recognise, gives the innocent explanation in specific terms, and then says what changes her assessment: the same feature across many independent groups. She separates what one instance shows from what the pattern shows.

> "Although more than 100 papers were authored by doctors from Jining No. 1 People’s Hospital in the Shandong province, there is little overlap between the authors. The papers were affiliated with a range of different departments, from Pediatrics (15 papers), Cardiology (6), Endocrinology (6), Nephrology (6), and Vascular Surgery (5)."

Checked: https://scienceintegritydigest.com/2020/02/21/the-tadpole-paper-mill/ (raw HTML via curl), retrieved 2026-12-14
She makes her point with exact per-department counts and no adjectives. The detail that would matter to an investigator, little author overlap within one hospital, comes first, and the tally supports it.
