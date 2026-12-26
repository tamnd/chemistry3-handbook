"""T1, Chapter 11, Section 5. How far the two answers can swing when a number of the plant is known only roughly."""

import math

from _t1 import page, tint, words
from _t1_11 import BASE, NH3, ROUND, plant

from chb.figlib import FULL, figure

H = 3.0
KNOWN = (("feed", 0.01, "fresh gas"), ("share", 0.10, "one pass"), ("out", 0.10, "leaves"), ("argon", 0.20, "argon"))
SWING = {}
for _key, _u, _ in KNOWN:
    _lo, _hi = plant(**{_key: BASE[_key] * (1 - _u)}), plant(**{_key: BASE[_key] * (1 + _u)})
    SWING[_key] = [100 * abs(b - a) / m for a, b, m in zip(_lo[:2], _hi[:2], plant())]
assert [round(SWING[k][1]) for k in ("feed", "share", "out", "argon")] == [2, 21, 4, 4]
assert SWING["share"][0] < 2.6 and SWING["argon"][0] < 0.5


@figure("t1-11-what-to-measure-first", size=(FULL, H), kind="drawing",
        alt="A field with four columns, the numbers of the plant with how well they are known: fresh gas to 1 percent, one pass to 10 percent, what leaves to 10 percent, argon to 20 percent. Two rows: what you want to know. In the row of the ammonia the first three discs are small and about equal, and the one of the argon is tiny. In the row of the recycle the disc of the one pass is by far the largest.")
def way(c):
    page(c, FULL, H)
    rows = ((4.3, "ammonia", NH3), (1.7, "recycle", ROUND))
    words(c, 0.2, 7.05, ["you know it to"], pos="right", gap=0, colour="mutedtext")
    words(c, 0.2, 5.6, ["you want to"], pos="right", gap=0, colour="mutedtext")
    words(c, 0.2, 5.2, ["know the"], pos="right", gap=0, colour="mutedtext")
    c.segment((0.2, 6.1), (13.2, 6.1), color="muted", width=0.9)
    c.segment((0.2, 3.15), (13.2, 3.15), color="light", width=0.8)
    for y, name, colour in rows:
        words(c, 0.2, y, name, pos="right", gap=0, colour=colour)
    for k, (key, u, name) in enumerate(KNOWN):
        x = 4.0 + 2.6 * k
        words(c, x, 7.05, name)
        words(c, x, 6.55, f"{100 * u:.0f} percent", colour="mutedtext")
        for (y, _, colour), v in zip(rows, SWING[key]):
            r = 0.27 * math.sqrt(v)
            c.circle((x, y), r, color=colour, width=1.1, fill=tint(colour, 0.5))
            if r > 0.9:
                words(c, x, y, f"{v:.0f}", colour="ink")
            else:
                words(c, x + r + 0.12, y, f"{v:.0f}" if v > 3 else f"{v:.1f}", pos="right", gap=0, colour=colour)
    words(c, 7.9, 0.15, "how far the answer can swing, in percent", colour="mutedtext")
