"""F7, Chapter 10, fig:cmb-check-triangle. Four patterns on the hydrogen atoms of ammonia."""

from _f7_10 import beads, page, polar

from chb.figlib import FULL, figure

SETS = {"A": (1, 1, 1), "B": (-1, -1, 2), "C": (1, -1, 0), "D": (1, 1, 0)}


@figure("f7-10-check-which-combination", size=(FULL, 1.55), kind="drawing",
        alt="Four triangles from above with the atoms 1, 2 and 3. Pattern A: 1, 1, 1. Pattern B: minus 1, minus 1, 2. Pattern C: 1, minus 1, 0. Pattern D: 1, 1, 0.")
def which(c):
    page(c, FULL, 1.55)
    for k, (name, values) in enumerate(SETS.items()):
        at = (1.5 + 3.4 * k, 1.85)
        beads(c, at, 0.88, values)
        for j in range(3):
            c.text(polar(1.52, 120 * j, at), str(j + 1), size="small", color="mutedtext")
        c.text((at[0] - 1.2, 3.4), name)
