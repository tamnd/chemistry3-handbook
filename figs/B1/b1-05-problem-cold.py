"""B1, Chapter 5, fig:fld-problem-cold. A protein that opens in the heat and in the cold: -200 kJ/mol at 320 K, and -8 kJ/(mol K) for the heat capacity."""

import math

import numpy as np
from _b1 import PROTEIN, STRUT, page
from _b1_03 import graph
from _b1_05 import COLD, HOT
from chb.figlib import FULL, figure


def balance(t, heat=-200.0, middle=320.0, cp=-8.0):
    """The balance of folding at t kelvin, with a heat that changes with the temperature."""
    return heat + cp * (t - middle) - t * (heat / middle + cp * math.log(t / middle))


@figure("b1-05-problem-cold", size=(FULL, 3.0), kind="graph",
        alt="A graph of the balance of folding in kilojoules per mole against the temperature from minus 15 to 65 degrees Celsius. The curve comes down from above, crosses zero near 0 degrees, is lowest, minus 7.6, near 23 degrees, "
            "and crosses zero again near 47 degrees.")
def draw(c):
    page(c, FULL, 3.0)
    at = graph(c, 1.4, 1.35, 11.3, 5.3, (-20, 70), (-10, 15), range(-20, 71, 10), range(-10, 16, 5), "temperature in °C", "balance of folding, $\\Delta G$ in kJ/mol", fx=lambda v: f"${v}$",
               fy=lambda v: f"${v:+d}$" if v else "$0$", zero=True)
    t = [v for v in np.linspace(-19, 66, 341) if balance(v + 273.15) < 14.6]
    y = [balance(v + 273.15) for v in t]
    assert round(min(y), 1) == -7.6 and abs(t[int(np.argmin(y))] - 23) < 1 and abs(balance(320)) < 1e-9 and abs(balance(273.15)) < 0.5
    c.path([at(*q) for q in zip(t, y)], color=PROTEIN, width=2.2)
    c.text(at(23, 12.4), STRUT + "above the line: the open chain is better", color="mutedtext")
    c.text(at(23, -1.6), STRUT + "folded is better", color="mutedtext")
    c.text(at(-4.5, 3.4), STRUT + "opens in the cold", pos="right", color=COLD, gap=6)
    c.text(at(49, 3.4), STRUT + "opens in the heat", pos="left", color=HOT, gap=6)
