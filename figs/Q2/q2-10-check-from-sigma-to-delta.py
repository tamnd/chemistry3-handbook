"""Q2, Chapter 10, fig:irn-check-sigma. Five carbon atoms with their shieldings and the reference."""

from _q2_10 import FULL, HYBRID, carbon, grid_table, page, tms

from chb.figlib import figure


PICK = (("methanol", "CH3", "methanol, CH$_3$"), ("ethane", "CH3", "ethane, CH$_3$"), ("propane", "CH2", "propane, CH$_2$"), ("ethanol-anti", "CH2", "ethanol, CH$_2$"), ("acetone", "CO", "acetone, C=O"))


@figure("q2-10-check-from-sigma-to-delta", size=(FULL, 2.45), kind="drawing",
        alt="A table with two columns, the carbon atom and its shielding in ppm: methanol, ethane, the middle atom of propane, the CH2 group of ethanol, the C=O "
            "atom of acetone, and as the last row tetramethylsilane, the reference.")
def fig(c):
    page(c, FULL, 2.45)
    grid_table(c, [[name, f"{carbon(m)[k]:.1f}".replace("-", "$-$")] for m, k, name in PICK] + [["reference: (CH$_3$)$_4$Si", f"{tms():.1f}"]],
               ["carbon atom", "shielding / ppm"], [5.2, 3.6], (2.0, 5.55), height=0.75, color=HYBRID)
