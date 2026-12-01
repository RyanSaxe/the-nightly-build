# Evidence record: reinforcement-learning/double-q-learning (researcher 01)

The primaries support the lesson's one idea, with two corrections to how the commission states it. First, van Hasselt 2010 does not prove the single estimator's upward bias in a numbered result in the paper. Section 2.1 says the bias exists, credits the proof to Smith and Winkler 2006, and puts a generalized proof (also called "Lemma 1") in a separate supplementary file. The paper's own Lemma 1 (p. 4) is the double estimator's result: its expectation is at most the maximum expected value, and the inequality is strict whenever the selecting estimator can pick a non-maximal variable. Second, the double estimator does not remove bias. It removes the upward bias only when the second estimator is independent of the first, and it can underestimate. Double DQN does not meet that independence condition. Van Hasselt, Guez and Silver 2016 call the target network "not fully decoupled" (p. 2097) and say that right after each copy "DQN and Double DQN both revert to Q-learning" (p. 2099). So the page can say that Double DQN reduces the bias but cannot say it removes it. No single primary owns E[max] ≥ max E. It follows in one line from max_i µ_i ≥ µ_j. Van Hasselt 2010 credits it to Jensen's inequality and to earlier work in economics and decision making, and Thrun and Schwartz 1993 were the first to state it for Q-learning. Sutton and Barto give Example 6.7's setup in full except one value, the number of actions at B ("many"). The authors' own code for Figure 6.5 uses 10. On tooling, gymnasium 1.4.0 and torch 2.15.0 are still the latest releases, and the previous lesson's uv header installs the CPU wheel and runs. The evidence is thinnest, and works against the commission, on the CartPole half. No primary measures Double DQN on CartPole. A researcher pilot (Contradictions, item 17) ran the previous lesson's dqn.py with and without the one-line Double DQN target on 10 seeds. At the previous lesson's 50,000 steps, the start-state estimate spends most of the run below the policy's measured discounted return and passes it by only a few units at the end. At 100,000 steps every run's estimate passes 100, the most any policy can earn, but Double DQN's reduction did not repeat across seed sets. It about halved the gap between estimate and return on seeds 0-4 (21.0 to 10.5) and left it unchanged on seeds 5-9 (34.8 to 35.3). The tabular case has a published figure averaged over 10,000 runs and the authors' code behind it. The CartPole comparison, as commissioned, may not show the decoupled target working.

## Sources

### 1. van Hasselt 2010, "Double Q-learning"

```text
URL:         https://proceedings.neurips.cc/paper/2010/hash/091d584fced301b442654dd8c23b3fc9-Abstract.html
             (PDF: https://proceedings.neurips.cc/paper_files/paper/2010/file/091d584fced301b442654dd8c23b3fc9-Paper.pdf)
Kind:        primary. The author introduces the double estimator and Double Q-learning and proves Lemma 1 and Theorem 1.
Establishes: firsthand: the double estimator, Lemma 1 (its bias is at most zero), Algorithm 1, Theorem 1 (tabular convergence), the roulette and grid-world runs.
             merely repeats: the single estimator's positive bias, which it credits to [15] Van den Steen 2004, [16] Smith and Winkler 2006, the winner's curse [17, 18] and Jensen's inequality [19].
Paraphrase:  Q-learning's target uses max_a Q_t(s_{t+1}, a) as an estimate of max_a E{Q_t(s_{t+1}, a)}, so it is the "single estimator" of a maximum expected value, and that estimator is biased upward. The double estimator splits the samples into two disjoint sets, picks a* as the maximizer of µ^A, and reports µ^B_{a*}. Because µ^B is independent of the choice, the result is a probability-weighted average of expected values, which is at most the maximum. It is strictly below the maximum when there is a chance of picking a non-maximal variable, and it is unbiased when the variables are iid. Double Q-learning keeps two tables, flips which one to update, selects a* with the table being updated and evaluates a* with the other.
Locators:    Abstract (p. 1); Section 1, eq. (1), the Q-learning update (p. 1); Section 2 opening paragraph, the attributions [15]-[19] (p. 2); Section 2.1 "The Single Estimator", eqs. (4)-(5) and the closing paragraph (pp. 2-3); Section 2.2 "The Double Estimator", eqs. (6)-(7) and the paragraph comparing (7) with (5) (p. 3); Lemma 1 and proof (p. 4); Section 3, first three paragraphs (p. 4); Algorithm 1 (p. 5); Theorem 1 (p. 5); Section 4.1 Roulette (p. 6); Section 4.2 Grid World and Figure 2 (p. 7); Section 5 (pp. 7-8). Page numbers are the PDF's own footers, 1-9. AAAI 2016 cites it as NIPS 23:2613-2621.
Quote:       Section 2.1 (p. 3): "However, in (3) the order of the max operator and the expectation operator is the other way around. This makes the maximal estimator max_i µ_i(S) a biased estimate for max_i E{X_i}. This result has been proven in previous work [16]. A generalization of this proof is included in the supplementary material accompanying this paper."
Quote:       Section 2 (p. 2): "This approach to approximate the value of the maximum expected value is positively biased, as discussed in previous work in economics [15] and decision making [16]. It is a bias related to the Winner's Curse in auctions [17, 18] and it can be shown to follow from Jensen's inequality [19]."
Quote:       Lemma 1 (p. 4), as printed: "Let X = {X1, . . . , XM} be a set of random variables and let µ^A = {µ^A_1, . . ., µ^A_M} and µ^B = {µ^B_1, . . . , µ^B_M} be two sets of unbiased estimators such that E{µ^A_i} = E{µ^B_i} = E{X_i}, for all i. Let M def= {j | E{X_j} = max_i E{X_i}} be the set of elements that maximize the expected values. Let a* be an element that maximizes µ^A: µ^A_{a*} = max_i µ^A_i. Then E{µ^B_{a*}} = E{X_{a*}} ≤ max_i E{X_i}. Furthermore, the inequality is strict if and only if P(a* ∉ M) > 0."
Quote:       After the proof (p. 4): "This happens when the variables have different expected values, but their distributions overlap. In contrast with the single estimator, the double estimator is unbiased when the variables are iid, since then all expected values are equal and P(a* ∈ M) = 1."
Quote:       Section 2.2 (p. 3), the independence the lemma's first equality needs: "Since µ^B is an independent, unbiased set of estimators, we have E{µ^B_j} = E{X_j} for all j, including all j ∈ Max^A."
Quote:       eq. (1) (p. 1): Q_{t+1}(s_t, a_t) = Q_t(s_t, a_t) + α_t(s_t, a_t) ( r_t + γ max_a Q_t(s_{t+1}, a) − Q_t(s_t, a_t) ).
Quote:       Algorithm 1, lines 6-7 and 9-10 (p. 5), as printed:
               6: Define a* = arg max_a Q^A(s', a)
               7: Q^A(s, a) ← Q^A(s, a) + α(s, a)( r + γ Q^B(s', a*) − Q^A(s, a) )
               9: Define b* = arg max_a Q^B(s', a)
              10: Q^B(s, a) ← Q^B(s, a) + α(s, a)( r + γ Q^A(s', b*) − Q^B(s, a) )
             Line 3 chooses a "based on Q^A(s, ·) and Q^B(s, ·)"; line 4 chooses "(e.g. random) either UPDATE(A) or UPDATE(B)". Section 3 (p. 4): "In our experiments, we calculated the average of the two Q values for each action and then performed ε-greedy exploration with the resulting average Q values."
Quote:       Section 3 (p. 4): "Double Q-learning is not a full solution to the problem of finding the maximum of the expected values of the actions. ... action a* may not be the action that maximizes the expected Q function max_a E{Q^A(s', a)}. In general E{Q^B(s', a*)} ≤ max_a E{Q^A(s', a*)}, and underestimations of the action values can occur." (The a* inside the right-hand max is as printed; see Contradictions.)
Quote:       Section 4.2 (p. 7): "We see Double Q-learning does not get much closer to this value in 10,000 learning steps than Q-learning. However, even if the error of the action values is comparable, the policies found by Double Q-learning are clearly much better."
```

