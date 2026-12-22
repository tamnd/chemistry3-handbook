"""P2, Chapter 7, fig:cat-enzyme-busy. Ten enzymes and more and more substrate: 2, 5 and 9 of them are busy.

The number of free molecules goes as 1 : 4 : 36 and the busy part is s/(1 + s) with s = 1/4, 1 and 9. The places are random."""

import random

from _p2_07 import MARK, PEROXIDE, YEAST

from chb.figlib import FULL, figure, tint

ENZYMES, W, H, BIG, DOT = 10, 10.0, 11.0, 0.95, 0.17
CASES = ((3, 0.25, "little sugar"), (12, 1.0, "some sugar"), (108, 9.0, "much sugar"))
BUSY = [round(ENZYMES * s / (1 + s)) for _, s, _ in CASES]
assert BUSY == [2, 5, 9] and [n for n, _, _ in CASES] == [round(12 * s) for _, s, _ in CASES]


def places(rnd, n, r, taken, gap):
    out = []
    while len(out) < n:
        p = rnd.uniform(r + 0.1, W - r - 0.1), rnd.uniform(r + 0.1, H - r - 0.1)
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > (r + s + gap) ** 2 for q, s in taken + [(o, r) for o in out]):
            out.append(p)
    return out


@figure("p2-07-enzyme-busy", size=(FULL, 2.4), panels=3, kind="particles",
        alt="Three boxes with ten enzymes each, drawn as brown discs with a notch. With 3 free sugar molecules, 2 enzymes hold one. "
            "With 12 free ones, 5 enzymes hold one. With 108 free ones, 9 enzymes hold one, and only one is empty.")
def enzyme_busy(*panels):
    for k, (c, (free, _, words)) in enumerate(zip(panels, CASES, strict=True)):
        rnd = random.Random(20 + k)
        c.path([(0, 0), (W, 0), (W, H), (0, H)], closed=True, color="muted", width=0.6)
        discs = places(rnd, ENZYMES, BIG, [], 0.25)
        for i, p in enumerate(discs):
            held = i < BUSY[k]
            c.circle(p, BIG, color=YEAST, width=0.9, fill=tint(YEAST, 0.45 if held else 0.85))
            slot = (p[0], p[1] + BIG * 0.62)
            c.circle(slot, DOT * 1.9, color=YEAST, width=0.7, fill="white")
            if held:
                c.circle(slot, DOT * 1.25, color=MARK, width=0.5, fill=MARK)
        for p in places(rnd, free, DOT, [(d, BIG) for d in discs], 0.06):
            c.circle(p, DOT, color=PEROXIDE, width=0.4, fill=PEROXIDE)
        c.caption = f"{words}: {BUSY[k]} of 10 busy"
