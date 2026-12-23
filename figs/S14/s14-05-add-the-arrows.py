"""S14, Chapter 5, fig:une-add-the-arrows. Two equal arrows with four angles between them, and their sum."""

import math

import numpy as np
from _s14_05 import MARK, page, stick, vec, words
from chb.figlib import FULL, figure, tint

ONE = 1.5
FOUR = (180, 150, 120, 90)
SUMS = [2 * ONE * math.cos(math.radians(a / 2)) for a in FOUR]
assert [f"{s:.1f}" for s in SUMS] == ["0.0", "0.8", "1.5", "2.1"]


@figure("s14-05-add-the-arrows", size=(FULL, 2.7), kind="drawing",
        alt="Four pictures of a molecule with a middle atom and two equal neighbours, with an angle of 180, 150, 120 and 90 degrees. Under each one its two arrows "
            "stand tip to tail with their sum: 0, 0.8, 1.5 and 2.1 debye.")
def add(c):
    page(c, FULL, 2.7)
    k = 0.72                                       # centimetres for 1 D in the walk
    for i, (angle, total) in enumerate(zip(FOUR, SUMS, strict=True)):
        x, a = 1.75 + 3.33 * i, math.radians(angle / 2)
        o = np.array([x, 5.55])
        us = [np.array([s * math.sin(a), -math.cos(a)]) for s in (-1, 1)]
        for u in us:
            stick(c, o, o + 1.2 * u)
            c.circle(o + 1.2 * u, 0.24, fill="white", color="ink", width=0.9)
        c.circle(o, 0.3, fill=tint("#4B5563", 0.5), color="ink", width=0.9)
        c.label((x, 6.35), rf"{angle}^\circ", pos="center")
        start = np.array([x, 3.35 if total > 0.1 else 2.5])
        off = np.array([0, 0.2]) if total < 0.1 else np.zeros(2)
        mid = start + k * ONE * us[0]
        vec(c, start + off, mid + off)
        vec(c, mid - off, mid - off + k * ONE * us[1])
        if total > 0.1:
            c.arrow(start, start + (0, -k * total), color=MARK, width=3.0)
        c.circle(start + off, 0.08, fill="ink", color=None)
        words(c, (x, 0.95), f"{total:.1f} D" if total > 0.1 else "0 D", colour=MARK)
    words(c, (6.75, 0.35), "the sum of two arrows of 1.5 D", size="footnotesize")
