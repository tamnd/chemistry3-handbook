"""F7, Chapter 11, fig:oct-three-fold. The turn by 120 degrees: a ring of three leaves, and a pair that mixes."""

from _f7_11 import TURN, axes, d_cloud, page, paint, polar

from chb.figlib import FULL, figure


@figure("f7-11-three-fold-turn-of-d", size=(FULL, 2.9), kind="orbital",
        alt="Left: the three clover leaves xy, yz and xz stand in a ring, with an arrow from each to the next one. Right: the clover leaf x squared minus y squared goes under the same turn to the leaf y squared minus z squared. This leaf is written as minus one half of x squared minus y squared and minus one half of z squared.")
def ring(c):
    page(c, FULL, 2.9)
    c.text((0.9, 7.0), "the three", size="small", color="mutedtext")
    c.text((6.9, 7.0), "the pair", size="small", color="mutedtext")
    mid = (3.15, 3.55)
    for k, n in enumerate(("xy", "yz", "xz")):
        at = polar(2.0, 90 - 120 * k, mid)
        v = (28, 20, 0.95, at)
        paint(axes(c, v, 1.2, off=0.16) + d_cloud(c, v, n, 1.05))
        c.label(polar(3.05, 90 - 120 * k + (0 if k == 0 else (-16 if k == 1 else 16)), mid) if k else (at[0] + 1.35, at[1] + 0.75), n, pos="center")
        a, b = polar(2.05, 90 - 120 * k - 42, mid), polar(2.05, 90 - 120 * k - 76, mid)
        c.arrow(a, b, color=TURN, width=1.5)
    v = (28, 20, 1.0, (8.1, 5.0))
    paint(axes(c, v, 1.2, off=0.16) + d_cloud(c, v, "x2", 1.08))
    c.label((8.1, 3.45), "x^2-y^2", pos="center", size="small")
    c.arrow((9.55, 5.0), (10.55, 5.0), color=TURN, width=1.5)
    v = (28, 20, 1.0, (12.0, 5.0))
    paint(axes(c, v, 1.2, off=0.16) + d_cloud(c, v, "y2-z2", 1.08))
    c.label((12.0, 3.45), "y^2-z^2", pos="center", size="small")
    y = 1.75
    c.label((7.0, y), r"=\;-\tfrac12", pos="center")
    v = (28, 20, 0.85, (8.6, y))
    paint(axes(c, v, 1.2, words=False) + d_cloud(c, v, "x2", 1.08))
    c.label((10.3, y), r"-\;\tfrac12", pos="center")
    v = (28, 20, 0.85, (11.85, y))
    paint(axes(c, v, 1.2, words=False) + d_cloud(c, v, "z2", 1.08))
    c.label((8.6, 0.35), "x^2-y^2", pos="center", size="small")
    c.label((11.85, 0.35), "2z^2-x^2-y^2", pos="center", size="small")
