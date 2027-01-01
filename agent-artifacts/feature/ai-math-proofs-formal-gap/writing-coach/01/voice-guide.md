# Voice guide: feature/ai-math-proofs-formal-gap (01)

## How this piece should sound

This is a short, visual-led explanatory feature for technical readers who know what a proof is and may not know what Lean, a formal statement or the repository's Comparator step checks. The register is a working mathematician explaining to a colleague in another field: level, exact, unhurried, and never selling. The reader is treated as someone who can follow a precise distinction once it is drawn, so draw it once in exact words and keep using those words. "Formalized", "machine-checked", "stated in Lean" and "proved" are different claims; pick one term per idea, as Tao holds "rigorous" and "post-rigorous" steady through his piece.

Where the material calls for it, say what a check establishes and what it leaves open in the same breath, the way Dijkstra puts presence and absence side by side in one sentence. The gap between a formal statement and the conjecture as mathematicians state it can be explained by a concrete instance rather than by adjectives; Scholze's "99.9% sure is not enough" shows how a confidence level can be stated plainly by the person holding it. Degrees of certainty belong to whoever asserts them, and the piece can attribute them that precisely.

Tao's taxonomy of errors shows how to describe mistakes without drama: what kind of error, how it is caught, what it does downstream. If the repository's own record of a withdrawal or an unformalized result figures in the piece, it can be described in that tone, neither as scandal nor as footnote. Keep Dijkstra's precision and drop his polemic; this article judges coverage, never the truth of any claimed theorem, and its charts carry the numbers while the prose says what each level on them means.

## Peter Scholze, "Liquid tensor experiment"

Source: https://xenaproject.wordpress.com/2020/12/05/liquid-tensor-experiment/

> "— with this theorem, the hope that the condensed formalism can be fruitfully applied to real functional analysis stands or falls. I think the theorem is of utmost foundational importance, so being 99.9% sure is not enough."

Checked: https://xenaproject.wordpress.com/2020/12/05/liquid-tensor-experiment/ (raw HTML via curl), retrieved 2027-01-01
He states a level of confidence as a number and then says why it is insufficient for this particular theorem. The stakes are his own and he names them in the first person, with no appeal to general principle.

> "— I spent much of 2019 obsessed with the proof of this theorem, almost getting crazy over it. In the end, we were able to get an argument pinned down on paper, but I think nobody else has dared to look at the details of this, and so I still have some small lingering doubts."

Checked: same URL, retrieved 2027-01-01
The distinction between "pinned down on paper" and checked by someone else is made through plain narrative. The admission of doubt is specific about its cause: nobody else has read the details.

> "Let me not say much about the proof in Lecture 9 — you can look for yourself — but to note that as indicated in b), it is a very delicate argument fighting with estimates against homological algebra. There is a hierarchy of implicit constants that have to be chosen, and you have to do it in exactly the right order."

Checked: same URL, retrieved 2027-01-01
He explains why an argument is fragile by naming the mechanism (constants chosen in order) in the field's own words. The aside "you can look for yourself" treats the reader as able to check.

## Terence Tao, "There's more to mathematics than rigour and proofs"

Source: https://terrytao.wordpress.com/career-advice/theres-more-to-mathematics-than-rigour-and-proofs/

> "The point of rigour is not to destroy all intuition; instead, it should be used to destroy bad intuition while clarifying and elevating good intuition. It is only with a combination of both rigorous formalism and good intuition that one can tackle complex mathematical problems; one needs the former to correctly deal with the fine details, and the latter to correctly deal with the big picture."

Checked: https://terrytao.wordpress.com/career-advice/theres-more-to-mathematics-than-rigour-and-proofs/ (raw HTML via curl), retrieved 2027-01-01
Each tool is assigned a precise job, and the sentence structure keeps the two jobs parallel so the reader can see the division. Tao's even-handedness is visible: he refuses to rank one above the other.

> "Mathematicians at the rigorous stage of development can still make formal errors because they have not yet perfected their formal understanding, or are unable to perform enough “sanity checks” against intuition or other rules of thumb to catch, say, a sign error, or a failure to correctly verify a crucial hypothesis in a tool.  However, such errors can usually be detected (and often repaired) once they are pointed out to them."

Checked: same URL, retrieved 2027-01-01
Errors are classified by cause and by how they get caught, with ordinary examples like a sign error. The tone is diagnostic, not accusatory, which is the voice of someone who has made such errors.

> "(In contrast, when unchecked by a solid intuition, once an error is introduced in an argument by a pre-rigorous or rigorous mathematician, it is possible for the error to propagate out of control until one is left with complete nonsense at the end of the argument.)"

Checked: same URL, retrieved 2027-01-01
A consequence is traced step by step to its end state in one sentence. Putting it in parentheses shows his habit of keeping the qualification close to the claim it qualifies.

## Edsger W. Dijkstra, "On the cruelty of really teaching computing science" (EWD 1036)

Source: https://www.cs.utexas.edu/~EWD/transcriptions/EWD10xx/EWD1036.html

> "Besides the notion of productivity, also that of quality control continues to be distorted by the reassuring illusion that what works with other devices works with programs as well. It is now two decades since it was pointed out that program testing may convincingly demonstrate the presence of bugs, but can never demonstrate their absence."

Checked: https://www.cs.utexas.edu/~EWD/transcriptions/EWD10xx/EWD1036.html (raw HTML via curl), retrieved 2027-01-01
The second sentence states exactly what a kind of check can and cannot establish, with the two halves set against each other. His impatience shows in "reassuring illusion", which is the polemical part this article leaves aside.

> "But such mechanisms are the exception, and the vast majority of our mechanisms are viewed as analogue devices whose behaviour is over a large range a continuous function of all parameters involved: if we press the point of the pencil a little bit harder, we get a slightly thicker line, if the violinist slightly misplaces his finger, he plays slightly out of tune."

Checked: same URL, retrieved 2027-01-01
An abstract property (continuity) is carried down to two physical instances a reader has felt. The examples are homely and exact, which is Dijkstra's taste.