### 2. van Hasselt 2010, supplementary "Single Estimator Overestimation Proof"

```text
URL:         https://proceedings.neurips.cc/paper_files/paper/2010/file/091d584fced301b442654dd8c23b3fc9-Supplemental.zip
             (file supplements/overestimation.pdf inside the archive, which also holds the experiment code and a Readme.txt)
Kind:        primary. The author's own one-page proof, published with the paper as its supplementary material.
Establishes: firsthand: the single estimator's bias, stated as E{max_i µ_i} ≥ max_i E{X_i}, with the condition for strictness. The author calls it "a generalization of the result in [1]", where [1] is Smith and Winkler 2006.
Paraphrase:  Fix any j whose expected value is maximal. Split on whether µ_j is among the maximal estimates. When it is, max_i µ_i equals µ_j. When it is not, max_i µ_i exceeds µ_j. So E{max_i µ_i} ≥ E{µ_j} = max_i E{X_i}, strictly whenever µ_j can fail to be the maximal estimate.
Locators:    single page; "Lemma 1" (the supplement numbers its own result Lemma 1, a different lemma from the paper's Lemma 1), eq. (1), and the proof below it.
Quote:       eq. (1): "Then, for all j ∈ M: E{max_i µ_i} ≥ E{µ_j} = E{X_j} def= max_i E{X_i}. Furthermore, the inequality is strict if and only if P(j ∉ Max) > 0, for any j ∈ M."
Quote:       Readme.txt: "Q-learning especially dislikes higher discount factors: setting it to 0.99 increases the overestimation with polynomial learning rates in the grid world from about 6 (as shown in the paper) to about 15. Double Q-learning seems far less effected."
```

### 3. van Hasselt, Guez and Silver 2016, "Deep Reinforcement Learning with Double Q-Learning" (AAAI-16)

```text
URL:         https://ojs.aaai.org/index.php/AAAI/article/view/10295  (DOI 10.1609/aaai.v30i1.10295; PDF https://ojs.aaai.org/index.php/AAAI/article/download/10295/10154)
Kind:        primary. The authors introduce Double DQN and report its Atari value estimates and scores.
Establishes: firsthand: the Double DQN target; Theorem 1 (a lower bound on max_a Q_t(s, a) − V_*(s) when errors sum to zero); Figure 1 (single-update bias against number of actions); Figure 2 (polynomial-fit illustration); Figure 3 (DQN against Double DQN value estimates and true values on six games); Table 1 (normalized scores on 49 games).
             merely repeats: Thrun and Schwartz 1993's upper bound; the DQN target and replay from Mnih et al. 2015.
Paraphrase:  The max in the Q-learning and DQN targets uses the same values to select an action and to evaluate it, which favors overestimated values. Double DQN keeps DQN unchanged except for the target. The online network θ_t selects the argmax at S_{t+1}, and the target network θ_t^- evaluates it. The target network is not independent of the online network: it is a periodic copy, so right after a copy the two targets coincide. On Atari, DQN's value estimates sat well above the discounted return its final policy actually earned, while Double DQN's sat much closer to its policy's return. The authors observed overestimation in all 49 games, and Double DQN raised the median normalized score.
Locators:    pages 2094-2100 of the proceedings. Abstract (p. 2094). Introduction, attribution of overestimation to function approximation (Thrun and Schwartz 1993) and noise (van Hasselt 2010, 2011), and "we unify these views" (p. 2094). "Background", eqs. (1)-(3), DQN target (3) (p. 2095). "Double Q-learning", eq. (4) (p. 2095). "Overoptimism due to estimation errors": Thrun and Schwartz bound, Theorem 1, uniform-error result (p. 2095); Figure 1 (p. 2096); Figure 2 (p. 2097). "Double DQN" section (pp. 2096-2097), the target equation is unnumbered at the top of p. 2097, left column. "Results on overoptimism" (pp. 2097-2098); Figure 3 and Table 1 (p. 2098). "Quality of the learned policies" (pp. 2098-2099). "Robustness to Human starts", the tuned version (p. 2099). "Discussion" (p. 2100).
Quote:       DQN target, eq. (3) (p. 2095): Y_t^DQN ≡ R_{t+1} + γ max_a Q(S_{t+1}, a; θ_t^-).
Quote:       Q-learning target rewritten, unnumbered (p. 2095): Y_t^Q = R_{t+1} + γ Q(S_{t+1}, argmax_a Q(S_{t+1}, a; θ_t); θ_t).
Quote:       Double Q-learning target, eq. (4) (p. 2095): Y_t^DoubleQ ≡ R_{t+1} + γ Q(S_{t+1}, argmax_a Q(S_{t+1}, a; θ_t); θ'_t).
Quote:       Double DQN target, unnumbered (p. 2097), as printed with a comma before θ_t^-: Y_t^DoubleDQN ≡ R_{t+1} + γ Q(S_{t+1}, argmax_a Q(S_{t+1}, a; θ_t), θ_t^-).
Quote:       p. 2095: "The max operator in standard Q-learning and DQN, in (2) and (3), uses the same values both to select and to evaluate an action. This makes it more likely to select overestimated values, resulting in overoptimistic value estimates. To prevent this, we can decouple the selection from the evaluation."
Quote:       pp. 2096-2097: "Although not fully decoupled, the target network in the DQN architecture provides a natural candidate for the second value function, without having to introduce additional networks. We therefore propose to evaluate the greedy policy according to the online network, but using the target network to estimate its value."
Quote:       p. 2097: "The update to the target network stays unchanged from DQN, and remains a periodic copy of the online network. This version of Double DQN is perhaps the minimal possible change to DQN towards Double Q-learning."
Quote:       p. 2099, tuned version: "we increased the number of frames between each two copies of the target network from 10,000 to 30,000, to reduce overestimations further because immediately after each switch DQN and Double DQN both revert to Q-learning."
Quote:       Theorem 1 (p. 2095), as printed: "Consider a state s in which all the true optimal action values are equal at Q_*(s, a) = V_*(s) for some V_*(s). Let Q_t be arbitrary value estimates that are on the whole unbiased in the sense that Σ_a (Q_t(s, a) − V_*(s)) = 0, but that are not all correct, such that (1/m) Σ_a (Q_t(s, a) − V_*(s))^2 = C for some C > 0, where m ≥ 2 is the number of actions in s. Under these conditions, max_a Q_t(s, a) ≥ V_*(s) + sqrt(C/(m−1)). This lower bound is tight. Under the same conditions, the lower bound on the absolute error of the Double Q-learning estimate is zero. (Proof in appendix.)"
Quote:       p. 2098, Results on overoptimism: "DQN is consistently and sometimes vastly overoptimistic about the value of the current greedy policy, as can be seen by comparing the orange learning curves in the top row of plots to the straight orange lines, which represent the actual discounted value of the best learned policy."
Quote:       p. 2098: "Figure 3 only shows a few examples, but overestimations were observed for DQN in all 49 tested Atari games, albeit in varying amounts."
Quote:       Figure 3 caption (p. 2098): "The straight horizontal orange (for DQN) and blue (for Double DQN) lines in the top row are computed by running the corresponding agents after learning concluded, and averaging the actual discounted return obtained from each visited state. These straight lines would match the learning curves at the right side of the plots if there is no bias."
Quote:       pp. 2098-2099: "Overoptimism does not always adversely affect the quality of the learned policy. For example, DQN achieves optimal behavior in Pong despite slightly overestimating the policy value."
Quote:       p. 2099: "For Double DQN we used the exact same hyper-parameters as for DQN, to allow for a controlled experiment focused just on reducing overestimations." "The only difference between Double DQN and DQN is the target, using Y_t^DoubleDQN rather than Y^DQN."
```

