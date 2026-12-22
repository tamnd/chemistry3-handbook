"""F1, Chapter 5, fig:are-units-of-areas. Six graphs of chemistry and what the area under each one is."""

from chb.figlib import FULL, figure, table

ROWS = (("heat capacity (J/K)", "temperature (K)", "J", "heat"),
        ("current (A)", "time (s)", "A s = C", "charge"),
        ("rate (mol/(L s))", "time (s)", "mol/L", "what has reacted"),
        ("pressure (Pa)", "volume (m³)", "Pa m³ = J", "work"),
        ("power (W)", "time (s)", "W s = J", "energy"),
        ("signal (mV)", "time (s)", "mV s", "grows with the amount"))


@figure("f1-05-units-of-areas", size=(FULL, 2.0), kind="drawing",
        alt="A table with four columns: what goes up on the graph, what goes to the right, the unit of the area, and what the area "
            "is. Current against time gives ampere seconds, which are coulombs, the charge. A rate against time gives moles per "
            "litre, what has reacted. Pressure against volume gives joules, the work.")
def units_of_areas(c):
    t = table.Table(c, ROWS, pad=0.18, head=("up", "to the right", "unit of area", "what the area is"), align="left", height=0.6)
    t.tint(col=2)
