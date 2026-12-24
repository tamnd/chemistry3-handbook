"""F6, Chapter 2, fig:alc-emblem. A riddle in the style of old books, made for this page."""

from _f6_02 import FULL, GOLD, GREY, INK, WATER, figure, page, smooth, tint


def bird(c, x, y, s, turn=1):
    """A bird in flight, from the side."""
    q = lambda pts: [(x + turn * s * u, y + s * v) for u, v in pts]
    c.polygon(q(smooth([(-0.9, 0.0), (-0.3, 0.12), (0.3, 0.22), (0.62, 0.3), (0.8, 0.22), (0.95, 0.16), (0.72, 0.1), (0.4, -0.12), (-0.2, -0.16), (-0.9, 0.0)])), color=INK, fill="white", width=1.0)
    c.polygon(q(smooth([(0.2, 0.15), (-0.1, 0.75), (-0.6, 1.05), (-0.45, 0.6), (-0.3, 0.1)])), color=INK, fill="#E5E7EB", width=1.0)


@figure("f6-02-problem-emblem", size=(FULL * 0.8, 2.8), aspect="auto", kind="drawing",
        alt="A lion lies at the bottom of a pot. Above it a bird flies up under a cold sky with stars, turns, and on the other side of a wall rain falls from the sky into a bowl.")
def emblem(c):
    page(c, FULL * 0.8, 2.8)
    c.rounded_rect(0.1, 0.1, 10.7, 7.0, 0.05, color=INK, width=1.4)
    c.polygon([(0.2, 5.6), (10.6, 5.6), (10.6, 6.9), (0.2, 6.9)], color=None, fill="#24365C")
    for x, y in ((0.9, 6.3), (2.1, 6.6), (3.3, 6.1), (4.6, 6.55), (5.7, 6.2), (7.0, 6.6), (8.3, 6.15), (9.6, 6.5)):
        c.polygon([(x, y + 0.13), (x + 0.035, y + 0.035), (x + 0.13, y), (x + 0.035, y - 0.035), (x, y - 0.13), (x - 0.035, y - 0.035), (x - 0.13, y), (x - 0.035, y + 0.035)],
                  color=None, fill="#F5F7FB")
    c.polygon([(6.1, 0.2), (6.7, 0.2), (6.7, 4.3), (6.1, 4.3)], color="#A65F46", fill="#E4CFC8", width=1.0)
    for k in range(1, 10):
        c.segment((6.1, 0.2 + 0.41 * k), (6.7, 0.2 + 0.41 * k), color="#A65F46", width=0.5)
        c.segment((6.3 + 0.2 * (k % 2), 0.2 + 0.41 * k), (6.3 + 0.2 * (k % 2), 0.2 + 0.41 * (k - 1)), color="#A65F46", width=0.5)
    pot = smooth([(1.0, 3.1), (0.75, 1.9), (1.2, 0.6), (3.0, 0.3), (4.8, 0.6), (5.25, 1.9), (5.0, 3.1)])
    c.polygon(pot, color="#B9785A", fill=tint("#B9785A", 0.75), width=1.8)
    # the lion: a body, a mane, a head seen from the side without eyes, two paws and a tail
    c.path(smooth([(1.75, 1.0), (1.35, 1.4), (1.5, 1.95), (1.25, 2.2)]), color="#9A6A08", width=2.0)
    c.circle((1.25, 2.25), 0.13, color="#9A6A08", fill="#9A6A08", width=0.4)
    c.polygon(smooth([(1.6, 0.75), (1.6, 1.35), (2.4, 1.65), (3.4, 1.6), (3.7, 1.0), (3.6, 0.7), (1.6, 0.7)]), color="#9A6A08", fill=tint(GOLD, 0.35), width=1.1)
    c.polygon(smooth([(3.3, 0.72), (4.4, 0.72), (4.5, 0.95), (3.5, 1.05), (3.3, 0.72)]), color="#9A6A08", fill=tint(GOLD, 0.35), width=1.0)
    c.circle((3.65, 1.75), 0.62, color="#9A6A08", fill="#C28F0E", width=1.1)
    c.polygon(smooth([(3.6, 1.45), (3.55, 2.0), (3.95, 2.15), (4.2, 1.85), (4.55, 1.7), (4.5, 1.42), (4.0, 1.35), (3.6, 1.45)]), color="#9A6A08", fill=tint(GOLD, 0.45), width=1.0)
    bird(c, 2.7, 3.9, 0.95)
    c.path(smooth([(3.75, 4.35), (4.6, 5.0), (5.6, 5.3), (6.8, 5.3), (7.8, 5.0)]), color=GREY, width=1.2, arrow="->", dash="dashed")
    for i in range(7):
        for j in range(4):
            x, y = 7.35 + 0.38 * i + 0.12 * (j % 2), 4.7 - 0.85 * j - 0.22 * (i % 3)
            c.segment((x, y), (x - 0.07, y - 0.32), color=WATER, width=1.4)
    c.polygon([(7.1, 1.15), (10.1, 1.15), (9.5, 0.3), (7.7, 0.3)], color="#475569", fill="#E5E7EB", width=1.2)
    c.polygon([(7.18, 1.03), (10.02, 1.03), (9.8, 0.72), (7.4, 0.72)], color=None, fill=tint(WATER, 0.55))
