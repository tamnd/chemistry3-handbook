"""F1, Chapter 2, fig:lgs-between-the-marks. One step of the ruler of powers of ten, with the numbers from 1 to 10."""

import math

from _f1_02 import GREEN, PLACES, RED, VIOLET, arc, lg

from chb.figlib import FULL, figure

LONG = 19.0


@figure("f1-02-between-the-marks", size=(FULL, 1.75), kind="graph",
        alt="One step of the ruler from 1 to 10. The marks of 2, 3, 4 and so on get closer to each other: 2 is at 0.30, 3 at 0.48, 5 at "
            "0.70 and 9 at 0.95. Three equal jumps go from 1 to 2, from 2 to 4 and from 4 to 8. The middle of the step, 0.5, "
            "belongs to 3.16.")
def between_the_marks(c):
    c.segment((0, 0), (LONG, 0), color=GREEN, width=1.2)
    for i, p in enumerate(PLACES):
        c.tick((LONG * p, 0), (0, 1), length=7, color=GREEN, width=1.0)
        c.label((LONG * p, 0), str(i + 1), pos="above", gap=6)
    c.segment((0, -2.0), (LONG, -2.0), color="muted", width=0.8)
    for i in range(11):
        c.tick((LONG * i / 10, -2.0), (0, 1), length=5, color="muted", width=0.8)
        c.label((LONG * i / 10, -2.0), f"{i / 10:.1f}", pos="below", size="footnotesize", gap=4, tick=True)
    c.text((LONG / 2, -3.4), "the place in the step", pos="center", gap=0)
    for a, b in ((1, 2), (2, 4), (4, 8)):
        arc(c, LONG * lg(a), LONG * lg(b), 1.1, 1.15)
        c.label((LONG * (lg(a) + lg(b)) / 2, 2.25), r"\times 2", pos="above", color=RED, gap=2)
    assert math.isclose(lg(math.sqrt(10)), 0.5)
    c.segment((LONG / 2, 0.15), (LONG / 2, -2.0), color=VIOLET, width=1.1, dash="dashed")
    c.label((LONG / 2, -0.95), "3.16", pos="left", color=VIOLET, gap=4)
