# Voice guide: feature/cohen-lenstra-5-torsion (01)

## How this piece should sound

The register is that of a mathematician explaining a colleague's new theorem
to people who took algebra and analysis courses and then went into other work.
Readers with mathematics and CS degrees can hold a definition in their heads
for five minutes; they do not need class groups replaced by a metaphor, and
they will notice if the piece goes soft on what was actually proved. Klarreich's
sensitivity piece shows the standard: she names Boolean functions, sensitivity
and query complexity by their real names, defines each in one sentence, and
then runs a single worked instance (the loan application) through them. Where
the material allows, the Cohen–Lenstra prediction and the 5-torsion statement
can be handled the same way: the term, a one-line definition, then a concrete
case small enough to check by hand.

State exactly what the theorem covers and where it stops. Howlett gives the
Kakeya conjecture as "a set's Minkowski dimension must be three" and then says
in plain terms what that number means and what the four-dimensional case
leaves open. If this result is conditional, partial, restricted to a family of
fields, or an average rather than a pointwise statement, the reader with a
degree wants that said in the sentence that states the result, not in a
closing caveat.

Place the result in its field through the reduction or the earlier step it
builds on, as Klarreich does with Gotsman and Linial and Howlett does with
Wolff's 2.5 bound. Named mathematicians, years and the specific prior bound
give a reader something to hold; "a long-standing question" gives nothing.

For the thread on how the human and the AI system divided the work, Tao's
pilot-project post is the model of tone: concrete about which tasks are
routine and which are hard, plain about verification, and neither excited nor
dismissive. Say what each party did, how it was checked, and what remains the
mathematician's judgment, at the level of detail the sources support. Quotation
from the people involved is useful where it states a fact or a reaction, as
Mathieu's "uh-oh" does; it should not carry the explanation.

## Erica Klarreich, "Decades-Old Computer Science Conjecture Solved in Two Pages" (Quanta Magazine)

Source: https://www.quantamagazine.org/mathematician-solves-computer-science-conjecture-in-two-pages-20190725/

> "If your application gets denied, you might wonder whether you could have changed the outcome by lying on a single question — perhaps, by claiming that you earn more than $50,000 when you really don’t. If that lie would have flipped the outcome, computer scientists say that the Boolean function is “sensitive” to the value of that particular bit. If, say, there are seven different lies you could have told that would have each separately flipped the outcome, then for your loan profile, the sensitivity of the Boolean function is seven."

Checked: https://www.quantamagazine.org/mathematician-solves-computer-science-conjecture-in-two-pages-20190725/ (raw HTML via curl), retrieved 2026-12-05
The definition arrives inside a single worked case and ends on a number, so a reader can compute the quantity before being told its formal name. Klarreich keeps the technical term in quotation marks and the example everyday; the precision is not lost to the analogy.

> "In 1992, Craig Gotsman, now of the New Jersey Institute of Technology, and Nati Linial of Hebrew University figured out that proving the sensitivity conjecture can be reduced to answering a simple question about cubes of different dimensions: If you choose any collection of more than half the corners of a cube and color them red, is there always some red point that is connected to many other red points? (Here, by “connected,” we mean that the two points share one of the outer edges of the cube, as opposed to being across a diagonal.)"

Checked: same URL, retrieved 2026-12-05
The history is told as a mathematical reduction with names and a year, and the reduced question is stated precisely enough to attempt. The parenthesis is the writer anticipating exactly the ambiguity a mathematically trained reader would raise.

> "When Huang’s paper landed in Mathieu’s inbox, her first reaction was “uh-oh,” she said. “When a problem has been around 30 years and everybody has heard about it, probably the proof is either very long and tedious and complicated, or it’s very deep.” She opened the paper expecting to understand nothing."

Checked: same URL, retrieved 2026-12-05
A specialist's reaction is used as evidence about the proof's length and depth, not as praise. The last sentence is Klarreich's own, short and dry.

