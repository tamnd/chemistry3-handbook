"""P1, Chapter 3, fig:lim-bend. The mass of the gas against the mass of the acid, for 2.00 g of soda.

The moving figure interactive/limit-lab has the same line for other masses of soda.
"""

from _p1_03 import ACID, ACIDS, BEND, CO2, SODA, gas

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TOP = gas(3)
assert round(TOP, 3) == 1.048 and abs(gas(BEND) - TOP) < 1e-12
ALT = ("A graph of the computed mass of carbon dioxide against the mass of citric acid from 0 to 3.2 g, for 2.00 g of "
       "soda. A straight line rises from zero to 1.048 g at 1.525 g of acid. From there on it is flat. The five "
       "glasses are points on it: three on the slope and two on the flat part.")


@figure("p1-03-bend-in-the-line", size=(4.6, 2.5), alt=ALT, kind="graph", aspect="auto")
def bend_in_the_line(c):
    ph.plot_frame(c, 0, 3.4, 0, 1.3, xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3], yticks=[0, 0.25, 0.5, 0.75, 1, 1.25],
                  x="m(\\mathrm{acid})", y="m(\\mathrm{CO_2})", xunit="g", yunit="g")
    c.path([(0, 0), (BEND, TOP), (3.3, TOP)], color=CO2, width=1.6)
    c.segment((BEND, 0), (BEND, TOP), color="muted", width=0.7, dash="dashed")
    for k, a in enumerate(ACIDS):
        c.point((a, gas(a)), color=CO2, r=2.2)
        c.text((a, gas(a)), f"{k + 1}", pos="above", color=CO2)
    c.text((0.44, 0.12), "the acid runs out", color=ACID, pos="right")
    c.text((1.62, 0.6), "the soda runs out", color=SODA, pos="right")
