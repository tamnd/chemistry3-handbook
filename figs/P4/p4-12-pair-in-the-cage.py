"""P4, Chapter 12, fig:cro-cage. Two partners in a ring of water molecules."""

from _p4_12 import HIDDEN, UNDER, WIDE, crowd, lines, math, page, partner, round_pair, water, way

from chb.figlib import figure

R = 0.42


@figure("p4-12-pair-in-the-cage", size=(WIDE, 2.55), kind="particles",
        alt="A blue ball A and a rose ball B touch each other in the middle of a crowd of grey water balls. The balls of the ring next to them are darker "
            "and nearly touch each other. No gap in the ring is as wide as a partner.")
def cage(c):
    page(c, WIDE, 2.55)
    a, b = (4.4, 3.25), (5.3, 3.25)
    x0, y0, x1, y1 = 0.7, 0.25, 9.0, 6.25
    ring = round_pair(a, b, 0.45 + R + 0.04, 8, 0.04)
    for q in crowd((x0, y0, x1, y1), R, fixed=[(*q, R) for q in (*ring, a, b)], seed=21, spread=1.02, shake=0.35):
        water(c, *q, R, k=0.88, width=0.5)
    for q in ring:
        water(c, *q, R, k=0.55, width=1.0)
    partner(c, *a, "A", 0.44)
    partner(c, *b, "B", 0.44)
    gaps = [math.dist(u, v) - 2 * R for u, v in zip(ring, ring[1:] + ring[:1], strict=True)]
    assert min(gaps) > 0 and max(gaps) < 0.3, gaps
    c.text((9.25, 5.3), "water", pos="right", gap=0, color="muted")
    way(c, (9.2, 5.3), (8.7, 5.2), layer=UNDER)
    lines(c, 9.25, 3.45, "the cage", pos="right", color=HIDDEN)
    far = max(ring, key=lambda q: q[0])
    way(c, (9.2, 3.4), (far[0] + R, far[1]), color=HIDDEN)
