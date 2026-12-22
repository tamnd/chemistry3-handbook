"""P1, Chapter 1, fig:ato-summary. Three roads to the atom in three views: fixed portions, grains that thin out, a room."""

import random

from _p1_01 import ATOM, COLUMN, COPPER, FACE, GRAIN, MARK, OXYGEN, edge

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

COLOURS = "real"   # dark mode of the site keeps them

assert f"{OXYGEN['CO']:.2f}" == "1.33" and f"{OXYGEN['CO2']:.2f}" == "2.66" and round(edge("Cu")) == 228
assert COLUMN[1][1] == 47 and f"{ATOM['Cu']:.1f}" == "63.5"
ROWS = (12.4, 7.4, 2.4)                         # the middle of the three rows


@figure("p1-01-summary-three-views", size=(FULL, 3.1), panels=3, kind="three-views",
        alt="Three rows in three views. Two bars of oxygen, 1.33 g and 2.66 g for 1 g of carbon; a molecule with one and one with "
            "two atoms of oxygen; the ratio 1 to 2. A column of orange grains, dense below and thin above; one grain with "
            "molecules that hit it; half for each 29.3 micrometres. A cube of copper of 8.96 g; a layer of its atoms; "
            "the room is M divided by the density and by the number in a mole.")
def summary(see, do, symbols):
    ch.three_views(see, do, symbols, height=15.2)
    for c in (see, do, symbols):
        for y in (4.95, 9.95):
            c.segment((0, y), (10, y), color="light", width=0.6)
    a, b, d = ROWS
    c, u = see, 2.45
    for y, n, words in ((a + 0.35, 1, "1.33 g"), (a - 1.55, 2, "2.66 g")):
        for k in range(n):
            x = 0.6 + k * 1.332 * u
            c.path([(x, y), (x + 1.332 * u, y), (x + 1.332 * u, y + 1.2), (x, y + 1.2)], closed=True, fill=FACE["O"], width=0.7)
        c.text((0.6 + 1.332 * u * n, y + 0.6), words, pos="right")
    rnd = random.Random(3)
    c.path([(2.6, b - 2.0), (7.4, b - 2.0), (7.4, b + 2.0), (2.6, b + 2.0)], closed=True, fill=tint(MARK, 0.9), width=0.8)
    for n, lo in ((30, 0), (14, 1), (7, 2), (3, 3)):
        for _ in range(n):
            c.circle((rnd.uniform(2.8, 7.2), b - 1.95 + lo + rnd.uniform(0.1, 0.9)), 0.12, fill=GRAIN, color=None)
    s, t = 2.7, 0.8
    x, y = 3.2, d - 1.85
    for pts, light in (([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], 0.55),
                       ([(x, y + s), (x + s, y + s), (x + s + t, y + s + t), (x + t, y + s + t)], 0.7),
                       ([(x + s, y), (x + s + t, y + t), (x + s + t, y + s + t), (x + s, y + s)], 0.4)):
        c.polygon(pts, fill=tint(COPPER, light), width=0.8)
    c.text((x + s / 2, y + s / 2), "8.96 g", halo=False)
    c.text((x + s + t + 0.2, y + s / 2 + 0.4), "1 cm", pos="right", gap=0)
    c = do
    ch.molecule(c, (5, a + 0.95), "CO", r=0.62)
    ch.molecule(c, (5, a - 0.95), "CO2", r=0.62)
    c.circle((5, b), 1.0, fill=tint(GRAIN, 0.35), color=GRAIN, width=1.0)
    for px, py, qx, qy in ((2.2, 1.2, 1.0, -0.45), (2.6, -0.9, 0.95, 0.35), (7.6, 0.9, -0.95, -0.3), (7.4, -1.3, -0.9, 0.5),
                           (4.4, 1.75, 0.2, -0.5), (5.9, -1.75, -0.3, 0.55), (1.2, 0.1, 0.9, 0.0), (8.8, -0.2, -0.9, 0.0)):
        c.circle((px, b + py), 0.2, fill=tint(MARK, 0.6), color=MARK, width=0.6)
        c.arrow((px + 0.28 * qx, b + py + 0.28 * qy), (px + qx, b + py + qy), color=MARK, width=0.9)
    r = 0.62
    for j in range(3):
        for i in range(6 - j % 2):
            c.circle((1.9 + (j % 2) * r + 2 * r * i, d - 1.08 + 1.732 * r * j), r, fill=tint(COPPER, 0.35), color=COPPER, width=0.8)
    c = symbols
    for y, first, second in ((a, "x_1 : x_2", "1 : 2"), (b, "N_0 \\to \\tfrac{1}{2} N_0", "29.3\\ \\text{µm}"),
                             (d, "V_1 = \\frac{M}{\\rho N_\\mathrm{A}}", "(0.228\\ \\mathrm{nm})^3")):
        c.label((5, y + 0.85), first, pos="center")
        c.label((5, y - 1.05), second, pos="center")
