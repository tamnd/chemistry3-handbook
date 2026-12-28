"""Check question: a layer of salt with four faults."""

from _m2_vac import *

S = 0.70


@figure("m2-09-check-find-four", size=(3.96, 2.35), aspect="auto", kind="drawing",
        alt="A layer of salt with ten columns and six rows. Four things are not as they should be: an empty chloride place at the lower left, a bromide ion on a chloride place at the upper left, a sodium ion between four other ions at the right, and an empty sodium place at the lower right.")
def find(c):
    page(c, 3.96, 2.35)
    at = layer(c, 1.85, 1.05, 10, 6, S, faults={(2, 1): None, (3, 4): "Br-", (8, 2): None}, between={(6.5, 3.5): "Na+"})
    note(c, 9.9, 0.2, "one layer of an ideal crystal of salt")
