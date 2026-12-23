"""S13, Chapter 12, fig:dec-three-views-decay. An old watch with radium paint, one decay of radium-226, and its two sums."""

import math

from _s13_12 import ALPHA, heap, nuclide, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

GLOW, DARK = "#65A30D", "#1F2937"
assert 226 == 222 + 4 and 88 == 86 + 2


@figure("s13-12-three-views-decay", size=(FULL, 2.7), panels=3, kind="three-views",
        alt="One decay in three views. What you see: an old watch in the dark, whose numbers and hands shine pale green. What the "
            "particles do: a large nucleus with 88 protons and 138 neutrons becomes one with 86 protons and 136 neutrons, and a "
            "packet of two protons and two neutrons flies away. What the symbols say: radium-226 with the proton number 88 gives "
            "radon-222 with 86 and helium-4 with 2. 226 is 222 plus 4, and 88 is 86 plus 2.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.6)
    see.path([(0.05, 0.05), (9.95, 0.05), (9.95, 9.55), (0.05, 9.55)], closed=True, color=None, fill=DARK)
    x, y = 5, 4.8
    for s in (-1, 1):
        see.path([(x - 1.3, y + 3.2 * s), (x + 1.3, y + 3.2 * s), (x + 1.1, y + 4.7 * s), (x - 1.1, y + 4.7 * s)], closed=True, color="#6B7280", width=0.7, fill="#374151")
    see.circle((x, y), 3.7, color="#9CA3AF", width=1.6, fill="#111827")
    for h in range(12):
        a = math.radians(90 - 30 * h)
        u, v = math.cos(a), math.sin(a)
        see.circle((x + 3.0 * u, y + 3.0 * v), 0.42, color=None, fill=tint(GLOW, 0.1), opacity=0.35)
        if h % 3:
            see.circle((x + 3.0 * u, y + 3.0 * v), 0.2, color=None, fill="#D9F99D")
        else:
            see.label((x + 2.95 * u, y + 2.95 * v), str(h or 12), pos="center", color="#D9F99D", size="footnotesize")
    see.segment((x, y), (x - 1.35, y + 0.95), color="#D9F99D", width=2.6)
    see.segment((x, y), (x + 1.5, y + 1.9), color="#D9F99D", width=1.8)
    see.circle((x, y), 0.2, color="#D9F99D", fill="#D9F99D", width=0.4)
    r = 0.122
    a = heap(do, 2.6, 6.9, 88, 138, r)
    do.text((5.0, 8.7), "radium", pos="right", size="footnotesize")
    do.text((5.0, 7.9), "88 protons", pos="right", size="footnotesize")
    do.text((4.7, 0.7), "86 protons", pos="right", size="footnotesize")
    do.arrow((2.6, 6.9 - a - 0.15), (2.6, 6.9 - a - 0.75), color="ink", width=1.0)
    heap(do, 2.6, 2.35, 86, 136, r)
    heap(do, 7.6, 4.0, 2, 2, r)
    do.arrow((4.9, 3.05), (7.1, 3.83), color=ALPHA, width=1.1)
    do.text((4.7, 1.5), "radon", pos="right", size="footnotesize")
    do.text((7.7, 5.0), "alpha", pos="center", size="footnotesize", color=ALPHA)
    symbols.label((5, 6.9), nuclide("Ra", 226, 88) + r" \to " + nuclide("Rn", 222, 86) + "+" + nuclide("He", 4, 2), pos="center", size="footnotesize")
    symbols.label((5, 4.6), "226 = 222 + 4", pos="center", size="footnotesize")
    symbols.label((5, 3.0), "88 = 86 + 2", pos="center", size="footnotesize")