### 4. van Hasselt, Guez and Silver, arXiv 1509.06461v3 (the same paper with its appendix)

```text
URL:         https://arxiv.org/abs/1509.06461v3
Kind:        primary. The authors' own extended version (v3, PDF created 10 Dec 2015), holding the appendix that the AAAI text points to with "(Proof in appendix.)".
Establishes: firsthand: the proof of Theorem 1; Theorem 2 (uniform errors); the Atari hyperparameters; per-game scores.
Paraphrase:  Theorem 2: with all true action values equal and errors independent and uniform on [−1, 1], E[max_a Q_t(s, a) − V_*(s)] = (m − 1)/(m + 1). The appendix proves it from the CDF of the maximum, ((1 + x)/2)^m. The Atari runs used γ = 0.99, learning rate 0.00025, τ = 10,000 steps between target copies, 50M steps (200M frames), a 1M-transition replay memory, updates every 4 steps with minibatches of 32, and ε falling linearly from 1 to 0.1 over 1M steps.
Locators:    Appendix, "Proof of Theorem 1" and "Theorem 2" with proof (PDF page 8 of 13, where the appendix begins); "Hyper-parameters" paragraph under "Experimental Details for the Atari 2600 Domain" (PDF page 9); per-game score table under "Supplementary Results in the Atari 2600 Domain" (from PDF page 9).
Quote:       Theorem 1 in the appendix reads "but that are not all zero" where the AAAI text reads "but that are not all correct".
```

### 5. Sutton and Barto, Reinforcement Learning: An Introduction, 2nd ed., Section 6.7

```text
URL:         http://incompleteideas.net/book/the-book-2nd.html  (PDF http://incompleteideas.net/book/RLbook2020.pdf; the https address returns a self-signed certificate, so the http address is the working one)
Kind:        primary for the textbook's framing, Example 6.7 and Figure 6.5. The authors ran the example. The idea itself is van Hasselt's, as the authors say in the bibliographical remarks.
Establishes: firsthand: the definition of "maximization bias"; Example 6.7's MDP and parameters; Figure 6.5; the double-learning argument for a bandit; eq. (6.10) and the boxed Double Q-learning algorithm.
             merely repeats: that maximization bias and double learning were introduced by van Hasselt (2010, 2011).
Paraphrase:  A maximum over estimated values is used as an estimate of the maximum value, which gives a positive bias. With many actions whose true values are all zero, the estimates scatter around zero and their maximum is positive. In Example 6.7, episodes start in A. "right" terminates with reward 0. "left" moves to B with reward 0. From B, "many" actions each terminate with a reward drawn from a normal distribution with mean −0.1 and variance 1.0. So left is always a mistake (expected return −0.1 against 0). Q-learning with ε-greedy actions initially learns to strongly favor left, while Double Q-learning is essentially unaffected. Using one estimate to choose the maximizing action and an independent one to value it gives E[Q2(A*)] = q(A*).
Locators:    PDF of the 2nd edition, © 2018, 2020 (the 2020 printing, PDF built 26 Apr 2022); printed page numbers. Section 6.7 "Maximization Bias and Double Learning" begins p. 134 (PDF page 156). Definition of maximization bias, p. 134, first paragraph of 6.7. Example 6.7, pp. 134-135. Figure 6.5 and caption, p. 135. Parameter sentence, p. 135, first paragraph below the figure. Bandit argument and "double learning", p. 135. Eq. (6.10), p. 136. Box "Double Q-learning, for estimating Q1 ≈ Q2 ≈ q_*", p. 136. Exercise 6.13, p. 136. Bibliographical and Historical Remarks 6.7, p. 140. The book is licensed CC BY-NC-ND 2.0 (copyright page).
Quote:       p. 134: "In these algorithms, a maximum over estimated values is used implicitly as an estimate of the maximum value, which can lead to a significant positive bias. ... The maximum of the true values is zero, but the maximum of the estimates is positive, a positive bias. We call this maximization bias."
Quote:       Example 6.7, pp. 134-135: "The MDP has two non-terminal states A and B. Episodes always start in A with a choice between two actions, left and right. The right action transitions immediately to the terminal state with a reward and return of zero. The left action transitions to B, also with a reward of zero, from which there are many possible actions all of which cause immediate termination with a reward drawn from a normal distribution with mean −0.1 and variance 1.0. Thus, the expected return for any trajectory starting with left is −0.1, and thus taking left in state A is always a mistake."
Quote:       p. 135: "Figure 6.5 shows that Q-learning with ε-greedy action selection initially learns to strongly favor the left action on this example. Even at asymptote, Q-learning takes the left action about 5% more often than is optimal at our parameter settings (ε = 0.1, α = 0.1, and γ = 1)."
Quote:       Figure 6.5 caption, p. 135: "Comparison of Q-learning and Double Q-learning on a simple episodic MDP (shown inset). Q-learning initially learns to take the left action much more often than the right action, and always takes it significantly more often than the 5% minimum probability enforced by ε-greedy action selection with ε = 0.1. In contrast, Double Q-learning is essentially unaffected by maximization bias. These data are averaged over 10,000 runs. The initial action-value estimates were zero. Any ties in ε-greedy action selection were broken randomly."
Quote:       What Figure 6.5 plots: y-axis "% left actions from A" (ticks 0, 5%, 25%, 50%, 75%, 100%); x-axis "Episodes" (1, 100, 200, 300); a dashed horizontal line at 5% labelled "optimal"; a red curve "Q-learning" and a green curve "Double Q-learning"; inset diagram with B's arrows labelled N(−0.1, 1) and A's two arrows labelled 0 for left and right.
Quote:       p. 135: "Suppose we divided the plays in two sets and used them to learn two independent estimates, call them Q1(a) and Q2(a) ... This estimate will then be unbiased in the sense that E[Q2(A*)] = q(A*)."
Quote:       eq. (6.10), p. 136: Q1(S_t, A_t) ← Q1(S_t, A_t) + α[ R_{t+1} + γ Q2(S_{t+1}, argmax_a Q1(S_{t+1}, a)) − Q1(S_t, A_t) ]. "If the coin comes up tails, then the same update is done with Q1 and Q2 switched, so that Q2 is updated."
Quote:       Box, p. 136: "Choose A from S using the policy ε-greedy in Q1 + Q2"; "With 0.5 probabililty:" (sic) Q1 update, "else:" Q2 update; "Initialize Q1(s, a) and Q2(s, a), for all s ∈ S+, a ∈ A(s), such that Q(terminal, ·) = 0".
Quote:       p. 136: "This is the algorithm used to produce the results in Figure 6.5. In that example, double learning seems to eliminate the harm caused by maximization bias."
Quote:       Remarks 6.7, p. 140: "Maximization bias and double learning were introduced and extensively investigated by van Hasselt (2010, 2011). The example MDP in Figure 6.5 was adapted from that in his Figure 4.1 (van Hasselt, 2011)."
```

### 6. Sutton's Lisp code for Figure 6.5 (book code page)

