"""S15, Chapter 5, fig:pct-three-views-chalk. A lump of chalk, its ions, and its slip."""

import math

from _s15_05 import shares

from chb.figlib import FULL, elements, figure, tint
from chb.figlib import chem as ch

P = shares({"Ca": 1, "C": 1, "O": 3})


@figure("s15-05-three-views-chalk", size=(FULL, 2.5), panels=3, kind="three-views",
        alt="Chalk in three views. What you see: a white lump. What the particles are: calcium ions and carbonate ions in turn, each carbonate with one C, three O and the charge 2 minus. "
            "What the symbols say: CaCO3, with Ca 40.0, C 12.0 and O 48.0 percent.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.0)
    see.path([(1.2, 2.6), (2.0, 5.6), (3.9, 7.2), (6.3, 6.9), (8.4, 5.2), (8.9, 3.0), (7.2, 1.9), (3.4, 1.7)], closed=True, width=1.0, fill=tint("ink", 0.93))
    see.path([(2.0, 5.6), (4.6, 5.0), (6.3, 6.9)], width=0.5, color="muted")
    see.path([(4.6, 5.0), (5.2, 3.2), (3.4, 1.7)], width=0.5, color="muted")
    see.path([(5.2, 3.2), (8.9, 3.0)], width=0.5, color="muted")
    see.text((5.0, 0.8), "a lump of chalk")
    for i in range(4):
        for j in range(3):
            x, y = 1.55 + 2.3 * i, 2.3 + 2.45 * j
            if (i + j) % 2 == 0:
                elements.atom(do, (x, y), "Ca", r=0.85, charge=2)
            else:
                for a in (90, 210, 330):
                    elements.atom(do, (x + 0.68 * math.cos(math.radians(a)), y + 0.68 * math.sin(math.radians(a))), "O", r=0.52, show="mark")
                elements.atom(do, (x, y), "C", r=0.4, show="mark")
                do.text((x + 1.0, y + 1.02), r"$2-$", size="small")
    symbols.label((5.0, 7.6), r"\mathrm{CaCO_3}", pos="center")
    for y, s in zip((5.6, 4.0, 2.4), P, strict=True):
        symbols.label((3.0, y), rf"\mathrm{{{s}}}", pos="center")
        symbols.text((6.3, y), rf"{P[s]:.1f}\,\%")
    symbols.text((5.0, 0.8), "the slip")
