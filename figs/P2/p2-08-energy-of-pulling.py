"""P2, Chapter 8, fig:pro-energy-of-pulling. Who pays when a proton leaves ethanoic acid in water. From nistwebbook2026."""

from _p2_08 import ACID, BASE

from chb.figlib import FULL, figure, tint

COST, BOND = 1457, 691                                 # kJ/mol: pull the gas molecule apart; the bond of a proton to one water
CROWD = COST - BOND
THERMAL = 8.314462618e-3 * 298                         # kJ/mol
assert CROWD == 766 and round(THERMAL, 2) == 2.48 and round(COST / THERMAL, -2) == 600


@figure("p2-08-energy-of-pulling", size=(FULL, 1.7), kind="graph",
        alt="Bars of energy on one scale. The upper bar is the cost of pulling a proton from ethanoic acid, 1457 kilojoules per mole. Below "
            "it two bars end to end have the same length: 691 for the new bond to one water molecule, and 766 for the pull of all the "
            "other water. The thermal energy, 2.48, is a thin line.")
def energy_of_pulling(c):
    unit, x0 = 14.0 / COST, 5.6

    def bar(y, a, b, colour, word, inside):
        c.polygon([(x0 + unit * a, y), (x0 + unit * b, y), (x0 + unit * b, y + 1.1), (x0 + unit * a, y + 1.1)], fill=tint(colour, 0.75), color=colour,
                  width=1.0)
        c.label((x0 + unit * (a + b) / 2, y + 0.55), inside, pos="center")
        if word:
            c.text((x0 - 0.3, y + 0.55), word, pos="left", gap=0)
    bar(4.6, 0, COST, ACID, "to pull it apart", r"1457\,\mathrm{kJ/mol}")
    bar(2.6, 0, BOND, BASE, "what comes back", r"691")
    bar(2.6, BOND, COST, BASE, "", r"766")
    c.text((x0 + unit * BOND / 2, 2.6), "one water takes the proton", pos="below", gap=4)
    c.text((x0 + unit * (BOND + COST) / 2, 2.6), "the crowd of water around the ions", pos="below", gap=4)
    c.polygon([(x0, 0), (x0 + unit * THERMAL, 0), (x0 + unit * THERMAL, 1.1), (x0, 1.1)], fill="ink", color="ink", width=0.5)
    c.text((x0 - 0.3, 0.55), "thermal energy", pos="left", gap=0)
    c.label((x0 + 0.3, 0.55), r"2.48", pos="right", gap=0)