```text
URL:         http://incompleteideas.net/book/code/code2nd.html  (files http://incompleteideas.net/book/code/singleQ.lisp and http://incompleteideas.net/book/code/doubleQ.lisp, linked there as "Double Q-learning vs conventional Q-learning Example 6.7, Figure 6.5 (Lisp)")
Kind:        primary. The code page lists these files under "some of the code that Rich used to generate the examples and figures in the 2nd edition (made available as is)".
Establishes: firsthand: the number of actions at B that the figure used (10), and the plotting call (10,000 runs of 300 episodes).
Paraphrase:  Both files set alpha 0.1 and epsilon 0.1, with gamma "assumed 1". Q for B is an array of 10. Going right updates Q(A, right) toward 0. Going left updates Q(A, left) toward max_a Q(B, a), or toward Q_{other}(B, argmax of this estimator) for the double version. It then picks a B action greedily (ties random; the double version uses the sum of both estimators), replaces it with a random one of the 10 with probability ε, and updates it toward (random-normal) − 0.1. Each episode returns 1 for left and 0 for right, and the commented plotting line averages 10,000 runs of 300 episodes.
Locators:    singleQ.lisp: header comment; defparameters; functions go-right, go-left; commented last line "(graph+ (multi-mean (loop repeat 10000 collect (run 300))))" appears in doubleQ.lisp.
Quote:       doubleQ.lisp header: "From B, there are 10 actions, all of which deterministically take the agent to termination."
```

### 7. van Hasselt 2011, "Insights in Reinforcement Learning" (PhD thesis, Utrecht University)

```text
URL:         https://ir.cwi.nl/pub/25713
Kind:        primary. The author's thesis, holding the Figure 4.1 MDP that Sutton and Barto adapted.
Establishes: firsthand: the original form of the example. State B is a bandit with M = |A(B)| actions whose rewards have mean zero and variance σ^2; the action from A to T pays a positive reward and is optimal.
Paraphrase:  Section 4.3.1 analyzes synchronous Q-learning with step size 1/N on this MDP and gives the expected overestimation of max_a Q_N(B, a) as x_M σ / sqrt(N) (eq. 4.21), with x_M growing in M. The number of actions M is left general.
Locators:    Section 4.3.1 "Episodic Bandit MDP", Figure 4.1 "Episodic MDP" (thesis p. 95); eq. (4.21) (p. 94); eqs. (4.22)-(4.23) (pp. 95-96).
```

### 8. Smith and Winkler 2006, "The Optimizer's Curse: Skepticism and Postdecision Surprise in Decision Analysis"

```text
URL:         https://doi.org/10.1287/mnsc.1050.0451  (Management Science 52(3):311-322; resolves to pubsonline.informs.org, which returns 403 to a scripted request. The text was checked in a full copy of the published PDF at https://gwern.net/doc/statistics/decision/2006-smith.pdf, with the journal's pagination.)
Kind:        primary for Proposition 1 and the name "optimizer's curse". Secondary for the earlier observations it credits to Brown 1974 and Harrison and March 1984.
Establishes: firsthand: Proposition 1. If V_i are conditionally unbiased estimates of µ_i and i* is the alternative with the largest estimate, then E[µ_{i*} − V_{i*}] ≤ 0, strictly if a non-maximal alternative can be chosen.
             merely repeats: that the phenomenon was noted by Brown 1974 (finance) and Harrison and March 1984 (postdecision surprise), and is analogous to the winner's curse (Capen et al. 1971).
Paraphrase:  The selected alternative's estimate overstates its true value on average, even when every estimate is unbiased. The statement compares the winning estimate with the winner's own true value, not with max_i µ_i, so it is a related statement and not E[max] ≥ max E as the lesson needs it. The proof is the same one-line comparison: µ_{i*} − V_{i*} ≤ µ_{j*} − V_{i*} ≤ µ_{j*} − V_{j*}.
Locators:    Section 2.3 "Formalizing the Optimizer's Curse", Proposition 1, eq. (1), proof with eqs. (2)-(3) (p. 315). Section 1, paragraph naming the winner's curse, Brown 1974 and Harrison and March 1984 (p. 311). Section 4 "Related Biases and 'Curses'" (p. 320).
Quote:       p. 320: "Neither Brown (1974) nor Harrison and March (1984) present a general result like our Proposition 1 or offer constructive advice about what to do about the curse as we do in §3."
```

### 9. Thrun and Schwartz 1993, "Issues in Using Function Approximation for Reinforcement Learning"

```text
URL:         https://www.ri.cmu.edu/pub_files/pub1/thrun_sebastian_1993_1/thrun_sebastian_1993_1.pdf
Kind:        primary. The authors' paper for the Proceedings of the Fourth Connectionist Models Summer School (1993); this is the preprint ("To appear in"), 9 pages.
Establishes: firsthand: the first statement, for Q-learning, that zero-mean noise in the estimates gives the max in the target a positive mean error, with the size of that error for uniform noise. Van Hasselt et al. 2016 (p. 2095) call this the first investigation of Q-learning's overestimations.
Paraphrase:  Model the stored values as targets plus independent zero-mean noise, uniform on [−ε, ε]. The error the max introduces into the target, Z_s = γ(max_a Q^approx(s', a) − max_a Q^target(s', a)), often has positive mean, because "max causes overestimation because it does not preserve the zero-mean property of the errors of its operands." When all n actions share one target value, E[Z_s] = γ ε (n − 1)/(n + 1), and in general 0 ≤ E[Z_s] ≤ γ ε (n − 1)/(n + 1).
Locators:    Section 2 "The Overestimation Phenomenon", eqs. (1)-(2), the Lemma and the Corollary (pp. 2-3 of the preprint).
Quote:       p. 3: "In short, max causes overestimation because it does not preserve the zero-mean property of the errors of its operands."
```

### 10. Fujimoto, van Hoof and Meger 2018, "Addressing Function Approximation Error in Actor-Critic Methods" (TD3)

```text
URL:         https://proceedings.mlr.press/v80/fujimoto18a.html  (read as arXiv 1802.09477v3)
Kind:        primary for its own finding about Double DQN's estimator in an actor-critic setting. It reports nothing about DQN itself.
Establishes: firsthand: in actor-critic with a slow-changing policy, the current and target networks were "too similar to make an independent estimation, and offered little improvement".
Paraphrase:  When the target network serves as Double DQN's second estimator, its usefulness depends on how different it is from the online network. In their continuous-control setting it was too close.
Locators:    Section 1, right column, second paragraph; Section 4.2 "Clipped Double Q-Learning for Actor-Critic", paragraph after eq. (8).
```

### 11. Gymnasium 1.4.0 documentation, Cart Pole

```text
URL:         https://gymnasium.farama.org/v1.4.0/environments/classic_control/cart_pole/
Kind:        primary. The Farama Foundation documents its own environment.
Establishes: firsthand: actions {0, 1}; +1 reward per step "including the termination step"; termination at pole angle outside ±12° (±0.2095) or cart position outside ±2.4; truncation after 500 steps for v1; start state uniform on (−0.05, 0.05) in every component; sutton_barto_reward option added in 1.0.0a2.
Paraphrase:  As above. All of it matched the installed package (see the run under Numbers).
Locators:    sections "Action Space", "Observation Space", "Rewards", "Starting State", "Episode End", "Version History".
Quote:       Rewards: "by default, a reward of +1 is given for every step taken, including the termination step. The default reward threshold is 500 for v1 and 200 for v0 due to the time limit on the environment."
```

### 12. uv documentation, "Using uv with PyTorch"

```text
URL:         https://docs.astral.sh/uv/guides/integration/pytorch/
Kind:        primary. Astral documents its own tool.
Establishes: firsthand: the [[tool.uv.index]] block (name "pytorch-cpu", url https://download.pytorch.org/whl/cpu, explicit = true) and the [tool.uv.sources] mapping of torch to that index, with explicit = true restricting the index to PyTorch packages.
Paraphrase:  The page describes these keys for a project's pyproject.toml. It says nothing about inline script metadata. That the same keys work in a script's PEP 723 block is shown by the run below, not by this page.
Locators:    section "Using a PyTorch index", CPU-only subsection.
```

