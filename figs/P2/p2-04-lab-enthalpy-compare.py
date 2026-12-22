"""P2, Chapter 4, fig:why-lab-enthalpy-compare. The enthalpy from the simulated cup against the table."""

from _p2_04 import SURR, WATER
from _p2_04_lab import DH, DH_FAR, OWN, U_OWN

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

SHORT = {"NaCl": "table salt", "Epsom": "Epsom salt", "Baking": "baking soda", "Dry": "dry soda", "Crystals": "soda crystals"}
assert abs(OWN["Epsom"] - DH["Epsom"]) < 2 * U_OWN["Epsom"] < DH["Epsom"] - DH_FAR["Epsom"]


@figure("p2-04-lab-enthalpy-compare", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="The enthalpy of dissolving from the simulated cup against the value from the table, in kilojoules for each mole. Five "
            "filled points with error bars lie on or near the line of equal values: dry soda at minus 28, table salt at 3, Epsom "
            "salt at 17, baking soda at 18 and soda crystals at 67. An open circle for Epsom salt with much water lies at 12, "
            "beside the line.")
def lab_enthalpy_compare(c):
    pl.plot_frame(c, -40, 80, -40, 80, x="\\mathrm{table}", y="\\mathrm{cup}", xunit="kJ/mol", yunit="kJ/mol",
                  xticks=(-40, -20, 0, 20, 40, 60), yticks=(-40, -20, 0, 20, 40, 60))
    c.segment((-36, -36), (76, 76), color="muted", width=0.8)
    for k, x in DH.items():
        colour = SURR if x < 0 else WATER
        c.segment((x, OWN[k] - U_OWN[k]), (x, OWN[k] + U_OWN[k]), color=colour, width=1.2)
        c.point((x, OWN[k]), r=2.0, color=colour)
    c.point((DH_FAR["Epsom"], OWN["Epsom"]), hollow=True, r=2.0, color=WATER)
    for k, dx, dy, pos in (("NaCl", 3, -1, "right"), ("Epsom", -14, 14, "left"), ("Baking", 3, -1, "right"), ("Dry", 3, -1, "right"),
                           ("Crystals", -3, 1, "left")):
        c.text((DH[k] + dx, OWN[k] + dy), SHORT[k], pos=pos)
    for x in (DH_FAR["Epsom"], DH["Epsom"]):
        c.segment((DH["Epsom"] - 13, OWN["Epsom"] + 13), (x - 0.8, OWN["Epsom"] + 3), color="muted", width=0.5)
