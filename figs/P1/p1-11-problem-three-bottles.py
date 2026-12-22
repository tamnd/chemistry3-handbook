"""P1, Chapter 11, fig:sha-problem-three-bottles. The three dichlorobenzenes, for a problem."""

from _p1_11f import ring

from chb.figlib import FULL, figure


@figure("p1-11-problem-three-bottles", size=(FULL, 1.95), panels=3, kind="structure",
        alt="Three flat rings of six C, each with two Cl and four H. In (a) the two Cl are on neighbouring carbons, in (b) one "
            "carbon lies between them, in (c) they are across from each other.")
def problem_three_bottles(*panels):
    for c, second in zip(panels, (1, 2, 3), strict=True):
        ring(c, (0, 0), chlorine=(0, second), size=0.85)
        c.fixed = 1.0
