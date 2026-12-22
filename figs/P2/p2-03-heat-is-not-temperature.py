"""P2, Chapter 3, fig:hea-heat-is-not-temperature. A spark at 1000 °C and a bath at 40 °C, with the energy of each above
the room as the area of a square."""

import math

from _p2_03 import C_WATER, MASS, RED, WATER, cp

from chb.figlib import WIDE, figure, tint

C_IRON = cp("Fe(cr)") / MASS["Fe"]                     # J/(g K), at 25 °C
SPARK = 8 * math.pi / 6 * 0.010 ** 3                   # g, a ball of iron 0.10 mm wide, 8 g/cm3
E_SPARK = SPARK * C_IRON * (1000 - 20)                 # J
E_BATH = 100e3 * C_WATER * (40 - 20)                   # J, 100 L
assert round(C_IRON, 2) == 0.45 and round(E_SPARK * 1000, 1) == 1.8 and round(E_BATH / 1e6, 1) == 8.4
SIDE = 3.0               # cm, the square of the bath as it is printed
TINY = SIDE * math.sqrt(E_SPARK / E_BATH) * 1e4        # micrometres, the square of the spark
assert 0.4 < TINY < 0.5


@figure("p2-03-heat-is-not-temperature", size=(WIDE, 2.5), kind="drawing",
        alt="Two thermometers and two squares. The spark is at 1000 degrees Celsius and the bath at 40 degrees. The "
            "square for the energy of the bath, 8.4 megajoules, is large. The square for the energy of the spark, 1.8 "
            "millijoules, is a place with nothing to see, because it is too small to print.")
def heat_is_not_temperature(c):
    c.fixed = 1.0
    for x, t, name, value in ((0.9, 1000, "a spark", r"1000\,\mathrm{^\circ C}"),
                              (5.6, 40, "a deep bath", r"40\,\mathrm{^\circ C}")):
        c.path([(x, 0.3), (x, 3.3), (x + 0.26, 3.3), (x + 0.26, 0.3)], width=0.7, fill="white")
        c.segment((x + 0.13, 0.3), (x + 0.13, 0.3 + 2.8 * t / 1000), color=RED, width=2.6)
        c.circle((x + 0.13, 0.15), 0.24, width=0.7, fill=RED)
        c.label((x + 0.13, 3.35), value, pos="above")
        c.text((x + (1.6 if t > 500 else 2.3), 4.35), name)
    c.path([(6.6, 0), (6.6 + SIDE, 0), (6.6 + SIDE, SIDE), (6.6, SIDE)], closed=True, color=WATER, width=0.8,
           fill=tint(WATER, 0.75))
    c.label((6.6 + SIDE / 2, SIDE / 2), r"8.4\ \mathrm{MJ}", pos="center")
    c.arrow((3.1, 1.3), (3.1, 0.1), color="muted", width=0.7)
    c.label((3.1, 1.65), r"1.8\ \mathrm{mJ}", pos="center")
    c.text((3.1, -0.25), "too small to print", color="muted")