### 13. PyTorch CPU wheel index and PyPI release metadata

```text
URL:         https://download.pytorch.org/whl/cpu/torch/ ; https://pypi.org/project/torch/2.15.0/ ; https://pypi.org/project/gymnasium/1.4.0/
Kind:        primary. The publishers' own file listings and release records.
Establishes: firsthand: torch 2.15.0 (uploaded to PyPI 2026-10-28) and gymnasium 1.4.0 (2026-10-05) are the latest releases on 2026-12-01. The CPU index carries torch 2.15.0 wheels for Linux x86_64 and aarch64 (manylinux_2_28), Windows amd64 and arm64, and macOS arm64 (macosx_14_0), for CPython 3.11-3.15. It has no macOS x86_64 wheel.
Locators:    file listing at the index URL; PyPI JSON API "info.version" and upload_time, read 2026-12-01.
```

### 14. The previous lesson, dqn-replay-and-target-networks (30 Nov 2026)

```text
URL:         read with `./nb history --show reinforcement-learning/dqn-replay-and-target-networks`
Kind:        primary for what the course has printed and run. Its listings and printed output are the course's own evidence.
Establishes: firsthand: the three listings and what each exports; DQN's start-state estimates on CartPole at γ = 0.99.
Paraphrase:  The lesson prints three complete listings, each with the same uv header (torch==2.15.0, gymnasium==1.4.0, torch from the pytorch-cpu index, explicit = true).
             dqn.py exports GAMMA (0.99), LR (1e-3), BATCH (64), STEPS (50_000), START (1_000), EPS_STEPS (10_000), BUFFER (50_000), PERIOD (250), EVAL_EVERY (2_500), EVAL_EPISODES (5); q_network() (4-64-64-2 MLP with ReLU); class Replay(capacity) with add(s, a, r, s_next, terminated) and sample(rng, n); greedy(q, s); evaluate(q, env), which returns the greedy policy's mean undiscounted return and the mean of max_a Q(s0, a) over EVAL_EPISODES start states; train(seed, buffer=BUFFER, period=PERIOD, batch=BATCH), which returns (step, mean return, mean max_a Q(s0, a)) per evaluation; main() with flags --seed, --buffer, --target-period, --batch.
             one_update.py imports q_network and GAMMA from dqn.py and defines grad, target, step, main.
             removals.py imports train from dqn.py and defines VERSIONS, SEEDS, run, main.
             For this lesson: q_network, Replay, greedy and the constants can be imported from dqn.py unchanged. The DQN target is hard-coded inside train(), on the line `y = R + GAMMA * (1 - T) * q_target(S_next).max(dim=1).values`, so train() cannot be reused for Double DQN by import. The writer must print a new training function, or a full copy of train() with a flag. evaluate() returns the undiscounted return G, not a discounted one, so it cannot supply the comparison the commission asks for (start-state estimate against the policy's discounted return) without a new evaluation function.
Locators:    listings "one_update.py · complete", "dqn.py · complete", "removals.py · complete"; output of uv run removals.py; the paragraph under Fig. 3 ("With C = 250, the mean estimates climb to about 100 ...").
Quote:       "With C = 250, the mean estimates climb to about 100, and no seed's peak passes 112. Double Q-learning, a later lesson, takes up estimates that settle above a policy's value."
Quote:       "A greedy policy uses only which of its two estimates is larger, so its return can't show whether they sit near 100 or near 2,000."
```

### 15. Shangtong Zhang, Python reimplementation of Example 6.7

```text
URL:         https://github.com/ShangtongZhang/reinforcement-learning-an-introduction/blob/master/chapter06/maximization_bias.py
Kind:        secondary. An independent reimplementation that the book's code page links as "Re-implementations in Python by Shangtong Zhang"; the book's authors did not write it.
Establishes: merely repeats: ε = 0.1, α = 0.1, γ = 1, rewards N(−0.1, 1). It chooses 10 actions at B with the comment "possible actions in B, maybe 10 actions", which corroborates that the book text leaves the number open.
Locators:    constants block at the top of the file (EPSILON, ALPHA, GAMMA, ACTIONS_B); take_action. The github.com page returned 403 to a scripted request from this environment. The file itself was read from the repository's raw copy on master.
```

## Contradictions

1. **The commission says the decoupled estimator "removes that bias".** Van Hasselt 2010 Lemma 1 (p. 4) proves no upward bias only for an independent second estimator, and the result can be strictly negative. Section 3 (p. 4) says "underestimations of the action values can occur." In the grid world (Section 4.2, Figure 2, p. 7), Double Q-learning's estimate of the start state's best action sits below the true value of about 0.36, and "does not get much closer to this value in 10,000 learning steps than Q-learning." Read from the plot (no numbers are printed), Double Q-learning's curve settles near −5 under both step sizes, while Q-learning's sits near +15 (step size 1/n) and falls toward +7 (1/n^0.8). The supplement's Readme puts the polynomial-rate overestimation at "about 6". For Double DQN the independence is weaker still. The target network is "not fully decoupled" from the online network (p. 2097), and the two targets coincide after each copy (p. 2099). The defensible wording: Double Q-learning removes the single estimator's upward bias when the two estimates are independent, and it can bias downward. Double DQN reduced the overestimation on Atari (van Hasselt et al. 2016, Figure 3). On CartPole the pilot in item 17 did not show a reliable reduction.

2. **Lemma 1's statement leaves out the independence its proof uses.** The lemma asks only for "two sets of unbiased estimators". Its first equality, E{µ^B_{a*}} = E{X_{a*}}, needs µ^B to be independent of the choice a*, which Section 2.2 states in prose: "Since µ^B is an independent, unbiased set of estimators" (p. 3). If the page states the lemma, it should state the independence condition.

3. **In Double Q-learning the two tables are not independent either.** Each table's target reads the other table (Algorithm 1, lines 7 and 10), so the two share bootstrapped information. Van Hasselt 2010 says Q^B "can be considered an unbiased estimate for the value of this action" (p. 4), a hedge and not a proof. Sutton and Barto state E[Q2(A*)] = q(A*) only for the bandit case (p. 135) and say of the full MDP that "double learning seems to eliminate the harm" (p. 136).

4. **Example 6.7 is the equal-means case of Lemma 1.** All of B's actions have the same mean, −0.1, so every action is in the set M and P(a* ∈ M) = 1 whatever the estimates are. Lemma 1 then gives the double estimator no bias at B, matching van Hasselt's remark after the proof (p. 4) on the iid case. One condition holds only approximately. With zero initial estimates and a constant step size of 0.1, an action's estimate after n updates has expectation −0.1(1 − 0.9^n), pulled toward the initial 0, so the estimators are not unbiased early in a run. On CartPole the two actions differ in value, so Lemma 1 allows a downward bias there. (This follows from the setup and the lemma. No source states it for Example 6.7.)

5. **Smith and Winkler do not own E[max] ≥ max E as the lesson needs it.** Their Proposition 1 (p. 315) bounds E[µ_{i*} − V_{i*}], the gap between the chosen alternative's true value and its estimate. Van Hasselt's supplement calls its own result "a generalization of the result in [1]". Smith and Winkler in turn say the phenomenon was "noted (but not named)" by Brown 1974 and Harrison and March 1984 (p. 311), and van Hasselt 2010 also cites Jensen 1906. The inequality the lesson uses needs no source: max_i µ_i ≥ µ_j for every j, so E[max_i µ_i] ≥ E[µ_j] = E[X_j] for every j, and so it is at least the largest E[X_j]. The supplement's proof (Source 2) is this argument split into two cases. For Q-learning, Thrun and Schwartz 1993 (p. 3) are first.

