"""P1, Chapter 9, fig:bon-pull-against-pull. Six pairs of atoms on a line of the measured share of a charge."""

import numpy as np
from _p1_09 import MARK, SHARE

from chb.figlib import FULL, figure
from chb.figlib import elements as el

COLOURS = "real"   # dark mode of the site keeps them

LINE = (("F", "F", 0.0), *((a, b, SHARE[a + b]) for a, b in (("H", "I"), ("H", "Cl"), ("H", "F"), ("Na", "Cl"), ("Li", "F"))))
RADIUS = {"H": 0.20, "F": 0.30, "Cl": 0.38, "I": 0.45, "Na": 0.40, "Li": 0.33}
PLACE = (0.0, 1.5, 3.3, 5.05, 7.2, 9.3)               # the middle of the drawing of each pair


@figure("p1-09-pull-against-pull", size=(FULL, 1.75), kind="story",
        alt="A line from zero to one hundred percent, for the share of one electron that the left atom has given to the "
            "right one. Above it six pairs of atoms with a pair of dots between them. At zero is F and F with the dots "
            "in the middle. HI is at 6, HCl at 18, HF at 41, NaCl at 79 and LiF at 84 percent, and the dots move more "
            "and more to the atom on the right.")
def pull_against_pull(c):
    c.view(-0.75, 10.75, -0.85, 2.6)
    c.path([(0, 0), (10, 0)], width=1.1)
    for k in (0, 25, 50, 75, 100):
        c.segment((k / 10, 0.1), (k / 10, -0.1), width=0.8)
        c.label((k / 10, -0.1), str(k), pos="below", gap=2)
    c.text((8.75, -0.62), "percent of one charge", pos="center", size="small")
    for (a, b, share), x in zip(LINE, PLACE, strict=True):
        ra, rb = RADIUS[a], RADIUS[b]
        left, right = np.array([x - 0.12 - ra, 1.6]), np.array([x + 0.12 + rb, 1.6])
        at = x + (0.12 + rb) * share / 100
        c.segment((share / 10, 0.0), (at, 0.8), color="muted", width=0.6)
        c.point((share / 10, 0), r=2.2, color=MARK)
        for place, name, r in ((left, a, ra), (right, b, rb)):
            el.atom(c, place, name, r=r, show="none")
            c.label((place[0], 1.17), f"\\mathrm{{{name}}}", pos="below", gap=0, size="footnotesize")
        for s in (-1, 1):
            c.point((at, 1.6 + 0.07 * s), r=1.5)
        c.text((x, 2.35), f"{round(share)} \\%", pos="center", size="small")
