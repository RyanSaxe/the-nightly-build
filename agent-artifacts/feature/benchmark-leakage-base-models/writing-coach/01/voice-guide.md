# Voice guide: feature/benchmark-leakage-base-models (writing coach 01)

## How this piece should sound

This is an engineer explaining a measurement to other engineers who run evals themselves. The register is the one in the Hugging Face leaderboard post and in Evan Miller's A/B-testing note: plain, technical, unhurried, with the exact names of the things being compared (the benchmark, the base model, the scoring rule, the probe) and no translation of practitioner vocabulary into lay terms. The reader already knows what a log-likelihood, a few-shot prompt and a held-out split are. Spend the words on what they do not know: how the continuation probe works and what a match on it can and cannot tell them.

The mechanism comes before the verdict where the material allows. Fourrier and colleagues show one MMLU prompt three ways and walk through how each implementation scores the "Zygote" case before they show the table; Miller lays out his four scenarios before he gives any number. The equivalent move here is to let the reader see one benchmark item, the prefix handed to the base model, and the continuation it returns, so that by the time a percentage appears they know what was counted. Each figure in the piece can carry that load, with the prose saying how to read it.

Numbers arrive the way Miller delivers 26.1%: set against the figure an engineer would have assumed, then a sentence on why the gap matters for a decision they make. The leaderboard post's "trained yourself a perfect reproduction of the LLaMA 65B model" passage does the same for score comparability by putting the reader in the position of someone holding two numbers that share a label. Where the leak-corrected score differs from the reported one, the material may call for that kind of concrete situation; where the difference is small, say so plainly.

Attribution is careful in the specific ways the exemplars show. The Hugging Face authors name the people they consulted and then take the errors on themselves. Anthropic's post names HELM and says exactly which prompting choice produced a misleading result, and gives the reason HELM made that choice. Here, every statement about a named base model or vendor belongs to the document that measured it, with the method stated in the same sentence or the next, and a measured reproduction rate is reported as what the probe saw, not as a statement about anyone's training decisions. Where a benchmark's items are widely reproduced on the web, or where the authors themselves flag an artefact, as with WinoGrande, that qualification sits beside the number it qualifies.

The Anthropic BBQ passage is the model for any place where the measurement could fool its own users: a concrete check someone ran, what it showed, and the consequence for the score, told in a few short sentences. If the researcher finds a false-positive check or a control for the continuation probe, that is the register to tell it in. This is a five-minute feature, so keep each of these moves short; one worked instance per section is room enough.

## Clémentine Fourrier, Nathan Habib, Julien Launay and Thomas Wolf, "What's going on with the Open LLM Leaderboard?"

Source: https://huggingface.co/blog/open-llm-leaderboard-mmlu

> "In our quest, we discussed with both the great @javier-m who collaborated on the evaluations of LLaMA and the amazing @slippylolo from the Falcon team. This being said, all the errors in the below should be attributed to us rather than them of course!"

Checked: https://huggingface.co/blog/open-llm-leaderboard-mmlu, retrieved 2026-12-13
The post is about a gap between a named team's published number and the leaderboard's own, and here, before any analysis, the authors say whom they asked on both sides and take responsibility for the errors. The tone is friendly and a little informal, and you can hear a team that would rather be corrected than win the argument.

> "In this case, the model got a +1 score for ranking the correct answer highest among the 4 options. But if we take a look at the full vocabulary it would have rather generated a word outside of our four options: the word “Zygote”"

Checked: https://huggingface.co/blog/open-llm-leaderboard-mmlu, retrieved 2026-12-13
One invented token makes the difference between two scoring rules visible: the model gets credit under one rule for an answer it would never have produced. The authors pick a deliberately odd word, and say elsewhere that it is an illustration, which keeps the example honest.

