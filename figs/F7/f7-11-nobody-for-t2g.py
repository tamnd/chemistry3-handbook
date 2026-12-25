"""F7, Chapter 11, fig:oct-nobody. The orbital xy among six balls: each ball in its plane meets as much plus as minus."""


from _f7_11 import FLAT4, MIRROR, balls, d_cloud, edges, page, paint, spot3, sticks

from chb.figlib import FULL, figure


@figure("f7-11-nobody-for-t2g", size=(FULL, 2.6), kind="orbital",
        alt="Left: the clover leaf xy among six balls. Its four lobes point between the balls. Right: the same from above. Each of the four balls stands between a plus lobe and a minus lobe. A dashed mirror line goes along x through two balls, and exchanges the lobes.")
def two(c):
    page(c, FULL, 2.6)
    v = (28, 20, 1.75, (3.3, 3.4))
    paint(edges(c, v) + sticks(c, v, metal=False) + balls(c, v, r=0.15) + d_cloud(c, v, "xy", 0.85, size=""))
    v = (90, 90, 2.1, (9.9, 3.4))
    a, b = spot3((-1.35, 0, 0), v)[0], spot3((1.35, 0, 0), v)[0]
    paint(sticks(c, v, FLAT4, metal=False) + balls(c, v, FLAT4, r=0.27) + d_cloud(c, v, "xy", 0.95, size=""))
    c.segment(a, b, color=MIRROR, width=1.4, dash="dashed")
    for p, n in (((1.5, 0, 0), "x"), ((0, 1.42, 0), "y")):
        c.label(spot3(p, v)[0], n, pos="center", size="small", color="mutedtext")
    c.text((9.9, 0.3), "seen from above", size="small", color="mutedtext")
    c.text((12.15, 2.35), "mirror", size="small", color=MIRROR)
