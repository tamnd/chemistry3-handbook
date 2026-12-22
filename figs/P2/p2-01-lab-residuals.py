"""P2, Chapter 1, fig:eqp-lab-residuals. How far each simulated loss lies below the promise of the equation."""

from _p2_01 import CO2, KEPT, MARK
from _p2_01_lab import GAP, SCATTER, SODA

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ALT = ("A graph of the measured loss less the promised loss against the mass of soda, for six simulated cups with error bars of 0.04 g. All six "
       "points lie below zero, between minus 0.09 and minus 0.20 g. A dashed line at minus 0.15 g is the gas that stays in the water.")
assert (round(min(GAP), 2), round(max(GAP), 2)) == (-0.20, -0.09)


@figure("p2-01-lab-residuals", size=(FULL, 2.1), aspect="auto", alt=ALT, kind="graph")
def lab_residuals(c):
    f = ph.Frame(c, (0, 11), (-0.3, 0.1))
    f.axes(r"\text{soda}", r"\text{loss} - \text{promise}", "g", "g", xticks=range(0, 11, 2), yticks=(-0.3, -0.2, -0.1, 0, 0.1),
           over=(0.3, 0.05))
    c.segment(f(0, 0), f(10.7, 0), color=MARK, width=1.2)
    c.segment(f(0, -KEPT), f(10.7, -KEPT), color="muted", width=0.9, dash="dashed")
    f.errorbars(SODA, GAP, yerr=SCATTER, color=CO2, r=2.4)
    c.text(f(0.2, 0.045), "the promise", pos="right", color=MARK, gap=0, halo=True)
    c.text(f(0.2, -0.245), "the gas that 100 mL of water can hold", pos="right", color="muted", gap=0, halo=True)
