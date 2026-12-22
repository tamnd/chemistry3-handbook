"""F4, Chapter 7, fig:arr-water-dipole. The arrows of water in both habits. Angle 104.5 degrees, 1.51 D and 1.85 D (P1, Chapter 11)."""

import numpy as np
from _f4_arrows import INK, crossed
from _f4_tags import STRUT, page

from chb.figlib import FULL, figure, molecules

H = 1.8
HALF = np.radians(104.48 / 2)
BOND = 1.85 / (2 * np.cos(HALF))          # the dipole moment of one O-H bond, in debye


@figure("f4-07-water-dipole", size=(FULL, H), aspect="auto", kind="structure",
        alt="A water molecule twice, with oxygen above and the two hydrogen atoms below. Left, this series: a thin arrow beside each "
            "bond from oxygen to hydrogen, and a thick arrow down for the sum. Right, the other habit: thin arrows with a cross from "
            "hydrogen to oxygen, and a thick one up. The sum is 1.85 debye in both.")
def water_dipole(c):
    page(c, FULL, H)
    assert abs(BOND - 1.51) < 0.005
    c.segment((6.73, 0.2), (6.73, 4.4), color="light", width=0.8)
    size = 1.0                             # cm for 1 D
    for x0, old in ((2.3, False), (9.05, True)):
        o = np.array([x0, 3.1])
        c.text((x0 + 0.9, 4.25), STRUT + ("with a cross" if old else "this series"), pos="center")
        for s in (-1, 1):
            u = np.array([s * np.sin(HALF), -np.cos(HALF)])
            h = o + 1.75 * u
            c.segment(o + 0.22 * u, h - 0.2 * u, width=0.8)
            molecules._letters(c, h, "H")
            n = np.array([s * np.cos(HALF), np.sin(HALF)])
            p, q = o + 0.12 * u + 0.36 * n, o + (0.12 + size * BOND) * u + 0.36 * n
            if old:
                crossed(c, q, p, INK, 1.0)
            else:
                c.path([p, q], color=INK, width=1.0, arrow="->")
        molecules._letters(c, o, "O")
        top, low = o + [0, -0.75], o + [0, -0.75 - size * 1.85]
        if old:
            crossed(c, low, top, INK, 2.2)
        else:
            c.path([top, low], color=INK, width=2.2, arrow="->")
        c.text((x0 + 0.25, 0.8), "the sum, 1.85 D", pos="right", gap=0, color=INK)
        c.text((x0 + 1.85, 2.9), "one bond, 1.51 D", pos="right", gap=0, color="muted")
        c.label((x0, 3.6), r"\delta^-", pos="center")
        for s in (-1, 1):
            c.label((x0 + s * 1.95, 1.8), r"\delta^+", pos="center")
