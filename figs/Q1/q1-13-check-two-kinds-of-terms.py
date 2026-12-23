"""Q1, Chapter 13, fig:scf-check-terms. Four electrons in three orbitals, for a question."""
from _q1_13 import electron, page

from chb.figlib import figure


@figure("q1-13-check-two-kinds-of-terms", size=(3.7, 1.5), kind="drawing",
        alt="Three orbitals as short lines at three heights. The lowest one, a, has two electrons with opposite spins, up and down. The next one, b, has one electron with spin up. The highest one, c, has one electron with spin up.")
def four(c):
    page(c, 3.7, 1.5)
    for y, name, spins in ((0.45, "a", (True, False)), (1.75, "b", (True,)), (2.65, "c", (True,))):
        c.segment((3.4, y), (5.9, y), width=1.4)
        c.label((3.0, y), name, pos="center")
        for i, up in enumerate(spins):
            electron(c, 4.65 + (0.5 * (i - 0.5) if len(spins) == 2 else 0), y + 0.36, up=up, h=0.55)
