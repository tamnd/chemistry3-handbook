"""T2, Chapter 1, fig:stw-check-where-is-the-flux. A profile with a hill, a valley and a straight part, and four places on it."""

from _t2 import GREY, MOLECULES, SUGAR, says, words
from _t2_01 import MARK, graph, math, page

from chb.figlib import FULL, figure

def curve(x):
    if x <= 6:
        return 2.6 + 1.4 * math.cos(math.pi * (x - 2) / 4)
    if x <= 7.5:
        return 1.2 + 0.15 * (x - 6) ** 2
    return 1.2 + 0.15 * 2.25 + 0.45 * (x - 7.5)


@figure("t2-01-check-where-is-the-flux", size=(FULL, 2.75), kind="graph",
        alt="A curve of concentration against the place. P is on the top of a hill, Q on the steep fall behind it, R at the bottom of "
            "a valley, and S on a straight part that climbs gently to the right.")
def views(c):
    page(c, FULL, 2.75)
    g = graph(c, (1.2, 1.4, 12.4, 5.7), (0, 11), (0, 4.4), [], [], "", "concentration")
    words(c, 12.4, 1.0, "place", pos="left")
    c.path([g(k / 20, curve(k / 20)) for k in range(0, 215)], color=MOLECULES, width=2.0)
    for name, x, dx, dy in (("P", 2, 0, 0.35), ("Q", 4, 0.35, 0.12), ("R", 6, 0, -0.4), ("S", 9, -0.1, 0.38)):
        u, v = g(x, curve(x))
        c.circle((u, v), 0.1, fill=SUGAR, color=SUGAR, width=0.6, layer=MARK)
        words(c, u + dx, v + dy, name, colour=SUGAR)
        c.segment((u, v - (0.65 if name == "R" else 0.1)), (u, 1.4), color=GREY, width=0.5, dash="dashed")
    says(c, 13.2, 0.3, "invented")
