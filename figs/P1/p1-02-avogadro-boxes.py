"""P1, Chapter 2, fig:mol-avogadro-boxes. Equal boxes of three gases have equal numbers and unequal masses."""

from _p1_02 import GAS, GAS_MASS

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("p1-02-avogadro-boxes", size=(FULL, 2.3), kind="particles",
        alt="Three equal boxes with eight molecules each: hydrogen, oxygen and carbon dioxide. For boxes of one litre "
            "the amounts are 0.040, 0.040 and 0.041 mol, and the masses 0.081, 1.292 and 1.784 g.")
def avogadro_boxes(c):
    for k, g in enumerate(("H2", "O2", "CO2")):
        x = 6.6 * k
        vessel = ch.box(c, x, 0, x + 5.6, 4.4)
        ch.fill(c, vessel, {g: 8}, r=0.36, seed=3 + k)
        c.label((x + 2.8, 4.95), "8\\ " + ch.tex(g), pos="center")
        c.text((x + 2.8, -0.62), f"one litre: {GAS_MASS[g] / GAS[g]:.3f} g")
