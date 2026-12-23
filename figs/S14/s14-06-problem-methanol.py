"""S14, Chapter 6, fig:shp-problem-methanol. Three drawings of methanol by three students."""

import math

import numpy as np
from _s14 import page
from _s14_06 import dashes, letter, plain, wedge

from chb.figlib import FULL, figure

COLOURS = "real"
KIND = {"plain": plain, "wedge": wedge, "dash": dashes}


@figure("s14-06-problem-methanol", size=(FULL, 1.55), kind="structure",
        alt="Three drawings, A to C, of methanol. A: a flat cross at C with three H and an O on plain lines, and a bend at O. B: at C two plain "
            "lines, to O and to H, and a wedge and dashes on the other side; C, O and H stand on one line. C: at C two plain lines, "
            "and the wedge and the dashes lie between them; there is a bend at O.")
def methanol(c):
    page(c, FULL, 1.55)
    b = 1.12
    sets = {"A": ([(90, "plain"), (180, "plain"), (-90, "plain")], -65), "B": ([(112, "plain"), (205, "dash"), (243, "wedge")], 0),
            "C": ([(112, "plain"), (72, "dash"), (36, "wedge")], -65)}
    for (name, (ways, bend)), x in zip(sets.items(), (1.75, 6.2, 10.7), strict=True):
        at = np.array([x, 1.95])
        o = at + (b, 0)
        for a, kind in ways:
            q = at + b * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
            KIND[kind](c, at, q)
            letter(c, q, "H")
        h = o + b * np.array([math.cos(math.radians(bend)), math.sin(math.radians(bend))])
        plain(c, at, o)
        plain(c, o, h)
        for p, s in ((at, "C"), (o, "O"), (h, "H")):
            letter(c, p, s)
        c.text((x - 1.35, 3.6), rf"\textbf{{{name}}}")
