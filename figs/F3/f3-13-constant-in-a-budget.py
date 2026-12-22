"""F3, Chapter 13, fig:con-constant-in-a-budget. The amount of a gas in a syringe: four lines, and one of them has no length."""

from _f3_13 import DOUBT, READ, tint
from _f3_13c import GAS, U_GAS

from chb.figlib import FULL, figure


@figure("f3-13-constant-in-a-budget", size=(FULL, 1.95), kind="graph",
        alt="Five bars in percent. Volume: 1.00. Pressure: 0.20. Temperature: 0.17. Gas constant: 0. Together: 1.03.")
def constant_in_a_budget(c):
    x0, u = 5.3, 6.2
    for i, (name, value) in enumerate([*GAS.items(), ("together", U_GAS)]):
        y, colour = 4.5 - 0.68 * i, DOUBT if name == "together" else READ
        c.text((0, y), name, pos="right", gap=0)
        if value:
            c.polygon([(x0, y - 0.21), (x0 + u * value, y - 0.21), (x0 + u * value, y + 0.21), (x0, y + 0.21)], fill=tint(colour, 0.35), color=colour, width=0.8)
        c.text((x0 + u * value + 0.15, y), f"{value:.2f}" if value else "0", pos="right", gap=0)
    c.segment((x0, 1.45), (x0, 4.8), width=0.8)
    c.text((0, 0.95), "Relative uncertainties in percent.", pos="right", gap=0)
