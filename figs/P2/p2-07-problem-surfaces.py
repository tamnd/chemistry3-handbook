"""P2, Chapter 7, fig:cat-problem-surfaces. Three surfaces from above: nearly empty, full of CO, full of oxygen."""

import random

from chb.figlib import FULL, elements, figure

COLOURS = "real"
CASES = ((3, 3), (59, 2), (2, 59))                     # places with CO and with O, of 64
assert all(co + ox <= 64 for co, ox in CASES)


@figure("p2-07-problem-surfaces", size=(FULL, 2.1), panels=3, kind="particles",
        alt="Three squares of 64 places on a metal from above. (a) 3 places hold CO, 3 hold oxygen and 58 are empty. (b) 59 hold CO, "
            "2 hold oxygen and 3 are empty. (c) 2 hold CO, 59 hold oxygen and 3 are empty.")
def problem_surfaces(*panels):
    for k, (c, (co, ox)) in enumerate(zip(panels, CASES, strict=True)):
        what = ["C"] * co + ["O"] * ox + [None] * (64 - co - ox)
        random.Random(k + 11).shuffle(what)
        for i, s in enumerate(what):
            p = (i % 8, i // 8)
            if s:
                elements.atom(c, p, s, 0.42, "none")
            else:
                c.circle(p, 0.42, color="muted", width=0.4, fill="light")
