"""P3, Chapter 6, fig:gib-three-views-cold-bag. The cold bag: the bag and a thermometer, the ions, the signs."""

import math

from _p3_06 import BAG, COLD, ENTROPY, FREE, HEAT, MATTER, STOCK, T25, WATER, bag, gibbs, ion, say, signed, thermometer, tint

from chb.figlib import FULL, figure
from chb.figlib.particles import three_views

H = 2.75
DH, DS = BAG
TS = T25 * DS / 1000
assert round(TS, 2) == 32.41 and round(gibbs(DH, DS), 2) == -6.72
LOOSE = ((5.6, 7.7, "+", 200), (7.3, 6.6, "-", 20), (8.8, 7.9, "+", 60), (5.9, 5.0, "-", 10), (8.5, 4.9, "+", -40), (7.1, 3.0, "-", -20), (5.2, 2.75, "+", 250), (9.0, 2.9, "-", 100))


@figure("p3-06-three-views-cold-bag", size=(FULL, H), panels=3, kind="three-views",
        alt="Left: a shut bag with a thermometer that stands low, and arrows of heat from the room into the bag. Middle: a corner of a crystal of plus and minus ions, and ions that "
            "have left it and move in the water. Right: the enthalpy is plus 25.69 kilojoules, T times the entropy is 32.41, so the Gibbs energy is minus 6.72.")
def cold_bag(see, do, symbols):
    see, do, symbols = three_views(see, do, symbols)
    bag(see, 5.4, 5.3, 4.6, 5.4, COLD)
    say(see, 5.4, 4.0, "shut", "mutedtext")
    thermometer(see, 5.4, 5.0, 2.2, 0.25, COLD)
    for x0, x1 in ((0.7, 2.7), (9.8, 8.1)):
        see.arrow((x0, 5.0), (x1, 5.0), color=HEAT, width=2.0)
    say(see, 1.5, 5.4, "$q$", HEAT, "above")
    say(see, 5.2, 1.25, "the room gives heat", "mutedtext")

    do.polygon([(0.3, 2.1), (9.8, 2.1), (9.8, 8.7), (0.3, 8.7)], fill=tint(WATER, 0.9), color=None)
    for i in range(4):
        for k in range(7):
            if i + max(0, k - 4) + max(0, 1 - k) < 4:
                plus = (i + k) % 2 == 0
                ion(do, 0.85 + 0.98 * i, 2.65 + 0.92 * k, "+" if plus else "-", MATTER if plus else STOCK, 0.44)
    for x, y, s, a in LOOSE:
        ion(do, x, y, s, MATTER if s == "+" else STOCK, 0.44)
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        do.arrow((x + 0.5 * u[0], y + 0.5 * u[1]), (x + 1.15 * u[0], y + 1.15 * u[1]), color="ink", width=0.8)
    say(do, 5, 1.25, "ions leave the crystal", "mutedtext")

    s = symbols
    for y, a, v, col in ((7.6, r"$\Delta H^\circ$", DH, HEAT), (6.4, r"$-T\,\Delta S^\circ$", -TS, ENTROPY)):
        say(s, 0.4, y, a, col, "right", gap=0)
        say(s, 9.7, y, f"${signed(v, 2)}$ kJ", col, "left", gap=0)
    s.segment((0.4, 5.6), (9.7, 5.6), color=STOCK, width=0.8)
    say(s, 0.4, 4.7, r"$\Delta G^\circ$", FREE, "right", gap=0)
    say(s, 9.7, 4.7, f"${signed(DH - TS, 2)}$ kJ", FREE, "left", gap=0)
    say(s, 5, 2.6, r"$\Delta G^\circ < 0$", FREE, size="large")
