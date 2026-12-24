"""P7, Chapter 3, fig:com-root-or-cube. A fixed neighbour gives the cube root, the cloud gives the root."""

from _p7 import STRUT, ion, page
from _p7_03 import names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

assert round(10 ** (1 / 3), 2) == 2.15 and round(10**0.5, 2) == 3.16


@figure("p7-03-root-or-cube", size=(FULL, 2.7), kind="graph",
        alt="Left: plus and minus ions in even rows, with the same distance d between all neighbours. Right: the energy against the molality from 0 "
            "to 0.1 mol/kg, 1 for both pictures at 0.01. At 0.1 the full curve of the cloud has 3.16 and the dashed curve of the crystal 2.15.")
def root(c):
    page(c, FULL, 2.7)
    for i in range(4):
        for j in range(4):
            ion(c, 1.0 + 1.1 * i, 1.9 + 1.1 * j, 1 if (i + j) % 2 == 0 else -1, 0.2)
    ph.dimension(c, (1.0, 5.75), (2.1, 5.75), "d")
    c.text((2.65, 0.95), STRUT + "energy with one over $d$:")
    c.text((2.65, 0.45), STRUT + "the cube root")
    f = ph.Frame(c, (0, 0.1), (0, 3.5), box=(7.0, 1.35, 11.6, 5.8))
    f.axes("", "", "", "", xticks=(0, 0.02, 0.04, 0.06, 0.08, 0.1), yticks=(0, 1, 2, 3), over=0.15)
    names(c, f, "molality, mol/kg", "energy, compared with 0.01", down=0.85, up=0.25)
    xs = [0.1 * (k / 200) ** 3 for k in range(201)]
    f.curve((xs, [(x / 0.01) ** 0.5 for x in xs]))
    f.curve((xs, [(x / 0.01) ** (1 / 3) for x in xs]), color="ink", dash="dashed", width=1.1)
    c.circle(f(0.01, 1), 0.08, fill="ink")
    c.text(f(0.1, 3.16), "3.16", pos="right", color="accent", gap=4)
    c.text(f(0.1, 2.154), "2.15", pos="right", gap=4)
    c.text(f(0.045, 2.75), STRUT + "cloud", color="accent")
    c.text(f(0.07, 1.6), STRUT + "crystal")