> "Let's say you've trained yourself a perfect reproduction of the LLaMA 65B model and evaluated it with the harness (score 0.488, see above). You're now comparing it to the published number (evaluated on the original MMLU implementation so with a score 0.637). ... But nothing could be further from the truth, these are just numbers which are not at all comparable even if they're both labelled as "MMLU score" (and evaluated on the very same MMLU dataset)."

Checked: https://huggingface.co/blog/open-llm-leaderboard-mmlu, retrieved 2026-12-13
The table's two numbers are turned into a situation an engineer could actually be in, and the conclusion is stated flatly. The quotation marks around "MMLU score" carry the point that a shared label does not mean a shared measurement.

## Anthropic Societal Impacts team, "Challenges in evaluating AI systems"

Source: https://www.anthropic.com/research/evaluating-ai-systems

> "After implementing BBQ, our results showed that some of our models were achieving a bias score of 0, which made us feel optimistic that we had made progress on reducing biased model outputs. When we shared our results internally, one of the main BBQ developers (who works at Anthropic) asked if we had checked a simple control to verify whether our models were answering questions at all. We found that they weren't—our results were technically unbiased, but they were also completely useless."

Checked: https://www.anthropic.com/research/evaluating-ai-systems, retrieved 2026-12-13
A score that looked good, the control that was missing, and what the control showed, in three sentences. The writers admit they were briefly pleased with the wrong result, and that admission makes the warning credible.

> "Simple formatting changes to the evaluation, such as changing the options from (A) to (1) or changing the parentheses from (A) to [A], or adding an extra space between the option and the answer can lead to a ~5% change in accuracy on the evaluation."

Checked: https://www.anthropic.com/research/evaluating-ai-systems, retrieved 2026-12-13
The claim is made checkable by listing the literal changes, down to the bracket shape and an extra space. The approximate figure keeps the "~" the source has, with no extra precision.

> "Because HELM needs to maintain consistency with how it prompts other models, it does not use the Human/Assistant format when evaluating our models. This means that HELM gives a misleading impression of Claude’s performance."

Checked: https://www.anthropic.com/research/evaluating-ai-systems, retrieved 2026-12-13
A named third party is criticised, and the sentence before the criticism states HELM's reason for its choice in terms HELM would accept. The writers are an interested party, the vendor of the model under discussion, and the passage makes that visible by saying "our models".

## Evan Miller, "How Not To Run an A/B Test"

Source: https://www.evanmiller.org/how-not-to-run-an-ab-test.html

> "When an A/B testing dashboard says there is a “95% chance of beating original” or “90% probability of statistical significance,” it’s asking the following question: Assuming there is no underlying difference between A and B, how often will we see a difference like we do in the data just by chance?"

Checked: https://www.evanmiller.org/how-not-to-run-an-ab-test.html, retrieved 2026-12-13
He starts from the exact words on the reader's own dashboard and rewrites them as the question the number actually answers. Defining the measurement in terms of what it is computed from is the whole technique, and he does it in one sentence.

> "Now suppose your new logo actually does nothing. What percent of the time will your experiment wrongly find a significant result? No more than five percent, right? Maybe six percent, in light of the preceding analysis? Try 26.1% – more than five times what you probably thought the significance level was."

Checked: https://www.evanmiller.org/how-not-to-run-an-ab-test.html, retrieved 2026-12-13
The reader's likely guesses are spoken aloud before the real figure, so the size of the error is felt against them. The questions are answered at once by the number, which is why they work, and the dry "Try 26.1%" is where Miller's own voice shows.

> "Repeated significance testing always increases the rate of false positives, that is, you’ll think many insignificant results are significant (but not the other way around). The problem will be present if you ever find yourself “peeking” at the data and stopping an experiment that seems to be giving a significant result."

Checked: https://www.evanmiller.org/how-not-to-run-an-ab-test.html, retrieved 2026-12-13
He states the direction of the bias, not only its existence, and the parenthesis rules out the opposite reading. Then he names the concrete behaviour that triggers it, in the reader's own word, "peeking".
