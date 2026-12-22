"""P2, Chapter 7, fig:cat-crowding. Two kinds of guests on the same places: the rate has a peak.

The model of the text with o = 1. The boxes have 64 places, filled by chance with the shares of the model."""

import random

from _p2_07 import MARK, meet, shares

from chb.figlib import FULL, elements, figure
from chb.figlib import physics as pl

COLOURS = "real"
CASES = ((0.2, "few"), (2, "best"), (20, "crowded"))
FULLNESS = {b: tuple(round(64 * s) for s in shares(b, 1)[:2]) for b, _ in CASES}
assert FULLNESS == {0.2: (6, 29), 2: (32, 16), 20: (58, 3)}
BEST = meet(2, 1)
PART = {b: meet(b, 1) / BEST for b, _ in CASES}
assert [round(PART[b], 2) for b, _ in CASES] == [0.33, 1.0, 0.33], PART


@figure("p2-07-crowding", size=(FULL, 2.2), kind="particles",
        alt="Left: a graph of the rate against the amount of carbon monoxide. It rises steeply, has a peak at 2, and falls slowly; at "
            "20 it is a third of the peak. Right: three surfaces from above with 64 places. Few: 6 with CO and 29 with oxygen. "
            "Best: 32 with CO and 16 with oxygen. Crowded: 58 with CO and 3 with oxygen.")
def crowding(c):
    g = pl.Frame(c, (0, 22), (0, 1.1), box=(0, 0, 11, 8))
    g.axes(x="b", y="", xticks=(0, 2, 10, 20), yticks=(0, 0.5, 1), grid=False)
    xs = [x / 20 for x in range(441)]
    g.curve((xs, [meet(x, 1) / BEST for x in xs]), color=MARK)
    for b, name in CASES:
        g.point(b, PART[b], color=MARK, r=2.2)
        c.text((b / 2, PART[b] * 8 / 1.1), name, pos="right" if b <= 2 else "above", gap=6)
    c.text((0, 8.3), "rate, best = 1", pos="above right", gap=4)
    for k, (b, name) in enumerate(CASES):
        rnd = random.Random(k + 1)
        co, ox = FULLNESS[b]
        what = ["C"] * co + ["O"] * ox + [None] * (64 - co - ox)
        rnd.shuffle(what)
        x0 = 14 + 9.3 * k
        for i, s in enumerate(what):
            p = (x0 + i % 8, i // 8 + 0.9)
            if s:
                elements.atom(c, p, s, 0.42, "none")
            else:
                c.circle(p, 0.42, color="muted", width=0.4, fill="white")
        c.text((x0 + 3.5, -0.4), name, pos="center", gap=0)
        c.text((x0 + 3.5, 9.3), f"{co} CO, {ox} O", pos="center", gap=0, color="muted")
