"""A layer with faults for a problem: which charge does it have?"""

from _m2_vac import *

S = 0.82


@figure("m2-09-problem-faulty-layer", size=(3.96, 2.65), aspect="auto", kind="drawing",
        alt="A layer of salt with ten columns and six rows. Two sodium places and one chloride place are empty, each a dashed ring. One calcium ion sits on a sodium place, a bromide ion on a chloride place, and a silver ion on a sodium place. The columns are counted from 1 at the left and the rows from 1 at the bottom.")
def layer_problem(c):
    page(c, 3.96, 2.65)
    at = layer(c, 1.35, 1.25, 10, 6, S, faults={(2, 4): None, (6, 2): None, (4, 1): None, (7, 3): "Ca2+", (1, 2): "Br-", (8, 0): "Ag+"})
    for i in range(10):
        words(c, at(i, 0)[0], 0.4, str(i + 1), colour="mutedtext")
    for j in range(6):
        words(c, 0.5, at(0, j)[1], str(j + 1), colour="mutedtext")
