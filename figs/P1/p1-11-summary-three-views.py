"""P1, Chapter 11, fig:sha-summary. Carbon dioxide and water in three views: the whole chapter in two rows."""

import math

from _p1_11c import BENT

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

COLOURS = "real"
BLUE = "#7DB7DE"
GAS = ((2.0, 11.0, 20), (6.6, 11.5, -50), (8.4, 8.4, 75), (3.9, 8.5, -15))
DROP = ((1.8, 4.6, 78), (4.8, 4.7, 104), (7.9, 4.5, 82), (3.3, 2.2, -98), (6.4, 2.1, -80))


def lewis(c, at, atoms, bonds, pairs):
    """A small Lewis structure: letters, lines (n for each bond) and lone pairs as two dots in a direction."""
    x0, y0 = at
    for a, b, n in bonds:
        (xa, ya), (xb, yb) = atoms[a][1], atoms[b][1]
        long = math.hypot(xb - xa, yb - ya)
        u = ((xb - xa) / long, (yb - ya) / long)
        for k in range(n):
            s = 0.32 * (k - (n - 1) / 2)
            c.segment((x0 + xa + 0.55 * u[0] - s * u[1], y0 + ya + 0.55 * u[1] + s * u[0]),
                      (x0 + xb - 0.55 * u[0] - s * u[1], y0 + yb - 0.55 * u[1] + s * u[0]), width=1.0)
    for name, (x, y) in atoms.values():
        c.text((x0 + x, y0 + y), name, pos="center")
    for who, a in pairs:
        x, y = atoms[who][1]
        d = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        for s in (-0.2, 0.2):
            c.point((x0 + x + 0.72 * d[0] - s * d[1], y0 + y + 0.72 * d[1] + s * d[0]), r=1.0)


@figure("p1-11-summary-three-views", size=(FULL, 3.1), panels=3, kind="three-views",
        alt="Two substances in three views. Carbon dioxide: a closed jar with a clear gas; straight molecules far apart; two groups at the "
            "carbon, 180 degrees, the two arrows cancel. Water: a glass of water; bent molecules close together, the hydrogen "
            "side of each toward an oxygen; four groups at the oxygen, 104.5 degrees, the two arrows add to 1.85 debye.")
def summary_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=13.0)
    see.path([(3.5, 11.6), (3.5, 11.1), (2.7, 10.5), (2.7, 7.4), (7.3, 7.4), (7.3, 10.5), (6.5, 11.1), (6.5, 11.6)], closed=True, width=1.2)
    see.polygon([(3.3, 11.6), (6.7, 11.6), (6.7, 12.3), (3.3, 12.3)], fill="light", width=1.0)
    see.text((5, 8.9), "a clear gas", pos="center", color="mutedtext", size="footnotesize")
    see.polygon([(3.0, 4.4), (7.0, 4.4), (6.6, 1.0), (3.4, 1.0)], fill=tint(BLUE, 0.45), color=None)
    see.path([(2.85, 5.6), (3.4, 1.0), (6.6, 1.0), (7.15, 5.6)], width=1.2)
    see.segment((3.0, 4.4), (7.0, 4.4), color="#4B8DB8", width=1.0)
    for x, y, a in GAS:
        ch.molecule(do, (x, y), "CO2", r=0.62, turn=a, show="none")
    for x, y, a in DROP:
        ch.molecule(do, (x, y), "H2O", r=0.95, turn=a, show="none")
    lewis(symbols, (5, 10.8), {"C": ("C", (0, 0)), "O": ("O", (-2.0, 0)), "P": ("O", (2.0, 0))}, (("C", "O", 2), ("C", "P", 2)),
          (("O", 120), ("O", 240), ("P", 60), ("P", 300)))
    symbols.arrow((3.1, 11.9), (4.7, 11.9), width=1.0)
    symbols.arrow((6.9, 11.9), (5.3, 11.9), width=1.0)
    symbols.text((5, 9.2), "2 groups, 180°", pos="center", size="footnotesize")
    symbols.text((5, 8.2), "sum 0", pos="center", color="accent", size="footnotesize")
    h = math.radians(BENT / 2)
    arm = (2.0 * math.sin(h), -2.0 * math.cos(h))
    lewis(symbols, (5, 5.4), {"O": ("O", (0, 0)), "H": ("H", (-arm[0], arm[1])), "K": ("H", arm)}, (("O", "H", 1), ("O", "K", 1)),
          (("O", 140), ("O", 40)))
    symbols.arrow((5, 4.6), (5, 3.0), color="accent", width=2.0)
    symbols.text((5, 2.1), "4 groups, 104.5°", pos="center", size="footnotesize")
    symbols.text((5, 1.1), "sum 1.85 D", pos="center", color="accent", size="footnotesize")
