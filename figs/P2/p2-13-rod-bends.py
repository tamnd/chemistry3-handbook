"""P2, Chapter 13, fig:sea-rod-bends. Carbon dioxide takes up water: the straight molecule has to bend."""

from _p2_13 import BICARB, GAS

from chb.figlib import FULL, figure, molecules
from chb.figlib import chem as ch

ch.conserved({"CO2": 1, "H2O": 1}, {"HCO3-": 1, "H+": 1})


@figure("p2-13-rod-bends", size=(FULL, 1.6), kind="structure",
        alt="Structural formulas. Left, carbon dioxide, a straight rod with 180 degrees at the carbon atom, and a water molecule. "
            "An arrow, with 19 seconds for one half. Right, hydrogencarbonate, a flat ion with three oxygen atoms around "
            "the carbon atom and 120 degrees between them, and a hydrogen ion.")
def rod_bends(c):
    c.fixed = 1.0
    for name, x, y in (("carbon-dioxide", 0.4, 0), ("water", 4.2, 0), ("hydrogencarbonate", 9.0, 0.0)):
        mol = molecules.structure(f"structures/{name}.yaml")
        molecules._place(c, x, y, lambda cc, p, mol=mol: molecules.lewis(cc, mol, at=p))
    c.label((3.55, 0), "+", pos="center")
    c.arrow((5.9, 0), (8.3, 0), width=1.2)
    c.text((7.1, 0.3), "one half in 19 s", pos="center")
    c.label((12.3, 0), "+\\ " + ch.tex("H+"), pos="center")
    c.text((1.5, -1.35), "straight, 180°", pos="center", color=GAS)
    c.text((9.9, -1.35), "flat, 120°", pos="center", color=BICARB)
