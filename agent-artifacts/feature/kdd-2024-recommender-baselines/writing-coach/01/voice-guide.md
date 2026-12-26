# Voice guide: feature/kdd-2024-recommender-baselines (01)

## How this piece should sound

This is a five-minute explainer for ML practitioners who run offline evaluations themselves and know what nDCG@10, a held-out split and a hyperparameter search are. Write to them as colleagues. Use the field's own words (baseline, tuned, rerun, significance test, dataset split) without softening them, and define only what is specific to this audit, such as what the authors count as "reproduced". Narayanan and Kapoor open by stating what OpenAI claimed in OpenAI's terms before saying anything about it; the seven KDD papers are owed the same treatment, each method's claim stated as its authors made it before the audit's result for it.

The register is plain and unhurried, with judgment stated where the evidence supports it and withheld where it does not. Lakens shows the pattern for checking a claim against a source: he quotes what was said, then what the paper reports, and lets the gap show; where the original authors behaved well he says so in a sentence ("All numbers were reproducible", "To their credit"). Where a method survived, where an original team shared code, or where a method could only be run on part of its data for a stated reason, the material may call for exactly that kind of sentence. Where the audit itself is limited, an unrefereed preprint covering one venue, say it in the same flat voice used for the papers it audits.

The visuals carry this piece, so the prose around them should do what Recht does with his bound: say what a number means for the practitioner's decision (how many test samples, how much tuning) rather than restate it. When a chart shows a method-by-stage progression, the sentence next to it can name what the reader should look at and stop. Recht also states plainly what he does not know; if the paper leaves a question open, such as why a baseline wins on one dataset and not another, saying so is better than supplying a reason.

Keep the piece short-sentenced and concrete, one idea per word: if "tuned baseline" means a specific procedure, use that phrase every time and do not rotate to "strong baseline" or "well-configured method". Humor, if any, should be as dry and brief as Recht's footnotes, and the brief's length leaves little room for it.

## Ben Recht, "The Adaptivity Paradox"

Source: https://www.argmin.net/p/the-adaptivity-paradox

> "It’s easy to cook up theory to convince yourself that all machine learning practice is overfitting. Statistical dogma states that every time you look at a holdout set, you leak information, defiling its purity. Let’s unwrap how this could be a problem."

Checked: https://www.argmin.net/p/the-adaptivity-paradox, retrieved 2026-12-26
He states the received view in its strongest, slightly mocking form, then commits to examining it rather than dismissing it. The "convince yourself" and "defiling its purity" are a working researcher's impatience with dogma, and the third sentence turns that impatience into a method.

> "This analysis, which is again woefully loose, says that if you want to test a lot of functions, it’s OK because your test sample only needs to grow logarithmically with the number of possible functions. The logarithm of 10,000 is about 9, and the logarithm of a trillion is about 27. For a factor of 3, you get a huge number of extra queries."

Checked: https://www.argmin.net/p/the-adaptivity-paradox, retrieved 2026-12-26
A bound is translated into two numbers a practitioner can hold, and then into what it means for how many models you may test. He flags the bound's weakness ("woefully loose") inside the same sentence that uses it, so the reader gets the result and its quality together.

> "When we looked at Kaggle competitions , the public test leaderboard errors were perfect predictors of the private test errors. So why? This is a great theory question!"

Checked: https://www.argmin.net/p/the-adaptivity-paradox, retrieved 2026-12-26
An empirical result that contradicts the theory is reported without hedging, and the open question is left open. The exclamation is the author enjoying a puzzle he cannot solve, and it makes not knowing sound like part of the work.

## Arvind Narayanan and Sayash Kapoor, "GPT-4 and professional benchmarks: the wrong answer to the wrong question"

Source: https://www.normaltech.ai/p/gpt-4-and-professional-benchmarks

> "OpenAI didn’t release much information about GPT-4 — not even the size of the model — but heavily emphasized its performance on professional licensing exams and other standardized tests. For instance, GPT-4 reportedly scored in the 90th percentile on the bar exam. So there’s been much speculation about what this means for professionals such as lawyers. We don’t know the answer, but we hope to inject some reality into the conversation."

Checked: https://www.normaltech.ai/p/gpt-4-and-professional-benchmarks, retrieved 2026-12-26
The claim under examination is stated first, with its headline number, before any critique. The last sentence admits what the authors cannot answer and sets a modest goal, which makes the criticism that follows easier to trust.

> "Benchmarks are already wildly overused in AI for comparing different models. They have been heavily criticized for collapsing a multidimensional evaluation into a single number. When used as a way to compare humans and bots, what results is misinformation."

Checked: https://www.normaltech.ai/p/gpt-4-and-professional-benchmarks, retrieved 2026-12-26
Three sentences move from a general complaint about evaluation practice to a specific, strong verdict. "Misinformation" is a hard word, and they use it once, at the end, after the ground has been laid.

> "But any programmer will tell you that especially in enterprise applications, a large percentage of code consists of templates and other mundane logic that we usually copy-paste. If this is the part that Copilot is automating, the productivity improvement would be negligible. To be clear, we’re not saying that Copilot is useless, just that metrics are meaningless without a qualitative understanding of how professionals use AI."

Checked: https://www.normaltech.ai/p/gpt-4-and-professional-benchmarks, retrieved 2026-12-26
They test a striking metric against how the work is actually done, then mark the limit of their own claim. The "to be clear" sentence is fairness to the product's makers stated outright, so the critique of the number is not read as a critique of the tool.

## Daniël Lakens, "Evaluating Dr. Cuddy’s Claim that the Debunking of Power Posing is a Myth"

Source: https://daniellakens.blogspot.com/2026/05/evaluating-dr-cuddys-claim-that.html

> "From the description in Cuddy’s blog, you might assume the “significant effects on arousal and valence, with suggestive differences in frontal brain activity between expansive and contractive postures” would support the hypothesis. But this is not the case. The significant effects were actually in the opposite direction of the hypothesis . This is not mentioned in the abstract of the Wainio-Theberge et al. article , and one would need to read the paper to get this information:"

Checked: https://daniellakens.blogspot.com/2026/05/evaluating-dr-cuddys-claim-that.html, retrieved 2026-12-26
He sets the claim beside the source in the claimant's exact words, then states the discrepancy in five words. He also says where the information sits (not in the abstract), which is a statistician telling readers how the error was easy to make.

> "First, I want to thank the authors for sharing their data, after I tried to access it by clicking the google drive link in the article. All numbers were reproducible."

Checked: https://daniellakens.blogspot.com/2026/05/evaluating-dr-cuddys-claim-that.html, retrieved 2026-12-26
A reproducibility check is reported as a plain fact, with credit to the people who made it possible. It costs two sentences and establishes that he checks things himself and reports what passed as readily as what failed.

> "The significant effect is a within-group association between two measures, which can't be attributed to the power posing manipulation. To their credit, the authors themselves never claim power posing affected risk-taking."

Checked: https://daniellakens.blogspot.com/2026/05/evaluating-dr-cuddys-claim-that.html, retrieved 2026-12-26
He names exactly what kind of result it is, in the statistician's vocabulary, and then separates what the original authors claimed from what was claimed on their behalf. The distinction between the study and its later citation is drawn in one sentence, without heat.
