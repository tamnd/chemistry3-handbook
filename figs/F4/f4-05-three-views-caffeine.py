"""F4, Chapter 5, fig:ske-three-views. Caffeine as white needles, as molecules and as a skeleton."""

import math

from _f4_skel import skeleton, sticks

from chb.figlib import FULL, figure, molecules, style
from chb.figlib import chem as ch

COLOURS = "real"
W, H = 4.1, 4.2
CAFFEINE = molecules.structure("structures/caffeine.yaml")
NEEDLES = ((0.95, 1.35, 20), (1.35, 1.5, 65), (1.6, 1.3, -12), (1.9, 1.65, 38), (2.15, 1.35, 4), (2.4, 1.75, -40), (2.7, 1.45, 58),
           (2.95, 1.3, -18), (1.55, 1.85, 8), (2.15, 2.1, -10), (1.85, 1.45, -55), (2.5, 1.3, 28), (3.3, 1.3, 14), (2.0, 1.95, 72))


@figure("f4-05-three-views-caffeine", size=(FULL, 2.2), panels=3, kind="three-views",
        alt="Three views of caffeine. What you see: a small heap of white needles on a dish. What the particles do: a model of one "
            "molecule from above, with two rings, and the same model from its edge, where it is flat. What the symbols say: the "
            "skeleton of caffeine, with lines, four letters N and two letters O.")
def three_views_caffeine(see, do, symbols):
    ch.three_views(see, do, symbols, frame=False)
    for c in (see, do, symbols):
        c.view(0, W, 0, H)
        c.path([(0, 0), (W, 0), (W, H), (0, H)], color="light", width=style.AXIS, closed=True, layer=0)
    for x, y, t in NEEDLES:
        u, v = 0.42 * math.cos(math.radians(t)), 0.42 * math.sin(math.radians(t))
        a, b = 0.12 * v, -0.12 * u
        see.path([(x - u, y - v), (x - 0.85 * u + a, y - 0.85 * v + b), (x + 0.85 * u + a, y + 0.85 * v + b), (x + u, y + v),
                  (x + 0.85 * u - a, y + 0.85 * v - b), (x - 0.85 * u - a, y - 0.85 * v - b)],
                 closed=True, fill="#FBFCFD", color="#64748B", width=0.7)
    see.path([(0.3, 1.45), (0.65, 0.98), (3.48, 0.98), (3.83, 1.45)], width=1.2)
    see.text((W / 2, 0.45), "white needles", color="mutedtext")
    sticks(do, CAFFEINE, (W / 2, 2.9), scale=0.36)
    sticks(do, CAFFEINE, (W / 2, 1.22), scale=0.36, tilt=90)
    do.text((W / 2, 0.38), "flat, seen two ways", color="mutedtext")
    skeleton(symbols, CAFFEINE, (W / 2, 2.55))
    symbols.text((W / 2, 0.45), "lines and letters", color="mutedtext")
