"""S13, Chapter 4, fig:iso-three-views-chlorine-gas. Chlorine in a closed tube, in three views."""

import math

from _s13_04 import HEAVY, ISO, LIGHT, WALL, atom, places_of

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

A, B = (round(s) for *_, s in ISO["Cl"])
assert (A, B) == (76, 24) and WALL["Cl"] == "35.45"
PAIRS = ((2.1, 7.7, 20), (5.2, 7.9, 75), (8.0, 7.2, 140), (1.8, 4.9, 100), (4.9, 5.4, 10), (8.1, 4.4, 60), (2.6, 2.1, 150), (5.7, 2.6, 110))
SECOND = places_of(16, 4)
KINDS = [[(2 * k + j) in SECOND for j in (0, 1)] for k in range(8)]
assert sum(map(sum, KINDS)) == 4 and any(sum(k) == 2 for k in KINDS) is False


@figure("s13-04-three-views-chlorine-gas", size=(FULL, 2.6), panels=3, kind="three-views",
        alt="Chlorine in three views. What you see: a pale yellow green gas in a closed glass tube. What the particles do: eight pairs of atoms fly "
            "about. Twelve atoms are light with 35 and four are heavy with 37. What the symbols say: chlorine-35 with 76 percent, "
            "chlorine-37 with 24 percent, and the wall table prints 35.45.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    see.path([(3.3, 1.9), (3.3, 7.2), (4.3, 8.1), (4.3, 8.7), (5.7, 8.7), (5.7, 8.1), (6.7, 7.2), (6.7, 1.9), (6.0, 1.2), (4.0, 1.2)], closed=True,
             color="ink", width=1.2, fill=tint("#A3B42A", 0.55))
    see.text((5, 0.55), "a gas in a closed tube", pos="center", size="footnotesize")
    for (x, y, t), kinds in zip(PAIRS, KINDS, strict=True):
        u, v = 0.52 * math.cos(math.radians(t)), 0.52 * math.sin(math.radians(t))
        for s, heavy in zip((-1, 1), kinds, strict=True):
            atom(do, x + s * u, y + s * v, 0.55, HEAVY if heavy else LIGHT, 37 if heavy else 35)
    do.text((5, 0.55), "the atoms go in pairs", pos="center", size="footnotesize")
    symbols.label((5, 7.6), rf"^{{35}}\mathrm{{Cl}}:\ {A}\,\%", pos="center", color=LIGHT)
    symbols.label((5, 6.3), rf"^{{37}}\mathrm{{Cl}}:\ {B}\,\%", pos="center", color=HEAVY)
    symbols.label((5, 4.2), r"\mathrm{Cl}\quad 35.45", pos="center", size="large")
    symbols.text((5, 3.1), "on the wall", pos="center", size="footnotesize", color="mutedtext")
