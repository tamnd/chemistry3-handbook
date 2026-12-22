"""F2, Chapter 7, fig:cry-rust. Clips that were taken out dry, and clips after a night in salt water."""

import random

from _f2_07 import SAND, STEEL, clip, dots, tint

from chb.figlib import WIDE, figure

RUST = "#A6501E"


@figure("f2-07-rust-in-the-water", size=(WIDE, 1.9), panels=2, kind="drawing",
        alt="Left: three clean paper clips on a sheet of paper. Right: a dish with brown water and brown sand on its ground, and three clips in it with rust spots.")
def rust(a, b):
    for c in (a, b):
        c.view(-6.4, 6.4, -0.8, 6.4)
        c.segment((-6.0, -0.12), (6.0, -0.12), color=STEEL, width=2.4)
    a.path([(-5.0, 0.4), (4.4, 0.4), (5.2, 5.2), (-4.2, 5.2)], closed=True, fill="white", color="muted", width=0.9)
    spots = ((-2.6, 2.6, 25), (0.3, 2.9, -20), (3.0, 2.5, 70))
    for x, y, t in spots:
        clip(a, (x, y), 0.95, t)
    b.path([(-5.3, 4.0), (-4.4, 0.05), (4.4, 0.05), (5.3, 4.0)], closed=True, fill=tint(RUST, 0.72), color=None)
    b.path([(-4.68, 1.3), (-4.4, 0.05), (4.4, 0.05), (4.68, 1.3)], closed=True, fill=tint(SAND, 0.4), color=None)
    dots(b, lambda x, y: True, (-4.2, 4.2, 0.2, 1.2), 110, 0.08, 4)
    b.segment((-5.3, 4.0), (5.3, 4.0), color=RUST, width=0.8)
    b.path([(-5.6, 5.4), (-4.4, 0.05), (4.4, 0.05), (5.6, 5.4)], width=1.3)
    rnd = random.Random(9)
    for x, y, t in ((-2.7, 1.9, 80), (0.2, 2.1, 100), (2.8, 1.9, 75)):
        clip(b, (x, y), 0.95, t, "#6B4A3A")
        for _ in range(7):
            b.circle((x + rnd.uniform(-1.3, 1.3), y + rnd.uniform(-0.4, 0.4)), 0.13, fill=RUST, color=None)
