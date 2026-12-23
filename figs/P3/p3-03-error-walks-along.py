"""P3, Chapter 3, fig:tab-walk. The error of a formation value against the number of carbon atoms."""

import math

from _p3_03 import HEAT, STOCK, grey, page, physics, words

from chb.figlib import FULL, figure

EACH, W0 = 0.13, 0.04                                    # carbon dioxide and water, kJ/mol, cox1989
JESSUP = 0.32
DOTS = ((0, 0.35, "ammonia", "right"), (1, 0.17, "carbon monoxide", "below"), (7, math.hypot(7 * EACH, JESSUP), "benzoic acid", "above"))


@figure("p3-03-error-walks-along", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The error in kJ/mol against the number of carbon atoms, from 0 to 10. A straight line goes up by 0.13 for each carbon atom, to 1.3 at ten. Dots: "
            "ammonia at 0 carbon atoms and 0.35, carbon monoxide at 1 and 0.17, benzoic acid at 7 and 0.96.")
def walk(c):
    page(c, FULL, 2.9)
    assert round(DOTS[2][1], 2) == 0.96
    f = physics.Frame(c, (0, 10.6), (0, 1.5), box=(1.2, 1.15, 13.0, 6.6))
    f.axes("", "", "", "", xticks=range(11), yticks=(0, 0.5, 1.0, 1.5))
    c.segment(tuple(f(0, 0)), tuple(f(10, 10 * EACH)), color=HEAT, width=1.8)
    for n in range(1, 11):
        c.segment(tuple(f(n - 1, (n - 1) * EACH)), tuple(f(n, (n - 1) * EACH)), color=HEAT, width=0.6)
        c.segment(tuple(f(n, (n - 1) * EACH)), tuple(f(n, n * EACH)), color=HEAT, width=0.6)
    words(c, *(f(9.3, 9 * EACH) + (0.75, -0.75)), "$+0.13$ for each", HEAT, pos="center")
    for x, y, name, pos in DOTS:
        c.circle(tuple(f(x, y)), 0.1, n=24, fill=STOCK, color=None)
        c.text(tuple(f(x, y)), r"\strut " + name, pos=pos, color=STOCK, gap=5) if pos != "below" else c.text(tuple(f(x, y) + (0.35, -0.42)), r"\strut " + name, pos="right", color=STOCK, gap=0)
    grey(c, 0.1, 7.0, "error of the formation value, in kJ/mol", pos="right")
    words(c, 7.0, 0.35, "carbon atoms in the molecule")
