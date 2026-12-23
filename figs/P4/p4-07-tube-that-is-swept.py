"""P4, Chapter 7, fig:hit-tube. One molecule sweeps a tube with the radius d; whoever has the centre inside is hit."""

from _p4_07 import FULL, INK, ONE, OTHER, SHAPE, SMALL, ball, both, page, text, tint

from chb.figlib import FILL, figure

H, R0, Y = 1.95, 0.42, 2.55
HIT = ((4.4, 2.85), (7.7, 1.92), (10.6, 3.22))
MISS = ((5.95, 3.62), (3.0, 0.95), (9.35, 1.3), (12.2, 4.3), (8.7, 4.35))
D2 = 2 * R0
assert all(abs(y - Y) < D2 for _, y in HIT) and all(abs(y - Y) > D2 for _, y in MISS) and MISS[0][1] - R0 < Y + D2


@figure("p4-07-tube-that-is-swept", size=(FULL, H), kind="drawing",
        alt="A ball flies from left to right inside a tube whose radius is d, the full width of a ball. Three balls have their centres inside the tube and are hit. One ball reaches into the tube "
            "with its edge, but its centre is outside, and it is missed. Four others are far away.")
def tube(c):
    page(c, FULL, H)
    x0, x1 = 1.3, 13.0
    c.polygon([(x0, Y - D2), (x1, Y - D2), (x1, Y + D2), (x0, Y + D2)], fill=tint(ONE, 0.9), color=None, layer=FILL)
    for s in (-1, 1):
        c.segment((x0, Y + s * D2), (x1, Y + s * D2), color=ONE, width=0.9)
    c.arrow((x0, Y), (13.25, Y), color=ONE, width=0.8, dash="dashed")
    for x, y in HIT:
        ball(c, x, y, R0, SHAPE, centre=True)
    for x, y in MISS:
        ball(c, x, y, R0, OTHER, centre=True)
    ball(c, x0, Y, R0, ONE, 0.5, centre=True)
    both(c, (2.35, Y), (2.35, Y + D2), r"$d$", INK, 3, "right")
    text(c, 7.7, 1.02, "centre inside: hit", SHAPE, size=SMALL)
    text(c, 5.95, 4.45, "centre outside: missed", INK, size=SMALL)
    text(c, 0.15, 4.45, "it flies", ONE, "right", gap=0, size=SMALL)
    c.segment((0.85, 4.2), (1.2, 3.05), color=ONE, width=0.5)
