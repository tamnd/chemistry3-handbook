"""Two equations for calcium chloride that enters salt, and the three balances of each."""

from _m2_defects import *


@figure("m2-09-three-balances", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A table with two equations. The first one leaves out the empty place: its places are one for sodium and two for chloride, its mass is right, its charge is one positive. "
            "The second one has the empty place: two places of each kind, the same mass, charge zero.")
def balances(c):
    page(c, FULL, 2.2)
    w = [2.4, 4.7, 0.6, 5.0, 0.6]
    rows = [["", "a first try", "", "with an empty place", ""],
            [r"$\mathrm{CaCl_2} \rightarrow$", r"$\mathrm{Ca_{Na}^{\bullet} + 2\,Cl_{Cl}^{\times}}$", "", r"$\mathrm{Ca_{Na}^{\bullet} + V_{Na}^{\prime} + 2\,Cl_{Cl}^{\times}}$", ""],
            ["1  places", "1 for Na, 2 for Cl", "-", "2 for Na, 2 for Cl", "+"],
            ["2  mass", "1 Ca, 2 Cl", "+", "1 Ca, 2 Cl", "+"],
            ["3  charge", "$+1$", "-", "$+1 - 1 = 0$", "+"]]
    table(c, 0.15, 5.45, w, rows, line=0.98)
    c.segment((2.5, 0.6), (2.5, 5.4), color="#D5D9DE", width=0.6)
    c.segment((7.85, 0.6), (7.85, 5.4), color="#D5D9DE", width=0.6)