## Joseph Howlett, "'Once in a Century' Proof Settles Math's Kakeya Conjecture" (Quanta Magazine)

Source: https://www.quantamagazine.org/once-in-a-century-proof-settles-maths-kakeya-conjecture-20250314/

> "Even the Kakeya set that overlaps the most has to take up some space, Fefferman found. That minimum volume depends on how thick the tubes are. Mathematicians quantify the relationship between the tubes’ thickness and the volume of the set using a number called the Minkowski dimension. The smaller the Minkowski dimension, the more you can reduce the set’s volume by thinning the tubes slightly."

Checked: https://www.quantamagazine.org/once-in-a-century-proof-settles-maths-kakeya-conjecture-20250314/ (raw HTML via curl), retrieved 2026-12-05
Four short sentences build the invariant from the picture already on the page, and the last one tells the reader which direction of the number means what. Howlett keeps the field's term and explains what it measures rather than replacing it.

> "Fortunately, Wang and Zahl didn’t have to start from zero. Tom Wolff proved in 1995 that no three-dimensional Kakeya set has a Hausdorff or Minkowski dimension below 2.5. But they needed a way to prove that a dimension between 2.5 and, say, 2.500001, was also impossible. Then they could repeat that argument to get a bound of 2.500002, and so on."

Checked: same URL, retrieved 2026-12-05
The proof strategy is described through actual numbers, so the induction is visible without being named. The prior result is credited with its author, year and exact bound.

> "In 2014, Larry Guth, a mathematician at the Massachusetts Institute of Technology, had proved that any counterexample to the Kakeya conjecture needed to be “grainy.” In a grainy set, there are many small 3D sections where lots of tubes overlap. Each of these “grains” is about one tube thick and a few times wider, but not nearly as long, with many tubes passing through it lengthwise."

Checked: same URL, retrieved 2026-12-05
A technical notion is introduced by what it rules out and then given dimensions a reader can picture. The writer trusts the reader with a structural statement about counterexamples.

## Terence Tao, "A pilot project in universal algebra to explore new ways to collaborate and use machine assistance?" (What's new)

Source: https://terrytao.wordpress.com/2024/09/25/a-pilot-project-in-universal-algebra-to-explore-new-ways-to-collaborate-and-use-machine-assistance/

> "Traditionally, mathematics research projects are conducted by a small number (typically one to five) of expert mathematicians, each of which are familiar enough with all aspects of the project that they can verify each other’s contributions. It has been challenging to organize mathematical projects at larger scales, and particularly those that involve contributions from the general public, due to the need to verify all of the contributions; a single error in one component of a mathematical argument could invalidate the entire project."

Checked: same URL (raw HTML via curl), retrieved 2026-12-05
Tao states the constraint on collaboration as verification, with a concrete number of people, before saying anything about tools. The parenthetical figure is a working mathematician's habit of quantifying even an aside.

> "For related reasons, it is also challenging to incorporate assistance from modern AI tools into a research project, as these tools can “hallucinate” plausible-looking, but nonsensical arguments, which therefore need additional verification before they could be added into the project."

Checked: same URL, retrieved 2026-12-05
The limitation of AI tools is stated as a matter-of-fact property with its consequence, in one sentence and without alarm. The scare quotes on "hallucinate" show a mathematician borrowing another field's word with some reserve.

> "Some existing automated proving tools for equational logic, such as Prover9 and Mace4 (for obtaining implications and anti-implications respectively), could then be used to handle most of the remaining “easy” cases (though some work may be needed to convert the outputs of such tools into Lean). The remaining “hard” cases could then be targeted by some combination of human contributors and more advanced AI tools."

Checked: same URL, retrieved 2026-12-05
The division of labour is set out by naming each tool and what it produces, and by sorting the work into easy and hard cases. The hedges ("most of", "some work may be needed") are specific about what is uncertain.
