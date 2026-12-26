"""O2, Chapter 9, fig:bnz-word. Four meanings of one word."""

import numpy as np
from _o2_09 import BRICK, CENTRE, OUT, PLUS, WRONG, filling, ladder, page, panel, polygon_levels, sticks, words

from chb.figlib import FULL, figure, tint

H = 1.95


@figure("o2-09-what-aromatic-meant", size=(FULL, H), aspect="auto", kind="story",
        alt="Four pictures in a row. A smell: a drop of resin with three waves over it. A family, from 1855: a ring of benzene with a bond to anything. A count, from 1931: three full levels with six "
            "electrons. A magnetic test, today: a ring between two poles of a magnet.")
def word(c):
    page(c, FULL, H)
    top = (("a smell", "long ago"), ("a family", "1855"), ("a count", "1931"), ("a magnetic test", "today"))
    xs = [1.65 + 3.387 * k for k in range(4)]
    for x, (name, year) in zip(xs, top, strict=True):
        panel(c, x - 1.55, 0.75, x + 1.55, 4.1)
        words(c, x, 4.5, name)
        words(c, x, 0.35, year, "muted")
    x = xs[0]
    t = np.linspace(0, 2 * np.pi, 50)
    s = (1 - np.cos(t)) / 2
    c.path(np.stack([x + 0.75 * np.sin(t) * np.sqrt(s) * 1.1, 2.45 - 1.35 * s], axis=1), color=OUT, width=1.1, closed=True, fill=tint(OUT, 0.55), layer=1)
    for k in (-1, 0, 1):
        h = np.linspace(0, 1, 30)
        c.path(np.stack([x + 0.5 * k + 0.12 * np.sin(2 * np.pi * h), 2.75 + 0.95 * h], axis=1), color="muted", width=1.1)
    x = xs[1]
    p = sticks(c, x - 0.15, 2.3, 6, (0, 2, 4), bondlength=0.85, width=1.3, fill=BRICK)
    c.path([p[1], p[1] + np.array([0.52, 0.3])], color="ink", width=1.3)
    lv = polygon_levels(6)
    ladder(c, xs[2], 2.45, lv, filling(lv, 6), 0.6, 0.7, 0.2, CENTRE, 0.4)
    x = xs[3]
    for s, name, colour in ((1, "S", PLUS), (-1, "N", WRONG)):
        a, b = 2.42 + s * 1.0, 2.42 + s * 1.5
        c.rounded_rect(x - 1.0, min(a, b), x + 1.0, max(a, b), 0.05, fill=tint(colour, 0.7), color=colour, width=0.9, layer=1)
        words(c, x, (a + b) / 2, f"${{\\mathrm{{{name}}}}}$", colour)
    for d in (-0.8, 0.8):
        c.path([(x + d, 1.5), (x + d, 3.34)], color="muted", width=1.0, arrow="->")
    a = np.linspace(0, 2 * np.pi, 7)
    c.path(np.stack([x + 0.55 * np.cos(a), 2.42 + 0.17 * np.sin(a)], axis=1), color="ink", width=1.6, fill=tint(BRICK, 0.8), closed=True)