6. **Printed typos the writer should not copy.**
   - Van Hasselt 2010, Section 3 (p. 4): "E{Q^B(s′, a∗)} ≤ max_a E{Q^A(s′, a∗)}". The a* inside the max is presumably meant to be a, matching the preceding sentence's max_a E{Q^A(s′, a)}.
   - Van Hasselt et al. 2016, p. 2097: the value estimate tracked during training is printed as (1/T) Σ_{t=1}^{T} argmax_a Q(S_t, a; θ). An average of argmax indices is not a value, and the plotted quantity is the value estimate, so max_a was meant. The same "argmax" appears in the arXiv v3 text.
   - The AAAI Double DQN equation has a comma before θ_t^- where eq. (4) has a semicolon.

7. **Target-copy period units disagree inside van Hasselt et al. 2016.** p. 2099 says DQN copied the target "from 10,000" frames and the tuned version "to 30,000" frames. The arXiv appendix says "The number of steps between target network updates was τ = 10,000", with each step four frames. The page should not quote the copy period from this paper. It is irrelevant to CartPole, where the course uses C = 250 updates.

8. **The AAAI text says "(Proof in appendix.)" but the proceedings version has no appendix.** The proofs are in arXiv v3 (Source 4). Theorem 1's wording also differs between the versions ("not all correct" against "not all zero").

9. **Theorem 1 of the 2016 paper needs all true action values equal.** Its bound sqrt(C/(m−1)) is a deterministic lower bound for errors that sum to zero, not an expectation. With m = 2 and errors summing to zero, the errors are +e and −e, so the max is exactly V_* + |e| = V_* + sqrt(C). CartPole's two actions usually differ in true value, so the theorem does not apply to it directly. Figure 1 (p. 2096) is the expectation version for independent standard-normal errors, where for two actions the single-estimator bias is E[max(Z1, Z2)] = 1/sqrt(π) ≈ 0.564 (a standard result: max(a, b) = (a + b)/2 + |a − b|/2; no source in this record prints it).

10. **The Lisp header comment disagrees with the Lisp code.** Both files' header comment describes rewards of −1 for right and −1.1 for wrong, with B's rewards of mean 0. The code pays 0 for right, 0 for the move to B, and (random-normal) − 0.1 at B, which matches the book. Trust the code and the book.

11. **"About 5% more often than is optimal" (Sutton and Barto, p. 135) means five percentage points.** The optimum on the figure is 5%, and the Q-learning curve ends near 10% at episode 300 (read from the plot; no number is printed).

12. **A 500-step CartPole episode cannot measure the value DQN estimates.** dqn.py stores truncated transitions as non-terminal, so the network estimates the value with no time limit. Its ceiling at γ = 0.99 is 100. A greedy episode cut at 500 steps can return at most (1 − 0.99^500)/0.01 = 99.343 discounted. A policy that never fails therefore shows an estimate-minus-return gap of up to 0.66 that is a measurement artifact, not maximization bias. Raising the evaluation time limit (gym.make("CartPole-v1", max_episode_steps=N), checked below) or adding the γ^500 tail fixes it. Van Hasselt et al. 2016 averaged "the actual discounted return obtained from each visited state" (Figure 3 caption), not from the start state only.

13. **Overestimation need not change the policy or its score.** Van Hasselt et al. 2016: DQN "achieves optimal behavior in Pong despite slightly overestimating the policy value" (pp. 2098-2099). The previous lesson found that the greedy return "can't show whether they sit near 100 or near 2,000". The comparison the commission asks for, estimate against measured discounted return, is the right measurement. A score comparison would not test the idea.

14. **The course's own CartPole overestimation is small.** The previous lesson's DQN start-state estimate averaged 104.0 over five seeds at step 50,000, with per-seed peaks from 98 to 109. No policy's value can exceed 100, so the mean estimate overstates every policy's value by at least 4 at that step. The late greedy return averaged 439 steps. The gap is a few units out of 100, far smaller than Atari's (Figure 3). No primary establishes whether Double DQN closes it by more than the seed spread. The pilot below says it does not, reliably, with these settings.

15. **TD3 (Fujimoto et al. 2018, Section 4.2) found the target network too similar to the online network to serve as an independent estimator, in actor-critic.** This is a different setting from DQN and does not contradict van Hasselt et al.'s Atari results. It supports the point in item 1 that the target network's independence is partial.

16. **Gymnasium's docs and spec disagree on the reward threshold.** The docs say "The default reward threshold is 500 for v1", while gym.make("CartPole-v1").spec.reward_threshold is 475.0 in gymnasium 1.4.0. Irrelevant unless the page mentions a "solved" threshold.

17. **Researcher pilot on CartPole (throwaway, not for the page). Double DQN did not reliably reduce the overestimation.** I ran the previous lesson's dqn.py training loop unchanged except for a flag that swaps in the Double DQN target (`b = q(S_next).argmax(dim=1, keepdim=True)`; `q_target(S_next).gather(1, b)`). Every 2,500 steps it records two numbers over 5 greedy episodes: the start-state estimate max_a Q(s0, a; θ), and the discounted return from s0 with the time limit lifted to 1,000 steps (so a policy that never fails scores 99.996, not 99.34). "Late" is the mean of the last 4 evaluations (20 episodes). Scripts and outputs: /tmp/claude-0/rl-researcher/pilot_double.py (seeds as arguments, PILOT_STEPS to change the budget) and pilot_differ.py; outputs pilot_0to4.txt, pilot_5to9.txt, pilot_100k.txt, pilot_100k_5to9.txt, pilot_differ.txt. These files sit under /tmp and may not survive. pilot_double.py imports q_network, Replay, greedy and the constants from dqn.py and adds about 100 lines: a copy of train() with a target flag, and a discounted evaluation. The DQN arm reproduced the previous lesson's printed estimate series exactly (6.1, 16.1, ..., 104.0), which confirms that the reconstructed dqn.py trains identically.

   At the previous lesson's 50,000 steps, the gap is small and appears only at the end. For most of the run, both targets' start-state estimates sit below the measured discounted return because the estimates are still climbing from zero. Seeds 0-4, mean over seeds at step 25,000: DQN estimate 71.4, return 84.3. From about step 32,500 the mean DQN estimate crosses back and forth over the mean return, which is noisy at 5 episodes per evaluation. It stays above the return only from step 47,500 on.

   ```text
   50,000 steps   late est − late discounted return, per seed          mean
   DQN  s0-4      −5.9   3.1   8.5   8.6  −0.1                         +2.8
   DDQN s0-4       1.9  −1.9  −4.5   3.0  −2.8                         −0.9
   DQN  s5-9      −0.0  −0.1   9.9  −6.6  14.1                         +3.5
   DDQN s5-9      −1.7  −5.9 −10.3  −0.5  −5.6                         −4.8
   step 50,000, mean est / mean return: DQN s0-4 104.0 / 98.5; DDQN s0-4 98.6 / 96.6; DQN s5-9 104.0 / 97.9; DDQN s5-9 95.6 / 99.4
   ```

   At 100,000 steps, every one of the 20 runs ends with a late estimate above 100, the most any policy can earn. Its policy's measured discounted return sits between 81 and 100. The estimates are still rising at the last evaluation. Double DQN's reduction does not hold across seed sets. It about halves the gap on seeds 0-4 and leaves the mean unchanged on seeds 5-9, where seeds 8 and 9 went the other way by 12 and 27.

   ```text
   100,000 steps  late est − late discounted return, per seed          mean
   DQN  s0-4      16.7  24.2  27.5  20.9  15.6                         21.0
   DDQN s0-4      15.3   5.4   7.9  13.3  10.8                         10.5
   DQN  s5-9      57.7  28.3  32.6  11.0  44.4                         34.8
   DDQN s5-9      52.0  21.5   8.4  23.2  71.2                         35.3
   late estimate range: DQN 111.0-154.0; DDQN 100.3-166.8
   step 100,000, mean est / mean return: DQN s0-4 120.3 / 93.8; DDQN s0-4 107.7 / 92.7; DQN s5-9 137.5 / 100.0; DDQN s5-9 130.1 / 92.8
   Double DQN's gap is smaller than DQN's on the same seed for 8 of the 10 seeds (not 9 or 8)
   ```

   Mean over seeds 0-4, start-state estimate at each evaluation from 52,500 to 100,000 steps (DQN, then Double DQN): 105.3/99.4, 106.2/100.5, 107.0/101.7, 108.1/103.2, 109.7/104.1, 110.2/105.1, 111.2/104.9, 111.6/105.2, 113.4/105.5, 115.5/105.5, 117.2/106.0, 117.4/105.9, 117.5/106.2, 117.9/106.8, 118.2/106.2, 117.9/106.8, 117.8/107.1, 118.1/108.2, 120.0/108.4, 120.3/107.7. The steps up to 50,000 repeat the previous lesson's series for DQN.

   One explanation I could rule out: the two networks usually agreeing on the best next action, which would make the targets identical. In Double DQN runs at 100,000 steps (seeds 0, 1, 5, 9), the online and target networks' argmax at the minibatch's next states differed for 14.9%, 18.7%, 13.6% and 10.4% of samples over the run. Per 2,500-step window the share ranged from 7.7% to 30.6%. Nothing in this record establishes why Double DQN's estimates still climb past 100. Two candidates the pilot did not test are positive correlation between the online and target networks' errors (the target network is a copy at most 250 updates old; van Hasselt et al. call it "not fully decoupled") and the upward drift the previous lesson measured, in which an update that raises Q(s, a) also raises Q(s′, ·). The second is not a selection bias at all.

   Consequence for the page: a 50,000-step run cannot show maximization bias on CartPole cleanly, because the estimate spends most of the run below the return. A 100,000-step run shows clear overestimation (every run above the ceiling) but not a reliable Double DQN reduction with these settings. Ten 100,000-step runs took about 4 minutes 40 seconds on 4 cores, within the series' few-minutes limit. The tabular Example 6.7 has no such ambiguity in the published figure.

