"""T3, Chapter 4, fig:svt-heat-to-boil. Heat to turn one kilogram of six liquids into vapour."""

from _t3 import ENERGY, WATER, page, says
from _t3_04 import HEAT, Paper, bar, beside

from chb.figlib import figure


@figure("t3-04-heat-to-boil", size=(5.3, 2.9), kind="graph", aspect="auto",
     alt="Six bars of the heat to boil one kilogram, in megajoules: water 2.26, ethanol 0.84, acetone 0.50, ethyl acetate 0.36, toluene 0.36, hexane 0.33.")
def boil(c):
    page(c, 5.3, 2.9)
    p = Paper(c, (3.4, 12.4), (1.35, 6.4), (0, 2.5), (6, 0))
    p.bottom((0, 0.5, 1, 1.5, 2, 2.5), "heat to boil 1 kg at its boiling point, in MJ", grid=True)
    for k, n in enumerate(("water", "ethanol", "acetone", "ethyl acetate", "toluene", "hexane")):
        v = HEAT[n] / 1000
        q = p.at(v, k + 0.5)
        bar(c, 3.4, q[1] - 0.27, q[0] - 3.4, 0.54, WATER if n == "water" else ENERGY)
        beside(c, (3.4, q[1]), n, "left", 0.2)
        beside(c, q, f"{v:.2f}", "right", 0.15)
    says(c, 13.2, 6.95, "measured values")
