"""T3, Chapter 11, fig:fpr-three-products. An account with one arrow of current and three products. No plant is shown."""

from _t3 import ENERGY, MASS, arrow, box, dotted_box, page, says, words
from _t3_11 import CL2, NAOH, OUT, H2
from _t3_numbers import molar

from chb.figlib import figure

SALT, WATER_IN = 2 * molar("NaCl") / CL2, 2 * molar("H2O") / CL2
assert abs(SALT + WATER_IN - sum(OUT.values())) < 1e-9 and (round(SALT, 2), round(WATER_IN, 2)) == (1.65, 0.51)
assert (round(CL2, 1), round(2 * NAOH, 1), round(H2, 2)) == (70.9, 80.0, 2.02)


@figure("t3-11-three-products-one-current", size=(5.3, 2.9), kind="drawing",
        alt="A box with the words one plant and a dotted line around it. From the left come 1.65 kilograms of salt and 0.51 kilograms of water. From above comes a wavy red arrow, 2.5 kilowatt hours. To the right leave three arrows: chlorine 1.00 kilogram, sodium hydroxide 1.13 kilograms, hydrogen 0.028 kilograms.")
def fig(c):
    page(c, 5.3, 2.9)
    box(c, 6.2, 3.4, 2.8, 2.6, "one plant", strong=True)
    dotted_box(c, 4.5, 1.8, 7.9, 5.0)
    for y, t in ((4.0, "salt 1.65 kg"), (2.8, "water 0.51 kg")):
        arrow(c, [(3.2, y), (4.75, y)])
        words(c, 3.05, y, t, pos="left")
    arrow(c, [(6.2, 6.4), (6.2, 4.75)], "energy")
    words(c, 6.5, 6.1, "current, 2.5 kWh", pos="right", colour=ENERGY)
    for y, t, m, w in ((4.3, "chlorine", "1.00 kg", 3.0), (3.4, "sodium hydroxide", "1.13 kg", 3.4), (2.5, "hydrogen", "0.028 kg", 0.8)):
        arrow(c, [(7.65, y), (9.0, y)], colour=MASS, width=w)
        words(c, 9.15, y, t, pos="right")
        words(c, 13.1, y, m, pos="left")
    says(c, 13.2, 0.6, "computed from the atoms; the current is our round number")