## Numbers

```text
Figure: Example 6.7 parameters: ε = 0.1, α = 0.1, γ = 1; B rewards normal, mean −0.1, variance 1.0; right and A→B rewards 0; initial estimates 0
Owner:  Sutton and Barto 2nd ed., pp. 134-135 (Example 6.7, Figure 6.5 caption)
Scope:  per episode; Figure 6.5 averages 10,000 runs over episodes 1-300

Figure: optimal share of left actions from A = 5% (ε/2 with two actions)
Owner:  Sutton and Barto, Figure 6.5 and caption, p. 135
Scope:  ε-greedy with ε = 0.1

Figure: number of actions at B = 10 in the authors' code; "many" in the book text
Owner:  singleQ.lisp / doubleQ.lisp on the book's code page; Sutton and Barto p. 134
Scope:  the runs behind Figure 6.5

Figure: Thrun and Schwartz overestimation, all n actions equal, noise uniform on [−ε, ε]: E[Z_s] = γ ε (n − 1)/(n + 1); in general 0 ≤ E[Z_s] ≤ γ ε (n − 1)/(n + 1)
Owner:  Thrun and Schwartz 1993, Lemma and Corollary, p. 3
Scope:  one application of the Q-learning update, independent errors

Figure: Theorem 2, errors iid uniform on [−1, 1], all true values equal: E[max_a Q_t(s, a) − V_*(s)] = (m − 1)/(m + 1); m = 2 gives 1/3
Owner:  van Hasselt, Guez and Silver, arXiv 1509.06461v3, Appendix, Theorem 2
Scope:  a single state, m actions

Figure: Theorem 1 bound: max_a Q_t(s, a) ≥ V_*(s) + sqrt(C/(m − 1)), tight; Double Q-learning's lower bound on absolute error is 0
Owner:  van Hasselt, Guez and Silver 2016, p. 2095 (proof in arXiv v3 appendix)
Scope:  one state, all true action values equal, errors summing to zero with mean square C

Figure: Figure 2 average errors (single estimator / Double-Q estimate): row 1 +0.61 / −0.02; row 2 +0.47 / +0.02; row 3 +3.35 / −0.02
Owner:  van Hasselt, Guez and Silver 2016, Figure 2, p. 2097
Scope:  10 actions, polynomial fits of degree 6 (rows 1-2) or 9 (row 3), true values sin(s) (row 1) or 2 exp(−s^2) (rows 2-3), states −6 to 6

Figure: normalized Atari scores, median / mean: no-op starts DQN 93% / 241%, Double DQN 115% / 330%; human starts DQN 47% / 122%, Double DQN 88% / 273%, Double DQN tuned 117% / 475%
Owner:  van Hasselt, Guez and Silver 2016, Table 1, p. 2098 (DQN no-op numbers taken from Mnih et al. 2015; DQN human-start numbers from Nair et al. 2015)
Scope:  49 games; normalized as (agent − random)/(human − random), eq. (5) p. 2099

Figure: overestimation observed for DQN in 49 of 49 tested Atari games
Owner:  van Hasselt, Guez and Silver 2016, p. 2098
Scope:  the 49 games of Mnih et al. 2015

Figure: Atari settings for both DQN and Double DQN: γ = 0.99, learning rate 0.00025, τ = 10,000 steps, 50M steps (200M frames), replay 1M transitions, update every 4 steps, minibatch 32, ε linear 1 → 0.1 over 1M steps; 6 seeds in Figure 3
Owner:  arXiv 1509.06461v3, Appendix "Hyper-parameters"; Figure 3 caption p. 2098
Scope:  Atari 2600

Figure: roulette, after 100,000 trials, Q-learning valued every betting action at $22.63-$22.67 (step size 1/n) and $9.58-$9.64 (1/n^0.8); every bet's expected value is −$0.053 per $1 except the "top line" at −$0.079; walk-away worth $0
Owner:  van Hasselt 2010, Section 4.1 and footnote 1, p. 6
Scope:  171 actions (170 bets plus walk-away), synchronous updates, γ = 0.95, 10 experiments

Figure: grid world true value of the start state's best action = 5γ^4 − Σ_{k=0}^{3} γ^k ≈ 0.36; rewards −12 or +10 per non-terminating step, +5 at the goal; optimal average reward per step +0.2
Owner:  van Hasselt 2010, Section 4.2, p. 7
Scope:  3×3 grid, 4 actions, γ = 0.95, 10,000 experiments

Figure: CartPole value ceiling at γ = 0.99: 1/(1 − γ) = 100; discounted return of a 500-step episode: 99.343; γ^500 = 0.00657
Owner:  arithmetic, printed by the researcher's env_check.py run (below); the ceiling also appears in the previous lesson
Scope:  +1 per step

Figure: previous lesson, DQN (buffer 50,000, C = 250): start-state estimate 104.0 at step 50,000 (mean of 5 seeds); peak per run 104 mean [98, 109]; late return 439 [363, 500]
Owner:  dqn-replay-and-target-networks, output of uv run removals.py
Scope:  5 seeds, evaluations every 2,500 steps, 5 greedy episodes each; late return is the mean of the last 4 evaluations

Figure: previous lesson, start-state estimate series for DQN (buffer 50,000, C = 250), mean of 5 seeds, steps 2,500 to 50,000 by 2,500: 6.1, 16.1, 25.9, 34.8, 43.0, 49.9, 56.0, 61.4, 66.7, 71.4, 76.1, 80.9, 85.2, 88.3, 91.6, 94.4, 97.3, 98.7, 101.7, 104.0
Owner:  dqn-replay-and-target-networks, output of uv run removals.py
Scope:  as above

Figure: CartPole-v1 in gymnasium 1.4.0: max_episode_steps 500; reward_threshold 475.0; theta_threshold_radians 0.20944 (12.0°); x_threshold 2.4; start state uniform in ±0.05; always-left from reset(seed=0) terminates after 11 steps with reward 1.0 on the terminating step; a hand policy (push toward angle + 0.5 × angular velocity) truncates at 500; with max_episode_steps=2000 the same policy terminates at step 582
Owner:  researcher run of env_check.py in /tmp/claude-0/rl-researcher/, 2026-12-01 (Python 3.11.18, gymnasium 1.4.0, torch 2.15.0+cpu, numpy 2.4.6)
Scope:  one environment instance; seeds as stated

Figure: torch 2.15.0 CPU wheel download 199.8 MiB
Owner:  uv's download log in the same run
Scope:  Linux x86_64, CPython 3.11
```

