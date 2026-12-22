"""P2, Chapter 12, fig:cor-which-ion-first. Salt water between two metals: the shortest climb comes first."""

from _p2_12_push import CL, ELECTRON, H_7, NA, O_7

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("p2-12-which-ion-first", size=(FULL, 3.2), kind="graph",
        alt="A scale of potentials with minus at the top. Four rungs: sodium at minus 2.71 volts, water to hydrogen at "
            "minus 0.41, water to oxygen at plus 0.81, and chloride to chlorine at plus 1.36. Three arrows climb: from "
            "oxygen to hydrogen 1.23 volts, from chlorine to hydrogen 1.77 volts, and from chlorine to sodium 4.07 volts.")
def ladder(c):
    f = ph.Frame(c, (0, 1), (1.7, -3.0), box=(0, 0, 8.6, 6.0))
    c.arrow((0, 6.1), (0, -0.2), width=0.9)
    for v in (-3, -2, -1, 0, 1):
        y = f(0, v)[1]
        c.segment((-0.08, y), (0.08, y), width=0.8)
        c.text((-0.2, y), str(v).replace("-", "−"), pos="left", gap=0, size="footnotesize")
    c.text((-0.2, 6.5), "potential in V", pos="right", gap=0)
    for v, name in ((NA, r"$\mathrm{Na^{+}}$ to $\mathrm{Na}$"), (H_7, r"water to $\mathrm{H_2}$"), (O_7, r"water to $\mathrm{O_2}$"),
                    (CL, r"$\mathrm{Cl^{-}}$ to $\mathrm{Cl_2}$")):
        y = f(0, v)[1]
        c.segment((0, y), (8.6, y), width=1.4)
        c.text((8.8, y), name, pos="right", gap=0)
    for x, a, b, name in ((1.6, O_7, H_7, "1.23 V"), (4.0, CL, H_7, "1.77 V"), (6.6, CL, NA, "4.07 V")):
        c.arrow((x, f(0, a)[1] + 0.05), (x, f(0, b)[1] - 0.06), color=ELECTRON, width=1.8)
        c.text((x + 0.2, (f(0, 0)[1] + f(0, H_7)[1]) / 2 if x < 6 else f(0, -1.4)[1]), name, pos="right", gap=0)
