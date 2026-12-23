"""S13, Chapter 3, fig:zed-three-views-carbon. A pencil line in three views."""

import math

from _s13 import ELECTRON, PROTON
from _s13_03 import row

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch


@figure("s13-03-three-views-carbon", size=(FULL, 2.4), panels=3, kind="three-views",
        alt=("Three views of a pencil line. What you see: a grey line on paper and the tip of a pencil. What the particles do: "
             "carbon atoms in a pattern of hexagons, each a pale cloud with a red dot in the middle. What the symbols say: C, Z = 6, "
             "that is six protons in each atom."))
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.8)
    see.curve([(1.0, 3.0), (2.6, 4.2), (4.2, 3.4), (5.9, 4.7)], color="#6B7280", width=2.4)
    a = math.radians(48)
    u, v = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))

    def at(s, t):
        return 5.9 + s * u[0] + t * v[0], 4.7 + s * u[1] + t * v[1]

    see.polygon([at(0, 0), at(1.3, 0.55), at(1.3, -0.55)], color="ink", width=0.8, fill=tint("#CA8A04", 0.8))
    see.polygon([at(0, 0), at(0.45, 0.19), at(0.45, -0.19)], color="ink", width=0.6, fill="ink")
    see.polygon([at(1.3, 0.55), at(1.3, -0.55), at(4.4, -0.55), at(4.4, 0.55)], color="ink", width=0.8, fill=tint("#CA8A04", 0.35))
    see.text((4.0, 1.6), "a grey line", pos="center")
    d = 1.5
    for j in range(5):
        for i in range(5):
            for k in range(2):
                x = 0.2 + d * math.sqrt(3) * (i - 0.5 * (j % 2)) + 0.65
                y = 1.0 + 1.5 * d * j + d * k
                if 0.8 < x < 9.2 and 0.8 < y < 9.0:
                    do.circle((x, y), 0.8, color=tint(ELECTRON, 0.4), width=0.5, fill=tint(ELECTRON, 0.84))
                    do.circle((x, y), 0.14, color=None, fill=PROTON)
    symbols.label((5, 7.4), r"\mathrm{C}", pos="center", size="Large")
    symbols.label((5, 5.6), r"Z = 6", pos="center")
    row(symbols, "p", 6, 2.5, 3.8, step=1.0, r=0.42)
    symbols.text((5, 2.2), "6 protons", pos="center")
