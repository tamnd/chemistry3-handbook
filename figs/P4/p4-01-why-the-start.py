"""P4, Chapter 1, fig:rat-why-the-start. One flask at the start, with two kinds, and later, with four kinds and a warmer liquid."""

import random

from _p4_01 import FORMED, FULL, HIDDEN, USED, WATER, page, tint

from chb.figlib import figure


def kind(c, x, y, k, r=0.13):
    if k == "A":
        c.circle((x, y), r, n=36, color=USED, width=0.9, fill=USED)
    elif k == "B":
        c.circle((x, y), r, n=36, color=USED, width=1.1, fill="white")
    elif k == "P":
        c.path([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], closed=True, color=FORMED, width=0.9, fill=FORMED)
    else:
        c.path([(x - r * 1.2, y - r), (x + r * 1.2, y - r), (x, y + r * 1.2)], closed=True, color=HIDDEN, width=1.0, fill=tint(HIDDEN, 0.5))


def flask(c, x, kinds, seed, warm):
    y, w, h = 0.75, 1.55, 2.0
    c.path([(x - w, y), (x + w, y), (x + w, y + h), (x - w, y + h)], closed=True, color=None, fill=tint(WATER, 0.85))
    c.segment((x - w, y + h), (x + w, y + h), color=WATER, width=0.7)
    c.path([(x - w, y + 3.0), (x - w, y), (x + w, y), (x + w, y + 3.0)], width=1.1)
    rnd, cells = random.Random(seed), [(i, j) for i in range(6) for j in range(4)]
    rnd.shuffle(cells)
    for k, (i, j) in zip(kinds, cells, strict=False):
        kind(c, x - w + 0.32 + 0.41 * i + rnd.uniform(-0.05, 0.05), y + 0.3 + 0.44 * j + rnd.uniform(-0.05, 0.05), k)
    u, top = x + 1.18, y + 3.5                              # a thermometer
    c.path([(u - 0.09, y + 0.5), (u + 0.09, y + 0.5), (u + 0.09, top), (u - 0.09, top)], closed=True, width=0.7, fill="white")
    c.circle((u, y + 0.42), 0.16, n=36, width=0.7, fill="#BE123C")
    c.path([(u - 0.045, y + 0.5), (u + 0.045, y + 0.5), (u + 0.045, warm), (u - 0.045, warm)], closed=True, color=None, fill="#BE123C")


@figure("p4-01-why-the-start", size=(FULL, 2.05), kind="particles",
        alt="Two vessels with a thermometer. At the start the liquid holds only dots of A and rings of B, and the list beside it has two "
            "lines. An hour later it holds a few dots of A and rings of B, squares of a product and triangles of something in "
            "between. The thermometer stands higher, and the list has five lines.")
def start(c):
    page(c, FULL, 2.05)
    flask(c, 1.7, "A" * 9 + "B" * 9, 3, 2.35)
    flask(c, 8.3, "AAABBB" + "P" * 9 + "III", 5, 3.35)
    c.text((1.7, 0.3), "at the start", pos="center")
    c.text((8.3, 0.3), "an hour later", pos="center")
    rows = (("A", "A"), ("B", "B"))
    for x, more in ((3.6, ()), (10.2, (("P", "product"), ("I", "in between"), ("T", "warmer?")))):
        for i, (k, words) in enumerate((*rows, *more)):
            y = 3.45 - 0.52 * i
            if k == "T":
                c.circle((x + 0.13, y), 0.12, n=36, width=0.7, fill="#BE123C")
            else:
                kind(c, x + 0.13, y, k)
            (c.label if k in "AB" else c.text)((x + 0.42, y), "\\text{" + words + "}" if k in "AB" else words, pos="right", gap=0)
