"""P1, Chapter 3, fig:lim-lab-simulated-points. The promise of the equation and five simulated readings of the home lab."""

from _p1_03 import ACIDS, BEND, CO2, MARK, gas
from _p1_03_lab import LOSS, SCATTER

from chb.figlib import figure
from chb.figlib import physics as ph


@figure("p1-03-lab-simulated-points", size=(4.6, 2.4), kind="graph", aspect="auto",
        alt="A graph of the lost mass against the mass of citric acid with 2.0 g of baking soda. The line of the equation rises "
            "to 1.05 g at 1.525 g of acid and is level after that. Five simulated points with bars of 0.03 g lie a little below "
            "it: 0.31, 0.66, 0.96, 0.95 and 0.94 g.")
def lab_simulated_points(c):
    f = ph.Frame(c, (0, 3.3), (0, 1.25))
    f.axes(r"\text{acid}", r"\text{loss}", "g", "g", xticks=(0, 0.5, 1, 1.5, 2, 2.5, 3), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2),
           over=(0.12, 0.06))
    f.curve(([0, BEND, 3.2], [0, gas(BEND), gas(3.2)]), color=MARK)
    f.errorbars(ACIDS, LOSS, yerr=SCATTER, color=CO2)
    c.text(f(2.0, 1.13), "the promise", color=MARK, pos="right", gap=0, halo=True)
    c.text(f(1.85, 0.8), "five glasses, simulated", color=CO2, pos="right", gap=0, halo=True)
