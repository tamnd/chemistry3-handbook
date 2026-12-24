"""P7, Chapter 8, fig:wal-constant-field. A straight and an invented bent way of the potential through a wall."""

from _p7 import STRUT, page, tint
from _p7_08 import FAT, water

from chb.figlib import FULL, figure


@figure("p7-08-constant-field", size=(FULL, 2.6), kind="graph",
        alt="The potential across a wall. It is flat and low inside, and flat and higher outside. In the wall two lines join the two levels: a straight one, and a "
            "dashed one that first rises steeply, then stays almost flat in the middle and rises steeply again.")
def field(c):
    page(c, FULL, 2.6)
    low, high, a, b, p, q = 1.35, 5.9, 4.4, 9.0, 2.0, 5.1
    water(c, 0.9, low, a, high)
    water(c, b, low, 12.9, high)
    c.path([(a, low), (b, low), (b, high), (a, high)], closed=True, color=None, fill=tint(FAT, 0.7))
    c.arrow((0.9, low), (0.9, high + 0.25), width=0.9)
    c.arrow((0.9, low), (13.15, low), width=0.9)
    c.text((0.8, high), r"$\varphi$", pos="left", gap=1)
    c.text((12.6, low), STRUT + "place", pos="below", gap=2)

    def bent(u):
        return 0.5 + 4 * (u - 0.5) ** 3 * (1 - 0.12) + 0.12 * (u - 0.5)

    assert abs(bent(0)) < 1e-9 and abs(bent(1) - 1) < 1e-9
    us = [k / 60 for k in range(61)]
    c.path([(a + (b - a) * u, p + (q - p) * bent(u)) for u in us], color="ink", width=1.6, dash="dashed")
    c.path([(0.9, p), (a, p), (b, q), (12.9, q)], color="accent", width=2.4)
    c.text((7.75, 4.5), STRUT + "constant field", pos=155, gap=3, color="accent")
    c.text((7.05, 3.05), STRUT + "with charges", pos="right", gap=0)
    c.text((7.05, 2.6), STRUT + "in the wall", pos="right", gap=0)
    for x, words in (((0.9 + a) / 2, "inside"), ((a + b) / 2, "wall"), ((b + 12.9) / 2, "outside")):
        c.text((x, low), STRUT + words, pos="below", gap=2)
