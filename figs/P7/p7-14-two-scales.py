"""P7, Chapter 14, fig:abs-two-scales. Seven couples between two rulers."""

from _p7 import page
from _p7_14 import ABS, COUPLES, STRUT, level, rung, say

from chb.figlib import FULL, figure

NAMES = {"Na": (r"$\mathrm{Na^+}$, Na", 0), "Zn": (r"$\mathrm{Zn^{2+}}$, Zn", 0), "H": (r"$\mathrm{H^+}$, $\mathrm{H_2}$", 0), "Cu": (r"$\mathrm{Cu^{2+}}$, Cu", 1),
         "Ag": (r"$\mathrm{Ag^+}$, Ag", 0), "O2": (r"$\mathrm{O_2}$, $\mathrm{H_2O}$", 1), "F2": (r"$\mathrm{F_2}$, $\mathrm{F^-}$", 0)}
LEFT, RIGHT = 3.9, 9.6


@figure("p7-14-two-scales", size=(FULL, 3.6), kind="graph",
        alt="Two vertical rulers with seven levels between them. Left, volts against hydrogen, from -4 at the top to 3 at the bottom. Right, electronvolts below rest outside, from 0 at the top to -8 at the bottom. "
            "From the top: sodium -2.71 and -1.73, zinc -0.76 and -3.68, hydrogen 0 and -4.44, copper 0.34 and -4.78, silver 0.80 and -5.24, oxygen and water 1.23 and -5.67, fluorine 2.89 and -7.33.")
def scales(c):
    page(c, FULL, 3.6)

    def y(e):
        return 8.0 + 0.92 * e

    c.arrow((LEFT, y(0) + 0.15), (LEFT, y(-8.1)), width=0.9)
    c.arrow((RIGHT, y(-8.1)), (RIGHT, y(0) + 0.35), width=0.9)
    for v in range(-4, 4):
        h = y(level(v))
        c.segment((LEFT - 0.1, h), (LEFT, h), width=0.7)
        say(c, (LEFT - 0.1, h), (f"+{v}" if v > 0 else f"−{-v}" if v else "0"), pos="left", gap=2)
    for e in range(-8, 1):
        c.segment((RIGHT, y(e)), (RIGHT + 0.1, y(e)), width=0.7)
        say(c, (RIGHT + 0.1, y(e)), f"−{-e}" if e else "0", gap=2)
    c.segment((LEFT, y(0)), (RIGHT, y(0)), dash="dashed", width=1.2)
    c.text(((LEFT + RIGHT) / 2, y(0) + 0.3), STRUT + "an electron at rest outside")
    for k, (name, right) in NAMES.items():
        h, m = y(level(COUPLES[k])), 8.2 if right else 5.4
        rung(c, LEFT, m - 0.85, h, color="accent")
        rung(c, m + 0.85, RIGHT, h, color="accent")
        c.text((m, h), STRUT + name)
    for k, t in enumerate(("potential", "against", "hydrogen, V")):
        say(c, (0.3, y(level(0)) + 0.4 - 0.4 * k), t, gap=0)
    for k, t in enumerate(("energy of the", "electron, eV")):
        say(c, (10.8, y(level(0)) + 0.2 - 0.4 * k), t, gap=0)
    assert abs(y(level(0)) - y(-ABS)) < 1e-9
