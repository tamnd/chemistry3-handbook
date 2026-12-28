"""B3, Chapter 3, fig:pkg-from-above. The middles of the 147 pairs of entry 1KX5, seen along the axis of the winding, with their numbers."""

import math

from _b3 import DNA, PROTEIN, page, tint
from _b3_01 import lines, panel, words
from _b3_03 import path
from chb.figlib import FULL, figure


@figure("b3-03-bead-from-above", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="Two circles, each with one half of the thread, seen along the axis of the bead. The first half runs from pair minus 73 to pair 0, the second half from 0 to pair 73. Each covers a little less than one turn. Pair 0 lies at the same place in both.")
def above(c):
    page(c, FULL, 3.1)
    _, pairs, protein = path()
    k, mid = 0.53, 3.95
    for x0, x1, low, high, title, side in ((0.1, 6.65, -73, 0, "the first half: −73 to 0", 1), (6.8, 13.35, 0, 73, "the second half: 0 to 73", -1)):
        panel(c, x0, 0.1, x1, 7.75)
        x = (x0 + x1) / 2
        words(c, x, 7.35, title)
        def at(u, v, x=x):
            return x + k * v, mid + k * u
        for *_, u, v, _ in protein:
            if math.hypot(u, v) > 3.6:           # the tails
                continue
            c.circle(at(u, v), 0.12, fill=tint(PROTEIN, 0.8), color=None)
        run = [(n, u, v) for n, u, v, _ in pairs]
        c.path([at(u, v) for _, u, v in run], color=tint(DNA, 0.75), width=7)
        half = [(int(n), u, v) for n, u, v in run if low <= float(n) <= high]
        c.path([at(u, v) for _, u, v in half], color=DNA, width=7)
        for n, u, v in half:
            r = math.hypot(u, v)
            if n % 10 == 0 or abs(n) == 73:
                c.circle(at(u, v), 0.075, fill="white", color=DNA, width=0.6)
                if abs(n) == 70:
                    continue
                out = 5.2 if abs(n) != 73 else r + 0.9
                words(c, *at(u / r * out, v / r * out), f"{n}".replace("-", "−"))
        c.segment(at(-0.25, 0), at(0.25, 0), color="ink", width=1.0)
        c.segment(at(0, -0.25), at(0, 0.25), color="ink", width=1.0)
        words(c, x, 0.42, "one step of 10 pairs is 46 degrees" if side > 0 else "it lies behind the first half")
