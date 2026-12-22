"""P1, Chapter 11, fig:sha-three-views-water. A drop of water in three views."""

import math

from _p1_11c import BENT, MU, two

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

BLUE = "#7DB7DE"
SIDE = [(1.0, 8.0), (0.95, 7.6), (0.85, 7.2), (0.95, 6.7), (1.3, 6.1), (1.65, 5.4), (1.8, 4.7), (1.7, 4.0), (1.35, 3.4),
        (0.75, 3.0), (0, 2.88)]
for _ in range(3):                                           # cut the corners, so that the drop is smooth
    SIDE = [SIDE[0], *[q for (a, b), (e, f) in zip(SIDE, SIDE[1:], strict=False)
                       for q in ((0.75 * a + 0.25 * e, 0.75 * b + 0.25 * f), (0.25 * a + 0.75 * e, 0.25 * b + 0.75 * f))], SIDE[-1]]
# (x, y, turn): with the turn 90 the two H are on the right. Each row turns its H to the next O, and the rows alternate.
MOLECULES = [(1.7, 8.0, 78), (4.7, 8.1, 104), (7.7, 7.9, 82), (3.5, 5.1, -98), (6.6, 5.0, -80), (1.9, 2.0, 100),
             (4.9, 2.1, 80), (7.9, 2.0, 96)]


@figure("p1-11-three-views-water", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of a drop of water. What you see: a drop that hangs from a tap. What the particles do: eight bent "
            "molecules close together, the hydrogen side of each near the oxygen of the next. What the symbols say: the molecule with an "
            "arrow beside each bond and their sum, 1.85 debye.")
def three_views_water(see, do, symbols):
    ch.three_views(see, do, symbols, height=10)
    see.polygon([(3.8, 9.9), (6.2, 9.9), (6.2, 8.0), (3.8, 8.0)], fill="light", width=1.0)
    see.polygon([(5 + x, y) for x, y in SIDE] + [(5 - x, y) for x, y in SIDE[::-1]], fill=tint(BLUE, 0.5), color="#4B8DB8", width=1.0)
    see.text((5, 1.2), "a drop on a tap", pos="center")
    for x, y, a in MOLECULES:
        ch.molecule(do, (x, y), "H2O", r=0.75, turn=a, show="none")
    # the symbols: the two bonds with their measured angle, an arrow beside each, and the sum
    half, top, long = math.radians(BENT / 2), (5.0, 8.0), 3.0
    for s in (-1, 1):
        d = (s * math.sin(half), -math.cos(half))
        n = (s * math.cos(half), math.sin(half))
        symbols.segment((top[0] + 0.62 * d[0], top[1] + 0.62 * d[1]), (top[0] + 2.45 * d[0], top[1] + 2.45 * d[1]), width=1.2)
        symbols.text((top[0] + long * d[0], top[1] + long * d[1]), "H", pos="center")
        a = [(top[0] + r * d[0] + 0.75 * n[0], top[1] + r * d[1] + 0.75 * n[1]) for r in (0.5, 2.6)]
        symbols.arrow(a[0], a[1], width=1.0)
    symbols.text(top, "O", pos="center")
    symbols.arrow((5.0, 7.1), (5.0, 7.1 - 2.1 * two(1, BENT)), color="accent", width=2.0)
    symbols.text((5.0, 3.4), f"sum {MU['H2O']:.2f} D", pos="center", color="accent")
    symbols.label((5.0, 1.2), r"\mathrm{H_2O}", pos="center")
