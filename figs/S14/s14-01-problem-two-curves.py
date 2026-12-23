"""S14, Chapter 1, fig:tie-problem-two-curves. The curves of F2 (P) and Br2 (Q), without their names: the shorter bond is the cheaper one."""

import math

from _s14 import morse
from _s14_01 import EV, MARK, PRICE, PUSH, WAVE, page, well

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def halogen(length, waves, mass, price):
    """Length in pm, vibration in waves for a centimetre (NIST Chemistry WebBook), mass of one atom in u, price in eV."""
    depth = price - 3.7 / EV + waves * WAVE / 2
    stiff = mass / 2 * 1.66053907e-27 * (2 * math.pi * 2.99792458e10 * waves) ** 2
    return depth, morse(length, depth, math.sqrt(stiff / (2 * depth * 1.602176634e-19)) * 1e-12)


P, first = halogen(141.193, 916.64, 18.9984, PRICE["F-F"])
Q, second = halogen(228.10, 325.32, 78.9183, PRICE["Br-Br"])
assert (f"{P:.2f}", f"{Q:.2f}") == ("1.66", "1.98")


@figure("s14-01-problem-two-curves", size=(WIDE, 2.35), kind="graph",
        alt="Two curves of energy against distance. P has its lowest point near 140 pm at about minus 1.7 eV. Q has it near 230 pm at about "
            "minus 2.0 eV, and it is dashed.")
def two_curves(c):
    page(c, WIDE, 2.35)
    f = ph.Frame(c, (0, 500), (-2.5, 0.5), box=(1.1, 0.75, 9.4, 5.3))
    f.axes("d", "E", "pm", "eV", xticks=(0, 100, 200, 300, 400, 500), yticks=(-2.5, -2, -1.5, -1, -0.5, 0, 0.5))
    well(f, first, 90, 500, colour=MARK)
    well(f, second, 150, 500, colour=PUSH, dash="dashed")
    c.text(f(132, -1.75), "P", pos="left", color=MARK)
    c.text(f(238, -2.1), "Q", pos="right", color=PUSH)