## Limits

- Van Hasselt 2010 states the single estimator's bias in Section 2.1 without a theorem or lemma number. The numbered proof is "Lemma 1" of the separate supplementary file, which shares its number with the paper's double-estimator Lemma 1. A citation should name the supplement or the section, not "Lemma 1" alone.
- No primary owns E[max] ≥ max E. I did not open Jensen 1906, Brown 1974, Harrison and March 1984, Capen, Clapp and Campbell 1971, Thaler 1988 or Van den Steen 2004. The page can derive the inequality in one line and cite van Hasselt 2010 Section 2 for its role in Q-learning and Thrun and Schwartz 1993 as the first statement for Q-learning.
- The book does not state how many actions B has. The authors' Lisp code uses 10, and so does the Python reimplementation. A writer who builds the example should say the count is their choice, or cite the authors' code.
- No primary reports Double DQN on CartPole. Every published overestimation measurement for Double DQN in this record is on Atari or on synthetic fits. The only CartPole evidence is the course's own DQN output (small overestimation at 50,000 steps) and the researcher pilot under Contradictions, item 17. On 10 seeds, the pilot did not show a reliable Double DQN reduction at either 50,000 or 100,000 steps.
- Nothing in this record establishes why the CartPole start-state estimates keep rising past 100 under the Double DQN target. The pilot ruled out the two networks almost always agreeing on the best next action (they differ for 10-19% of sampled next states). It did not test correlated errors between the online and target networks, a longer copy period, or the previous lesson's update-drift mechanism.
- The Double DQN target equation is unnumbered in both versions. Cite it as "the Double DQN target, p. 2097".
- Figure 3 of van Hasselt et al. 2016 prints no estimate or true-value numbers. Any number the page takes from it would be read off a plot.
- The AAAI proceedings PDF has no appendix. Theorem 1's proof, Theorem 2 and the hyperparameters come from arXiv v3.
- Smith and Winkler's publisher page refused a scripted request (403). I read the paper in a full copy of the published PDF and recorded the DOI.
- The CPU index has no macOS x86_64 wheel for torch 2.15.0, so the previous lesson's header will not install on an Intel Mac. This is inherited, not new to this lesson.
- I reconstructed dqn.py's indentation from the `nb history --show` text, which strips it, to run the import check. The reconstruction reproduced the previous lesson's first printed line exactly, but I did not compare it byte for byte with the published listing.
- I did not check `sarsa-and-q-learning` or `epsilon-greedy-exploration` for tabular listings the Example 6.7 code could import. The brief named only the DQN lesson.

## Source assets

```text
Asset: Figure 6.5, Sutton and Barto 2nd ed., p. 135 (PDF page 157 of RLbook2020.pdf): "% left actions from A" against episodes 1-300 for Q-learning (red) and Double Q-learning (green), with the dashed 5% "optimal" line and the inset MDP (A, B, left/right, N(−0.1, 1))
Shows: the tabular case the lesson starts from: Q-learning's early surge toward left and its slow decline that stays above 5%, against Double Q-learning near the optimum. The inset doubles as a diagram of the MDP.
Crop:  keep both axes with their labels, the 5% dashed line and its label, both curve labels and the inset; omit the caption text (cite it instead). The book is CC BY-NC-ND 2.0, so reproduce it unaltered.

Asset: Figure 3, top row, van Hasselt, Guez and Silver 2016, p. 2098: value estimates for DQN (orange) and Double DQN (blue) on Alien, Space Invaders, Time Pilot and Zaxxon, each with straight lines at its final policy's true discounted value
Shows: the comparison the CartPole experiment repeats: a value-estimate learning curve against a flat line for the policy's measured discounted return, for both targets.
Crop:  keep the four top-row panels, the y-axis label "Value estimates", the x-axis "Training steps (in millions)" and the four legend labels in the Zaxxon panel; omit the middle and bottom rows unless the page discusses score collapse.

Asset: Figure 1, van Hasselt, Guez and Silver 2016, p. 2096: bars of single-update bias against number of actions (2 to 1024), max_a Q(s, a) − V_*(s) in orange against Q'(s, argmax_a Q(s, a)) − V_*(s) in blue
Shows: the single estimator's bias grows with the number of actions while the double estimator's stays near zero, for independent standard-normal errors.
Crop:  keep both legend entries, the y-axis "error" and the x-axis "number of actions"; the caption's error model must be stated beside it.

Asset: Algorithm 1, van Hasselt 2010, p. 5
Shows: the tabular Double Q-learning update as printed, with the selecting and evaluating tables in lines 6-7 and 9-10.
Crop:  the whole algorithm box, lines 1-13.

Asset: van Hasselt 2010, Figure 2, p. 7: grid-world reward per step (top row) and max_a Q(S, a) in the start state (bottom row) for Q-learning and Double Q-learning, with the dotted true value
Shows: in the bottom row Q-learning's estimate sits above the dotted true value and Double Q-learning's below it, the downward bias in a run.
Crop:  keep both rows, both step-size columns, the legend and the 3×3 grid diagram with S and G.

Asset: Smith and Winkler 2006
Shows: None found that carries this lesson's argument better than prose.

Asset: Thrun and Schwartz 1993, Figure 1, p. 3
Shows: None found: the figure's panels (a)-(c) do not render in the CMU PDF; only the caption is present.

Asset: Gymnasium Cart Pole page
Shows: None found beyond the environment animation, which the previous lesson already covers.

Asset: van Hasselt 2011 thesis, Figure 4.1, p. 95
Shows: None found: a four-box line drawing of the same MDP without Example 6.7's parameters; Figure 6.5's inset shows it with them.

Asset: arXiv 1509.06461v3 appendix; the book's Lisp code; Fujimoto et al. 2018; uv documentation; PyTorch index and PyPI listings
Shows: None found.
```

## Discarded

```text
https://faculty.fuqua.duke.edu/~jes9/bio/The_Optimizers_Curse.pdf: returned a Duke faculty directory page, not the paper.
https://jimsmith.host.dartmouth.edu/wp-content/uploads/2022/04/pds_correction.pdf: 403; it corrects Smith and Winkler's Figure 3 simulation numbers, which this lesson does not use.
https://incompleteideas.net/book/RLbook2020.pdf (https): self-signed certificate; the same file over http is recorded instead.
https://gymnasium.farama.org/environments/classic_control/cart_pole/ (unversioned): same text as the v1.4.0 page, but the unversioned page will change with later releases, so the versioned page is recorded.
```
