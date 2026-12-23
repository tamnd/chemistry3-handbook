"""E1, Chapter 8, fig:lau-hard-water. Twelve soap ions in soft water, and the same with four calcium ions: eight are lost."""

from _e1 import ion, page, polar, surfactant, water
from _e1_08 import STRUT

from chb.figlib import FULL, figure

SOAP, CALCIUM = 12, 4
LOST = 2 * CALCIUM
assert SOAP - LOST == 4


@figure("e1-08-ten-litres", size=(FULL, 2.45), kind="particles",
        alt="Left: soft water with twelve soap ions, all free. Right: hard water with the same twelve. Each of four calcium ions holds two of them, "
            "and four soap ions are left.")
def ten_litres(c):
    page(c, FULL, 2.45)
    for x0, head, foot in ((0.1, "soft water", "12 soap ions can work"), (6.9, "hard water", "4 can work, 8 are lost to calcium")):
        water(c, x0, 0.75, x0 + 6.45, 5.55, skin=False)
        c.text((x0 + 3.22, 5.88), STRUT + head)
        c.text((x0 + 3.22, 0.35), STRUT + foot)
    turn = (20, 160, 300, 75, 200, 330, 110, 250, 10, 180, 45, 285)
    for k in range(SOAP):
        surfactant(c, polar((0.95 + 1.6 * (k % 4), 4.7 - 1.55 * (k // 4)), turn[k], -0.45), turn[k], -1, 0.95, 0.16, bend=18 * (-1) ** k)
    for k in range(CALCIUM):
        p = (8.6 + 3.05 * (k % 2), 4.75 - 0.95 * (k // 2) - 0.02)
        for s in (1, -1):
            surfactant(c, (p[0] + 0.42 * s, p[1]), 0 if s > 0 else 180, -1, 0.85, 0.16, bend=10 * s)
        ion(c, p, r"\mathrm{Ca^{2+}}", r=0.27)
    for p, a in (((7.75, 2.75), 335), ((10.2, 2.3), 20), ((9.2, 1.45), 190), ((12.6, 1.35), 160)):
        surfactant(c, p, a, -1, 0.95, 0.16, bend=18)
