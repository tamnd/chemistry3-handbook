"""T2, Chapter 1, fig:stw-twice-the-way. The ways 1, 2 and 3, and the times as tiles: 1, 4 and 9."""

from _t2 import SUGAR, WATER, words
from _t2_01 import clock, page, rect

from chb.figlib import FULL, figure


@figure("t2-01-twice-the-way", size=(FULL, 2.35), kind="graph",
        alt="Three rows. A way of 1 has one tile of time, a way of 2 has a square of four tiles, a way of 3 has a square of nine "
            "tiles.")
def views(c):
    page(c, FULL, 2.35)
    x = 0.9
    s = 1.12
    for k in (1, 2, 3):
        c.arrow((x, 0.95), (x + k * s, 0.95), color=WATER, width=2.0)
        words(c, x + k * s / 2, 0.45, f"{k} mm", colour=WATER)
        for i in range(k):
            for j in range(k):
                rect(c, x + i * s + 0.03, 1.35 + j * s + 0.03, x + (i + 1) * s - 0.03, 1.35 + (j + 1) * s - 0.03, colour=SUGAR, fill=SUGAR, k=0.75)
                words(c, x + (i + 0.5) * s, 1.35 + (j + 0.5) * s, "16")
        words(c, x + k * s / 2, 1.35 + k * s + 0.3, f"{k * k} × 16 min", colour=SUGAR)
        x += k * s + (1.6 if k == 1 else 1.7)
    words(c, 0.5, 5.5, "each tile is 16 minutes", pos="right", colour=SUGAR)
    assert [round(clock(k * 1e-3) / clock(1e-3)) for k in (1, 2, 3)] == [1, 4, 9]
