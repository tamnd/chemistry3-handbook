"""P3, Chapter 5, fig:low-stairs, the still picture of interactive/p3-stairs-of-entropy. The entropy of butadiene and of water from the cold end to the gas."""

import math

from _p3_05 import HEAT, MATTER, WORK, S, curve, draw, page, physics, table, top, words

from chb.figlib import FULL, figure

M = 54.0993                                                       # g/mol with the joule of 1945
PATH = "data/P3/butadiene-1945/extract/heat-capacity.csv"
SOLID, LIQUID = ([tuple((T, M * cp, M * s)) for T, cp, s in table(PATH, "T_K", "C_int_J_per_g_K", "S_int_J_per_g_K", state=k)] for k in ("solid", "liquid"))
BOIL, JUMP = 268.74, 83.64
ICE = [(T, cp) for T, cp in table("data/P2/iapws-ice-water/extract/ice-heat-capacity.csv", "T_K", "Cp_J_per_mol_K")]
REST, MELT, STEAM, KETTLE = 3.4, 21.99, 108.95, 373.13


def ice():
    """The entropy of ice with its rest at zero: the areas between the lines of the table, and a third of the first value."""
    out = [(0.0, REST), (10.0, REST + ICE[1][1] / 3)]
    for a, b in zip(ICE[1:], ICE[2:]):
        k = (b[1] - a[1]) / (b[0] - a[0])                         # C is a line, so the area under C/T is this
        out.append((b[0], out[-1][1] + k * (b[0] - a[0]) + (a[1] - k * a[0]) * math.log(b[0] / a[0])))
    return out


@figure("p3-05-stairs-of-entropy", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="Entropy against temperature for two substances. Butadiene starts at zero, climbs to 85, jumps by 48.6 at 164 K, climbs to 187, jumps by 83.6 at 269 K and ends near 279 at 298 K. Water starts at "
            "3.4, climbs to 41.5, jumps by 22 at 273 K, climbs to 87 and jumps by 109 at 373 K.")
def stairs(c):
    page(c, FULL, 3.5)
    f = physics.Frame(c, (0, 400), (0, 300), box=(1.1, 1.1, 13.0, 7.9))
    f.axes("", "", "", "", xticks=(0, 50, 100, 150, 200, 250, 300, 350, 400), yticks=(0, 50, 100, 150, 200, 250, 300))
    m = SOLID[-1][0]
    solid, liquid = curve(lambda T: S(T, SOLID), 0, m), curve(lambda T: S(T, LIQUID), LIQUID[0][0], BOIL)
    top_of = liquid[-1][1] + JUMP
    assert abs(m - 164.24) < 0.02 and (round(solid[-1][1], 1), round(liquid[-1][1], 1), round(top_of, 1)) == (85.2, 186.7, 270.3), (solid[-1], liquid[-1], top_of)
    draw(c, f, [*solid, *liquid, (BOIL, top_of), (298.15, 278.8)], MATTER, 2.0)
    cold = ice()
    a = cold[-1][1]
    assert abs(a - REST - 38.0) < 0.2, a
    water = curve(lambda T: 69.95 + 75.4 * math.log(T / 298.15), 273.15, KETTLE, 40)
    assert abs(water[0][1] - a - MELT) < 0.3, (a, water[0])
    e = water[-1][1] + STEAM
    draw(c, f, [*cold, *water, (KETTLE, e), (400, e + 36 * math.log(400 / KETTLE))], WORK, 2.0)
    words(c, *f(62, 62), "butadiene", MATTER)
    words(c, *f(200, 18), "water", WORK)
    words(c, *(f(m, 110) + (-0.15, 0)), "melts, + 48.6", MATTER, pos="left")
    words(c, *(f(BOIL, 228) + (-0.15, 0)), "boils, + 83.6", MATTER, pos="left")
    words(c, *(f(273.15, 52) + (0.2, 0)), "melts, + 22.0", WORK, pos="right")
    words(c, *(f(KETTLE, 140) + (-0.15, 0)), "boils, + 109", WORK, pos="left")
    c.arrow(tuple(f(14, 27)), tuple(f(1.5, 6)), color=HEAT, width=1.2)
    words(c, *(f(14, 31) + (-0.05, 0.1)), "3.4", HEAT)
    top(c, 8.4, r"$S_\mathrm{m}$ \strut in J/(mol K)")
    words(c, 7.1, 0.35, "temperature in K")
