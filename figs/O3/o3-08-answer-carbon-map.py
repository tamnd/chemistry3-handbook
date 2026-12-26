"""O3, Chapter 8, fig:kie-answer-map. The chain of the problem with the effects of the model."""

from _o3_08 import FULL, chain, figure, page
@figure("o3-08-answer-carbon-map", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="The chain of five carbon atoms with X on C2 and H on C3. The effects are 1.001 at C1, 1.035 at C2, 1.024 at C3, 1.000 at C4 and 1.000 at "
            "C5. C2 and C3 are marked.")
def answer_map(c):
    page(c, FULL, 2.2)
    chain(c, ("1.001", "1.035", "1.024", "1.000", "1.000"))
