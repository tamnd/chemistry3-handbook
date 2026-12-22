"""F2, Chapter 8, fig:dis-three-views. One extraction in three views: two layers, dots that share themselves, and the ratio."""

import random

from _f2_08 import WATER, tint
from _f2_08_funnel import LIGHT, OIL, WET

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

UP, LOW = 24, 8
assert UP == 3 * LOW


@figure("f2-08-three-views-extraction", size=(FULL, 2.6), panels=3, kind="three-views",
        alt="Three views of an extraction. What you see: a glass with two layers of the same height. What the particles do: 24 dots in the upper layer and 8 in the lower, with arrows both ways across the "
            "border. What the symbols say: K is the concentration in the solvent over the concentration in the water, 3, and the share left is one over one plus K V over W.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    for y, fill in ((1.0, WET), (3.6, OIL)):
        see.path([(2.4, y), (7.6, y), (7.6, y + 2.6), (2.4, y + 2.6)], closed=True, color=None, fill=fill)
        see.segment((2.4, y + 2.6), (7.6, y + 2.6), color="muted", width=0.8)
    see.path([(2.1, 8.2), (2.4, 7.9), (2.4, 1.0), (7.6, 1.0), (7.6, 7.9), (7.9, 8.2)], width=1.1)
    rng = random.Random(3)
    do.path([(0.4, 0.4), (9.6, 0.4), (9.6, 4.6), (0.4, 4.6)], closed=True, color=None, fill=tint(WATER, 0.82))
    do.path([(0.4, 4.6), (9.6, 4.6), (9.6, 8.8), (0.4, 8.8)], closed=True, color=None, fill=tint(LIGHT, 0.75))
    do.segment((0.4, 4.6), (9.6, 4.6), color="muted", width=0.8)
    for n, y in ((LOW, 0.4), (UP, 4.6)):
        cells = [(i, j) for i in range(9) for j in range(4) if (i not in (3, 5) or j not in ((3,) if y < 1 else (0,)))]
        for i, j in rng.sample(cells, n):
            do.circle((0.95 + 1.01 * i + rng.uniform(-0.2, 0.2), y + 0.62 + 0.98 * j + rng.uniform(-0.15, 0.15)), 0.24, fill="#7A2A6B", color="#7A2A6B", width=0.2)
    do.arrow((4.0, 3.9), (4.0, 5.4), color="ink", width=1.2)
    do.arrow((6.0, 5.4), (6.0, 3.9), color="ink", width=1.2)
    symbols.text((5, 7.2), r"$K = \dfrac{c_\mathrm{solvent}}{c_\mathrm{water}} = 3$", gap=0)
    symbols.text((5, 4.5), r"left: $\dfrac{1}{1 + KV/W}$", gap=0)
    symbols.text((5, 2.0), r"$V = W$: \ $\dfrac{1}{4}$", gap=0)
