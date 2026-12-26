"""P7, Chapter 12, fig:pou-check-which-crossing. Four answers around one crossing."""

from _p7 import page
from _p7_12 import CEILING, MARK, current, rest

from chb.figlib import figure

W = 4.24
E = rest(CEILING)
RINGS = {"A": (E, CEILING / 2, "right"), "B": (rest(CEILING / 2), CEILING / 2, "left"), "C": (rest(CEILING * 2), CEILING * 2, "right"), "D": (rest(CEILING / 2), CEILING, "left")}


@figure("p7-12-check-which-crossing", size=(W, 2.9), kind="graph",
        alt="The rising line of iron and the level line of oxygen cross at a full point, -0.453 volts and 21.6. Four rings: A straight below the point at half the current, B down on the iron "
            "line at half the current, C up on the iron line at twice the current, D to the left on the oxygen line.")
def check(c):
    page(c, W, 2.9)
    f = current(c, (1.6, 1.2, 10.2, 6.4), xr=(-0.6, -0.3), xt=(-0.6, -0.5, -0.4, -0.3), yr=(0, 2), yt=(0, 1, 2))
    p = f.lines(c, left=-0.6, right=-0.3)
    c.circle(p, 0.12, fill="ink", layer=MARK)
    for name, (e, j, side) in RINGS.items():
        q = f.at(e, j)
        c.circle(q, 0.12, color="accent", width=1.3, fill="white", layer=MARK)
        c.text(q, r"\textbf{" + name + "}", pos={"A": "right", "B": "below right", "C": "below right", "D": "above left"}[name], gap=6)
        assert side
