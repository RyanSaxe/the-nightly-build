# researcher brief: reinforcement-learning/one-step-actor-critic (01)

Inputs:
- `editorial-direction.md` (artifact root): standing directions, including the lesson template and the series prompt
- `commission.md` (artifact root): the topic, the one idea and the sources the page will use

Output: `researcher/01/evidence.md` in the artifact root

Work from these inputs. Do not tour the repository, the Git history or the archive for background. Where something you need is missing, ask me.

The page cites little. Establish, with locators: (1) Sutton and Barto 2nd ed. §13.5, the one-step actor-critic algorithm as boxed (its update order, step sizes, the I discount factor), and the text's statement about the bias that bootstrapping introduces; (2) whether Barto, Sutton and Anderson 1983 introduced the actor-critic architecture and what its "adaptive critic element" computed, from the paper itself; (3) one source, if any, that states the condition under which a learned critic leaves the policy gradient unbiased (e.g. Sutton et al. 2000's compatible function approximation, or Konda and Tsitsiklis), only so the writer can say in one sentence where that condition is taught later or what it requires. Give the Go-deeper reading pointers (which section of each to read). Record a stable URL for each (the incompleteideas.net copy of the book is fine).
