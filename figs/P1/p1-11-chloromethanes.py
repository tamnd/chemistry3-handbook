"""P1, Chapter 11, fig:sha-chloromethanes. The dipole moments of methane with zero to four Cl, against equal arrows."""

import math

import numpy as np
from _p1_11c import MU

from chb.figlib import WIDE, domains, figure
from chb.figlib import physics as ph

MEASURED = [0, MU["CH3Cl"], MU["CH2Cl2"], MU["CHCl3"], 0]
CORNERS = np.array(domains.directions(4)[0])
EQUAL = [float(np.linalg.norm(1.87 * CORNERS[:n].sum(axis=0))) for n in range(5)]      # n equal arrows to n corners
assert [round(x, 2) for x in EQUAL] == [0, 1.87, 2.16, 1.87, 0]
assert abs(EQUAL[2] - 2 * 1.87 / math.sqrt(3)) < 1e-9


@figure("p1-11-chloromethanes", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="A graph of the dipole moment against the number of chlorine atoms, from zero to four. Equal arrows give 0, "
            "1.87, 2.16, 1.87 and 0 debye. The measured values are 0, 1.87, 1.60, 1.01 and 0.")
def chloromethanes(c):
    f = ph.Frame(c, (-0.25, 4.6), (0, 2.6))
    f.axes("", r"\mu", "", r"\mathrm{D}", xticks=[], yticks=[0, 0.5, 1, 1.5, 2, 2.5], grid=False)
    for n, name in enumerate((r"\mathrm{CH_4}", r"\mathrm{CH_3Cl}", r"\mathrm{CH_2Cl_2}", r"\mathrm{CHCl_3}", r"\mathrm{CCl_4}")):
        c.tick((n, 0), (0, 1))
        c.label((n, 0), name, pos="below", tick=True)
    c.path(list(enumerate(EQUAL)), color="ink", width=1.0, dash="dashed")
    c.path(list(enumerate(MEASURED)), color="accent", width=1.6)
    for n in range(5):
        if EQUAL[n] != MEASURED[n]:
            c.point((n, EQUAL[n]), r=2.6, hollow=True)
        c.point((n, MEASURED[n]), r=2.8, color="accent")
        if MEASURED[n]:
            c.text((n, MEASURED[n]), f"{MEASURED[n]:.2f}", pos=("above left", "below", "below left")[n - 1], color="accent", gap=5 if n > 1 else 3)
    c.text((2, EQUAL[2]), "equal arrows, 2.16", pos="above", gap=4)
    c.text((3, EQUAL[3]), "1.87", pos="above right", gap=3)
    c.text((1.45, 1.62), "measured", pos="below", color="accent", gap=4)
