"""T2, Chapter 1, fig:stw-slope-and-flux. A hill of concentration, its slope at three places, and the arrow of the flux under each."""

from _t2 import GREY, MOLECULES, SUGAR, flux, words
from _t2_01 import MARK, graph, math, page

from chb.figlib import FULL, figure

S = 2.0
hill = lambda x: math.exp(-x * x / 2 / S / S)                      # noqa: E731
fall = lambda x: x / S / S * hill(x)                               # noqa: E731


@figure("t2-01-slope-and-flux", size=(FULL, 3.0), kind="graph",
        alt="A curve like a hill. At the top the line that touches it is level and there is no arrow. On the steep side the line is "
            "steep and the arrow of the flux is long. Far out the line is gentle and the arrow is short.")
def views(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.0, 2.5, 12.6, 6.5), (-1.2, 8), (0, 1.12), [], [], "", "concentration")
    words(c, 12.6, 2.15, "place", pos="left")
    c.path([g(x / 20, hill(x / 20)) for x in range(-24, 161)], color=MOLECULES, width=2.0)
    for x, half, name in ((0, 0.9, "slope zero"), (2.0, 1.0, "steep"), (4.8, 0.95, "gentle")):
        y = hill(x)
        c.segment(g(x - half, y + fall(x) * half), g(x + half, y - fall(x) * half), color=SUGAR, width=1.4)
        c.circle(g(x, y), 0.09, fill=SUGAR, color=SUGAR, width=0.6, layer=MARK)
        u = g(x, 0)[0]
        c.segment(g(x, y), (u, 1.6), color=GREY, width=0.6, dash="dashed")
        words(c, u + (0.0 if x == 0 else 0.35), g(x, y)[1] + 0.32, name, pos="center" if x == 0 else "right", colour=SUGAR)
        if x:
            flux(c, (u, 1.4), (u + 8.2 * fall(x), 1.4), "molecules", width=1.6)
            words(c, u, 0.85, "large flux" if x == 2.0 else "small flux", pos="right", colour=MOLECULES)
        else:
            c.circle((u, 1.4), 0.09, fill=MOLECULES, color=MOLECULES, width=0.6)
            words(c, u, 0.85, "flux zero", colour=MOLECULES)
