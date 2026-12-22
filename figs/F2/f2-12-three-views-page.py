"""F2, Chapter 12, fig:nbk-three-views. One event on one page: what the eye saw, a picture of the particles, and a line of symbols."""

import math

from _f2_12 import INK, PAPER, STEEL, WATER, hand

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

ch.conserved({"Na+": 1, "Cl-": 1}, {"NaCl": 1})


@figure("f2-12-three-views-page", size=(FULL, 2.6), panels=3, kind="three-views",
        alt="Three views of salt that is left when the water has gone. What you see: small white cubes in a dish, with the note: Friday 17 April, white cubes, about 1 mm. What the particles do: sodium and "
            "chloride ions stand side by side in rows, and one more of each arrives from the water. What the symbols say: Na+ in water and Cl- in water give solid NaCl.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    see.path([(5 + 4.2 * math.cos(math.pi * i / 30), 5.6 + 2.3 * math.sin(math.pi * i / 30)) for i in range(60)], closed=True, fill=tint(STEEL, 0.8), color=STEEL, width=1.0)
    for x, y, a in ((3.4, 5.2, 0.9), (4.9, 6.2, 0.75), (5.6, 4.6, 1.0), (6.9, 5.9, 0.8), (3.9, 6.6, 0.55), (4.5, 4.4, 0.5), (6.7, 4.9, 0.5)):
        d = 0.3 * a
        see.polygon([(x - a / 2, y - a / 2), (x + a / 2, y - a / 2), (x + a / 2, y + a / 2), (x - a / 2, y + a / 2)], fill="white", width=0.7)
        see.polygon([(x - a / 2, y + a / 2), (x + a / 2, y + a / 2), (x + a / 2 + d, y + a / 2 + d), (x - a / 2 + d, y + a / 2 + d)], fill="white", width=0.7)
        see.polygon([(x + a / 2, y - a / 2), (x + a / 2 + d, y - a / 2 + d), (x + a / 2 + d, y + a / 2 + d), (x + a / 2, y + a / 2)], fill=tint(STEEL, 0.75), width=0.7)
    see.polygon([(0.5, 0.4), (9.5, 0.4), (9.5, 2.7), (0.5, 2.7)], fill=PAPER, width=0.7)
    hand(see, 5, 2.05, "Fri 17: white cubes,", pos="center")
    hand(see, 5, 1.05, "about 1 mm", pos="center")
    do.polygon([(0.1, 0.1), (9.9, 0.1), (9.9, 9.0), (0.1, 9.0)], fill=tint(WATER, 0.88), color=None)
    r = {"Cl-": 1.13, "Na+": 0.77}
    for j in range(3):
        for i in range(5 if j < 2 else 2):
            ch.molecule(do, (1.2 + 1.9 * i, 1.25 + 1.9 * j), "Cl-" if (i + j) % 2 == 0 else "Na+", r=r["Cl-" if (i + j) % 2 == 0 else "Na+"], show="symbol")
    for p, k, to in (((5.0, 8.1), "Cl-", (5.0, 6.35)), ((7.6, 7.7), "Na+", (6.95, 6.0))):
        ch.molecule(do, p, k, r=r[k], show="symbol")
        do.arrow((p[0] - (0.12 if k == "Na+" else 0), p[1] - r[k] - 0.1), to, color=INK, width=1.3)
    symbols.text((5, 7.4), r"$\mathrm{Na^+(aq)}$", gap=0)
    symbols.text((5, 6.2), r"$+$", gap=0)
    symbols.text((5, 5.0), r"$\mathrm{Cl^-(aq)}$", gap=0)
    symbols.arrow((5, 4.1), (5, 2.7), color="ink", width=1.4)
    symbols.text((5, 1.8), r"$\mathrm{NaCl(s)}$", gap=0)
