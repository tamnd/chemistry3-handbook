"""P1, Chapter 9, fig:bon-problem-curves. The curves of two molecules without their names: O2 and Cl2."""

import math

from _p1_09 import ENERGY, LENGTH, PULL, PUSH

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

# The number of waves of the vibration in 1/cm, NIST Chemistry WebBook, and the masses of the atoms in g/mol.
WAVES, MASS = {"O2": 1580.19, "Cl2": 559.7}, {"O2": 15.995, "Cl2": 34.969}


def morse(name):
    """The curve of Morse with the measured length, depth and stiffness of the molecule, in pm and kJ/mol."""
    d, deep = LENGTH[name], ENERGY[name] - 3.7 + WAVES[name] * 0.01196266 / 2          # the depth for the nuclei at rest
    stiff = MASS[name] / 2 * 1e-3 * (2 * math.pi * 2.99792458e10 * WAVES[name]) ** 2   # J/m2 for one mole
    a = math.sqrt(stiff / (2 * deep * 1e3)) * 1e-12                                    # 1/pm
    return lambda x: deep * ((1 - math.exp(-a * (x - d))) ** 2 - 1), d, deep


@figure("p1-09-problem-curves", size=(WIDE, 2.4), kind="graph",
        alt="Two curves of the energy of two atoms against their distance. Curve A has its lowest point at 121 pm and "
            "about 500 kJ/mol below zero. Curve B has its lowest point at 199 pm and about 245 kJ/mol below zero.")
def problem_curves(c):
    f = ph.Frame(c, (80, 400), (-560, 130), box=(0, 0, 8.0, 5.0))
    f.axes("d", "E", "pm", "kJ/mol", xticks=range(100, 401, 50), yticks=range(-500, 101, 100), grid=True)
    for name, letter, colour, at in (("O2", "A", PULL, (150, -430)), ("Cl2", "B", PUSH, (232, -225))):
        curve, d, deep = morse(name)
        assert abs(curve(d) + deep) < 1e-9
        low = next(x for x in range(80, 400) if curve(x) < 125)
        f.curve(curve, low, 400, color=colour, width=1.5)
        c.label(f(*at), letter, color=colour, pos="right")
