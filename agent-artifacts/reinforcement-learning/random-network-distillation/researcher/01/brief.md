# researcher brief: reinforcement-learning/random-network-distillation (01)

Inputs:
- ../../editorial-direction.md — the layered direction for this lesson
- ../../commission.md — topic, one idea, case, boundaries
Output: researcher/01/evidence.md (beside this brief)

Work from these inputs. Do not tour the repository, the Git history or the archive for
background. Where something you need is missing, ask me.

The page cites little; gather only what it will use. Needed:
1. Burda, Edwards, Storkey, Klimov, "Exploration by Random Network Distillation"
   (arXiv 1810.12894 / ICLR 2019): exact locators for the method definition, the
   Section 2.2 sources of prediction error, observation and intrinsic-reward
   normalization, the two-value-head combination of intrinsic and extrinsic returns
   and its non-episodic intrinsic return, the noisy-TV discussion, and the headline
   Montezuma's Revenge figure with its compute.
2. The source that names and demonstrates the noisy-TV problem (Burda, Edwards, Pathak
   et al., "Large-Scale Study of Curiosity-Driven Learning", 2018, and/or the earlier
   origin if one clearly exists), with the locator of the demonstration.
3. Any result connecting prediction error of a fitted model to visit counts or
   pseudo-counts (Bellemare et al. 2016 pseudo-counts; any analysis of RND as a count)
   that the lesson could cite for "error stands in for 1/√N", and anything that
   contradicts it.
4. Whether the original RND code (openai/random-network-distillation) still exists and
   its key defaults (predictor proportion, gammas, coefficients) with file locators.
Record contradictions in full.
