"""P7, Chapter 4, fig:lay-no-electron-crosses. The border before a step and after it."""

from _p7 import STRUT, electron, page
from _p7_04 import metal, plus, wet_ion

from chb.figlib import FULL, figure

BEFORE = ((3.0, 1.2, 1), (3.9, 2.2, -1), (2.95, 3.0, -1), (4.9, 3.1, 1), (3.85, 3.9, 1), (5.2, 1.4, -1), (2.95, 4.6, 1), (5.1, 4.6, -1))
AFTER = ((2.42, 1.2, -1), (2.42, 2.25, -1), (2.42, 3.4, -1), (2.42, 4.5, -1), (4.4, 1.6, 1), (4.95, 3.9, 1), (3.7, 3.0, -1), (5.2, 2.6, -1))
assert sum(s for _, _, s in BEFORE) == 0 and sum(s for _, _, s in AFTER) == -4 and len(BEFORE) == len(AFTER)


@figure("p7-04-no-electron-crosses", size=(FULL, 2.35), kind="particles",
        alt="Two pictures of a metal beside salt water. Before the step: eight electrons in the metal, and four plus and four minus ions spread in "
            "the water. After it: four electrons are left in the metal, four plus signs stand at its skin, four minus ions stand in front of "
            "them, and farther away are two plus ions and two minus ions.")
def border(c):
    page(c, FULL, 2.35)
    for x0, ions, words in ((0.3, BEFORE, "before the step"), (7.1, AFTER, "after the step")):
        c.path([(x0 + 1.9, 0.75), (x0 + 5.8, 0.75), (x0 + 5.8, 5.1), (x0 + 1.9, 5.1)], closed=True, color=None, fill="#E4EDF6")
        metal(c, x0 + 0.3, 0.75, x0 + 1.9, 5.1)
        for x, y, s in ions:
            wet_ion(c, x0 + x - (0.15 if x < 2.5 else 0), y, s)
        c.text((x0 + 3.05, 0.35), STRUT + words)
    for k in range(4):
        electron(c, 0.95, 1.3 + 1.07 * k)
        electron(c, 1.75, 1.3 + 1.07 * k)
        electron(c, 7.85, 1.3 + 1.07 * k)
        plus(c, 8.8, (1.2, 2.25, 3.4, 4.5)[k])
    c.arrow((7.9, 5.1), (7.9, 5.75), width=1.1)
    c.text((8.05, 5.55), STRUT + "four electrons left through the wire", pos="right", gap=1)
