"""O3, Chapter 5, fig:hid-answer-three-laws. The three sets with the curves that fit them."""

from _o3_05 import page, three_laws

from chb.figlib import FULL, figure


@figure("o3-05-answer-three-laws", size=(FULL, 2.2), kind="graph",
        alt="The same three sets with their curves: a level line for U, a bend with the ceiling 4.0 for V, and a line through zero for W.")
def views(c):
    page(c, FULL, 2.2)
    three_laws(c, True)
