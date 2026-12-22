"""F1, Chapter 11, fig:cha-store. One place takes 0 to 3 packets from a large store, and the ways of the store fall by the same factor each time."""

from _f1_11 import HEAVY, LIGHT, MARK
from _f1_11d import one_place, shares

from chb.figlib import FULL, figure, tint


@figure("f1-11-store", size=(FULL, 2.7), kind="drawing",
        alt="Four rows. In each a small place stands beside a large store. The place has 0, 1, 2 and 3 packets. The store is described by a bar for its "
            "number of ways: 1, x, x squared and x cubed times the first number. Here each bar is half as long as the one above it.")
def store(c):
    p = one_place(1000, 1000, 3)
    assert all(abs(p[j + 1] / p[j] - 0.5) < 0.001 for j in range(3)) and shares(999, 999) * 1000 > shares(999, 1000)
    for j in range(4):
        y, w = -1.15 * j, 6.4 * 0.5 ** j
        c.path([(0, y + 0.42), (0, y - 0.42), (1.5, y - 0.42), (1.5, y + 0.42)], color="ink", width=1.0)
        for m in range(j):
            x = 0.1 + 0.46 * m
            c.polygon([(x, y - 0.36), (x + 0.38, y - 0.36), (x + 0.38, y + 0.02), (x, y + 0.02)], fill=HEAVY, color="none", width=0)
        c.rounded_rect(3.1, y - 0.42, 6.1, y + 0.42, 0.15, fill=tint(LIGHT, 0.75), color=LIGHT, width=1.0)
        c.text((4.6, y), ("all packets", "1 less", "2 less", "3 less")[j], pos="center", size="footnotesize")
        if j:
            c.arrow((3.0, y), (1.6, y), color=HEAVY, width=1.2)
        c.polygon([(6.9, y - 0.25), (6.9 + w, y - 0.25), (6.9 + w, y + 0.25), (6.9, y + 0.25)], fill=MARK, color="none", width=0)
        c.label((6.9 + w + 0.15, y), ("W_0", "x\\,W_0", "x^2\\,W_0", "x^3\\,W_0")[j], pos="right", color=MARK)
    c.text((0.75, 0.8), "one place", pos="center")
    c.text((4.6, 0.8), "store", pos="center")
    c.text((6.9, 0.8), "ways of the store", pos="right", gap=0)
