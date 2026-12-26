"""F7, Chapter 8, fig:wig-check-who-stays. Xenon tetrafluoride and four of its moves, for the check."""

from _f7 import INVERSION, axis, colour, page, plane
from _f7_08 import SQUARE, ball_and_stick, in_model

from chb.figlib import FULL, figure

FOUR = (("C4", "C_4"), ("C2'", "C_2'"), ("i", "i"), ("sh", r"\sigma_\mathrm{h}"))


@figure("f7-08-check-who-stays", size=(FULL, 2.0), kind="drawing",
        alt="A flat square molecule of xenon tetrafluoride four times. First with an upright axis C4 through the xenon atom. Then with the axis C2 with one line through two fluorine atoms. Then with a ring in the colour of the inversion around the xenon atom. Last with the mirror sigma h in the plane of the molecule.")
def four(c):
    page(c, FULL, 2.0)
    for k, (name, word) in enumerate(FOUR):
        x = 1.75 + 3.33 * k
        v = (28, 30, 0.62, (x, 2.3))
        more = []
        if name == "C4":
            more = axis(c, in_model((0, 0, 1)), 4, *v, half=2.0, clear=0.45)
        if name == "C2'":
            more = axis(c, in_model((0, 1, 0)), 2, *v, half=2.45, clear=0.45)
        if name == "sh":
            more = plane(c, in_model((0, 0, 1)), *v, half=2.05, up=(1, 0, 0))
        ball_and_stick(c, v, ("Xe", *"FFFF"), SQUARE, [(0, i) for i in (1, 2, 3, 4)], more=more, size=0.95)
        if name == "i":
            at = v[3]
            c.circle(at, 0.4, color=INVERSION, width=1.6)
        c.label((x, 4.65), word, pos="center", color=colour(name))
